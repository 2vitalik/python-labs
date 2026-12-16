"""A change of a defense's impressions (T449): a page sends only the keys it changed, and they are merged into what is
saved at that moment — a second tab or an old page during the deploy wipes nothing, a key this version of the words does
not know stays. Every field the teacher touched is stamped with the desk's version: `seen`; `scale` is the version the
defense was filled by, and moves only with its first start or end."""
from datetime import timedelta

import defense_vocab as V
from defense_bank import asks, bad, phrases
from models.defense import Defense, now

FRESH = timedelta(hours=12)  # a defense begun that close to now is going on, not one of days ago put in order
KEYS = {"facts": V.FACTS, "rates": V.RATES, "marks": V.MARKS}
WHOLE = ("grade", "phrases", "asks")  # the fields stamped as a whole


def fits(field: str, key: str, v) -> bool:
    """A value the words know; None — the key goes."""
    if field == "facts":
        return key in V.FACTS and (v is None or isinstance(v, str) and v in V.ANSWERS)
    if field == "rates":
        halves = {x / 2 for x in range(2, 2 * len(V.RATES[key][1]) + 1)} if key in V.RATES else set()
        return bool(halves) and (v is None or type(v) in (int, float) and v in halves)
    return key in V.MARKS and (v is None or isinstance(v, bool))


def known(name: str) -> bool:
    """A field `seen` may name: grade, phrases, asks or a key of facts, rates, marks."""
    field, _, key = name.partition(".")
    return name in WHOLE or key in KEYS.get(field, ())


def marks(saved: list, sent: list | dict) -> tuple[list, set]:
    """The marks and the ones touched: a dict merges, a list — an old page — replaces as before."""
    if not (all(m in V.MARKS for m in sent) if isinstance(sent, list) else all(fits("marks", k, v) for k, v in sent.items())):
        bad()
    out = sent if isinstance(sent, list) else [m for m in saved if sent.get(m, True)] + [m for m, on in sent.items() if on and m not in saved]
    return out, set(out) ^ set(saved)


def merged(d: Defense, patch: dict) -> dict:
    """The patch as `record` takes it: each block merged into the saved one, each field changed stamped — a key sent with
    the value it has (an old page sends them all) changes nothing. Anything unknown — 422 before a thing is saved."""
    out = {k: v for k, v in patch.items() if k not in ("facts", "rates", "marks", "phrases", "asks", "seen")}
    stamps = set(patch.get("seen") or [])
    if not all(known(n) for n in stamps):
        bad()
    for field in ("facts", "rates"):
        sent = patch.get(field) or {}
        if not all(fits(field, k, v) for k, v in sent.items()):
            bad()
        if sent:
            saved = getattr(d, field)
            out[field] = {k: v for k, v in (saved | sent).items() if k not in sent or v is not None}
            stamps |= {f"{field}.{k}" for k, v in sent.items() if saved.get(k) != v}
    if patch.get("marks") is not None:
        out["marks"], touched = marks(d.marks, patch["marks"])
        stamps |= {f"marks.{m}" for m in touched}
    if patch.keys() & {"grade", "grade_final", "grade_note"}:
        stamps.add("grade")
    for field, merge in (("phrases", phrases), ("asks", asks)):
        if patch.get(field):
            out[field] = merge(getattr(d, field), patch[field])
            stamps.add(field)
    if stamps:
        out["seen"] = d.seen | dict.fromkeys(sorted(stamps), V.SCALE)
    return rebased(d, out)


def answered(d: Defense, out: dict) -> list[str]:
    """The fields holding an answer once `out` is in: a key of facts or rates, a mark, a grade, phrases, asks."""
    get = lambda k: out.get(k, getattr(d, k))  # noqa: E731
    return [f"{f}.{k}" for f in KEYS for k in get(f)] + [k for k in WHOLE if (get(k) is not None if k == "grade" else get(k))]


def rebased(d: Defense, out: dict) -> dict:
    """The first start or end of a defense going on now: from here on it goes by the new desk, and what was answered by the
    old one keeps that version, field by field — in the same change as the time."""
    start = out.get("started_at", d.started_at)
    first = any(out.get(k) and not getattr(d, k) for k in ("started_at", "ended_at"))
    if d.scale >= V.SCALE or not first or not start or abs(start - now()) > FRESH:
        return out
    return out | {"seen": {f: d.scale for f in answered(d, out)} | out.get("seen", d.seen), "scale": V.SCALE}
