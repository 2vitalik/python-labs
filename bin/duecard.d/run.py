"""bin/duecard — the help is in the wrapper; every command is a module of its own here."""
import argparse
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path += [str(p) for p in (ROOT / "bin", ROOT / "app" / "api", ROOT / "core" / "api") if str(p) not in sys.path]


def build(a, write: bool) -> int:
    """Every card anew; returns how many differ from the kept ones in what was «by the deadline»."""
    from collections import Counter

    import cardrow
    import cardstore
    import copybase
    import course
    import onecard
    from ruleson import Rules

    course.agree()
    started, base, rules, moved, n, failed = time.time(), copybase.read(a.base, a.names), Rules(cardstore.HOME), 0, 0, 0
    relit = Counter()
    for user in base.users:
        for lab in course.LABS:
            try:
                card = onecard.build(base, user, lab, rules)
            except Exception as e:  # noqa: BLE001 — one student's odd data must not cost the rest their cards
                failed += 1
                print(f"💥 {user['nick']} · лаба {lab}: {type(e).__name__}: {e}")
                continue
            old = cardstore.load(user["nick"], lab)
            if lines := cardstore.drift(old, card):
                moved += 1
                print(f"⚠️ {user['nick']} · лаба {lab}: «на строк» не те, що записано" + ("" if a.accept or not write else " — лишаю записане"))
                print("\n".join(f"     {line}" for line in lines))
                card = card if a.accept else cardstore.keep(old, card, lines)
            relit.update(cardrow.relit(old, card))
            if write:
                cardstore.save(card)
            n += 1
        rules.save()  # a first run reads hundreds of commits: what is read stays if it is cut short
    if write:
        cardstore.ledger()
    print(f"{a.base}: студентів {len(base.users)}, карток {n}, не зібрано {failed}, комітів прочитано правилами {rules.new}, "
          f"розбіжностей «на строк» {moved}{'' if write else ' — нічого не записано'} · {time.time() - started:.0f} с")
    print("світла проти записаних: " + (" · ".join(f"{k} {v}" for k, v in sorted(relit.items())) or "без змін"))
    return moved + failed


def main():
    p = argparse.ArgumentParser(prog="bin/duecard")
    p.add_argument("what", choices=("restore", "build", "check", "stats", "push"))
    p.add_argument("names", nargs="*")  # restore — the copy's file; build, check — nicks
    p.add_argument("-b", "--base", default="")
    p.add_argument("--accept", action="store_true")
    p.add_argument("--who", action="store_true")
    p.add_argument("--to", default="")
    p.add_argument("--dry", action="store_true")
    a = p.parse_args()
    if a.what in ("restore", "build", "check") and not a.base:
        sys.exit("яка база? -b python_labs_t<тікет>_<назва>")
    if a.what == "push" and not a.dry and not a.to:  # a write names its site aloud; a dry look reads the server
        sys.exit("куди писати? --to prod | dev — або --dry, щоб лише глянути")
    if a.what == "restore":
        import restore
        restore.restore(Path(a.names[0]).expanduser() if a.names else sys.exit("який файл копії?"), a.base)
    elif a.what in ("build", "check"):
        sys.exit(1 if build(a, a.what == "build") and a.what == "check" else 0)
    elif a.what == "stats":
        import cardstats
        cardstats.stats(a.who)
    else:
        import sitepush
        sitepush.push(a.to or "prod", a.dry)


if __name__ == "__main__":
    main()
