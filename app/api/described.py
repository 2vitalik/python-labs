"""What a description is worth by itself (T417): every rule its own coin — a leaf, a tree once the sentence is complex —
every state of an entity, every parameter the student named in a word of their own. Catalog cards like any other: the
price and its steps live on them; auto_claims.sync keeps their claims in step with the description."""
RULE, COMPLEX, STATE, OWN_STAT = "rule-own", "rule-complex", "entity-state", "stat-own"
SELF = (RULE, COMPLEX, STATE, OWN_STAT)
TWIN = {RULE: COMPLEX, COMPLEX: RULE}


def is_complex(rule) -> bool:
    """Three and more conditions and effects together: a check and several changes in the code, not one line."""
    return len(rule.cond) + len(rule.then) >= 3


def turned(claim, want: dict) -> str:
    """The card a rule's own claim goes over to once the sentence grew complex or plain again: the claim itself stays,
    with its place among the repeats; "" — it stays where it is."""
    other = TWIN.get(claim.task, "")
    stays = (claim.task, "", claim.rule) in want
    return other if claim.auto and claim.rule and not stays and (other, "", claim.rule) in want else ""


def wanted(parts: list, rules: list, cat: dict) -> list[tuple[tuple[str, str, str], dict]]:
    """((card slug, part id, rule id), params), one per claim. A parameter of the student's own counts once a game, as a
    catalog one does: on the first entity that has it."""
    out = [((COMPLEX if is_complex(r) else RULE, "", str(r.id)), {}) for r in rules]
    named = set()
    for p in parts:
        if p.kind != "entity":
            continue
        out += [((STATE, str(p.id), ""), {"name": s}) for s in p.states]
        for s in p.stats:
            if s["key"] not in cat["stat"] and s["key"].lower() not in named:
                named.add(s["key"].lower())
                out.append(((OWN_STAT, str(p.id), ""), {"name": s.get("label") or s["key"]}))
    return out
