
from database import get_connection
from progression import calculate_level, get_xp_reward


def complete_lesson(user_id, course_key, lesson_id):
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return False, 0

    if (
        user_id <= 0
        or not isinstance(course_key, str)
        or not course_key.strip()
        or not isinstance(lesson_id, str)
        or not lesson_id.strip()
    ):
        return False, 0

    connection = get_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        user = connection.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if user is None:
            connection.rollback()
            return False, 0

        existing = connection.execute(
            """
            SELECT id FROM lesson_completions
            WHERE user_id = ?
              AND course_key = ?
              AND lesson_id = ?
            """,
            (user_id, course_key, lesson_id)
        ).fetchone()

        if existing:
            connection.rollback()
            return True, 0

        connection.execute(
            """
            INSERT INTO lesson_completions
            (user_id, course_key, lesson_id)
            VALUES (?, ?, ?)
            """,
            (user_id, course_key, lesson_id)
        )

        reward = get_xp_reward("lesson")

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
                (user_id, reward, calculate_level(reward))
            )
        else:
            new_xp = max(0, int(profile[0])) + reward

            connection.execute(
                """
                UPDATE profiles
                SET xp = ?, level = ?
                WHERE user_id = ?
                """,
                (new_xp, calculate_level(new_xp), user_id)
            )

        connection.commit()
        return True, reward

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def count_completed_lessons(user_id):
    try:
        user_id = int(user_id)
    except (TypeError, ValueError):
        return 0

    if user_id <= 0:
        return 0

    connection = get_connection()

    try:
        row = connection.execute(
            """
            SELECT COUNT(*)
            FROM lesson_completions
            WHERE user_id = ?
            """,
            (user_id,)
        ).fetchone()

        return row[0]

    finally:
        connection.close()
