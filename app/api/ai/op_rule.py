"""A rule the student says stands instead of one the game has (T400, `replaces`): an operation «було → стало» on that rule.
The click writes the new sentence as the rule's form does (my_rules.clean) — the rule keeps its id and its claims; the
undo writes the old one back. The cards the new sentence came with are not added: the rule keeps its own."""
from types import SimpleNamespace

from fastapi import HTTPException

from ai.context import Ctx
from ai.op_read import DRIFT, GONE, LATE, SO
from ai.out import Out
from core.models.history import record
from models.game import Game
from models.rule import Rule
from models.vocab import CONDITIONS, EFFECTS, SIDES, TRIGGERS, sentence
from routes.my_rules import RuleIn, clean, reworded


def stored(rule: Rule) -> dict:
    return {"when": rule.when, "cond": rule.cond, "then": rule.then, "note": rule.note}


def three(r: dict) -> tuple:
    return r["when"], r["cond"], r["then"]


def plan(out: Out, q: str, old: str, rid: str, data: dict, needs: list) -> None:
    """`old` — the rule replaced; `rid` — the game's rule the new sentence already is, "" — none; `data` — names as titles."""
    ctx = out.ctx
    if rid:
        return out.unknown(q, f"таке правило вже є: {ctx.label(rid)} — старе прибери сам", kind="change")
    rule = {"when": data["when"], "cond": data.get("cond", []), "then": data["then"], "note": data.get("note", "")}
    d = {"act": "replace", "what": "rule", "ref": old, "title": ctx.label(old), "part": "", "key": "", "label": "",
         "was": ctx.said(old), "now": sentence(SimpleNamespace(**rule), str), "gone": [], "lost": {}, "rule": rule, "back": False}
    out.add("op", d, q, needs=needs, made=f"r-{old}", raw={"was": stored(ctx.laws[old])})


def ids(ctx: Ctx, rule: dict) -> tuple[dict, list[str]]:
    """The sentence with the game's ids for its titles; the titles the game has not."""
    lack = []

    def one(dic: dict, item: dict) -> dict:
        out = dict(item)
        for a in (dic.get(item.get("kind")) or {"args": []})["args"]:
            v = item.get(a["name"])
            if a["type"] in ("entity", "window") and isinstance(v, str) and v and v not in SIDES:
                if hit := ctx.part(a["type"], v):
                    out[a["name"]] = hit[0]
                else:
                    lack.append(v)
        return out
    return {"when": one(TRIGGERS, rule["when"]), "cond": [one(CONDITIONS, c) for c in rule["cond"]],
            "then": [one(EFFECTS, e) for e in rule["then"]]}, list(dict.fromkeys(lack))


async def run(ctx: Ctx, it: dict, game: Game, actor: str) -> str:
    """"" — written or found so; else why not (op_run.step)."""
    d, raw = it["data"], it["raw"]
    if not (law := ctx.laws.get(d["ref"])):
        it.update(state="exists", hint=GONE, made="")
        return ""
    new, lack = ids(ctx, d["rule"])
    if lack:
        return "спершу додай: " + ", ".join(f"«{t}»" for t in lack)
    c = await clean(RuleIn(**new, note=d["rule"]["note"] or law.note), game)
    cur = stored(law)
    if three(c) == three(cur):
        it.update(state="exists", hint=SO)
        return ""
    if three(cur) != three(raw["was"]):
        d["was"], raw["was"] = ctx.said(d["ref"]), cur
        return DRIFT
    await reworded(law, await record(law, c, actor=actor), actor)
    raw.update(was=cur, now=c)
    it["state"], d["back"] = "added", True
    return ""


async def back(ctx: Ctx, it: dict, actor: str) -> None:
    law = ctx.laws.get(it["data"]["ref"])
    if not law or three(stored(law)) != three(it["raw"]["now"]):
        raise HTTPException(409, LATE)
    await reworded(law, await record(law, it["raw"]["was"], actor=actor), actor)
