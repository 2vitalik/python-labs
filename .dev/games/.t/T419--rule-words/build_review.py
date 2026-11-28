"""review.src.html → review.html (T417's builder): the parts of src/ and the pictures of img/ go inside the page, one file to
publish. `<!--@ src/x -->` puts a part in; `<!--diff src/diff/x.diff -->` a diff («+» added, «-» taken away, «#» the file);
a picture wider than WIDTH is narrowed by macOS sips. The dictionary's parts (src/gen-*.html) are made here from
models.vocab.vocab() and the labels of 210c59b — never by hand.
Run from the repo root: PYTHONPATH=app/api:core/api SESSION_SECRET=x ~/.venvs/python-labs/bin/python <this file>"""
import base64
import html
import re
import struct
import subprocess
import tempfile
from pathlib import Path

from models.vocab import vocab

HERE = Path(__file__).parent
ROOT = HERE.parents[3]
WIDTH = 1000
SLOTS = [("triggers", "КОЛИ", "when"), ("conditions", "ЯКЩО", "if"), ("effects", "ТО", "then")]
BEFORE = "210c59b"
e = html.escape


def shelf(w: dict) -> str:
    return "off" if w.get("off") else "core" if w.get("core") else "more"


def words_part(v: dict) -> str:
    out = []
    for slot, kw, cls in SLOTS:
        dic = v[slot]
        n = {s: sum(shelf(w) == s for w in dic.values()) for s in ("core", "more", "off")}
        out.append(f'<div class="wslot"><h4 class="kwh {cls}">{kw} <small>{n["core"]} основних · {n["more"]} ще · {n["off"]} відкладених</small></h4>')
        groups = {}
        for k, w in dic.items():
            groups.setdefault(w["group"], []).append((k, w))
        for g, rows in groups.items():
            rows.sort(key=lambda r: ("core", "more", "off").index(shelf(r[1])))
            chips = "".join(f'<span class="wc {shelf(w)}" title="{e(k)}: {e(w.get("hint") or w.get("off") or "")}">{e(w["label"])}</span>' for k, w in rows)
            out.append(f'<div class="wgrp"><b>{e(g)}</b><div>{chips}</div></div>')
        out.append("</div>")
    return "\n".join(out)


def off_part(v: dict) -> str:
    rows = []
    for slot, kw, cls in SLOTS:
        for k, w in v[slot].items():
            if w.get("off"):
                twin = "нечітке" if k in ("use", "fill") else "двійник"
                rows.append(f'<tr><td><span class="kw {cls}">{kw}</span></td><td><b>{e(w["label"])}</b> <code>{k}</code></td>'
                            f'<td>{e(w["off"].removeprefix("Бери "))}</td><td><span class="chip {"warn" if twin == "нечітке" else "ok"}">{twin}</span></td></tr>')
    return "\n".join(rows)


def old_labels() -> dict:
    src = subprocess.run(["git", "show", f"{BEFORE}:app/api/models/vocab.py"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    out, slot = {}, None
    for line in src.splitlines():
        m = re.match(r"(TRIGGERS|CONDITIONS|EFFECTS)\b", line)
        if m:
            slot = m[1].lower()
        m = re.match(r'\s+"(\w+)": w\("([^"]+)"', line)
        if slot and m:
            out[(slot, m[1])] = m[2]
    return out


def labels_part(v: dict) -> str:
    old = old_labels()
    rows = []
    for slot, kw, cls in SLOTS:
        for k, w in v[slot].items():
            was = old.get((slot, k))
            if was and was != w["label"]:
                rows.append(f'<tr><td><span class="kw {cls}">{kw}</span></td><td class="was">{e(was)}</td><td><b>{e(w["label"])}</b></td></tr>')
    return "\n".join(rows)


def png(path: Path) -> bytes:
    data = path.read_bytes()
    if struct.unpack(">I", data[16:20])[0] <= WIDTH:  # the IHDR width
        return data
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / path.name
        subprocess.run(["sips", "--resampleWidth", str(WIDTH), str(path), "--out", str(out)], check=True, capture_output=True)
        return out.read_bytes()


def diff(path: Path) -> str:
    kind = {"+": "add", "-": "del", "#": "file"}
    lines = path.read_text().rstrip("\n").split("\n")
    return '<pre class="diff">' + "".join(
        f'<span class="{kind.get(line[:1], "ctx")}">{html.escape(line[1:] if line[:1] == "#" else line) or " "}</span>' for line in lines) + "</pre>"


def build():
    v = vocab()
    (HERE / "src/gen-words.html").write_text(words_part(v))
    (HERE / "src/gen-off.html").write_text(off_part(v))
    (HERE / "src/gen-labels.html").write_text(labels_part(v))
    page = (HERE / "review.src.html").read_text()
    for _ in range(3):  # a part may put in a part
        page = re.sub(r"<!--@ ([\w./-]+) -->", lambda m: (HERE / m[1]).read_text(), page)
    page = re.sub(r"<!--diff ([\w./-]+) -->", lambda m: diff(HERE / m[1]), page)
    page = re.sub(r'src="(img/[^"]+\.png)"', lambda m: f'src="data:image/png;base64,{base64.b64encode(png(HERE / m[1])).decode()}"', page)
    page = page.replace("ʼ", "’")  # the fonts of the page have this apostrophe, not the modifier letter
    (HERE / "review.html").write_text(page)
    print(f"review.html: {len(page) // 1024} KB")


build()
