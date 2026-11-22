"""A request of «Описати словами» in the game's history (T400): its row tells the whole of it, as the draft is now — the
outline, the answers and the questions put away, the proposals by state with their names, how long each step took, and
the price for the teacher alone. A draft gone or from before T400 has none of these: its row keeps the text."""
from collections import Counter

from models.draft import SKIPS, apart, took

ASKED = {"outline": "конспект", "questions": "уточнення", "items": "пропозиції", "took": "час", "cost": "ціна"}  # a request's own lines
# a proposal's state, an applied operation by its act → the word; the first two name the things, the rest count them
STATES = (("added", "додано"), ("rejected", "відхилено"), ("open", "чекають"), ("change", "змінено"), ("remove", "видалено"),
          ("exists", "уже в грі"))
STEPS = {"outline": "конспект", "cards": "картки"}  # a call's step → the request's time in words


def states(items: list[dict]) -> str:
    """«додано: Гравець, Монета і ще 2 · відхилено: Двері · чекають: 3 · змінено: 1 · видалено: 1»; a phrase that became no
    proposal is in the row's title, an operation is counted, not named."""
    n, named = Counter(), {"added": [], "rejected": []}
    for it in items:
        group, title = it.get("group"), (it.get("data") or {}).get("title")
        if group == "unknown":
            continue
        state = apart(it)[1] if group == "op" and it.get("state") == "added" else it.get("state")
        n[state] += 1
        if state in named and group != "op" and title:
            named[state].append(title)

    def told(s: str) -> str:
        more = n[s] - len(named.get(s, []))
        return ", ".join(named[s]) + (f" і ще {more}" if more else "") if named.get(s) else str(n[s])
    return " · ".join(f"{word}: {told(s)}" for s, word in STATES if n[s])


def request(snap: dict, teacher: bool) -> list[dict]:
    """The outline, the answers and the put away, the proposals by state, the time; the price — for the teacher only. A
    draft gone or older than these — none of them."""
    asked = [f"{q['text']} — {q.get('answer') or SKIPS[q['skip']]}" for q in snap.get("questions") or []
             if q.get("answer") or q.get("skip") in SKIPS]
    secs = " · ".join(f"{STEPS.get(step, step)} {s:.0f} с" for step, s in took(snap.get("calls") or []).items())
    outline = (snap.get("approved") or "").split("\n\n## Уточнення\n")[0] or snap.get("outline")  # the answers are a line of their own
    lines = {"outline": outline, "questions": "\n".join(asked), "items": states(snap.get("items") or []),
             "took": secs, "cost": f"${snap['cost']:.3f}" if teacher and snap.get("cost") else ""}
    return [{"key": k, "label": ASKED[k], "old": None, "new": v} for k, v in lines.items() if v]
