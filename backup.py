from pathlib import Path
from datetime import datetime
import sqlite3
import shutil

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "cyber_lab.db"
BACKUP_DIR = BASE_DIR / "backups"


def create_backup():
    if not DATABASE_PATH.exists():
        return {
            "success": False,
            "message": "Database file not found"
        }

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = BACKUP_DIR / f"cyber_lab_{timestamp}.db"

    try:
        with sqlite3.connect(DATABASE_PATH) as source:
            with sqlite3.connect(backup_path) as destination:
                source.backup(destination)

        return {
            "success": True,
            "path": str(backup_path),
            "message": "Backup created successfully"
        }

    except sqlite3.Error as error:
        return {
            "success": False,
            "message": str(error)
        }


def list_backups():
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    backups = sorted(
        BACKUP_DIR.glob("cyber_lab_*.db"),
        key=lambda path: path.stat().st_mtime,
        reverse=True
    )

    return [
        {
            "name": backup.name,
            "path": str(backup),
            "size": backup.stat().st_size
        }
        for backup in backups
    ]
