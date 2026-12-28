"""review.src.html → review.html: draws the bars from the numbers of report.md. python3 -I build_review.py"""
from pathlib import Path

HERE = Path(__file__).parent
SUM = {"ok": ("✅", "вчасно"), "ext": ("⏳", "з подовженням"), "soft": ("🤝", "є підстава піти назустріч"), "form": ("🟡", "код вчасно, решта пізно"),
       "late": ("🐢", "пізно"), "part": ("🧩", "досі не все"), "none": ("❌", "нічого"), "look": ("👀", "глянути")}
LABS = (("1 · 27.10", (54, 16, 2, 0, 19, 4, 6, 0)), ("2 · 13.11", (46, 8, 17, 0, 17, 2, 11, 0)),
        ("3 · 02.12", (32, 12, 3, 8, 22, 6, 15, 3)), ("4 · 11.12 (було 08.12)", (22, 16, 3, 7, 31, 3, 18, 1)))
DAYS = (("1–2 дні", 8), ("3–7 днів", 10), ("8–14 днів", 14), ("15 і більше", 57))
MISSES = (("За буквою", "усе, що не ✅ і не ⏳", (27, 17, 18, 15, 24)), ("Після назустріч", "лише 🐢, 🧩, ❌", (40, 17, 14, 11, 19)))
LOSS_KEY = (("ok", "запас монеток покрив усе"), ("ext", "межа 60 втримала все"), ("m1", "мінус 1–3"), ("m2", "мінус 4–6"), ("m3", "мінус 7–9"),
            ("m4", "мінус 11"), ("look", "монеток нема"))
LOSS = (("2 · 3 · 3 · 3", "разом 201 бал", (6, 2, 15, 17, 7, 2, 12)), ("Усюди по 2", "разом 140 балів", (7, 2, 23, 13, 4, 0, 12)))
MARK_KEY = (("look", "без монеток"), ("none", "нижче 60"), ("g1", "60–69"), ("g2", "70–79"), ("g3", "80–89"), ("g4", "90–100"))
MARKS = (("Без мінуса", (12, 1, 24, 44, 8, 12)), ("2 · 3 · 3 · 3", (12, 1, 30, 39, 7, 12)), ("Усюди по 2", (12, 1, 30, 39, 7, 12)))


def bar(parts, total, label):
    """Exact proportions; a number too wide for its segment hangs under it."""
    assert sum(n for _, n in parts) == total, (label, parts)
    segs = "".join(f'<span class="c-{k}{" tiny" if n / total < .055 else ""}" style="flex:{n}"><b>{n}</b></span>' for k, n in parts if n)
    return f'<div class="bar" role="img" aria-label="{label}">{segs}</div>'


def key(items):
    return '<ul class="key">' + "".join(f'<li><i class="c-{k}"></i>{text}</li>' for k, text in items) + "</ul>"


def deadlines():
    rows = []
    for name, nums in LABS:
        said = ", ".join(f"{SUM[k][1]} {n}" for k, n in zip(SUM, nums) if n)
        rows.append(f'<div class="dl"><p><b>Дедлайн {name.replace(' (', ' <small>(').replace(')', ')</small>')}</b><span>вчасно <strong>{nums[0] + nums[1]}</strong></span></p>'
                    + bar(list(zip(SUM, nums)), 101, f"Дедлайн {name}: {said}") + "</div>")
    return "".join(rows) + key((k, f"{e} {t}") for k, (e, t) in SUM.items())


def days():
    assert sum(n for _, n in DAYS) == sum(nums[4] for _, nums in LABS) == 89
    return "".join(f'<div class="hb"><span>{t}</span><div><i class="c-late" style="width:{n / 57 * 86:.1f}%"></i><b>{n}</b></div></div>' for t, n in DAYS)


def misses():
    rows = "".join(f'<div class="dl"><p><b>{t}</b><span>{why}</span></p>'
                   + bar([(f"m{i}" if i else "ok", n) for i, n in enumerate(nums)], 101,
                         f"{t}: " + ", ".join(f"{i} пропусків — {n}" for i, n in enumerate(nums))) + "</div>" for t, why, nums in MISSES)
    return rows + key([("ok", "0 пропусків")] + [(f"m{i}", str(i)) for i in range(1, 5)])


def stack(rows, legend, total):
    out = []
    for name, side, nums in rows:
        said = ", ".join(f"{text} — {n}" for (_, text), n in zip(legend, nums) if n)
        out.append(f'<div class="dl"><p><b>{name}</b><span>{side}</span></p>' + bar([(k, n) for (k, _), n in zip(legend, nums)], total, f"{name}: {said}") + "</div>")
    return "".join(out) + key(legend)


def loss():
    return stack(LOSS, LOSS_KEY, 61)


def marks():
    return stack([(name, "", nums) for name, nums in MARKS], MARK_KEY, 101)


html = (HERE / "review.src.html").read_text(encoding="utf-8")
for draw in (deadlines, days, misses, loss, marks):
    mark = f"<!--{draw.__name__}-->"
    assert html.count(mark) == 1, mark
    html = html.replace(mark, draw())
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html)} chars")
