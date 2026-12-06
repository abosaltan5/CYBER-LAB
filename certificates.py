from datetime import datetime


def create_certificate_data(username, course_name, certificate_id):
    return {
        "certificate_id": certificate_id,
        "student_name": username,
        "course_name": course_name,
        "academy_ar": "أكاديمية سايبر لاب",
        "academy_en": "CYBER LAB ACADEMY",
        "issued_at": datetime.now().strftime("%Y-%m-%d"),
        "status": "verified"
    }


def generate_certificate_id():
    import uuid
    return str(uuid.uuid4()).upper()


def validate_certificate(certificate):
    required_fields = [
        "certificate_id",
        "student_name",
        "course_name",
        "academy_ar",
        "issued_at"
    ]

    return all(
        certificate.get(field)
        for field in required_fields
    )


def issue_certificate(user_id, course_key):
    import uuid
    from database import get_connection
    from courses import COURSES
    from lessons import LESSONS

    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return "invalid", None

    course = COURSES.get(course_key)
    course_lessons = LESSONS.get(course_key, [])

    if user_id <= 0 or not course or not course_lessons:
        return "invalid", None

    lesson_ids = [lesson["id"] for lesson in course_lessons]
    course_title = course["title_ar"]

    connection = get_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        user = connection.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if user is None:
            connection.rollback()
            return "invalid", None

        placeholders = ",".join("?" for _ in lesson_ids)

        completed = connection.execute(
            f"""
            SELECT DISTINCT lesson_id
            FROM lesson_completions
            WHERE user_id = ?
              AND course_key = ?
              AND lesson_id IN ({placeholders})
            """,
            (user_id, course_key, *lesson_ids)
        ).fetchall()

        if {row[0] for row in completed} != set(lesson_ids):
            connection.rollback()
            return "incomplete", None

        existing = connection.execute(
            """
            SELECT certificate_code
            FROM certificates
            WHERE user_id = ? AND title = ?
            """,
            (user_id, course_title)
        ).fetchone()

        if existing:
            connection.rollback()
            return "already", existing[0]

        certificate_code = "CL-" + uuid.uuid4().hex.upper()

        connection.execute(
            """
            INSERT INTO certificates
            (user_id, title, certificate_code)
            VALUES (?, ?, ?)
            """,
            (user_id, course_title, certificate_code)
        )

        connection.commit()
        return "issued", certificate_code

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
