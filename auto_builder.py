from pathlib import Path
import re
import datetime
import task_runner

BASE = Path(__file__).resolve().parent
TASKS_FILE = BASE / "tasks.yaml"
LOGS = BASE / "logs"
BACKUPS = BASE / "backups"

REQUIRED_DIRS = [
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

SECTION_CHECKS = {
    "setup": [
        "app.py", "config.py", "database.py",
        "templates", "static", "commands"
    ],
    "database": [
        "database.py", "auth.py", "cyber_lab.db"
    ],
    "backend": [
        "app.py", "auth.py", "config.py",
        "courses.py", "helpers.py"
    ],
    "frontend": [
        "templates/base.html",
        "templates/index.html",
        "static/css",
        "static/js"
    ],
    "education": [
        "courses.py", "lessons.py", "labs.py"
    ],
    "quiz": [
        "quizzes.py", "quiz_engine.py", "progression.py"
    ],
    "security": [
        "security.py", "config.py", "auth.py"
    ],
    "testing": [
        "tests", "tests/test_core.py"
    ],
    "final": [
        "app.py", "database.py", "security.py",
        "templates", "static", "tests",
        "requirements.txt"
    ],
}


def log(message):
    LOGS.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with (LOGS / "auto_builder.log").open(
        "a", encoding="utf-8"
    ) as file:
        file.write(f"{stamp} | {message}\n")

    print(message)


def header():
    print("\n" + "=" * 46)
    print("          CYBER LAB AUTO BUILDER")
    print("=" * 46)


def load_sections():
    if not TASKS_FILE.is_file():
        print("[ERROR] tasks.yaml not found.")
        return []

    content = TASKS_FILE.read_text(encoding="utf-8")
    sections = []

    current = None

    for line in content.splitlines():
        name_match = re.match(
            r"^\s*-\s*name:\s*([a-zA-Z0-9_-]+)\s*$",
            line
        )

        description_match = re.match(
            r"^\s*description:\s*(.*?)\s*$",
            line
        )

        if name_match:
            if current:
                sections.append(current)

            current = {
                "name": name_match.group(1),
                "description": ""
            }

        elif description_match and current:
            current["description"] = (
                description_match.group(1)
            )

    if current:
        sections.append(current)

    return sections


def build_structure():
    print("\n[STRUCTURE] Checking folders...")

    for folder in REQUIRED_DIRS:
        path = BASE / folder
        existed = path.exists()

        path.mkdir(parents=True, exist_ok=True)

        log(
            f"[{'READY' if existed else 'CREATED'}] "
            f"{folder}"
        )

    print("[SUCCESS] Folder check completed.")
    return True


def section_status(section_name):
    required = SECTION_CHECKS.get(section_name)

    if required is None:
        return False, []

    missing = []

    for item in required:
        if not (BASE / item).exists():
            missing.append(item)

    return len(missing) == 0, missing


def show_progress():
    sections = load_sections()

    if not sections:
        print("[ERROR] No project sections found.")
        return

    print("\n========== PROJECT PROGRESS ==========")

    ready_count = 0

    for section in sections:
        name = section["name"]
        description = section["description"]

        ready, missing = section_status(name)

        if ready:
            ready_count += 1
            status = "FILES READY"
        else:
            status = "FILES MISSING"

        print(f"\n[{status}] {name}")
        print(description)

        for item in missing:
            print(f"  - Missing: {item}")

    total = len(sections)
    percentage = round(
        ready_count / total * 100
    ) if total else 0

    print("\n======================================")
    print(f"Sections with required files: {ready_count}/{total}")
    print(f"File presence indicator: {percentage}%")
    print(
        "Note: This is not a functionality or "
        "security completion percentage."
    )


def project_report():
    header()

    print("\nPROJECT:", BASE.name)

    print("\n[IMPORTANT FILES]")

    important_files = [
        "app.py",
        "database.py",
        "config.py",
        "auth.py",
        "courses.py",
        "lessons.py",
        "quizzes.py",
        "quiz_engine.py",
        "labs.py",
        "security.py",
        "translations.py",
        "certificates.py",
        "progression.py",
        "backup.py",
        "task_runner.py",
        "tasks.yaml",
    ]

    for name in important_files:
        status = (
            "FOUND"
            if (BASE / name).is_file()
            else "MISSING"
        )
        print(f"[{status}] {name}")

    print("\n[DIRECTORIES]")

    for name in REQUIRED_DIRS:
        status = (
            "FOUND"
            if (BASE / name).is_dir()
            else "MISSING"
        )
        print(f"[{status}] {name}")

    show_progress()


def run_task(name):
    allowed_tasks = {
        "structure": task_runner.build_structure,
        "backup": task_runner.backup_database,
        "python": task_runner.check_python,
        "database": task_runner.inspect_database,
        "tests": task_runner.run_tests,
        "safe_checks": task_runner.safe_checks,
    }

    function = allowed_tasks.get(name)

    if function is None:
        log(f"[BLOCKED] Unknown task: {name}")
        return False

    print(f"\n[START] {name}")

    try:
        result = function()

        if result:
            log(f"[PASS] {name}")
        else:
            log(f"[FAIL] {name}")

        return bool(result)

    except Exception as error:
        log(f"[ERROR] {name}: {error}")
        return False


def main():
    while True:
        header()

        print("1. Full project report")
        print("2. Build missing folders")
        print("3. Show project progress")
        print("4. Backup database")
        print("5. Check Python syntax")
        print("6. Inspect database")
        print("7. Run project tests")
        print("8. Run all safe checks")
        print("0. Exit")

        choice = input("\nChoose: ").strip()

        if choice == "0":
            print("CYBER LAB AUTO BUILDER closed.")
            break

        elif choice == "1":
            project_report()

        elif choice == "2":
            run_task("structure")

        elif choice == "3":
            show_progress()

        elif choice == "4":
            run_task("backup")

        elif choice == "5":
            run_task("python")

        elif choice == "6":
            run_task("database")

        elif choice == "7":
            run_task("tests")

        elif choice == "8":
            run_task("safe_checks")

        else:
            print("[WARNING] Invalid choice.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
