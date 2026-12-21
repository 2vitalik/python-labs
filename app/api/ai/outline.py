"""Step 1 of «Описати словами» (T392): the student's text → an outline with typed questions. The server keeps only the
questions with a footing in the text and about what the game lacks, the weightiest first, as many as the text deserves —
no second call to check the first. A question brings its ready answers and the outline's line it is about (T400).
outline.md is the model's instruction; approved() is what step 2 gets."""
import re
from pathlib import Path

from ai import sections
from ai.schema import S, arr, enum, obj
from core import ai_quote as quote
from models.draft import SKIPS

KINDS = ("contradiction", "same", "unclear", "missing")  # also the order the student reads them in
TOPICS = ("win", "lose", "controls", "contact", "effect", "leads", "levels")
WHOLE = ("win", "lose", "controls")  # the game at large: a quote may be none, the game may have it already
SCHEMA = obj(outline=S, questions=arr(obj(kind=enum(KINDS), topic=enum(["", *TOPICS]), text=S, quote=S, options=arr(S), line=S)),
             skipped=arr(S))
ANSWER = 500  # an answer is a sentence: a pasted wall of text stays out of step 2
OPTIONS, OPTION = 4, 60  # ready answers: at most four, each a short phrase — a longer one is dropped, not cut
SAME = ("Так, це воно", "Ні, це інше")  # a «same» question's answers when the model gave none
MARK = re.compile(r"^\s*(?:[-*]|\d+\.)\s+")  # a list item's marker
EMPHASIS = re.compile(r"[*_`]")  # the model copies a line with its **name** or without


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


def options(given, kind: str) -> list[str]:
    out, seen = [], set()
    for o in (str(o).strip() for o in given or []):
        if o and len(o) <= OPTION and (key := " ".join(o.lower().split())) not in seen:
            seen.add(key)
            out.append(o)
    return out[:OPTIONS] or (list(SAME) if kind == "same" else [])


def bare(line: str) -> str:
    """A line as lines are compared: no list marker, no emphasis, the spaces collapsed, no full stop at the end."""
    return " ".join(EMPHASIS.sub("", MARK.sub("", line)).split()).removesuffix(".").rstrip()


def sift(answer: dict, text: str, have: dict) -> tuple[list[dict], list[dict]]:
    """(the questions that stay, in the order to read, capped; the dropped ones with `why`) — ai.pilot shows the latter.
    A question's line stays only if the outline has it — as the outline has it, without the marker; the first of the alike."""
    has, kept, dropped, seen = have.get("has") or {}, [], [], set()
    md = sections.clean(str(answer.get("outline") or "")).splitlines()
    lines = {bare(x): MARK.sub("", x).strip() for x in reversed(md) if bare(x)}  # reversed: an earlier line overwrites a later
    for x in answer.get("questions") or []:
        q = {k: str(x.get(k) or "").strip() for k in ("kind", "topic", "text", "quote")}
        q |= {"options": options(x.get("options"), q["kind"]), "line": lines.get(bare(str(x.get("line") or "")), "")}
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
    """(the outline, the questions {key, kind, topic, text, quote, options, line, answer, skip}, the phrases not about the game)."""
    kept, _ = sift(answer, text, have)
    # a whole-game question may stand without a quote, but a quote the text lacks is not shown as the student's words
    questions = [{"key": f"q{i}"} | q | {"quote": q["quote"] if quote.found(q["quote"], text) else "", "answer": "", "skip": ""}
                 for i, q in enumerate(kept, 1)]
    skipped = [s for s in (str(x).strip() for x in answer.get("skipped") or []) if s]
    return sections.clean(str(answer.get("outline") or "")), questions, skipped


def approved(draft, outline: str, answers: dict[str, str], skips: dict[str, str] | None = None) -> str:
    """What step 2 gets: the outline as the student left it, without «## Уточни», and the answers given as «## Уточнення».
    A line with «— не сказано» stays: it often says something too («підбирає її; що вона дає — не сказано»), and step 2
    is told to take the said and leave the gap. `draft` — its questions name the answers' keys; None — none. A question
    put off (`skips`: later) and not answered goes as «ще не вирішив»; skipped or odd — not at all."""
    def said(key: str) -> str:
        return str(answers.get(key) or "").strip()[:ANSWER] or (SKIPS["later"] if (skips or {}).get(key) == "later" else "")
    block = [f"- {q['text']} — {a}" for q in (draft.questions if draft else []) if (a := said(q["key"]))]
    return "\n\n".join(x for x in (sections.clean(outline), "\n".join(["## Уточнення", *block]) if block else "") if x)
