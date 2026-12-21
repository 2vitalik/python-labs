"""bin/checks push — the checks of a local base to a site through its API, with the agent's token: for a teacher who works
with the table on the server (T453 K3). Writes to the site: only with the teacher's word."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "bin"))
from siteapi import call

BATCH = 40  # documents a request


async def read() -> list[dict]:
    from core.config import settings
    from core.db import mongo

    return [d | {"at": d["at"].isoformat() + "+00:00"} async for d in mongo[settings.db_name].checks.find({}, {"_id": 0})]


def send(docs: list[dict], to: str) -> dict:
    sent = [call(to, "PUT", "/checks", {"docs": docs[i:i + BATCH]}) for i in range(0, len(docs), BATCH)]
    return {"set": sum(s["set"] for s in sent), "unknown": sum(s["unknown"] for s in sent)}


async def push(a):
    from core.config import settings

    docs = await read()
    if a.dry:
        return print(f"{settings.db_name} → {a.to}: було б надіслано {len(docs)} — сухо")
    n = send(docs, a.to)
    print(f"{settings.db_name} → {a.to}: надіслано {n['set']}, сайт не знає студентів: {n['unknown']}")
