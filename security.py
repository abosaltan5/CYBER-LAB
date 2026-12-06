import re
import secrets
from werkzeug.security import check_password_hash


def generate_csrf_token():
    return secrets.token_urlsafe(32)


def validate_password(password):
    if not password or len(password) < 8:
        return False, "كلمة المرور يجب أن تكون 8 أحرف على الأقل"

    if len(password) > 128:
        return False, "كلمة المرور طويلة جدًا"

    return True, "كلمة المرور مقبولة"


def validate_username(username):
    if not username:
        return False

    return bool(re.fullmatch(r"[A-Za-z0-9_]{3,30}", username))


def validate_email(email):
    if not email:
        return False

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    return bool(re.fullmatch(pattern, email))


def verify_password(password_hash, password):
    try:
        return check_password_hash(password_hash, password)
    except (TypeError, ValueError):
        return False


SECURITY_SETTINGS = {
    "session_http_only": True,
    "session_same_site": "Lax",
    "max_login_attempts": 5,
    "password_min_length": 8,
    "allow_unsafe_file_execution": False,
    "allow_arbitrary_shell_commands": False
}
