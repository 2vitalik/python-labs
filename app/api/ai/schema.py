"""The JSON schema of the model's answer (AI-CONTRACT §1): closed objects, every field required, empty is "" / [], values of
arguments are strings. The words, entity types, window types and field options are enums from the vocab and the catalog;
a card's slug is a free string — 400+ values are too many for an enum, the server checks it (normalize.py).
The proposals' schema is too big for the API's grammar (T392): the prompt shows its shape(), the answer is fit() to it."""
import json

from ai.source import Source
from models.vocab import CONDITIONS, EFFECTS, FIELD, LEVEL, TRIGGERS

S = {"type": "string"}
HINT = "x-hint"  # a big enum's name for the prompt — shape() reads it; not JSON Schema, so no grammar gets it
FEW = 10  # an enum this small is listed in the shape, a bigger one is named by its hint
WIDE = 100  # an object shorter than this stays on one line of the shape
YES = {"true", "так", "yes", "1", "on"}
CHANGED = ("entity", "window", "level", "rule", "field")  # `changes[].what`: whose
ACTS = ("set", "rename", "remove")  # `changes[].act`
PARTS = ("stat", "state", "item", "description", "prop")  # `changes[].part`: which bit of it; "" — the thing whole


def obj(**props) -> dict:
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


def arr(x: dict) -> dict:
    return {"type": "array", "items": x}


def enum(values, hint: str = "") -> dict:
    return {"type": "string", "enum": list(values)} | ({HINT: hint} if hint else {})


def prop(spec: dict, src: Source) -> dict:
    """A field property: one choice may be "" (not said), several — a list; the bool is "" or "on"."""
    if spec["type"] == "choice":
        values = src.values(spec["key"])
        return arr(enum(values)) if spec.get("multi") else enum(["", *values])
    return enum(["", "on"]) if spec["type"] == "bool" else S


def build(src: Source) -> dict:
    arg = obj(name=S, value=S)
    claim = obj(slug=S, params=arr(arg))
    field = obj(**{f["key"]: prop(f, src) for f in FIELD if f["key"] != "layers"}, quote=S)
    # `same` (T392) — the thing of the game this one may repeat under another name: its title, or a rule's label «П3»; "" — none
    entity = obj(title=S, role=enum(src.opts("role"), "тип сутності зі словника"), icon=S, description=S, stats=arr(obj(key=S, value=S, unit=S)),
                 states=arr(S), claims=arr(claim), same=S, quote=S)
    rule = obj(when=obj(kind=enum(TRIGGERS, "слово зі словника (КОЛИ)"), args=arr(arg)),
               cond=arr(obj(kind=enum(CONDITIONS, "слово зі словника (ЯКЩО)"), **{"not": {"type": "boolean"}}, args=arr(arg))),
               then=arr(obj(kind=enum(EFFECTS, "слово зі словника (ТО)"), args=arr(arg))), note=S, claims=arr(claim), same=S,
               replaces=S, quote=S)  # `replaces` (T400) — «П3»: the game's rule this one stands instead of; "" — a new rule
    window = obj(title=S, task=enum((t.slug for t in src.of("window")), "тип вікна зі словника"), description=S, claims=arr(claim),
                 items=arr(obj(title=S, window=S, task=S, note=S)), same=S, quote=S)
    level = obj(title=S, description=S, mode=enum(["", *LEVEL[0]["options"]]), count=S, size=S, claims=arr(claim), same=S, quote=S)
    return obj(field=field, entities=arr(entity), rules=arr(rule), windows=arr(window), levels=arr(level),
               claims=arr(obj(slug=S, params=arr(arg), quote=S)),
               # T400: what the student says to change or remove of what the game has — ai/ops.py tells which of these it can do
               changes=arr(obj(what=enum(CHANGED), name=S, act=enum(ACTS), part=enum(["", *PARTS]), key=S, value=S, quote=S)),
               # `kind` (T392): plan — not in the game yet · change — of what the game has, the student's to make · "" — not laid
               unknown=arr(obj(quote=S, why=S, kind=enum(["", "plan", "change"]), candidates=arr(S))))


def mismatch(v, s: dict, at: str = "$") -> list[str]:
    """Where `v` breaks the schema — the subset build() uses; for the smoke and ai.replay, no library needed."""
    if "enum" in s:
        return [] if v in s["enum"] else [f"{at}: {v!r} — не з переліку"]
    kind = s["type"]
    if kind in ("string", "boolean"):
        return [] if isinstance(v, {"string": str, "boolean": bool}[kind]) else [f"{at}: має бути {kind}"]
    if kind == "array":
        return [p for i, x in enumerate(v) for p in mismatch(x, s["items"], f"{at}[{i}]")] if isinstance(v, list) else [f"{at}: має бути список"]
    if not isinstance(v, dict):
        return [f"{at}: має бути обʼєкт"]
    out = [f"{at}: зайве поле «{k}»" for k in v if k not in s["properties"]]
    out += [f"{at}: нема поля «{k}»" for k in s["required"] if k not in v]
    return out + [p for k, x in v.items() if k in s["properties"] for p in mismatch(x, s["properties"][k], f"{at}.{k}")]


def shape(s: dict, indent: str = "") -> str:
    """The answer's skeleton for the prompt: "" — a string, false — a boolean, [x] — a list, a small enum's values by « | »,
    a big one by its hint. The same bytes for the same schema: it is in the cached prompt."""
    if "enum" in s:
        few = 0 < len(s["enum"]) <= FEW
        return " | ".join(json.dumps(v, ensure_ascii=False) for v in s["enum"]) if few else f'"<{s.get(HINT) or "значення зі словника"}>"'
    if s["type"] != "object":
        return {"string": '""', "boolean": "false"}.get(s["type"]) or f"[{shape(s['items'], indent)}]"
    rows, inner = [(f'"{k}": ', x) for k, x in s["properties"].items()], indent + "  "
    flat = "{" + ", ".join(k + shape(x) for k, x in rows) + "}"
    if "\n" not in flat and len(indent + flat) <= WIDE:
        return flat
    return "{\n" + ",\n".join(inner + k + shape(x, inner) for k, x in rows) + "\n" + indent + "}"


def fit(v, s: dict) -> tuple:
    """(`v` in the schema's shape, what was off — mismatch() before fitting). Never raises: the schema's keys only, a missing
    one empty, a list where a list is, a string where a string is (a number as its digits); a value off an enum's list
    stays as it is — the checks after say why in words the student reads."""
    return fitted(v, s), mismatch(v, s)


def fitted(v, s: dict):
    kind = "string" if "enum" in s else s["type"]
    if kind == "string":
        return v if isinstance(v, str) else "" if v is None or isinstance(v, (list, dict)) else json.dumps(v)
    if kind == "boolean":
        return v is True or (not isinstance(v, bool) and str(v).strip().lower() in YES)
    if kind == "array":
        item = s["items"]
        return [fitted(x, item) for x in v if item.get("type") != "object" or isinstance(x, dict)] if isinstance(v, list) else []
    v = v if isinstance(v, dict) else {}
    return {k: fitted(v.get(k), x) for k, x in s["properties"].items()}
