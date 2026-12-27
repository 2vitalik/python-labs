"""bin/videos links — every version of every link the students gave, off a session's copy of the server's base."""
import json
from pathlib import Path

import book
from copybase import connect


def read(db) -> list[dict]:
    users = {u["email"]: u for u in db.users.find({"status": "student"}) if not u.get("test") and not u["email"].endswith("@etalon")}
    owner = {g["_id"]: users[g["owner"]] for g in db.student_games.find({}, {"owner": 1}) if g["owner"] in users}
    out = []
    for doc in db.videos.find({"game": {"$in": list(owner)}}):
        user, versions = owner[doc["game"]], doc["versions"]
        for v, x in enumerate(versions, 1):
            out.append({"nick": user["email"].split("@")[0], "group": user.get("group") or "без-групи", "slot": doc["slot"], "v": v, "of": len(versions),
                        "link": x["link"], "at": x["at"].isoformat(timespec="milliseconds").replace("+00:00", "Z")})
    return sorted(out, key=lambda r: (r["group"], *book.key(r)))


def links(base: str, home: Path) -> None:
    rows = read(connect(base))
    home.mkdir(parents=True, exist_ok=True)
    (home / book.LINKS).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(f"{base}: посилань {len(rows)}, рядків відео {len({(r['nick'], r['slot']) for r in rows})}, студентів {len({r['nick'] for r in rows})} → {home / book.LINKS}")
