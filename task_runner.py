
from pathlib import Path
import ast
import sqlite3
import subprocess
import sys
import datetime

BASE = Path(__file__).resolve().parent
LOGS = BASE / "logs"
BACKUPS = BASE / "backups"
DB = BASE / "cyber_lab.db"

IGNORED = {".venv", "venv", "__pycache__"}

def log(message):
    LOGS.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with (LOGS / "runner.log").open("a", encoding="utf-8") as file:
        file.write(f"{stamp} | {message}\n")
    print(message)


def build_structure():
    folders = [
        "templates/auth",
        "templates/dashboard",
        "static/css",
        "static/js",
        "static/images",
        "commands",
        "logs",
        "backups",
        "tests",
    ]

    for folder in folders:
        path = BASE / folder
        existed = path.exists()
        path.mkdir(parents=True, exist_ok=True)
        log(f"[{'READY' if existed else 'CREATED'}] {folder}")

    return True


def backup_database():
    if not DB.is_file():
        log("[WARNING] Database not found.")
        return False

    BACKUPS.mkdir(parents=True, exist_ok=True)

    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    destination = BACKUPS / f"cyber_lab_{stamp}.db"

    source = sqlite3.connect(DB)
    target = sqlite3.connect(destination)

    try:
        source.backup(target)
        result = target.execute("PRAGMA quick_check").fetchone()

        if not result or result[0] != "ok":
            destination.unlink(missing_ok=True)
            log("[ERROR] Backup verification failed.")
            return False

        log(f"[BACKUP] Verified: {destination.name}")
        return True

    except sqlite3.Error as error:
        destination.unlink(missing_ok=True)
        log(f"[ERROR] Backup failed: {error}")
        return False

    finally:
        target.close()
        source.close()


def check_python():
    print("\n[PYTHON] Checking project files...")

    checked = 0
    errors = 0

    for file in sorted(BASE.rglob("*.py")):
        if any(part in IGNORED for part in file.relative_to(BASE).parts):
            continue

        try:
            source = file.read_text(encoding="utf-8")
            ast.parse(source, filename=str(file))
            checked += 1
            log(f"[PASS] {file.relative_to(BASE)}")

        except (SyntaxError, UnicodeDecodeError) as error:
            errors += 1
            log(f"[FAIL] {file.relative_to(BASE)}: {error}")

    print(f"\nChecked: {checked} | Errors: {errors}")
    return errors == 0


def inspect_database():
    if not DB.is_file():
        log("[WARNING] Database not found.")
        return False

    connection = sqlite3.connect(
        f"file:{DB}?mode=ro",
        uri=True
    )

    try:
        tables = connection.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' ORDER BY name"
        ).fetchall()

        print("\n[DATABASE] Tables:")

        for (name,) in tables:
            count = connection.execute(
                f'SELECT COUNT(*) FROM "{name}"'
            ).fetchone()[0]

            print(f"- {name}: {count} rows")

        result = connection.execute(
            "PRAGMA quick_check"
        ).fetchone()

        if not result or result[0] != "ok":
            log("[ERROR] Database check failed.")
            return False

        log("[PASS] Database integrity verified.")
        return True

    finally:
        connection.close()


def run_tests():
    test_dir = BASE / "tests"

    if not test_dir.is_dir():
        log("[WARNING] Tests folder not found.")
        return False

    log("[TESTS] Starting tests...")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "unittest",
            "discover",
            "-s",
            "tests",
            "-v",
        ],
        cwd=BASE,
        check=False,
    )

    success = result.returncode == 0

    log(
        "[PASS] All tests passed."
        if success
        else f"[FAIL] Tests returned {result.returncode}."
    )

    return success


def safe_checks():
    results = [
        ("Python syntax", check_python()),
        ("Database", inspect_database()),
        ("Project tests", run_tests()),
    ]

    print("\n===== RESULTS =====")

    for name, success in results:
        print(f"[{'PASS' if success else 'FAIL'}] {name}")

    return all(success for _, success in results)


TASKS = {
    "structure": build_structure,
    "backup": backup_database,
    "python": check_python,
    "database": inspect_database,
    "tests": run_tests,
    "safe_checks": safe_checks,
}


def execute_task(task_name):
    task = TASKS.get(task_name)

    if task is None:
        log(f"[BLOCKED] Unknown task: {task_name}")
        return False

    log(f"[START] Task: {task_name}")

    try:
        success = task()
        log(
            f"[FINISHED] {task_name}"
            if success
            else f"[FAILED] {task_name}"
        )
        return success

    except Exception as error:
        log(f"[ERROR] {task_name}: {error}")
        return False


def main():
    while True:
        print("\n" + "=" * 42)
        print("       CYBER LAB TASK ENGINE")
        print("=" * 42)

        print("1. Build project structure")
        print("2. Backup database")
        print("3. Check Python syntax")
        print("4. Inspect database")
        print("5. Run project tests")
        print("6. Run all safe checks")
        print("0. Exit")

        choice = input("\nChoose: ").strip()

        choices = {
            "1": "structure",
            "2": "backup",
            "3": "python",
            "4": "database",
            "5": "tests",
            "6": "safe_checks",
        }

        if choice == "0":
            print("CYBER LAB TASK ENGINE closed.")
            break

        task_name = choices.get(choice)

        if task_name:
            execute_task(task_name)
        else:
            print("[WARNING] Invalid choice.")


if __name__ == "__main__":
    main()
