"""What the parts of a description say they are (T270 §6) and what is drawn on the site (T276) — the places auto_claims.sync
keeps a claim on; what a description is worth by itself is described.py's."""
import moments
from models.game import Game, Part


def wanted(parts: list[Part], cat: dict) -> dict[tuple[str, str], dict]:
    """(card slug, part id) → params, for every card the parts say they are."""
    out = {}
    for p in parts:
        pid = str(p.id)
        if p.kind == "window" and p.task:
            out[(p.task, pid)] = {}
        elif p.kind == "entity":
            if role := cat["role"].get(p.role):
                out[(role.slug, pid)] = {}
            for s in p.stats:
                if stat := cat["stat"].get(s["key"]):
                    out[(stat.slug, pid)] = {"value": s["value"]}
        elif p.kind in ("field", "level"):
            for key, v in p.props.items():
                for x in v if isinstance(v, list) else [v]:
                    if x is not False and (opt := cat["fieldopt"].get(f"{key}:{'on' if x is True else x}")):
                        out[(opt.slug, pid)] = {}
    return out


def drawn(game: Game, parts: list[Part], cards: set[str]) -> list[tuple[str, str]]:
    """(card slug, part id) of what is drawn (T276), a pair per claim: a level with a map — on it; every scenario of three
    frames and more — one more at game level. A card the catalog has not (yet) — nothing."""
    out = [(moments.MAP, str(p.id)) for p in parts if moments.MAP in cards and p.kind == "level" and str(p.props.get("map") or "").strip()]
    return out + [(moments.FRAMES, "")] * (moments.full(game.moments) if moments.FRAMES in cards else 0)
