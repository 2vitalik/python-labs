"""review.src.html → review.html: draws the bars from the numbers of report.md. python3 -I build_review.py"""
from pathlib import Path

HERE = Path(__file__).parent
SUM = {"ok": ("✅", "вчасно"), "ext": ("⏳", "з подовженням"), "soft": ("🤝", "є підстава піти назустріч"), "form": ("🟡", "код вчасно, решта пізно"),
       "late": ("🐢", "пізно"), "part": ("🧩", "досі не все"), "none": ("❌", "нічого"), "look": ("👀", "глянути")}
LABS = (("1 · 27.10", (54, 16, 2, 0, 19, 4, 6, 0)), ("2 · 13.11", (46, 8, 17, 0, 17, 2, 11, 0)),
        ("3 · 02.12", (32, 12, 3, 8, 22, 6, 15, 3)), ("4 · 08.12", (11, 23, 7, 6, 32, 3, 18, 1)))
DAYS = (("1–2 дні", 5), ("3–7 днів", 6), ("8–14 днів", 16), ("15 і більше", 63))
MISSES = (("За буквою", "усе, що не ✅ і не ⏳", (25, 17, 20, 15, 24)), ("Після назустріч", "лише 🐢, 🧩, ❌", (39, 18, 14, 11, 19)))
PAY = (("ok", 6, "запас монеток покрив усе"), ("ext", 6, "покрив частину"), ("m1", 13, "втрата 3"), ("m2", 11, "втрата 6"),
       ("m3", 8, "втрата 9"), ("m4", 6, "втрата 12"), ("look", 12, "монеток нема"))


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
        rows.append(f'<div class="dl"><p><b>Дедлайн {name}</b><span>вчасно <strong>{nums[0] + nums[1]}</strong></span></p>'
                    + bar(list(zip(SUM, nums)), 101, f"Дедлайн {name}: {said}") + "</div>")
    return "".join(rows) + key((k, f"{e} {t}") for k, (e, t) in SUM.items())


def days():
    assert sum(n for _, n in DAYS) == sum(nums[4] for _, nums in LABS) == 90
    return "".join(f'<div class="hb"><span>{t}</span><div><i class="c-late" style="width:{n / 63 * 86:.1f}%"></i><b>{n}</b></div></div>' for t, n in DAYS)


def misses():
    rows = "".join(f'<div class="dl"><p><b>{t}</b><span>{why}</span></p>'
                   + bar([(f"m{i}" if i else "ok", n) for i, n in enumerate(nums)], 101,
                         f"{t}: " + ", ".join(f"{i} пропусків — {n}" for i, n in enumerate(nums))) + "</div>" for t, why, nums in MISSES)
    return rows + key([("ok", "0 пропусків")] + [(f"m{i}", str(i)) for i in range(1, 5)])


def pay():
    return bar([(k, n) for k, n, _ in PAY], 62, "62 студенти з пропусками: " + ", ".join(f"{t} — {n}" for _, n, t in PAY)) + key((k, t) for k, _, t in PAY)


html = (HERE / "review.src.html").read_text(encoding="utf-8")
for draw in (deadlines, days, misses, pay):
    mark = f"<!--{draw.__name__}-->"
    assert html.count(mark) == 1, mark
    html = html.replace(mark, draw())
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html)} chars")
