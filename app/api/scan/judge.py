"""The judge (T401 §6а): a model reads a student's code on HEAD and says of every doubtful card — whole by its rule — and every
blind one (no rule) whether the card's sentence is true there. One request per student; the verdicts go into the scan.
A scan already judged on the same HEAD, engine and cards is not asked again: data/reviews/<нік>/judge.json keeps the verdicts.

  cd app/api && uv run python -m scan.judge [нік…] [--model M] [--dry] [-t dev] [--ask] [--again]

No nick — every data/reviews/<нік>/scan.json. --dry — the scan is written, nothing goes to the site. --ask — a blind card the
model says «так» to still wants the student's line, like a doubtful one. Costs money: the key in .env."""
import argparse
import asyncio
import json
import sys
from collections import Counter
from datetime import UTC, datetime

from scan.judge_ask import judge, key
from scan.judge_code import ROOT, clone
from scan.judge_merge import merge

REVIEWS = ROOT / "data" / "reviews"
MODEL = "claude-haiku-5-5"  # T401 замір: no false «так» on a clear card, as Opus, at 1/25 of its price; Opus — before a deadline
WORKERS = 4  # students at once; the first goes alone and writes the cached start
TOKENS = ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")

async def one(nick: str, a) -> str:
    path, kept = REVIEWS / nick / "scan.json", REVIEWS / nick / "judge.json"
    s = json.loads(path.read_text())
    was = json.loads(kept.read_text()) if kept.exists() else {}
    if a.again or {k: was.get(k) for k in key(s)} != key(s) or "verdicts" not in was:
        if not (home := clone(nick)):
            return f"{nick:24} нема клону"
        was = key(s) | {"model": a.model, "at": datetime.now(UTC).isoformat(timespec="seconds")} | await judge(s, home, a.model)
        kept.write_text(json.dumps(was, ensure_ascii=False, indent=1))
        paid = f" · токенів {sum(was['usage'].get(k, 0) for k in TOKENS)}/{was['usage'].get('output_tokens', 0)} · ${was['cost']:.4f} · {was['seconds']} с"
    else:
        paid = " · з judge.json"
    if "error" in was:
        return f"⚠️ {nick:22} {was['error']}{paid}"
    s["findings"] = merge(s["findings"], was["verdicts"], s["head"], a.ask)
    path.write_text(json.dumps(s, ensure_ascii=False, indent=1))
    if not a.dry:
        sys.path.insert(0, str(ROOT / "bin"))
        from siteapi import call
        call(a.target, "PUT", f"/students/{nick}/scan", s)
    n = Counter(v["verdict"] for v in was["verdicts"].values())
    fake = f" · вигаданих рядків {was['fake']}" if was["fake"] else ""
    return f"{nick:24} карток {len(was['verdicts']):2} · так {n['yes']:2} · частково {n['part']:2} · ні {n['no']:2}{fake}{paid}"


async def main(a) -> None:
    nicks = a.nicks or sorted(p.parent.name for p in REVIEWS.glob("*/scan.json"))
    gate = asyncio.Semaphore(WORKERS)

    async def run(nick: str) -> None:
        async with gate:
            print(await one(nick, a), flush=True)

    if nicks:
        await run(nicks[0])  # alone: it writes the cached start the rest read
        await asyncio.gather(*map(run, nicks[1:]))
    print(f"студентів {len(nicks)}" + (" · нічого не надіслано" if a.dry else f" · на сайт {a.target}"))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("nicks", nargs="*")
    p.add_argument("--model", default=MODEL)
    p.add_argument("-t", "--target", default="dev")
    p.add_argument("--dry", action="store_true")
    p.add_argument("--ask", action="store_true")
    p.add_argument("--again", action="store_true")
    asyncio.run(main(p.parse_args()))
