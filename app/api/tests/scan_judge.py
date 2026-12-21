"""The judge offline (T401): a fake model, a scratch git repo — the merge, made-up lines dropped, a second run without a request.
cd app/api && uv run python tests/scan_judge.py"""
import asyncio
import json
import subprocess
import sys
import tempfile
from argparse import Namespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core import ai_client as client
from scan import judge
from scan.rules import DOUBT, LLM

YES, NO, PART = sorted(DOUBT)[:3]  # doubtful cards: whole and confirmed, whole and denied, partial — not asked
B = sorted(LLM)  # blind: yes with a line, yes with made-up lines only, part, no; the rest unanswered
calls: list[str] = []


def git(home: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=home, capture_output=True, text=True, check=True).stdout.strip()


async def fake(model, system, user, schema):
    calls.append(user)
    ref = lambda f, n: {"file": f, "line": n}
    cards = [{"task": YES, "verdict": "yes", "reason": "Так.", "refs": [ref("main.py", 3), ref("main.py", 999), ref("ghost.py", 1)]},
             {"task": NO, "verdict": "no", "reason": "Ні.", "refs": []},
             {"task": B[0], "verdict": "yes", "reason": "Є.", "refs": [ref("main.py", 1)]},
             {"task": B[1], "verdict": "yes", "reason": "Ніби є.", "refs": [ref("main.py", 50)]},
             {"task": B[2], "verdict": "part", "reason": "Частково.", "refs": []},
             {"task": B[3], "verdict": "no", "reason": "Нема.", "refs": []},
             {"task": "no-such-card", "verdict": "yes", "reason": "?", "refs": []}]
    return {"cards": cards}, {"model": model, "input_tokens": 100, "output_tokens": 10}


def finding(task, sha, file, line, ok=True):
    return {"task": task, "how": "ast", "note": "", "state": "full" if ok else "part", "sha": sha, "since": "", "doubt": True,
            "ask": DOUBT[task], "parts": [{"label": "x", "ok": ok, "got": "", "refs": [{"file": file, "line": line, "end": line, "text": "", "sha": ""}]}]}


with tempfile.TemporaryDirectory() as tmp:
    home, reviews = Path(tmp, "repo"), Path(tmp, "reviews")
    home.mkdir()
    git(home, "init", "-q")
    (home / "old.py").write_text("a = 1\nb = 2\n")
    git(home, "add", "-A"), git(home, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "one")
    old = git(home, "rev-parse", "HEAD")
    (home / "old.py").unlink()
    (home / "main.py").write_text("x = 1\ny = 2\nwith open('r.txt', 'a') as f:\n    f.write('1')\n")
    git(home, "add", "-A"), git(home, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "two")
    head = {"sha": git(home, "rev-parse", "HEAD"), "at": "2026-11-20T10:00:00+00:00"}
    scan = {"repo": "", "head": head, "engine": "1", "stats": {},
            "findings": [finding(YES, head["sha"], "main.py", 3), finding(NO, old, "old.py", 2), finding(PART, head["sha"], "main.py", 1, False)]}
    (reviews / "n").mkdir(parents=True)
    (reviews / "n" / "scan.json").write_text(json.dumps(scan))
    judge.REVIEWS, judge.clone, client.ask = reviews, lambda nick: home, fake
    a = Namespace(model="m", dry=True, ask=False, again=False, target="dev")

    print(asyncio.run(judge.one("n", a)))
    got = {f["task"]: f for f in json.loads((reviews / "n" / "scan.json").read_text())["findings"]}
    kept = json.loads((reviews / "n" / "judge.json").read_text())
    assert len(calls) == 1 and f"=== old.py@{old[:7]} ===" in calls[0] and f"- {PART} " not in calls[0], "one request, old file shown, partial not asked"
    assert kept["fake"] == 3 and kept["verdicts"][YES]["refs"] == [{"file": "main.py", "line": 3, "text": "with open('r.txt', 'a') as f:"}]
    assert got[YES]["doubt"] is False and got[YES]["how"] == "ast+llm" and got[YES]["note"] == "Так."
    assert got[NO]["doubt"] is True and got[NO]["state"] == "full" and got[NO]["note"] == "Ні." and got[NO]["ask"]
    assert got[PART] == scan["findings"][2], "a card not asked stays as it was"
    assert got[B[0]]["how"] == "llm" and got[B[0]]["state"] == "full" and got[B[0]]["sha"] == head["sha"] and got[B[0]]["since"] == head["at"]
    assert got[B[0]]["parts"][0]["refs"][0]["text"] == "x = 1" and "doubt" not in got[B[0]]
    assert got[B[1]]["state"] == "part", "«так» without a line that exists is not proven"
    assert got[B[2]]["state"] == "part" and got[B[3]]["state"] == "none" and got[B[3]]["note"] == "Нема."
    assert not set(B[4:]) & set(got) and "no-such-card" not in got

    first = (reviews / "n" / "scan.json").read_text()
    print(asyncio.run(judge.one("n", a)))
    assert len(calls) == 1 and (reviews / "n" / "scan.json").read_text() == first, "the same head and engine — no request, the same scan"

    a.ask = True
    asyncio.run(judge.one("n", a))
    got = {f["task"]: f for f in json.loads((reviews / "n" / "scan.json").read_text())["findings"]}
    assert len(calls) == 1 and got[B[0]]["doubt"] is True and got[B[0]]["ask"] == LLM[B[0]] and "doubt" not in got[B[2]]

    a.again = True
    asyncio.run(judge.one("n", a))
    assert len(calls) == 2, "--again asks anew"
print("scan_judge: ok")
