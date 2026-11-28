"""review.src.html → review.html: the site.env block comes byte-for-byte from report.md ({{c:B}} — fenced block B).
Then checks that report.md is on the page verbatim: the fenced block as one <pre>, every `inline` span (site.env lines
among them), every table cell with a digit, every ticket reference (T413 Q1 «a»…) and every number of the report.
Fails on anything missing. Run from anywhere: python3 build_review.py"""
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
NUM = r"\d+(?:[.,:]\d+)*"
TICKET = r"T\d{3}(?: Q\d+(?:–Q\d+)?(?:, Q\d+)*)?(?: «[a-e]»)?"

report = (HERE / "report.md").read_text()
blocks = re.findall(r"^```\n(.*?)\n```$", report, re.S | re.M)
page = re.sub(r"\{\{c:(\d+)\}\}", lambda m: html.escape(blocks[int(m[1])], quote=False), (HERE / "review.src.html").read_text())
(HERE / "review.html").write_text(page)
print(f"review.html: {len(page) // 1024} KB")

pres = {html.unescape(p) for p in re.findall(r"<pre[^>]*>(.*?)</pre>", page, re.S)}
visible = re.sub(r"<(style|script|title)[^>]*>.*?</\1>", " ", page, flags=re.S)
text = re.sub(r"[ \t\n]+", " ", html.unescape(re.sub(r"<[^>]+>", "", visible)))

prose = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", re.sub(r"^```\n.*?\n```$", "", report, flags=re.S | re.M))
spans = sorted(set(re.findall(r"`([^`\n]+)`", prose)))
plain = prose.replace("**", "").replace("`", "")
cells = [c.strip() for line in plain.splitlines() if line.startswith("|") and not re.match(r"^\|[\s:|-]+\|$", line)
         for c in line.strip("|").split("|")]
cells = sorted({c for c in cells if re.search(r"\d", c)})
tickets = sorted(set(re.findall(TICKET, plain)))
numbers = sorted(set(re.findall(NUM, plain)) - set(re.findall(NUM, text)))
env = [s for s in spans if re.fullmatch(r"[A-Z_]+ ?= ?\S+", s)]

checks = {
    "site.env block": [b for b in blocks if b not in pres],
    "inline spans": [s for s in spans if s not in text],
    "table cells": [c for c in cells if c not in text],
    "tickets": [t for t in tickets if t not in text],
    "numbers": numbers,
}
totals = {"site.env block": len(blocks), "inline spans": len(spans), "table cells": len(cells), "tickets": len(tickets),
          "numbers": len(set(re.findall(NUM, plain)))}
print(" · ".join(f"{k}: {totals[k] - len(v)}/{totals[k]}" for k, v in checks.items()), f"· site.env lines among spans: {len(env)}")
for kind, lost in checks.items():
    for x in lost:
        print(f"  MISSING {kind}:", repr(x))
sys.exit(1 if any(checks.values()) else 0)
