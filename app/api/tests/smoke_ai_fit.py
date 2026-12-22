"""Smoke: the proposals' answer without the API's grammar (T392) — schema.fit() on a right answer, on each kind of damage and
on garbage; client.parsed() on a bare object, a fenced one, text around it, garbage; client.ask() without a schema on a
fake API; client.request() with and without one; schema.shape() — the same bytes, every top-level key, small enums listed,
big ones by their hint. Pure functions, no base. Run from app/api: uv run python tests/smoke_ai_fit.py"""
import asyncio
import copy
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.getcwd())
from ai import schema  # noqa: E402
from ai.schema import S, arr, enum, obj  # noqa: E402
from ai.source import Source  # noqa: E402
from core import ai_client as client  # noqa: E402
from core.config import settings  # noqa: E402

settings.anthropic_api_key = "x"  # the client is made with a key; no call leaves this file

BIG = [f"w{i}" for i in range(20)]
SCH = obj(field=obj(size=S, wrap=enum(["", "on"]), control=arr(enum(["direct", "mouse"]))),
          entities=arr(obj(title=S, role=enum(BIG, "тип сутності зі словника"), stats=arr(obj(key=S, value=S)), states=arr(S))),
          rules=arr(obj(when=obj(kind=enum(BIG), args=arr(obj(name=S, value=S))), cond=arr(obj(kind=S, **{"not": {"type": "boolean"}})))),
          unknown=arr(obj(quote=S, kind=enum(["", "plan", "change"]))))
RIGHT = {"field": {"size": "17×7", "wrap": "on", "control": ["direct"]},
         "entities": [{"title": "Гравець", "role": "w1", "stats": [{"key": "lives", "value": "3"}], "states": ["звичайний"]}],
         "rules": [{"when": {"kind": "w2", "args": [{"name": "a", "value": "Гравець"}]}, "cond": [{"kind": "chance", "not": False}]}],
         "unknown": [{"quote": "потім туман", "kind": "plan"}]}
EMPTY = {"field": {"size": "", "wrap": "", "control": []}, "entities": [], "rules": [], "unknown": []}
DEL = object()  # damaged(): the key goes
results = []


def check(name, cond, extra=""):
    results.append(bool(cond))
    print(("PASS " if cond else "FAIL ") + name + (f" · {extra}" if extra and not cond else ""))


def damaged(**changes):
    v = copy.deepcopy(RIGHT)
    for path, x in changes.items():  # "entities.0.role" → v["entities"][0]["role"]
        *head, last = path.split(".")
        at = v
        for k in head:
            at = at[int(k)] if isinstance(at, list) else at[k]
        if x is DEL:
            del at[last]
        else:
            at[int(last) if isinstance(at, list) else last] = x
    return v



def only_enums_left(fitted):
    """After fit() the answer breaks the schema only where a word is off the list."""
    return all("не з переліку" in m for m in schema.mismatch(fitted, SCH))


# fit()
before = copy.deepcopy(RIGHT)
check("fit: a right answer as it is, no repairs", schema.fit(RIGHT, SCH) == (RIGHT, []) and before == RIGHT)
cases = [
    ("a missing key → its empty value", damaged(rules=DEL), lambda f: f["rules"] == [], "$: нема поля «rules»"),
    ("a missing nested key → its empty value", damaged(**{"entities.0.stats": DEL}), lambda f: f["entities"][0]["stats"] == [], "$.entities[0]: нема поля «stats»"),
    ("an extra key → dropped", damaged(notes="зайве"), lambda f: "notes" not in f, "$: зайве поле «notes»"),
    ("a list that is not a list → []", damaged(entities={"title": "Гравець"}), lambda f: f["entities"] == [], "$.entities: має бути список"),
    ("a scalar where an object is → the item dropped", damaged(entities=["Гравець", RIGHT["entities"][0]]),
     lambda f: f["entities"] == RIGHT["entities"], "$.entities[0]: має бути обʼєкт"),
    ("a number in a string → its digits", damaged(**{"entities.0.stats.0.value": 10}), lambda f: f["entities"][0]["stats"][0]["value"] == "10",
     "$.entities[0].stats[0].value: має бути string"),
    ("true in a string → «true»", damaged(**{"entities.0.title": True}), lambda f: f["entities"][0]["title"] == "true", "має бути string"),
    ("null in a string → «»", damaged(**{"field.size": None}), lambda f: f["field"]["size"] == "", "$.field.size: має бути string"),
    ("a list or an object in a string → «»", damaged(**{"entities.0.title": ["Гравець"], "unknown.0.quote": {"a": 1}}),
     lambda f: f["entities"][0]["title"] == "" and f["unknown"][0]["quote"] == "", "має бути string"),
    ("«так» in a boolean → true", damaged(**{"rules.0.cond.0.not": "так"}), lambda f: f["rules"][0]["cond"][0]["not"] is True, "має бути boolean"),
    ("1 and «true» in a boolean → true, «ні» and 0 → false", damaged(**{"rules.0.cond": [{"kind": "a", "not": 1}, {"kind": "b", "not": "true"},
                                                                                         {"kind": "c", "not": "ні"}, {"kind": "d", "not": 0}]}),
     lambda f: [c["not"] for c in f["rules"][0]["cond"]] == [True, True, False, False], "має бути boolean"),
    ("a word off the list → kept as it is", damaged(**{"entities.0.role": "гравець"}), lambda f: f["entities"][0]["role"] == "гравець",
     "$.entities[0].role: 'гравець' — не з переліку"),
    ("a number for a word → its digits, kept", damaged(**{"unknown.0.kind": 5}), lambda f: f["unknown"][0]["kind"] == "5", "не з переліку"),
    ("a string where an object is → the empty object", damaged(**{"rules.0.when": "contact"}),
     lambda f: f["rules"][0]["when"] == {"kind": "", "args": []}, "$.rules[0].when: має бути обʼєкт"),
]
for name, v, ok, said in cases:
    keep = copy.deepcopy(v)
    fitted, repaired = schema.fit(v, SCH)
    check(f"fit: {name}", ok(fitted) and any(said in r for r in repaired) and only_enums_left(fitted) and v == keep, (fitted, repaired))
