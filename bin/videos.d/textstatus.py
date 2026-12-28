"""The state of the videos' words in words: a line per video as it is done, and the table of bin/videos status."""
from collections import Counter
from pathlib import Path

import ledger
from ledger import MUTE
from prose import clock
from recordings import ORDER, recordings

KINDS = {"defense": "захисти", "gold": "золоті", "demo": "демки"}
STATES = {"ok": "📝 є", "listen": "👂 послухати", "mute": "🔇 без звуку", "wait": "⏳ чекає", "err": "⚠️ помилка"}
SURE = 0.9  # of the language: below it two languages are mixed, or the sound is poor
SILENCE = -60  # dB: below it there is no sound at all, above — a game's noises and nobody speaking


def ranges(low: list[int]) -> str:
    """3, 4, 7 → 3:00–5:00, 7:00–8:00"""
    out = []
    for m in low:
        if out and out[-1][1] == m:
            out[-1][1] = m + 1
        else:
            out.append([m, m + 1])
    return ", ".join(f"{a}:00–{b}:00" for a, b in out)


def brief(r: dict) -> str:
    out = [KINDS[r["kind"]], r["paths"][0], STATES[r["state"]]]
    if r["dur"] is not None:
        out.append(f"{clock(r['dur'])}, мовлення {r['share']:.0%}" + (f", {r['lang']} {r['sure']}" if r["lang"] else f", рівень {r['rms']:.0f} дБ"))
    out += [f"{v} {n}" for v, n in r["voices"].items()]
    if r["match"]:
        out.append(f"збіг із {r['main']}: " + ", ".join(f"{v} {x}" for v, x in r["match"].items()))
    if r["low"]:
        out.append(ranges(r["low"]))
    return " · ".join(out + [f"⚠️ {v}: {e[:80]}" for v, e in r["err"].items()])


def why(r: dict) -> str:
    """What a video is to be looked at for; nothing — its words are all right."""
    out = []
    if r["state"] == "mute":
        out.append(STATES["mute"] + (": цілковита тиша" if r["rms"] < SILENCE else ": звук є, а голосу нема"))
    if r["state"] == "listen":
        out.append(f"{STATES['listen']}: " + (ranges(r["low"]) or f"голоси збігаються лише на {max(r['match'].values()):.0%}"))
    if r["kind"] == "defense" and r["lang"] and r["sure"] < SURE:
        out.append(f"🗣 мова непевна: {r['lang']} {r['sure']}")
    return " · ".join(out + [f"⚠️ {v}: {e[:80]}" for v, e in r["err"].items()])


def who(home: Path) -> None:
    book = ledger.load(home)
    for x in recordings(home):
        if (r := book.get(x.key)) and (text := why(r)):
            slots = ", ".join(sorted({f"{f['slot']} v{f['v']}" for f in x.rows}))
            print(f"{x.rows[0]['group']:10} {x.rows[0]['nick']:30} {slots:34} {clock(r['dur'] or 0):>6}  {text}")


def table(home: Path) -> None:
    recs, book = recordings(home), ledger.load(home)
    lines = {r.key: book.get(r.key) or {"state": "wait"} for r in recs}
    n = Counter((r.kind, lines[r.key]["state"]) for r in recs)
    print(f"\nтексти, різних відео {len(recs)}\n{'':10}" + "".join(f"{x:>14}" for x in ("разом", *STATES.values())))
    for k in ORDER:
        print(f"{KINDS[k]:10}" + "".join(f"{x:14}" for x in (sum(n[k, s] for s in STATES), *(n[k, s] for s in STATES))))
    mute = [r for r in lines.values() if r["state"] == "mute"]
    dead = sum(r["rms"] < SILENCE for r in mute)
    print(f"без звуку: мовлення менше за {MUTE} с — цілковита тиша {dead}, звук є, а голосу нема {len(mute) - dead}")
    print(f"звірено між голосами: {sum(bool(r.get('match')) for r in lines.values())}")
    asked = [lines[r.key].get("voices", {}).get("youtube", -1) for r in recs if r.youtube and lines[r.key]["state"] != "mute"]
    print(f"субтитри YouTube: є {sum(x > 0 for x in asked)} · YouTube їх не зробив {asked.count(0)} · ще не питали {asked.count(-1)}")
