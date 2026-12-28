"""bin/videos packet — what a model needs to make one right text of a video: its voices side by side, the names in the
student's code, the rules (packet.md). A packet goes by the video's key: no names of people in the names of files."""
import sys
from pathlib import Path

import accept
import ledger
import sidecar
from names import KINDS, names
from prose import clock, doubtful, paragraphs, text, words
from recordings import chosen, recordings, stems
from voices import REPOS

RULES = Path(__file__).with_suffix(".md")
LETTERS = "АБВГ"


def between(said: list[list], start: float, end: float) -> str:
    return text([w for w in said if start <= (w[0] + w[1]) / 2 < end]) or "—"


def body(was: dict, said: dict[str, list[dict]]) -> str:
    main = paragraphs(said[was["main"]])
    others = {v: words(x) for v, x in said.items() if v != was["main"] and x}
    head = " · ".join(f"{a} — {v}" + (" (основний)" if v == was["main"] else "") for a, v in zip(LETTERS, (was["main"], *others)))
    out, starts = [f"## Голоси\n\n{head}"], [p[0][0] for p in main] + [float("inf")]
    for i, p in enumerate(main):
        start = 0.0 if i == 0 else starts[i]
        rows = [text(p), *(between(x, start, starts[i + 1]) for x in others.values())]
        mark = " ⚠️" if doubtful(p, was["low"]) else ""
        out.append(f"[{clock(p[0][0])}]{mark}\n" + "\n".join(f"{a}: {r}" for a, r in zip(LETTERS, rows)))
    return "\n\n".join(out)


def code(row: dict) -> str:
    found = names(REPOS / row["group"] / row["nick"])
    rows = [f"- {KINDS[k]}: {', '.join(x)}" for k, x in found.items() if x]
    return "## Назви з коду студента\n\n" + ("\n".join(rows) or "репозиторію нема — лише слова самого Python")


def packets(home: Path, who: list[str], out: Path, limit: int, redo: bool) -> None:
    out.mkdir(parents=True, exist_ok=True)
    book, n = ledger.load(home), 0
    for r in chosen(recordings(home), who):
        was, at = book.get(r.key), stems(home, r)
        if not was or not was["main"] or was["state"] not in ("ok", "listen") or (not redo and sidecar.get(at, ".md")):
            continue
        rules = RULES.read_text().replace("{key}", r.key)
        f = out / f"{r.key}.md"
        f.write_text(f"# Пакет {r.key}\n\n{rules}\n{code(r.rows[0])}\n\n{body(was, ledger.heard(at))}\n")
        n += 1
        print(f"{f} · {clock(was['dur'])} · {', '.join(was['voices'])}")
        if n == limit:
            break
    print(f"пакетів {n}; готовий текст — {out}/<ключ>.text.md, на місце — bin/videos packet --take {out}/*.text.md")


def take(home: Path, files: list[Path]) -> None:
    recs, book = {r.key: r for r in recordings(home)}, ledger.load(home)
    for f in files or sys.exit("які файли? packet --take <ключ>.text.md …"):
        if not (r := recs.get(f.name.split(".")[0])) or r.key not in book:
            print(f"⚠️ {f.name}: нема відео з таким ключем")
            continue
        at, was = stems(home, r), book[r.key]
        final, said = f.read_text().strip() + "\n", ledger.heard(at)
        wrong, notes = accept.check(final, said[was["main"]], said, names(REPOS / r.rows[0]["group"] / r.rows[0]["nick"]))
        if not wrong:
            sidecar.put(at, ".md", final)
            book[r.key] = ledger.line(r, at, was, {}, was["err"])
            ledger.save(home, book)
        print(f"{'❌' if wrong else '✅'} {f.name}: {wrong or notes}")
