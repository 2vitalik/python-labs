"""The judge's verdicts into the scan (T401 §6а). A doubtful card the model confirms is added in one click (`ast+llm`); one it
does not stays doubtful with the model's sentence — the student may answer it with a line. A blind card becomes a finding
of its own (`llm`) on HEAD, whatever the verdict: «нема» with the reason is news to the student too."""
from scan.rules import DOUBT, LLM
from scan.types import FULL, Finding, Part, Ref

SEEN, SOME, REST, NOT = "модель бачить у коді", "модель бачить частину", "решти бракує", "модель не бачить у коді"


def blind(slug: str, v: dict, head: dict, ask: bool) -> dict:
    """`ask` — a whole blind card still wants the student's line, like a doubtful one: the measurement decides (judge.md)."""
    refs = [Ref(r["file"], r["line"], r["line"], r["text"]) for r in v["refs"] if "@" not in r["file"]]  # HEAD's lines only
    verdict = v["verdict"]  # «так» without a line that exists came as «частково» from judge_prompt.check
    parts = {"yes": [Part(SEEN, refs)], "part": [Part(SOME, refs, ok=True), Part(REST, ok=False)], "no": [Part(NOT, ok=False)]}
    f = Finding(slug, parts[verdict], "llm", v["reason"]).api() | {"sha": head["sha"], "since": head["at"] if verdict == "yes" else ""}
    return f | ({"doubt": True, "ask": LLM[slug]} if ask and verdict == "yes" else {})


def merge(findings: list[dict], verdicts: dict[str, dict], head: dict, ask: bool = False) -> list[dict]:
    """The findings with the verdicts in; a card without a verdict stays as it was. Merging twice gives the same."""
    out = []
    for f in findings:
        v = verdicts.get(f["task"])
        if f["task"] in LLM and v:
            continue
        if v and f["task"] in DOUBT and f["state"] == FULL:
            yes = v["verdict"] == "yes"
            f = f | {"doubt": not yes, "how": "ast+llm" if yes else "ast", "note": v["reason"]}
            f |= {"ask": f.get("ask") or DOUBT[f["task"]]} if not yes else {}
        out.append(f)
    return out + [blind(slug, verdicts[slug], head, ask) for slug in sorted(LLM) if slug in verdicts]
