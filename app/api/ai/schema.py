"""The JSON schema of «Описати словами»'s answer (AI-CONTRACT §1), built of the parts in core/ai_schema.py: values of arguments
are strings; the words, entity types, window types and field options are enums from the vocab and the catalog; a card's slug
is a free string — 400+ values are too many for an enum, the server checks it (normalize.py).
The proposals' schema is too big for the API's grammar (T392): the prompt shows its shape(), the answer is fit() to it."""
from ai.source import Source
from core.ai_schema import B, HINT, S, arr, enum, fit, mismatch, obj, shape  # noqa: F401 — the game's callers take them from here
from models.vocab import CONDITIONS, EFFECTS, FIELD, LEVEL, TRIGGERS

CHANGED = ("entity", "window", "level", "rule", "field")  # `changes[].what`: whose
ACTS = ("set", "rename", "remove")  # `changes[].act`
PARTS = ("stat", "state", "item", "description", "prop")  # `changes[].part`: which bit of it; "" — the thing whole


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
               cond=arr(obj(kind=enum(CONDITIONS, "слово зі словника (ЯКЩО)"), **{"not": B}, args=arr(arg))),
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
