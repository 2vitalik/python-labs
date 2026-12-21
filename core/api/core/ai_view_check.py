"""The model's answer of «Вид за запитом» checked into items (T475): every key against the catalog and every condition against
its column's type (ai_view_spec.py), the quote against the request. No base here — the smoke calls it."""
from core.ai_quote import found
from core.ai_schema import fitted
from core.ai_view import SCHEMA
from core.ai_view_spec import OF_LAB, column, spec_why, tidy


def item(kind: str, op: str, quote: str, text: str, sure: bool, why: str = "", **more) -> dict:
    return {"kind": kind, "op": op, "quote": quote, "said": found(quote, text), "sure": sure, "ok": not why, "why": why} | more


def cond(c: dict, cols: dict, labs: int, add: bool) -> tuple[dict, str]:
    col, name, why = column(c["key"], cols, labs)
    spec = tidy(col, c["spec"])
    return {"key": c["key"], "spec": spec, "not": c["no"], "name": name}, why or (spec_why(col, spec) if add else "")


def filter_item(f: dict, text: str, cols: dict, labs: int) -> dict:
    alts = [cond(c, cols, labs, f["op"] == "add") for c in f["alts"]]
    why = "; ".join(dict.fromkeys(w for _, w in alts if w)) or ("" if alts else "нема жодної умови")
    return item("filter", f["op"], f["quote"], text, f["sure"], why, alts=[a for a, _ in alts])


def keys_item(kind: str, part: dict, keys: list[str], text: str, cols: dict, labs: int) -> dict:
    found_ = [column(k.removeprefix("-"), cols, labs) for k in keys]
    why = "; ".join(dict.fromkeys(w for _, _, w in found_ if w))
    return item(kind, "set", part["quote"], text, part["sure"], why, keys=keys, names=[n for _, n, _ in found_])


def base_item(base: dict, text: str, view: str, views: list[dict]) -> dict:
    slug, by = base["slug"].strip(), {v["slug"]: v for v in views}
    v = by.get(slug)
    why = "" if slug in ("", view) else f"виду „{slug}“ нема" if not v else f"вид „{slug}“ в архіві" if v.get("archived_at") else ""
    out = item("base", "set", base["quote"], text, True, why, slug=slug, name=f"{v.get('emoji', '')} {v['title']}".strip() if v else slug or "з нуля")
    return out | ({"said": True} if view and slug == view else {})


def lab_item(lab: dict, text: str, labs: int) -> list[dict]:
    n = lab["n"].strip()
    if not n:
        return []
    why = "" if n.isdigit() and 1 <= int(n) <= labs else f"лаби {n} нема: у курсі {labs}" if n.isdigit() else f"„{n}“ — не номер лаби"
    return [item("lab", "set", lab["quote"], text, True, why, n=int(n) if n.isdigit() else n)]


def one_lab(out: list[dict]) -> None:
    """«по четвертій лабі» beside one column is that column's lab, not the view's: a lab item whose number stands in another
    item's key is left for the teacher to tick."""
    lab = next((x for x in out if x["kind"] == "lab" and x["ok"]), None)
    keys = [k.removeprefix("-") for x in out for k in (x.get("key"), *x.get("keys", []), *(c["key"] for c in x.get("alts", []))) if k]
    if lab and any((m := OF_LAB.fullmatch(k)) and int(m[1] or m[4]) == lab["n"] for k in keys):
        lab["sure"] = False


def items(answer: dict, text: str, view: str, catalog: dict, views: list[dict], labs: int) -> list[dict]:
    """The items in their order — base, lab, columns, filters, groups, sort, not understood; the same item twice — the first."""
    a, cols = fitted(answer, SCHEMA), {c["key"]: c for c in catalog["cols"]}
    out = [base_item(a["base"], text, view, views), *lab_item(a["lab"], text, labs)]
    for c in a["cols"]:
        _, name, why = column(c["key"], cols, labs, sets=True)
        out.append(item("col", c["op"], c["quote"], text, c["sure"], why, key=c["key"], name=name))
    out += [filter_item(f, text, cols, labs) for f in a["filters"]]
    if a["group"]["set"]:
        out.append(keys_item("group", a["group"], a["group"]["keys"], text, cols, labs))
    if a["sort"]["set"]:
        out.append(keys_item("sort", a["sort"], [("-" if k["desc"] else "") + k["key"] for k in a["sort"]["keys"]], text, cols, labs))
    one_lab(out)
    out += [item("unknown", "", u["quote"], text, False, u["why"] or "не зрозумів") for u in a["unknown"]]
    seen, kept = set(), []
    for x in out:
        same = (x["kind"], x["op"], x.get("key"), str([(c["key"], c["spec"], c["not"]) for c in x.get("alts", [])]))
        if x["kind"] == "unknown" or same not in seen:
            seen.add(same)
            kept.append(x)
    return [{"id": f"i{i}"} | x for i, x in enumerate(kept, 1)]
