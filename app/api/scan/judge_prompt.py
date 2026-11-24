"""The judge's one request per student (T401): the instruction and every card it may be asked about are the same for all —
the cached start; the student's numbered code and their cards to judge come after. The answer's lines are checked against
the code: a file or a line that is not there is dropped."""
from functools import cache
from pathlib import Path

import yaml

from scan.judge_code import ROOT, render
from scan.rules import DOUBT, LLM

CATALOG = ROOT / "data" / "catalog" / "tasks.yaml"  # the catalog's snapshot in git: a card's title and description
VERDICTS = ("yes", "part", "no")
S = {"type": "string"}


def obj(**props) -> dict:
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


def schema() -> dict:
    ref = obj(file=S, line={"type": "integer"})
    card = obj(task={"type": "string", "enum": sorted(DOUBT | LLM)}, verdict={"type": "string", "enum": list(VERDICTS)},
               reason=S, refs={"type": "array", "items": ref})
    return obj(cards={"type": "array", "items": card})


def texts(x) -> dict[str, str]:
    """slug → «☘️ Назва #lab1 — опис» from the snapshot's nesting: zones, subzones, families with children."""
    if isinstance(x, list):
        return {k: v for i in x for k, v in texts(i).items()}
    if isinstance(x, dict):
        return {k: v for key, val in x.items() for k, v in ({key: val} if isinstance(val, str) else texts(val)).items()}
    return {}


@cache
def system() -> str:
    cards = texts(yaml.safe_load(CATALOG.read_text())) if CATALOG.exists() else {}
    out = [(Path(__file__).parent / "judge.md").read_text().strip(), "## Картки"]
    for slug in sorted(DOUBT | LLM):
        title = " ".join(w for w in cards.get(slug, "").split(" ")[1:] if not w.startswith("#"))
        out.append(f"### {slug} ({'сумнівна' if slug in DOUBT else 'сліпа'})\nКартка: {title or slug}\n"
                   f"Перевір: {DOUBT.get(slug) or LLM[slug]}")
    return "\n\n".join(out)


def asked(s: dict) -> tuple[list[dict], list[str]]:
    """The doubtful findings whole by the rule — those a click would add — and every blind card."""
    return [f for f in s["findings"] if f["task"] in DOUBT and f["state"] == "full"], sorted(LLM)


def proof(f: dict, head: str) -> str:
    at = f"@{f['sha'][:7]}" if f["sha"] != head else ""
    found = [f"«{p['label']}» — " + ", ".join(f"{r['file']}{at}:{r['line']}" if r["file"] else f"коміт {r['sha'][:7]} «{r['text']}»"
                                            for r in p["refs"]) for p in f["parts"] if p["refs"]]
    return "; ".join(found) or "без рядків"


def message(s: dict, files: dict[str, list[str]], rest: list[str]) -> str:
    doubt, blind = asked(s)
    head = s["head"]["sha"]
    rows = [f"- {f['task']} (сумнівна) — правило знайшло: {proof(f, head)}" for f in doubt] + [f"- {x} (сліпа)" for x in blind]
    return (f"Репозиторій студента на коміті {head[:7]}.\n\n{render(files, rest)}\n\n"
            f"## Картки цього студента ({len(rows)})\n\n" + "\n".join(rows))


def check(answer: dict, files: dict[str, list[str]], slugs: set[str]) -> tuple[dict[str, dict], int]:
    """{slug: {verdict, reason, refs}} of the asked cards, the first answer of each; refs only to lines that exist. And how
    many refs were made up."""
    out, fake = {}, 0
    for c in answer.get("cards", []):
        if c.get("task") not in slugs or c["task"] in out or c.get("verdict") not in VERDICTS:
            continue
        refs = []
        for r in c.get("refs", []):
            got = files.get(str(r.get("file", "")))
            line = r.get("line") if isinstance(r.get("line"), int) else 0
            if got is None or not 1 <= line <= len(got):
                fake += 1
            elif len(refs) < 3 and all((x["file"], x["line"]) != (r["file"], line) for x in refs):
                refs.append({"file": r["file"], "line": line, "text": got[line - 1].strip()[:120]})
        proven = any("@" not in r["file"] for r in refs)  # a blind card stands on HEAD's lines
        verdict = "part" if c["verdict"] == "yes" and c["task"] in LLM and not proven else c["verdict"]
        out[c["task"]] = {"verdict": verdict, "reason": " ".join(str(c.get("reason", "")).split()), "refs": refs}
    return out, fake
