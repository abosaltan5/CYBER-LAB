
from pathlib import Path
import sqlite3
import uuid

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "cyber_lab.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def _table_columns(connection, table_name):
    rows = connection.execute(
        f"PRAGMA table_info({table_name})"
    ).fetchall()
    return {row[1] for row in rows}


def init_db():
    connection = get_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        tables = [
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER UNIQUE NOT NULL,
                level INTEGER DEFAULT 1,
                xp INTEGER DEFAULT 0,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS lessons (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                content TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS quizzes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                lesson_id INTEGER,
                title TEXT NOT NULL,
                FOREIGN KEY(lesson_id) REFERENCES lessons(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS quiz_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                quiz_id INTEGER NOT NULL,
                score INTEGER DEFAULT 0,
                total INTEGER NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id),
                FOREIGN KEY(quiz_id) REFERENCES quizzes(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS certificates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                certificate_code TEXT,
                issued_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS lesson_completions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                course_key TEXT NOT NULL,
                lesson_id TEXT NOT NULL,
                completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, course_key, lesson_id),
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
            """
        ]

        for sql in tables:
            connection.execute(sql)

        quiz_columns = _table_columns(
            connection, "quiz_results"
        )

        if "total" not in quiz_columns:
            connection.execute("""
                ALTER TABLE quiz_results
                ADD COLUMN total INTEGER NOT NULL DEFAULT 0
            """)

        certificate_columns = _table_columns(
            connection, "certificates"
        )

        if "certificate_code" not in certificate_columns:
            connection.execute("""
                ALTER TABLE certificates
                ADD COLUMN certificate_code TEXT
            """)

        old_certificates = connection.execute("""
            SELECT id FROM certificates
            WHERE certificate_code IS NULL
               OR certificate_code = ''
        """).fetchall()

        for row in old_certificates:
            code = "CL-" + uuid.uuid4().hex.upper()
            connection.execute("""
                UPDATE certificates
                SET certificate_code = ?
                WHERE id = ?
            """, (code, row[0]))

        indexes = [
            """
            CREATE INDEX IF NOT EXISTS idx_lesson_completions_user
            ON lesson_completions(user_id)
            """,
            """
            CREATE INDEX IF NOT EXISTS idx_quiz_results_user
            ON quiz_results(user_id)
            """,
            """
            CREATE INDEX IF NOT EXISTS idx_certificates_user
            ON certificates(user_id)
            """,
            """
            CREATE UNIQUE INDEX IF NOT EXISTS idx_certificates_code
            ON certificates(certificate_code)
            WHERE certificate_code IS NOT NULL
            """
        ]

        for sql in indexes:
            connection.execute(sql)

        connection.commit()
        print("[SUCCESS] Database initialized safely")

    except Exception as error:
        connection.rollback()
        print("[ERROR] Database initialization failed:", error)
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
