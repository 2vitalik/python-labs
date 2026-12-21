"""JSON schemas of the model's answers, the parts any of them is built of (AI-CONTRACT §1): closed objects, every field
required, empty is "" / []. A schema small enough goes to the API as its grammar; one too big is shown in the prompt by its
shape() and the answer is fit() to it (T392)."""
import json

S = {"type": "string"}
B = {"type": "boolean"}
HINT = "x-hint"  # a big enum's name for the prompt — shape() reads it; not JSON Schema, so no grammar gets it
FEW = 10  # an enum this small is listed in the shape, a bigger one is named by its hint
WIDE = 100  # an object shorter than this stays on one line of the shape
YES = {"true", "так", "yes", "1", "on"}


def obj(**props) -> dict:
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


def arr(x: dict) -> dict:
    return {"type": "array", "items": x}


def enum(values, hint: str = "") -> dict:
    return {"type": "string", "enum": list(values)} | ({HINT: hint} if hint else {})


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
