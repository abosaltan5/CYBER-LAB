import secrets
import string
from datetime import datetime


def generate_token(length=32):
    return secrets.token_urlsafe(length)


def generate_code(length=8):
    characters = string.ascii_uppercase + string.digits
    return "".join(secrets.choice(characters) for _ in range(length))


def format_date(value, output_format="%Y-%m-%d"):
    if not value:
        return ""

    if isinstance(value, str):
        try:
            value = datetime.fromisoformat(value)
        except ValueError:
            return value

    return value.strftime(output_format)


def clean_text(value, max_length=500):
    if value is None:
        return ""

    text = str(value).strip()
    return text[:max_length]


def calculate_percentage(part, total):
    if total <= 0:
        return 0

    percentage = (part / total) * 100
    return round(max(0, min(100, percentage)), 2)


def arabic_status(status):
    statuses = {
        "active": "نشط",
        "inactive": "غير نشط",
        "completed": "مكتمل",
        "pending": "قيد الانتظار",
        "failed": "غير ناجح",
        "success": "ناجح"
    }

    return statuses.get(status, "غير محدد")


def safe_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def safe_dict(value):
    if isinstance(value, dict):
        return value

    return {}
