"""Server: every lab4*/lab5* page reads, and every link in it (media, files, other pages) answers."""
import json, re, sys
from urllib.request import Request, urlopen
from urllib.error import HTTPError
sys.path.insert(0, sys.argv[1])
from siteapi import call, target

url, token = target("ods")
have = call("ods", "GET", "/content")
print("content keys:", sorted(have.keys()))
pages = call("ods", "GET", "/guide")
slugs = [p["slug"] if isinstance(p, dict) else p for p in (pages if isinstance(pages, list) else pages.get("pages", []))]
mine = [s for s in slugs if re.match(r"lab[45](-|$)", s)]
print("pages lab4/5 on server:", len(mine), mine)
links, bad = set(), []
for s in mine:
    p = call("ods", "GET", f"/guide/{s}")
    text = p.get("text") or p.get("body") or p.get("md") or ""
    if not text:
        bad.append((s, "empty", list(p.keys())))
    for m in re.findall(r"\]\(([^)\s]+)", text) + re.findall(r'src="([^"]+)"', text):
        links.add((s, m))
kinds = {}
for s, l in sorted(links):
    if l.startswith(("http://", "https://")) and "labs.in.ua" not in l:
        kinds.setdefault("external", []).append(l); continue
    if l.startswith("#"):
        continue
    path = l.split("#")[0]
    if not path.startswith("/"):
        kinds.setdefault("relative", []).append((s, l)); continue
    if path.startswith("/media/") or path.startswith("/api/"):
        try:
            with urlopen(Request(url + path, headers={"Authorization": f"Bearer {token}"})) as r:
                n = len(r.read())
            kinds.setdefault("media ok", []).append(n)
            if n == 0: bad.append((s, l, "0 bytes"))
        except HTTPError as e:
            bad.append((s, l, e.code))
    else:
        kinds.setdefault("site path", []).append(path)
for k, v in kinds.items():
    print(k, len(v), (sorted(set(v))[:40] if k in ("site path", "external", "relative") else ""))
print("BAD:", bad or "none")
