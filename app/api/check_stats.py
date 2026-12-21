"""bin/checks stats — the spread of the stored checks, numbers only; bin/checks view — the view «Перевірки» of /table."""
from collections import Counter
from statistics import quantiles

COLS = "group,risk,llm,match,code.scan,rep.level,rep.text,code.size,code.span,grade,gname,gfill,claims,gh,commits"
VIEW = {"slug": "checks", "title": "Перевірки", "emoji": "🔎", "folder": "Кінець семестру",
        "about": "Безплатні метрики звіту й коду: обсяг опису, рядки коду, час роботи, що знайшов скан; 🚩 — кого варто дати "
                 "перевірити моделлю (оцінку не підтвердив живий захист, а числа розходяться із заявленим).",
        "query": {"cols": COLS, "group": "-", "sort": "-risk,match"}}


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
    print(f"  match: з заявками на картки коду {len(m)}; підтверджено частка {q([x['ok'] / x['of'] for x in m])}")
    print(f"  risk: {sum(bool(d['risk']['why']) for d in docs)} · м'якші {sum(bool(d['risk']['soft']) for d in docs)} · "
          f"суворіші {sum(bool(d['risk']['wide']) for d in docs)} · живий захист {sum(d['live'] for d in docs)}")
    print(f"  причини: {dict(Counter(w.split(' ')[0] + '…' for d in docs for w in d['risk']['why']))}")


async def view(a):
    """The view as the site's own would be — made once; one the teacher changed or archived stays as it is."""
    from core.config import settings
    from core.models.view import View, ViewVersion

    from db import init_db

    await init_db()
    if await View.find_one(View.slug == VIEW["slug"]):
        return print(f"{settings.db_name}: вид «{VIEW['title']}» уже є — не чіпаю")
    v = await View(**VIEW, version=1, pinned=False).insert()
    await ViewVersion(view=v.slug, n=1, title=v.title, emoji=v.emoji, query=v.query, at=v.created_at).insert()
    print(f"{settings.db_name}: вид «{v.title}» у папці «{v.folder}» — /table?view={v.slug}")
