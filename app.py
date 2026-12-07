import secrets
from functools import wraps

from flask import (
    Flask, render_template, request, redirect,
    url_for, session, flash, jsonify, abort
)

from config import Config, BASE_DIR
from database import get_connection, init_db
from auth import register_user, login_user
from security import (
    generate_csrf_token,
    validate_username,
    validate_email,
    validate_password,
)
from courses import get_courses
from lessons import get_lesson
from labs import LABS
from quizzes import QUIZZES
from lesson_quizzes import LESSON_QUIZZES
from quiz_storage import save_quiz_result
from progression import calculate_level, calculate_progress
from lesson_progress import complete_lesson, count_completed_lessons
from certificates import issue_certificate


app = Flask(__name__)
app.config.from_object(Config)
init_db()


@app.before_request
def set_language():
    language = request.args.get("lang")

    if language in ("ar", "en"):
        session["language"] = language


@app.context_processor
def inject_csrf_token():
    if "csrf_token" not in session:
        session["csrf_token"] = generate_csrf_token()

    return {"csrf_token": session["csrf_token"]}


def csrf_is_valid():
    submitted = request.form.get("csrf_token", "")
    saved = session.get("csrf_token", "")

    return bool(saved) and secrets.compare_digest(submitted, saved)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("يرجى تسجيل الدخول أولاً.")
            return redirect(url_for("login"))

        return view(*args, **kwargs)

    return wrapped


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "success",
        "project": "CYBER-LAB-v2"
    })


@app.route("/courses")
def courses():
    language = session.get("language", "ar")

    return render_template(
        "courses.html",
        courses=get_courses(language)
    )


@app.route("/courses/<course_key>")
def course_detail(course_key):
    course_list = get_courses(session.get("language", "ar"))

    course = next(
        (item for item in course_list if item["key"] == course_key),
        None
    )

    if course is None:
        abort(404)

    return render_template(
        "courses.html",
        courses=[course]
    )


@app.route("/lesson/<course_key>/<lesson_id>")
def lesson_detail(course_key, lesson_id):
    lesson = get_lesson(course_key, lesson_id)

    if lesson is None:
        abort(404)

    language = session.get("language", "ar")

    title_key = "title_en" if language == "en" else "title_ar"
    description_key = (
        "description_en" if language == "en" else "description_ar"
    )
    content_key = "content_en" if language == "en" else "content_ar"

    return render_template(
        "lesson.html",
        lesson=lesson,
        course_key=course_key,
        title=lesson.get(title_key, lesson_id),
        description=lesson.get(description_key, ""),
        content=lesson.get(content_key, "")
    )

@app.route(
    "/lesson/<course_key>/<lesson_id>/complete",
    methods=["POST"]
)
@login_required
def complete_lesson_route(course_key, lesson_id):
    if not csrf_is_valid():
        abort(400)

    if get_lesson(course_key, lesson_id) is None:
        abort(404)

    return redirect(url_for(
        "lesson_quiz",
        course_key=course_key,
        lesson_id=lesson_id
    ))


