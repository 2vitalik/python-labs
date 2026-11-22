"""Step 1 of «Описати словами» (T392): the student's text → an outline with typed questions. The server keeps only the
questions with a footing in the text and about what the game lacks, the weightiest first, as many as the text deserves —
no second call to check the first. outline.md is the model's instruction; approved() is what step 2 gets."""
from pathlib import Path

from ai import quote, sections
from ai.schema import S, arr, enum, obj

KINDS = ("contradiction", "same", "unclear", "missing")  # also the order the student reads them in
TOPICS = ("win", "lose", "controls", "contact", "effect", "leads", "levels")
WHOLE = ("win", "lose", "controls")  # the game at large: a quote may be none, the game may have it already
SCHEMA = obj(outline=S, questions=arr(obj(kind=enum(KINDS), topic=enum(["", *TOPICS]), text=S, quote=S)), skipped=arr(S))
ANSWER = 500  # an answer is a sentence: a pasted wall of text stays out of step 2


def system() -> str:
    return (Path(__file__).parent / "outline.md").read_text()


def cap(text: str) -> int:
    return 2 if len(text) < 300 else 3 if len(text) < 800 else 5


def why_not(q: dict, text: str, has: dict) -> str:
    """"" — the question stays; else why it goes."""
    if not q["text"] or q["kind"] not in KINDS:
        return "порожнє" if not q["text"] else "тип не з переліку"
    if q["kind"] == "missing" and q["topic"] not in TOPICS:
        return "прогалина без теми з переліку"
    if q["kind"] == "missing" and q["topic"] in WHOLE:
        return "у грі це вже є" if has.get(q["topic"]) else ""
    return "" if quote.found(q["quote"], text) else "цитати нема в тексті"


def sift(answer: dict, text: str, have: dict) -> tuple[list[dict], list[dict]]:
    """(the questions that stay, in the order to read, capped; the dropped ones with `why`) — ai.pilot shows the latter."""
    has, kept, dropped, seen = have.get("has") or {}, [], [], set()
    for x in answer.get("questions") or []:
        q = {k: str(x.get(k) or "").strip() for k in ("kind", "topic", "text", "quote")}
        same = " ".join(q["text"].lower().split())
        why = why_not(q, text, has) or ("повтор" if same in seen else "")
        if why:
            dropped.append(q | {"why": why})
            continue
        seen.add(same)
        kept.append(q)
    kept.sort(key=lambda q: KINDS.index(q["kind"]))
    n = cap(text)
    return kept[:n], dropped + [q | {"why": f"понад стелю {n}"} for q in kept[n:]]


def tidy(answer: dict, text: str, have: dict) -> tuple[str, list[dict], list[str]]:
    """(the outline, the questions {key, kind, text, quote, answer}, the phrases not about the game)."""
    kept, _ = sift(answer, text, have)
    # a whole-game question may stand without a quote, but a quote the text lacks is not shown as the student's words
    questions = [{"key": f"q{i}", "kind": q["kind"], "text": q["text"], "quote": q["quote"] if quote.found(q["quote"], text) else "",
                  "answer": ""} for i, q in enumerate(kept, 1)]
    skipped = [s for s in (str(x).strip() for x in answer.get("skipped") or []) if s]
    return sections.clean(str(answer.get("outline") or "")), questions, skipped


def approved(draft, outline: str, answers: dict[str, str]) -> str:
    """What step 2 gets: the outline as the student left it, without «## Уточни», and the answers given as «## Уточнення».
    A line with «— не сказано» stays: it often says something too («підбирає її; що вона дає — не сказано»), and step 2
    is told to take the said and leave the gap. `draft` — its questions name the answers' keys; None — none."""
    said = [(q["text"], str(answers.get(q["key"]) or "").strip()[:ANSWER]) for q in (draft.questions if draft else [])]
    block = [f"- {ask} — {a}" for ask, a in said if a]
    return "\n\n".join(x for x in (sections.clean(outline), "\n".join(["## Уточнення", *block]) if block else "") if x)
