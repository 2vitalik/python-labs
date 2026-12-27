"""A copy of the server's base (bin/backup) → a local base of this session, with a label of where it came from: every card
says which copy it was read off."""
import subprocess
from datetime import UTC, datetime
from pathlib import Path

from copybase import LABEL, connect

SERVER = "python_labs"  # the base's name inside the copy


def restore(file: Path, name: str) -> None:
    db = connect(name)  # refuses anything but a session's own copy
    if not file.exists():
        raise SystemExit(f"нема файла {file}")
    subprocess.run(["mongorestore", "--quiet", "--gzip", f"--archive={file}", f"--nsInclude={SERVER}.*", f"--nsFrom={SERVER}.*",
                    f"--nsTo={name}.*", "--drop"], check=True)
    db[LABEL].delete_many({})
    db[LABEL].insert_one({"file": file.name, "taken_at": datetime.fromtimestamp(file.stat().st_mtime, UTC), "restored_at": datetime.now(UTC)})
    print(f"{file.name} → {name}: студентів {db.users.count_documents({'status': 'student'})}, знімків ігор {db.game_days.count_documents({})}")
