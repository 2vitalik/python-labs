"""bin/videos — the help is in the wrapper; every command is a module of its own here."""
import argparse
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.append(str(ROOT / "bin"))  # siteapi


def path(said: str) -> Path:
    return (Path(os.environ.get("VIDEOS_FROM", ".")) / Path(said).expanduser()).resolve()


def main():
    p = argparse.ArgumentParser(prog="bin/videos")
    p.add_argument("what", choices=("sync", "links", "get", "take", "status", "text", "packet", "push"))
    p.add_argument("names", nargs="*")  # get — nicks; take — the file, the nick, the slot, the version
    p.add_argument("--home", type=path, default=ROOT / "data" / "videos")
    p.add_argument("--who", action="store_true")
    p.add_argument("--to", default="", choices=("dev", "prod"))
    p.add_argument("--dry", action="store_true")
    p.add_argument("--steps", default="")  # text
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--redo", action="store_true")
    p.add_argument("--out", type=path)  # packet
    p.add_argument("--take", action="store_true")
    a = p.parse_args()
    if a.what == "sync":
        import sync
        sync.sync(a.home, a.to or "prod")
    elif a.what == "links":
        import links
        links.links(a.to or "prod", a.home)
    elif a.what == "get":
        import get
        get.get(a.home, set(a.names))
    elif a.what == "take":
        if len(a.names) not in (3, 4) or not (a.names[3:] or ["1"])[0].isdigit():
            sys.exit("take <файл> <нік> <слот> [v]")
        import take
        take.take(a.home, path(a.names[0]), *a.names[1:3], v=int((a.names[3:] or [0])[0]))
    elif a.what == "status":
        import status
        status.status(a.home, a.who)
    elif a.what == "text":
        import text
        try:
            text.text(a.home, a.names, [s for s in a.steps.split(",") if s] or list(text.STEPS), a.limit, a.redo)
        except KeyboardInterrupt:
            sys.exit("\nперервано — повторний запуск почне з цього відео")
    elif a.what == "packet":
        import packet
        if a.take:
            packet.take(a.home, [path(f) for f in a.names])
        else:
            packet.packets(a.home, a.names, a.out or sys.exit("куди скласти? --out <тека>"), a.limit, a.redo)
    else:
        if not a.dry and not a.to:  # a write names its site aloud
            sys.exit("куди писати? --to dev | prod — або --dry, щоб лише глянути")
        import videopush
        videopush.push(a.home, a.to or "dev", a.dry)


if __name__ == "__main__":
    main()