@app.route("/lesson/<course_key>/<lesson_id>/quiz", methods=["GET", "POST"])
@login_required
def lesson_quiz(course_key, lesson_id):
    lesson = get_lesson(course_key, lesson_id)
    quiz = LESSON_QUIZZES.get(lesson_id)

    if lesson is None:
        abort(404)

    if quiz is None:
        flash("اختبار هذا الدرس قيد الإعداد حاليًا.")
        return redirect(url_for(
            "lesson_detail",
            course_key=course_key,
            lesson_id=lesson_id
        ))

    language = session.get("language", "ar")
    questions = quiz.get("questions", [])

    if request.method == "POST":
        if not csrf_is_valid():
            abort(400)

        score = 0
        results = []

        for index, question in enumerate(questions):
            options_key = "options_en" if language == "en" else "options_ar"
            explanation_key = "explanation_en" if language == "en" else "explanation_ar"
            question_key = "question_en" if language == "en" else "question_ar"
            options = question.get(options_key, question.get("options_ar", []))

            try:
                selected = int(request.form.get(f"answer_{index}", ""))
            except (TypeError, ValueError):
                selected = -1

            valid = 0 <= selected < len(options)
            correct = question.get("answer", -1)
            is_correct = valid and selected == correct

            if is_correct:
                score += 1

            results.append({
                "question": question.get(question_key, ""),
                "selected_text": options[selected] if valid else (
                    "Not answered" if language == "en" else "لم تتم الإجابة"
                ),
                "correct_text": options[correct] if isinstance(correct, int) and 0 <= correct < len(options) else "",
                "is_correct": is_correct,
                "explanation": question.get(explanation_key, "")
            })

        try:
            save_quiz_result(
                user_id=session["user_id"],
                quiz_key=f"lesson_{lesson_id}",
                title=f"CYBER-LAB:lesson_{lesson_id}",
                score=score,
                total=len(questions),
                award_xp=False
            )
        except Exception:
            app.logger.exception("Could not save lesson quiz result")

        passed = score >= 4

        if passed:
            success, reward = complete_lesson(
                session["user_id"],
                course_key,
                lesson_id
            )
            if success and reward > 0:
                flash(f"اجتزت الاختبار وأكملت الدرس! حصلت على {reward} XP.")
            elif success:
                flash("اجتزت الاختبار، والدرس مكتمل سابقًا.")
            else:
                flash("اجتزت الاختبار، لكن تعذّر تسجيل إكمال الدرس.")

            if success:
                certificate_status, certificate_code = issue_certificate(
                    session["user_id"], course_key
                )
                if certificate_status == "issued":
                    flash(f"تهانينا! صدرت شهادتك: {certificate_code}")

        return render_template(
            "lesson_quiz_result.html",
            quiz_title=quiz.get("title_en" if language == "en" else "title_ar", lesson_id),
            score=score,
            total=len(questions),
            results=results,
            passed=passed,
            course_key=course_key,
            lesson_id=lesson_id,
            is_ar=language != "en"
        )

    safe_questions = []
    for question in questions:
        options_key = "options_en" if language == "en" else "options_ar"
        question_key = "question_en" if language == "en" else "question_ar"
        safe_questions.append({
            "question": question.get(question_key, ""),
            "options": question.get(options_key, question.get("options_ar", []))
        })

    return render_template(
        "lesson_quiz.html",
        quiz_title=quiz.get("title_en" if language == "en" else "title_ar", lesson_id),
        quiz_key=lesson_id,
        questions=safe_questions,
        course_key=course_key,
        lesson_id=lesson_id
    )

@app.route("/labs")
def labs():
    return render_template("labs.html", labs=LABS)


@app.route("/quizzes")
def quizzes():
    quiz_list = {}

    for key, quiz in QUIZZES.items():
        quiz_list[key] = {
            "title_ar": quiz.get("title_ar", key),
            "title_en": quiz.get("title_en", key),
            "questions": [{} for _ in quiz.get("questions", [])]
        }

    return render_template(
        "quizzes.html",
        quizzes=quiz_list
    )


@app.route("/quiz/<quiz_key>", methods=["GET", "POST"])
def quiz_detail(quiz_key):
    quiz = QUIZZES.get(quiz_key)

    if quiz is None:
        abort(404)

    questions = quiz.get("questions", [])
    language = session.get("language", "ar")

    if request.method == "POST":
        if not csrf_is_valid():
            abort(400)

        score = 0
        results = []

        for index, question in enumerate(questions):
            submitted = request.form.get(f"answer_{index}", "")

            try:
                selected = int(submitted)
            except (TypeError, ValueError):
                selected = -1

            options_key = (
                "options_en" if language == "en" else "options_ar"
            )

            explanation_key = (
                "explanation_en"
                if language == "en"
                else "explanation_ar"
            )

            options = question.get(
                options_key,
                question.get("options_ar", [])
            )

            correct = question.get("answer", -1)

            valid_selection = (
                isinstance(selected, int)
                and 0 <= selected < len(options)
            )

            is_correct = (
                valid_selection
                and selected == correct
            )

            if is_correct:
                score += 1

            correct_text = ""

            if isinstance(correct, int) and 0 <= correct < len(options):
                correct_text = options[correct]

            results.append({
                "question": question.get(
                    "question_en" if language == "en" else "question_ar",
                    ""
                ),
                "selected_text": (
                    options[selected]
                    if valid_selection
                    else (
                        "Not answered"
                        if language == "en"
                        else "لم تتم الإجابة"
                    )
                ),
                "correct_text": correct_text,
                "is_correct": is_correct,
                "explanation": question.get(explanation_key, "")
            })

        # حفظ النتيجة للمستخدم المسجل فقط
        if "user_id" in session and questions:
            try:
                save_quiz_result(
                    user_id=session["user_id"],
                    quiz_key=quiz_key,
                    title=f"CYBER-LAB:{quiz_key}",
                    score=score,
                    total=len(questions)
                )
            except Exception:
                app.logger.exception(
                    "Could not save quiz result"
                )

        return render_template(
            "quiz_result.html",
            quiz_title=quiz.get(
                "title_en" if language == "en" else "title_ar",
                quiz_key
            ),
            score=score,
            total=len(questions),
            results=results
        )

    safe_questions = []

    for question in questions:
        options_key = (
            "options_en" if language == "en" else "options_ar"
        )

        question_key = (
            "question_en" if language == "en" else "question_ar"
        )

        safe_questions.append({
            "question": question.get(question_key, ""),
            "options": question.get(
                options_key,
                question.get("options_ar", [])
            )
        })

    return render_template(
        "quiz.html",
        quiz_title=quiz.get(
            "title_en" if language == "en" else "title_ar",
            quiz_key
        ),
        quiz_key=quiz_key,
        questions=safe_questions
    )


