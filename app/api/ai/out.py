"""The proposals being made of one answer (AI-CONTRACT §3, T392): keys, states, what points at what, what adds to a thing the
game has. A proposal names the others it needs by (kind, title) while the answer is read; finish() turns those into keys once
every proposal has one. Operations on what the game has (T400) are a group of their own: ops.py."""
from ai.check import card
from ai.context import Ctx

PREFIX = {"field": "f", "entity": "e", "rule": "r", "window": "w", "level": "l", "claim": "c", "op": "x", "unknown": "u"}
ONTO = "уже є в грі — додасться лише нове"
KINDS = ("entity", "window", "level")


def quote(x: dict) -> str:
    return " ".join(str(x.get("quote", "")).split())[:300]


def text(x: dict, key: str) -> str:
    return " ".join(str(x.get(key, "")).split())


def title(x: dict) -> str:
    return text(x, "title")


class Out:
    def __init__(self, ctx: Ctx):
        self.ctx = ctx
        self.items = {g: [] for g in PREFIX}
        # (kind, title.lower()) → (token, title): the game's entities and windows by id, proposals by a «new:» token
        self.names = {k: v for k, v in ctx.parts.items() if k[0] in ("entity", "window")}
        self.keys: dict[tuple, str] = {}  # (kind, title.lower()) → the proposal's key
        self.failed: set[tuple] = set()  # proposals that did not pass: a rule naming one does not either

    def add(self, group: str, data: dict, quote: str, hint: str = "", needs=(), state: str = "open",
            on: str = "", made: str = "", differs=(), like: dict | None = None, **more) -> str:
        """`more` — what the panel does not show: an operation's `raw` (ops.py)."""
        n = len(self.items[group]) + 1
        key = "f" if group == "field" else f"{PREFIX[group]}{n}"
        self.items[group].append({"key": key, "group": group, "data": data, "quote": quote, "hint": hint,
                                  "needs": [] if state == "exists" else list(needs), "state": state, "made": made,
                                  "on": on, "differs": list(differs), "like": like, "loose": False} | more)
        return key

    def onto(self, group: str, ref: str, data: dict, quote: str, more: bool, differs=(), needs=()) -> str:
        """A thing the game has: open with only what it lacks (`more`), else «exists»; either way it points at the thing."""
        made = f"{'r' if group == 'rule' else 'p'}-{ref}"
        if more:
            return self.add(group, data, quote, ONTO, needs, on=ref, made=made, differs=differs)
        return self.add(group, data, quote, state="exists", made=made, differs=differs)

    def unknown(self, quote: str, why: str, candidates=(), kind: str = "") -> None:
        """`kind` — the model's own: plan · change; "" — anything else, the server's reasons too."""
        cards = [c for c in dict.fromkeys(candidates) if c in self.ctx.cards]
        self.add("unknown", {"why": why, "candidates": cards, "kind": kind}, quote)

    def name(self, kind: str, title: str) -> tuple:
        """A proposal the rules and menus may point at; its key comes with add()."""
        ref = (kind, title.lower())
        self.names[ref] = (f"new:{kind}:{title.lower()}", title)
        return ref

    def like(self, x: dict, kind: str, own: str = "") -> dict | None:
        """`same` of the answer, if it names a thing of the game: a rule by its label («П3»), else a part by title."""
        same = text(x, "same")
        if not same or same.lower() == own.lower():
            return None
        if rid := self.ctx.rule(same):
            return {"ref": f"r-{rid}", "title": self.ctx.said(rid)}
        for k in sorted(KINDS, key=lambda k: k != kind):
            if have := self.ctx.part(k, same):
                return {"ref": f"p-{have[0]}", "title": have[1]}
        return None

    def claims(self, x: dict, where: str, label: str, anchor: tuple | None) -> tuple[list, list]:
        """The good cards of a proposal; a bad one goes to «не розпізнано» with the proposal's quote. Second: those not yet
        claimed on `anchor` (part, rule) — every one when the proposal is new to the game (None)."""
        good = []
        for c in x.get("claims") or []:
            data, why = card(self.ctx, c, where, False)
            if not data:
                self.unknown(quote(x), f"{label}: {why}", [str(c.get("slug", ""))])
            elif data not in good:
                good.append(data)
        return good, [c for c in good if anchor is None or (c["slug"], *anchor) not in self.ctx.claimed]

    def finish(self) -> list[dict]:
        out = [it for g in PREFIX for it in self.items[g]]
        for it in out:
            it["needs"] = list(dict.fromkeys(self.keys[r] for r in it["needs"] if r in self.keys))
        return out
