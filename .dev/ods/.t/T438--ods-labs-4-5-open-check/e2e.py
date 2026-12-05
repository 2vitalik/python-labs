# /// script
# dependencies = ["nbformat", "nbclient", "ipykernel", "numpy", "scipy", "sympy", "matplotlib", "marimo", "nbconvert", "scikit-learn", "pymongo"]
# ///
"""Labs 4–5, the student's path through the site's own code, on real cards of the dev base (read-only):
all cards — the notebook is made in both formats, check() names = the card's answers; chosen cards — the served notebook,
solved by the hints, runs, check() posts to a fake SITE, the site's verdict on those posts, the answer line and the file."""
import copy
import importlib.util
import json
import re
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from pymongo import MongoClient

ROOT = Path("/Users/v6u/Main Dropbox/Dev/Dev.v4/Nure/python-labs")
SITE = ROOT / "sites/ods/data/labs/site"
sys.path[:0] = [str(ROOT / "sites/ods/api"), str(ROOT / "bin")]
import labs_check, labs_facts, labs_grade, labs_nb, labs_start  # noqa: E402
from siteapi import call  # noqa: E402

CHOSEN = {4: ["ПЗПІ-24-03", "ПЗПІ-24-25", "ПЗПІ-24-48"], 5: ["ПЗПІ-24-03", "ПЗПІ-24-25", "ПЗПІ-24-48"]}
TOKEN = "e2e-token"
posts = []


class Fake(BaseHTTPRequestHandler):
    def do_POST(self):
        posts.append((self.path, json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
        self.send_response(200), self.send_header("Content-Type", "application/json"), self.end_headers()
        self.wfile.write(b'{"ok": true}')

    def log_message(self, *a):
        pass


server = HTTPServer(("127.0.0.1", 0), Fake)
threading.Thread(target=server.serve_forever, daemon=True).start()
PORT = server.server_port
db = MongoClient()["ods"]
src = lambda c: c.source if isinstance(c.source, str) else "".join(c.source)  # noqa: E731
fails = []


def say(ok, what):
    print("✔" if ok else "✘", what)
    if not ok:
        fails.append(what)


def hints_of(lab):
    spec = importlib.util.spec_from_file_location(f"hints{lab}", SITE / f"lab{lab}/tools/hints.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


students = call("ods", "GET", "/students")
for lab in (4, 5):
    print(f"\n=== лаба {lab}")
    shape = db.lab_shapes.find_one({"lab": lab})
    tpl_j, tpl_m = bytes(shape["jupyter"]), shape["marimo"]
    names = set(re.findall(r'check\(\\?"(\w+)', tpl_j.decode()))
    names.discard("назва")  # the service cell's own example, not a step
    say(shape["live"], f"будова: live={shape['live']}, check() у шаблоні: {len(names)}")
    cards = {v["vid"]: v for v in db.variants.find({"lab": lab})}
    bad = []
    for vid, v in cards.items():
        card = f'{v["card"]}\nTOKEN = "{TOKEN}"'.split("\n")
        try:
            labs_start.made("jupyter", tpl_j, card), labs_start.made("marimo", tpl_m, card)
        except ValueError as e:
            bad.append(f"{vid}: {e}")
        if set(v["answers"]) != names:
            bad.append(f"{vid}: імена {sorted(set(v['answers']) ^ names)}")
    say(not bad, f"усі {len(cards)} карток дев-бази: ноутбук у двох форматах робиться, імена check() = відповіді картки" + (f" — {bad[:5]}" if bad else ""))

    server_cards = {r["variants"][str(lab)]["vid"]: r["variants"][str(lab)].get("total") for r in students if str(lab) in r.get("variants", {})}
    miss = [vid for vid in server_cards if vid not in cards]
    diff = [vid for vid, t in server_cards.items() if vid in cards and t not in (None, len(cards[vid]["answers"]))]
    say(not miss and not diff, f"сервер: закріплено {len(server_cards)} карток; усі є в дев-базі, число відповідей те саме" + (f" — нема {miss}, інше {diff}" if miss or diff else ""))

    hinted = hints_of(lab).by_hints(nbformat.read(SITE / f"lab{lab}/solved/lab{lab}-jupyter.hid.ipynb", as_version=4))
    for vid in CHOSEN[lab]:
        v = cards[vid]
        served = nbformat.reads(labs_start.made("jupyter", tpl_j, f'{v["card"]}\nTOKEN = "{TOKEN}"'.split("\n")).decode(), as_version=4)
        if len(served.cells) != len(hinted.cells):
            say(False, f"{vid}: клітинок {len(served.cells)} проти {len(hinted.cells)}")
            continue
        cut = next(i for i, c in enumerate(json.loads(tpl_j)["cells"]) if "".join(c["source"]).lstrip().startswith("# ✂"))
        for i, (a, b) in enumerate(zip(served.cells, hinted.cells)):
            s = src(a)
            if i == cut:
                continue
            if 'SITE = "https://ods.labs.in.ua"' in s:
                a.source = s.replace("https://ods.labs.in.ua", f"http://127.0.0.1:{PORT}")
                continue
            if a.cell_type == "code":
                a.source = src(b)
        before = len(posts)
        with tempfile.TemporaryDirectory() as where:
            NotebookClient(served, timeout=900, kernel_name="python3", allow_errors=True, resources={"metadata": {"path": where}}).execute()
        out = [o.get("text", "") for c in served.cells if c.cell_type == "code" for o in c.get("outputs", []) if o.get("output_type") == "stream"]
        errs = [o.get("ename") for c in served.cells if c.cell_type == "code" for o in c.get("outputs", []) if o.get("output_type") == "error"]
        ok_marks, bad_marks = sum(t.count("✅") for t in out), sum(t.count("❌") for t in out)
        mine = posts[before:]
        sent = {b["name"]: b["value"] for _, b in mine}
        right = all(p == f"/api/variants/{lab}/live" and b["vid"] == vid and b["token"] == TOKEN for p, b in mine)
        live = labs_check.verdict(sent, v["answers"])
        say(not errs and bad_marks == 0 and ok_marks == len(names),
            f"{vid}: ноутбук із сайту за підказками — ✅ {ok_marks}, ❌ {bad_marks}, винятків {len(errs)} {errs[:3]}")
        say(right and len(mine) >= len(names) and all(x["ok"] for x in live.values()),
            f"{vid}: check() → сайт: {len(mine)} запитів, адреса/картка/токен {'так' if right else 'НІ'}, "
            f"сайт зарахував {sum(x['ok'] for x in live.values())}/{len(v['answers'])}")
        data = nbformat.writes(served).encode()
        facts = labs_facts.facts(labs_nb.read(data), shape)
        n, lvid, values = labs_check.parse_line(facts["line"])
        line = labs_check.verdict(values, v["answers"])
        got = sum(x["ok"] for x in line.values())
        grade = labs_grade.grade(got, len(v["answers"]), True, facts, None, "")
        say((n, lvid) == (lab, vid) and facts["vid"] == vid and facts["lab"] == lab and got == len(v["answers"]),
            f"{vid}: файл на «Мою лабу» — картка {facts['vid']}, лаба {facts['lab']}, рядок {got}/{len(v['answers'])}, "
            f"кроки {facts['count']}, підказка оцінки: {json.dumps(grade, ensure_ascii=False)[:160]}")

print("\nПІДСУМОК:", "усе ✔" if not fails else f"{len(fails)} ✘")
