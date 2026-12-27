"""The ledger in numbers: the lights of the three criteria, how late, the levels, the flags. No names unless asked for."""
import json
from collections import Counter

import cardstore
from course import LABS, PLANS

SIGN = {"ok": "✅", "late": "🐢", "no": "❌", "look": "❓", "wait": "⏳"}
LEVEL = {"": "нема", "demo": "🟣", "async": "🔵", "online": "🟢"}
BY = {"fact": "факт", "rules": "правила", "review": "звіт агента"}
STEPS = ((1, "1 день"), (2, "2"), (7, "3–7"), (10 ** 6, ">7"))  # days late


def step(days: int) -> str:
    return next(word for top, word in STEPS if days <= top)


def lights(rows: list[dict], key: str, days: str) -> str:
    n = Counter(r[key] for r in rows)
    late = Counter(step(r[days]) for r in rows if r[key] == "late")
    how = " (" + " · ".join(f"{w}: {late[w]}" for _, w in STEPS) + ")" if n["late"] else ""
    return " · ".join(f"{SIGN[k]} {n[k]}{how if k == 'late' else ''}" for k in SIGN if n[k])


def spread(rows: list[dict], key: str, words: dict | None = None) -> str:
    n = Counter(r[key] for r in rows)
    return " · ".join(f"{(words or {}).get(k, k)} {n[k]}" for k in sorted(n, key=lambda k: (k is None, str(k))))


def stats(who: bool) -> None:
    led = json.loads(cardstore.LEDGER.read_text())
    print(f"копія {led['src'].get('copy')} · база знала до {led['src'].get('base_at')} · зібрано {led['src'].get('built_at')}")
    for lab in LABS:
        rows = [r for r in led["rows"] if r["lab"] == lab]
        done = [r for r in rows if "code" in r]
        print(f"\nДедлайн {lab} · студентів {len(rows)} · подовжень, що діють: {sum(r['extended'] for r in rows)} · чекають: {len(rows) - len(done)}")
        for key, title in (("code", "💻 код  "), ("demo", "🎬 демка"), ("wood", "☘️ опис "), ("all", "🏁 разом")):
            print(f"  {title}: {lights(done, key, 'days' if key == 'all' else key + '_days')}")
            if key == "code":
                wait = [r | {"code": r["guess"], "code_days": r["guess_days"]} for r in done if r["guess"]]
                print(f"     звідки: {spread(done, 'code_by', BY)} · ❓ за правилами було б: {lights(wait, 'code', 'code_days') or '—'}")
                pairs = Counter((r["rules"], r["code"]) for r in done if r["rules"])
                print("     правила → звіт агента: " + (" · ".join(f"{SIGN[a]}→{SIGN[b]} {n}" for (a, b), n in sorted(pairs.items())) or "звітів нема")
                      + f" · той самий день «готово з»: {sum(r['rules'] == r['code'] == 'late' and r['rules_days'] == r['code_days'] for r in done)}")
        print(f"  ☘️ рівень на строк: {spread(done, 'level', LEVEL)} · свій (захист по факту): {spread(done, 'own', LEVEL)}"
              f" · план на строк: {spread(done, 'plan_due', LEVEL | {'': 'не обрано'})}")
        print(f"  💻 правила на зрізі, обовʼязкових із 4: {spread([r for r in done if r['cut']], 'k')} · зрізу нема: "
              f"{sum(r['clone'] and not r['cut'] for r in done)} · читати нічого: {spread([r for r in done if not r['clone']], 'why')}")
        print(f"  🚩 {' · '.join(f'{f} {n}' for f, n in Counter(f for r in done for f in r['flags']).most_common()) or 'нема'}"
              f" · розходиться із записаним: {sum(r['drift'] for r in done)}")
        if who:
            for r in sorted(done, key=lambda r: (r["all"], r["group"], r["nick"])):
                print(f"   {SIGN[r['all']]} {r['group']:10} {r['nick']:24} код {SIGN[r['code']]}{r['code_days'] or ''} демка {SIGN[r['demo']]}{r['demo_days'] or ''}"
                      f" опис {SIGN[r['wood']]}{r['wood_days'] or ''} · {r['wood_due']:g} ☘️ {LEVEL[r['level']]}/{LEVEL[r['own']]} {' '.join(r['flags'])}")
    both = Counter(tuple(r["all"] for r in led["rows"] if r["nick"] == nick) for nick in {r["nick"] for r in led["rows"]})
    print("\nОбидва дедлайни (3, 4): " + " · ".join(f"{SIGN[a]}{SIGN[b]} {n}" for (a, b), n in both.most_common()))
    assert all(p in LEVEL for p in PLANS)
