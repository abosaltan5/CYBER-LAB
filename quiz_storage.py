from database import get_connection
from progression import calculate_level, get_xp_reward


def save_quiz_result(
    user_id,
    quiz_key,
    title,
    score,
    total,
    award_xp=True
):
    try:
        user_id = int(user_id)
        score = int(score)
        total = int(total)
    except (TypeError, ValueError):
        return False, "بيانات الاختبار غير صالحة"

    if (
        user_id <= 0
        or not isinstance(quiz_key, str)
        or not quiz_key.strip()
        or not isinstance(title, str)
        or not title.strip()
        or total <= 0
        or score < 0
        or score > total
        or not isinstance(award_xp, bool)
    ):
        return False, "بيانات الاختبار غير صالحة"

    connection = get_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        user = connection.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if user is None:
            connection.rollback()
            return False, "المستخدم غير موجود"

        quiz_title = f"CYBER-LAB:{quiz_key}"

        quiz = connection.execute(
            "SELECT id FROM quizzes WHERE title = ?",
            (quiz_title,)
        ).fetchone()

        if quiz is None:
            cursor = connection.execute(
                """
                INSERT INTO quizzes (lesson_id, title)
                VALUES (NULL, ?)
                """,
                (quiz_title,)
            )
            quiz_id = cursor.lastrowid
        else:
            quiz_id = quiz[0]

        previous_pass = connection.execute(
            """
            SELECT id FROM quiz_results
            WHERE user_id = ?
              AND quiz_id = ?
              AND score = ?
              AND total = ?
            LIMIT 1
            """,
            (user_id, quiz_id, total, total)
        ).fetchone()

        connection.execute(
            """
            INSERT INTO quiz_results
            (user_id, quiz_id, score, total)
            VALUES (?, ?, ?, ?)
            """,
            (user_id, quiz_id, score, total)
        )

        earned_xp = 0

        if award_xp and score == total and previous_pass is None:
            earned_xp = get_xp_reward("quiz_pass")

        if earned_xp:
            profile = connection.execute(
                "SELECT xp FROM profiles WHERE user_id = ?",
                (user_id,)
            ).fetchone()

            if profile is None:
                connection.execute(
                    """
                    INSERT INTO profiles (user_id, xp, level)
                    VALUES (?, ?, ?)
                    """,
                    (
                        user_id,
                        earned_xp,
                        calculate_level(earned_xp)
                    )
                )
            else:
                new_xp = max(0, int(profile[0])) + earned_xp

                connection.execute(
                    """
                    UPDATE profiles
                    SET xp = ?, level = ?
                    WHERE user_id = ?
                    """,
                    (
                        new_xp,
                        calculate_level(new_xp),
                        user_id
                    )
                )

        connection.commit()

        return True, {
            "earned_xp": earned_xp,
            "quiz_id": quiz_id
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
