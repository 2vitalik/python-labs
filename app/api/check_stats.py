"""bin/checks stats — the spread of the stored checks, numbers only."""
from collections import Counter
from statistics import quantiles


def q(xs: list[float]) -> str:
    xs = sorted(xs)
    if len(xs) < 2:
        return f"n={len(xs)} {xs}"
    a, b, c = quantiles(xs, n=4)
    return f"n={len(xs)} · мін {xs[0]:g} · Q1 {a:g} · медіана {b:g} · Q3 {c:g} · макс {xs[-1]:g}"


async def stats(a):
    from core.config import settings
    from core.db import mongo

    docs = [d async for d in mongo[settings.db_name].checks.find({"test": False})]
    cloned = [d for d in docs if d["code"]["clone"]]
    print(f"{settings.db_name}: справжніх студентів {len(docs)}, з клоном {len(cloned)}")
    for name, get in (("code.size, рядків", lambda d: d["code"]["lines"]), ("code.size, файлів", lambda d: d["code"]["files"]),
                      ("code.span, днів", lambda d: d["code"]["days"]), ("комітів", lambda d: d["code"]["commits"]),
                      ("комітів за добу до строку", lambda d: d["code"]["rush"]), ("частка коду за одну добу", lambda d: d["code"]["day"])):
        print(f"  {name}: {q([get(d) for d in cloned])}")
    print(f"  rep.text: {q([d['rep']['text'] for d in docs])}")
    print(f"  rep.level: {dict(Counter(d['rep']['level'] for d in docs))}")
    m = [d["match"] for d in docs if d["match"]["of"]]
    print(f"  match: з заявками на картки коду {len(m)}; підтверджено частка {q([x['ok'] / x['of'] for x in m])}"
          f"; скан старіший за код — {sum(bool(d['scan'].get('stale')) for d in docs)}")
    print(f"  risk: {sum(bool(d['risk']['why']) for d in docs)} · вужча (пороги вдвічі суворіші) {sum(bool(d['risk'].get('narrow')) for d in docs)} · "
          f"ширша (вдвічі м'якші) {sum(bool(d['risk']['wide']) for d in docs)} · живий захист {sum(d['live'] for d in docs)}")
    print(f"  причини: {dict(Counter(w.split(' ')[0] + '…' for d in docs for w in d['risk']['why']))}")
