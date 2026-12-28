"""bin/videos status — what came and what did not, in numbers; --who — by name, to fetch by hand."""
from collections import Counter
from pathlib import Path

import book
import state
import textstatus

KINDS = {"demo": "демки", "defense": "захисти", "gold": "золоті"}
STATES = {"ok": "💾 є", "no": "⚠️ не вийшло", "wait": "⏳ ще не"}


def who(rows: list[dict]) -> None:
    for r in rows:
        if r["state"] != "ok":
            text, emoji = state.WHY[r["why"]]
            print(f"{r['group']:10} {r['nick']:30} {r['slot']:12} v{r['v']}  {emoji} {text}  {r['link']}")
    print("\nскачане руками — bin/videos take <файл> <нік> <слот>")


def status(home: Path, names: bool) -> None:
    rows, links, said = state.rows(home), book.links(home), book.said(home)
    came = sum(bool(book.files(home, said[book.key(r)])) for r in links)
    print(f"рядків відео {len(rows)} · студентів {len({r['nick'] for r in rows})} · версій посилань {len(links)}, на диску {came} · останнє посилання {max(r['at'] for r in links)[:10]}\n")
    n = Counter((state.kind(r["slot"]), r["state"]) for r in rows)
    print(f"{'':10}" + "".join(f"{x:>14}" for x in ("разом", *STATES.values())))
    for k, title in KINDS.items():
        print(f"{title:10}" + "".join(f"{x:14}" for x in (sum(n[k, s] for s in STATES), *(n[k, s] for s in STATES))))
    whys = Counter(r["why"] for r in rows if r["why"])
    print("\nчому ні: " + (" · ".join(f"{emoji} {text} {whys[w]}" for w, (text, emoji) in state.WHY.items() if whys[w]) or "усе є"))
    files = state.files(rows)
    print(f"останні версії: файлів {len(files)} · {sum(x['dur'] for x in files) / 3600:.1f} год · {sum(x['size'] for x in files) / 2 ** 30:.1f} ГБ, повтори — раз")
    textstatus.table(home)
    if names:
        print()
        who(rows)
        print("\nтексти, на які глянути:")
        textstatus.who(home)
