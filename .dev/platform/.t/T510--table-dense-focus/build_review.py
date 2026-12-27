"""review.src.html → review.html, images beside it (img/*.png). python3 -I build_review.py

{{key}} — a number from NUM, {{=key}} — the same inside an attribute.
DRAFT: PENDING numbers are underlined, a missing shot leaves a labelled hole; otherwise it drops out with its figure."""
import re
import struct
from pathlib import Path

HERE = Path(__file__).parent
DRAFT = False
# keys of NUM that may still change: underlined in a draft
PENDING = set()
# Chromium, 1512×850: m2-before-cr.json and m2-after-cr-773a860c.json of the QA stand;
# «Дедлайн 3» and «Дедлайн 4» — QA phase 5, e447e095
NUM = {
    "top_page": 302, "top_focus": 119,
    "head_page": 108, "head_focus": 108,
    "room_was": 394, "room_page": 412, "room_focus": 594,
    "avg_was": "7,0", "avg_page": "7,5", "avg_focus": "12,0",
    "start_was": 9, "start_page": 9, "start_focus": 15,
    "all_was": 7, "all_page": 8, "all_focus": 12,
    "lab1_was": 7, "lab1_page": 8, "lab1_focus": 12,
    "due1_was": 6, "due1_page": 6, "due1_focus": 12,
    "checks_was": 7, "checks_page": 6, "checks_focus": 10,
    "start_width": 908, "name_start": 232,
}
# title, students seen: before, page, focus mode; table width: before, now
VIEWS = [
    ("Усе", 7, 8, 12, 1462, 1066), ("Старт", 9, 9, 15, 1462, 908), ("Старт (копія)", 11, 12, 17, 1462, 917),
    ("Лаба 1", 7, 8, 12, 1462, 1152), ("Лаба 2", 7, 8, 12, 1462, 1150), ("Лаба 3", 7, 8, 12, 1462, 1309),
    ("Лаба 4", 7, 8, 12, 1462, 1309), ("Лаба 5", 7, 8, 12, 1462, 1212),
    ("Дедлайн 1", 6, 6, 12, 1569, 1462), ("Дедлайн 2", 6, 7, 12, 1542, 1460),
    ("Дедлайн 3", 5, 5, 10, 1484, 1459), ("Дедлайн 4", 5, 5, 10, 1484, 1459),
    ("Дедлайн 5", 6, 7, 12, 1462, 1404), ("Захист і звʼязок", 7, 8, 13, 1551, 1454),
    ("Оцінити після захисту", 8, 8, 12, 1462, 1004), ("Без захисту", 8, 8, 12, 1462, 977),
    ("Огляд лаб", 7, 7, 11, 1462, 990), ("Telegram: черга обробки", 9, 10, 15, 1462, 880),
    ("Загублені", 6, 6, 11, 1462, 1082), ("Борги", 6, 7, 10, 1462, 922),
    ("Не вклався в строк", 7, 7, 11, 1462, 1118), ("Перевірки", 7, 6, 10, 1780, 1462),
]
html = (HERE / "review.src.html").read_text(encoding="utf-8")
kept, gone = [], []


def png_size(path):
    head = path.read_bytes()[:24]
    return struct.unpack(">II", head[16:24]) if head[:8] == b"\x89PNG\r\n\x1a\n" else None


def figure(m):
    block = m.group(0)
    src = re.search(r'<img src="(img/[^"]+)"', block).group(1)
    path = HERE / src
    if not path.exists():
        gone.append(src)
        caption = re.search(r"<figcaption>.*?</figcaption>", block, re.S).group(0)
        return f'<figure class="shot"><div class="hole">{src[4:]}</div>{caption}</figure>\n' if DRAFT else ""
    kept.append(src)
    size = png_size(path)
    return block.replace(f'<img src="{src}"', f'<img src="{src}" width="{size[0]}" height="{size[1]}"', 1) if size else block


html = re.sub(r'<figure class="shot"[^>]*>.*?</figure>\n?', figure, html, flags=re.S)
html = html.replace("{{views}}", "\n".join(
    f'<tr><td>{t}</td><td class="z">{was}</td><td{" class=lo" if page < was else ""}>{page}</td><td class="g">{focus}</td><td>{w0} → {w1}</td></tr>'
    for t, was, page, focus, w0, w1 in VIEWS))
html = re.sub(r"\{\{=(\w+)\}\}", lambda m: str(NUM[m[1]]), html)
html = re.sub(r"\{\{(\w+)\}\}", lambda m: f'<span class="dr">{NUM[m[1]]}</span>' if DRAFT and m[1] in PENDING else str(NUM[m[1]]), html)
if not DRAFT:
    html = re.sub(r'<p class="note" id="draft">.*?</p>\n?', "", html, flags=re.S)
left = html.count("⏳") + html.count('class="dr"')
if not DRAFT and left:
    print(f"! draft marks written by hand are still in the text: {left}")
(HERE / "review.html").write_text(html, encoding="utf-8")
print(f"review.html: {len(html)} chars, draft: {DRAFT}, shots in: {len(kept)}, missing: {len(gone)}")
for s in kept:
    print("  +", s)
for s in gone:
    print("  -", s)
