
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_connection


def register_user(username, email, password):
    username = username.strip()
    email = email.strip().lower()

    if not username or not email or not password:
        return False, "جميع الحقول مطلوبة"

    if len(password) < 8 or len(password) > 128:
        return False, "كلمة المرور يجب أن تكون بين 8 و128 حرفًا"

    password_hash = generate_password_hash(password)
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
            """,
            (username, email, password_hash)
        )
        connection.commit()
        return True, "تم إنشاء الحساب بنجاح"

    except Exception:
        connection.rollback()
        return False, "اسم المستخدم أو البريد الإلكتروني مستخدم بالفعل"

    finally:
        connection.close()


def login_user(username, password):
    identifier = username.strip()

    connection = get_connection()

    try:
        user = connection.execute(
            """
            SELECT id, username, password_hash
            FROM users
            WHERE username = ? OR email = ?
            """,
            (identifier, identifier.lower())
        ).fetchone()

        if user and check_password_hash(user[2], password):
            return True, {
                "id": user[0],
                "username": user[1]
            }

        return False, None

    finally:
        connection.close()