@app.route("/register", methods=["GET", "POST"])
def register():
    error = None

    if request.method == "POST":
        if not csrf_is_valid():
            abort(400)

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if password != confirm_password:
            error = "كلمتا المرور غير متطابقتين."

        elif not validate_username(username):
            error = "اسم المستخدم غير صالح."

        elif not validate_email(email):
            error = "البريد الإلكتروني غير صالح."

        else:
            valid_password = validate_password(password)

            if isinstance(valid_password, tuple):
                password_ok, password_message = valid_password
            else:
                password_ok = bool(valid_password)
                password_message = "كلمة المرور غير صالحة."

            if not password_ok:
                error = password_message

            else:
                success, message = register_user(
                    username,
                    email,
                    password
                )

                if success:
                    flash(message)
                    return redirect(url_for("login"))

                error = message

    return render_template(
        "auth/register.html",
        error=error
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        if not csrf_is_valid():
            abort(400)

        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        success, user = login_user(username, password)

        if success:
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["csrf_token"] = generate_csrf_token()

            return redirect(url_for("dashboard"))

        error = "اسم المستخدم أو كلمة المرور غير صحيحة."

    return render_template(
        "auth/login.html",
        error=error
    )


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    if not csrf_is_valid():
        abort(400)

    session.clear()
    flash("تم تسجيل الخروج.")

    return redirect(url_for("index"))

@app.route("/dashboard")
@login_required
def dashboard():
    connection = get_connection()

    try:
        user_id = session["user_id"]

        profile = connection.execute(
            "SELECT xp, level FROM profiles WHERE user_id = ?",
            (user_id,)
        ).fetchone()

        total_xp = profile[0] if profile else 0
        level = profile[1] if profile else calculate_level(total_xp)

        completed_lessons = count_completed_lessons(user_id)

        passed_quizzes = connection.execute(
            """
            SELECT COUNT(DISTINCT quiz_id)
            FROM quiz_results
            WHERE user_id = ?
              AND total > 0
              AND score = total
            """,
            (user_id,)
        ).fetchone()[0]

        return render_template(
            "dashboard/index.html",
            completed_lessons=completed_lessons,
            total_xp=total_xp,
            level=level,
            passed_quizzes=passed_quizzes,
            progress=calculate_progress(total_xp)
        )

    finally:
       connection.close()

@app.route("/certificates")
@login_required
def certificates():
    connection = get_connection()

    groups = [
        {
            "course_name": "شهادة أساسيات Linux وTermux وPython",
            "certificate_style": "linux",
            "courses": ["أساسيات Linux", "مختبر Termux", "تعلم Python"],
        },
        {
            "course_name": "شهادة الشبكات وأمن التطبيقات",
            "certificate_style": "network",
            "courses": ["أساسيات الشبكات", "أمن تطبيقات الويب", "تحليل تطبيقات APK"],
        },
        {
            "course_name": "شهادة التحليل الرقمي",
            "certificate_style": "forensics",
            "courses": ["تحليل البرمجيات الخبيثة", "التحليل الجنائي الرقمي"],
        },
        {
            "course_name": "ELITE - شهادة النخبة",
            "certificate_style": "elite",
            "courses": ["ELITE - شهادة النخبة"],
        },
    ]

    try:
        rows = connection.execute(
            """
            SELECT title, certificate_code, issued_at, users.username
            FROM certificates
            JOIN users ON users.id = certificates.user_id
            WHERE certificates.user_id = ?
            ORDER BY certificates.issued_at
            """,
            (session["user_id"],)
        ).fetchall()

        records = {}
        for row in rows:
            title = row[0].removeprefix("منحة إدارية | ").strip()
            records[title] = {
                "certificate_code": row[1],
                "issued_at": row[2],
                "student_name": row[3],
                "is_admin_grant": row[0].startswith("منحة إدارية | "),
            }

        certificate_list = []

        for group in groups:
            selected = [
                records[name]
                for name in group["courses"]
                if name in records
            ]

            if len(selected) != len(group["courses"]):
                continue

            certificate_list.append({
                "course_name": group["course_name"],
                "certificate_style": group["certificate_style"],
                "course_names": group["courses"],
                "certificate_codes": [
                    item["certificate_code"] for item in selected
                ],
                "issued_at": max(item["issued_at"] for item in selected),
                "student_name": selected[0]["student_name"],
                "certificate_type": (
                    "administrative_grant"
                    if all(item["is_admin_grant"] for item in selected)
                    else "completion"
                ),
            })

        return render_template(
            "certificates.html",
            certificates=certificate_list
        )

    finally:
        connection.close()

@app.route("/link-safety")
@login_required
def link_safety():
    return render_template("link_safety.html")



@app.route("/profile")
@login_required
def profile_page():
    user_id = session["user_id"]
    connection = get_connection()
    try:
        user = connection.execute(
            "SELECT username, email, created_at FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if user is None:
            session.clear()
            flash("تعذر العثور على الحساب. يرجى تسجيل الدخول مجددًا.")
            return redirect(url_for("login"))

        profile_row = connection.execute(
            "SELECT xp, level FROM profiles WHERE user_id = ?",
            (user_id,)
        ).fetchone()

        total_xp = profile_row[0] if profile_row else 0
        level = profile_row[1] if profile_row else calculate_level(total_xp)

        certificates_count = connection.execute(
            "SELECT COUNT(*) FROM certificates WHERE user_id = ?",
            (user_id,)
        ).fetchone()[0]

        stats = {
            "total_xp": total_xp,
            "level": level,
            "completed_lessons": count_completed_lessons(user_id),
            "certificates_count": certificates_count
        }

        profile = {
            "username": user[0],
            "email": user[1] or "غير متوفر",
            "created_at": user[2] or "غير متوفر"
        }

        return render_template(
            "profile.html",
            profile=profile,
            stats=stats
        )
    finally:
        connection.close()


@app.route("/activity")
@login_required
def activity_page():
    user_id = session["user_id"]
    language = session.get("language", "ar")
    connection = get_connection()
    activities = []

    try:
        lesson_rows = connection.execute(
            """
            SELECT course_key, lesson_id, completed_at
            FROM lesson_completions
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchall()

        for row in lesson_rows:
            lesson = get_lesson(row[0], row[1]) or {}
            title_key = "title_en" if language == "en" else "title_ar"
            lesson_title = lesson.get(title_key, row[1])

            activities.append({
                "title": (
                    "Lesson completed: " if language == "en"
                    else "إكمال درس: "
                ) + str(lesson_title),
                "category": "LESSON" if language == "en" else "درس",
                "description": (
                    "You successfully completed a lesson."
                    if language == "en"
                    else "تم تسجيل إكمال هذا الدرس بنجاح."
                ),
                "created_at": row[2] or ""
            })

        quiz_rows = connection.execute(
            """
            SELECT q.title, qr.score, qr.total, qr.created_at
            FROM quiz_results AS qr
            JOIN quizzes AS q ON q.id = qr.quiz_id
            WHERE qr.user_id = ?
            """,
            (user_id,)
        ).fetchall()

        for row in quiz_rows:
            quiz_key = row[0].removeprefix("CYBER-LAB:")
            quiz = QUIZZES.get(quiz_key, {})
            title_key = "title_en" if language == "en" else "title_ar"
            quiz_title = quiz.get(title_key, quiz_key)

            activities.append({
                "title": (
                    "Quiz attempt: " if language == "en"
                    else "محاولة اختبار: "
                ) + str(quiz_title),
                "category": "QUIZ" if language == "en" else "اختبار",
                "description": (
                    f"Score: {row[1]} / {row[2]}"
                    if language == "en"
                    else f"النتيجة: {row[1]} من {row[2]}"
                ),
                "created_at": row[3] or ""
            })

        certificate_rows = connection.execute(
            """
            SELECT title, certificate_code, issued_at
            FROM certificates
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchall()

        for row in certificate_rows:
            activities.append({
                "title": (
                    "Certificate issued: " if language == "en"
                    else "إصدار شهادة: "
                ) + str(row[0]),
                "category": (
                    "CERTIFICATE" if language == "en" else "شهادة"
                ),
                "description": (
                    f"Certificate code: {row[1]}"
                    if language == "en"
                    else f"رقم الشهادة: {row[1]}"
                ),
                "created_at": row[2] or ""
            })

        activities.sort(
            key=lambda item: item["created_at"],
            reverse=True
        )

        return render_template(
            "activity.html",
            activities=activities
        )
    finally:
        connection.close()


STATIC_PAGES = {
    "achievements": "achievements.html",
    "announcements": "announcements.html",
    "challenges": "challenges.html",
    "feedback": "feedback.html",
    "file-analysis": "file_analysis.html",
    "glossary": "glossary.html",
    "help": "help.html",
    "learning-center": "learning_center.html",
    "learning-paths": "learning_paths.html",
    "notifications": "notifications.html",
    "phishing-awareness": "phishing_awareness.html",
    "resources": "resources.html",
    "security-center": "security_center.html",
    "security-reports": "security_reports.html",
    "settings": "settings.html",
    "study-planner": "study_planner.html",
    "support": "support.html",
    "system-logs": "system_logs.html",
    "url-analysis": "url_analysis.html"
}


@app.route("/pages/<page_key>")
@login_required
def static_page(page_key):
    template_name = STATIC_PAGES.get(page_key)
    if template_name is None:
        abort(404)
    return render_template(template_name)


@app.route("/analytics")
@login_required
def analytics():
    user_id = session["user_id"]
    connection = get_connection()

    try:
        total_lessons = sum(
            course["lesson_count"]
            for course in get_courses(session.get("language", "ar"))
        )

        completed_lessons = connection.execute(
            """
            SELECT COUNT(*)
            FROM lesson_completions
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchone()[0]

        quiz_stats = connection.execute(
            """
            SELECT COUNT(*),
                   COALESCE(AVG(
                       CASE WHEN total > 0
                       THEN score * 100.0 / total
                       END
                   ), 0)
            FROM quiz_results
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchone()

        profile = connection.execute(
            "SELECT xp, level FROM profiles WHERE user_id = ?",
            (user_id,)
        ).fetchone()

        total_xp = profile[0] if profile else 0
        level = profile[1] if profile else calculate_level(total_xp)

        completion_rate = (
            round(completed_lessons * 100 / total_lessons)
            if total_lessons else 0
        )

        return render_template(
            "analytics.html",
            total_lessons=total_lessons,
            completed_lessons=completed_lessons,
            remaining_lessons=max(total_lessons - completed_lessons, 0),
            completion_rate=completion_rate,
            quiz_attempts=quiz_stats[0],
            average_quiz_score=round(quiz_stats[1], 1),
            total_xp=total_xp,
            level=level
        )
    finally:
        connection.close()



@app.route("/api/music-library")
def music_library():
    categories = {
        "arabic": "الأغاني العربية",
        "foreign": "الأغاني الأجنبية",
        "islamic/energetic": "الأناشيد الإسلامية الحماسية",
        "islamic/calm": "الأناشيد الإسلامية الهادئة",
    }

    allowed_extensions = {".mp3", ".ogg", ".wav", ".m4a"}
    library = {}

    for folder, title in categories.items():
        directory = BASE_DIR / "static" / "audio" / folder
        tracks = []

        if directory.is_dir():
            for file in sorted(directory.iterdir()):
                if file.is_file() and file.suffix.lower() in allowed_extensions:
                    tracks.append({
                        "title": file.stem,
                        "url": url_for(
                            "static",
                            filename=f"audio/{folder}/{file.name}"
                        )
                    })

        library[folder] = {
            "title": title,
            "tracks": tracks
        }

    return jsonify(library)

@app.errorhandler(404)
def page_not_found(error):
    return "الصفحة غير موجودة - 404", 404


@app.errorhandler(400)
def bad_request(error):
    return "طلب غير صالح - 400", 400

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
