"""students.src.html → students.html: the parts of src/ go inside (`<!--@ src/x.css -->`), pictures stay files in img/ and are
published beside the page. `python3 build_page.py img` first narrows the raw pictures into img/ (macOS sips): RAW/shots/<name>.png,
or a cut of one (ffmpeg) — a line of cuts.txt `<name> <source> <x> <y> <w> <h>` in the source's own pixels, the source beside this
file or in RAW. RAW is out of git (.dev/.drafts/T411/page); img/ is in git, so the page builds without it."""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
RAW = HERE.parents[2] / ".drafts" / "T411" / "page"
WIDTH = 1500


def size(path: Path) -> tuple[int, int]:
    out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(path)], check=True, capture_output=True, text=True).stdout
    return tuple(int(n) for n in re.findall(r": (\d+)", out))


def narrow(path: Path):
    if size(path)[0] > WIDTH:
        subprocess.run(["sips", "--resampleWidth", str(WIDTH), str(path)], check=True, capture_output=True)


def images():
    img = HERE / "img"
    img.mkdir(exist_ok=True)
    for src in sorted((RAW / "shots").glob("*.png")):
        out = img / src.name
        out.write_bytes(src.read_bytes())
        narrow(out)
    cuts = HERE / "cuts.txt"
    for line in cuts.read_text().splitlines() if cuts.exists() else []:
        if not line.strip() or line.startswith("#"):
            continue
        name, source, x, y, w, h = line.split()
        out = img / f"{name}.png"
        # ffmpeg, not sips: sips cuts from the middle whatever offset it is given
        where = HERE / source if (HERE / source).exists() else RAW / source
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(where), "-vf", f"crop={w}:{h}:{x}:{y}", str(out)], check=True, capture_output=True)
        narrow(out)
    print(f"img: {len(list(img.glob('*.png')))} pictures, {sum(p.stat().st_size for p in img.glob('*.png')) // 1024} KB")


def page():
    text = (HERE / "students.src.html").read_text()
    for _ in range(3):  # a part may put in a part
        text = re.sub(r"<!--@ ([\w./-]+) -->", lambda m: (HERE / m[1]).read_text(), text)
    for name in re.findall(r'src="(img/[^"]+)"', text):
        if not (HERE / name).exists():
            print("missing:", name)
    text = re.sub(r'<img src="(img/[^"]+)"', lambda m: '<img src="%s" width="%d" height="%d"' % (m[1], *size(HERE / m[1])) if (HERE / m[1]).exists() else m[0], text)
    text = text.replace("ʼ", "’")  # the fonts of the page have this apostrophe, not the modifier letter
    (HERE / "students.html").write_text(text)
    print(f"students.html: {len(text) // 1024} KB")


images() if sys.argv[1:] == ["img"] else page()