for junk in (None, [], ["не", "обʼєкт"], "текст", 42):
    check(f"fit: garbage {junk!r} → the empty shape", schema.fit(junk, SCH) == (EMPTY, ["$: має бути обʼєкт"]), schema.fit(junk, SCH))
deep = {"field": [None], "entities": [{"stats": [[1], {"key": {"a": 1}}], "states": [None, 1, "a"], "role": None}],
        "rules": [{"when": [1], "cond": "x"}, 7], "unknown": [{"kind": None}]}
fitted, repaired = schema.fit(deep, SCH)
check("fit: nested garbage never raises, fits", only_enums_left(fitted) and fitted["entities"][0]["stats"] == [{"key": "", "value": ""}]
      and fitted["entities"][0]["states"] == ["", "1", "a"] and fitted["rules"] == [{"when": {"kind": "", "args": []}, "cond": []}] and repaired, fitted)

# client.parsed()
for name, text, want in [
    ("a bare object", '{"a": 1}', {"a": 1}),
    ("a ```json fence", 'Ось:\n```json\n{"a": {"b": [1, 2]}}\n```\nГотово.', {"a": {"b": [1, 2]}}),
    ("a bare ``` fence", '```\n{"a": 1}\n```', {"a": 1}),
    ("text around it", 'Ось відповідь: {"a": "x } y"} — і все.', {"a": "x } y"}),
    ("no braces", "нема тут json", None),
    ("a list, not an object", "[1, 2]", None),
    ("cut short", '{"a": [1, 2', None),
    ("reversed braces", "} {", None),
    ("empty", "", None),
]:
    check(f"parsed: {name}", client.parsed(text) == want, client.parsed(text))

# client.request() and client.ask() without a schema
check("request: no schema — no grammar, the effort stays", "format" not in client.request("claude-haiku-5-5", "s", "u", None)["output_config"]
      and client.request("claude-haiku-5-5", "s", "u", None)["output_config"]["effort"])
check("request: a schema — the grammar", client.request("claude-haiku-5-5", "s", "u", SCH)["output_config"]["format"]["schema"] is SCH)
USAGE = SimpleNamespace(input_tokens=10, cache_creation_input_tokens=0, cache_read_input_tokens=0, output_tokens=5)
sent = {}


def api(text):
    async def create(**kw):
        sent.update(kw)
        return SimpleNamespace(model="claude-haiku-5-5", usage=USAGE, stop_reason="end_turn",
                               content=[SimpleNamespace(type="thinking", thinking="…"), SimpleNamespace(type="text", text=text)])
    return SimpleNamespace(messages=SimpleNamespace(create=create), beta=SimpleNamespace(messages=SimpleNamespace(create=create)))


real = client.client
client.client = lambda key: api('Ось:\n```json\n{"entities": []}\n```')
answer, usage = asyncio.run(client.ask("claude-haiku-5-5", "s", "u"))
check("ask without a schema: the fenced text parsed, no grammar sent", answer == {"entities": []} and usage["output_tokens"] == 5
      and "format" not in sent["output_config"], (answer, sent.get("output_config")))
client.client = lambda key: api("Вибач, не можу.")
try:
    asyncio.run(client.ask("claude-haiku-5-5", "s", "u"))
    err = None
except client.AskError as e:
    err = e
check("ask without a schema: no object → «не за формою», the usage kept (paid)", err and err.message == "Модель відповіла не за формою — спробуй ще раз"
      and err.usage["output_tokens"] == 5, err and (err.message, err.usage))
client.client = real

# shape()
full = schema.build(Source([]))
sh = schema.shape(full)
check("shape: the same bytes twice", sh == schema.shape(schema.build(Source([]))))
check("shape: every top-level key", all(f'"{k}": ' in sh for k in full["properties"]), sh[:300])
check("shape: a small enum listed, a big one by its hint, no hint key", '"kind": "" | "plan" | "change"' in sh
      and '"role": "<тип сутності зі словника>"' in sh and '"<слово зі словника (ТО)>"' in sh and schema.HINT not in sh, sh)
check("shape: a big enum without a hint, an empty one → «значення зі словника»", '"<значення зі словника>"' in schema.shape(SCH["properties"]["rules"])
      and schema.shape(enum([])) == '"<значення зі словника>"')
check("shape: a short object on one line, a wide one over lines", schema.shape(obj(a=S, b=arr(obj(c=S)), d={"type": "boolean"}))
      == '{"a": "", "b": [{"c": ""}], "d": false}' and sh.startswith('{\n  "field": {\n'), sh[:80])

ok = sum(results)
print(f"\n{ok}/{len(results)} PASS")
sys.exit(0 if ok == len(results) else 1)
