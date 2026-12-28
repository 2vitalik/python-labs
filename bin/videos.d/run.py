"""bin/videos — the help is in the wrapper; every command is a module of its own here."""
import argparse
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path += [str(p) for p in (ROOT / "bin", ROOT / "bin" / "duecard.d") if str(p) not in sys.path]  # siteapi; copybase


def path(said: str) -> Path:
    return (Path(os.environ.get("VIDEOS_FROM", ".")) / Path(said).expanduser()).resolve()


def main():
    p = argparse.ArgumentParser(prog="bin/videos")
    p.add_argument("what", choices=("sync", "links", "get", "take", "status", "push"))
    p.add_argument("names", nargs="*")  # get — nicks; take — the file, the nick, the slot, the version
    p.add_argument("--home", type=path, default=ROOT / "data" / "videos")
    p.add_argument("-b", "--base", default="")
    p.add_argument("--who", action="store_true")
    p.add_argument("--to", default="", choices=("dev", "prod"))
    p.add_argument("--dry", action="store_true")
    a = p.parse_args()
    if a.what == "sync":
        import sync
        sync.sync(a.home, ROOT)
    elif a.what == "links":
        import links
        links.links(a.base or sys.exit("яка база? -b python_labs_t<тікет>_<назва>"), a.home)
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
    else:
        if not a.dry and not a.to:  # a write names its site aloud
            sys.exit("куди писати? --to dev | prod — або --dry, щоб лише глянути")
        import videopush
        videopush.push(a.home, a.to or "dev", a.dry)


if __name__ == "__main__":
    main()
