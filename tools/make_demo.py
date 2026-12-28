#!/usr/bin/env python3
"""Freeze the current app into demo/ (the tester copy at /thatgood/demo/).

The demo only changes when this is run again; everyday builds never touch it.
It shares the album data, covers and daily release list with the main app (../),
and saves its data under separate "demo:" keys on the phone.
Usage: python3 tools/make_demo.py   (from the repo root, after build.py)
"""
import json, os, re, shutil, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(root, "index.html"), encoding="utf-8").read()
build = re.search(r"const BUILD = (\d+)", src).group(1)
subs = [
    ("`covers/", "`../covers/"),
    ("/^(covers\\/", "/^(\\.\\.\\/covers\\/"),
    ('fetch("data/', 'fetch("../data/'),
    ('"data/users/"', '"../data/users/"'),
    ('"extra.json"', '"../extra.json"'),
    ('"newrel.json"', '"../newrel.json"'),
    ('href="icon-', 'href="../icon-'),
    ('href="data/albums-', 'href="../data/albums-'),
    ('src="data/albums-', 'src="../data/albums-'),
]
# the gecko icon is the main app's only; the demo keeps the old one
out = re.sub(r'icon-gk-(\d+)\.png(\?v=\d+)?', r'icon-\1.png?v=11', src)
for a, b in subs:
    n = out.count(a)
    if n == 0:
        sys.exit(f"make_demo: expected to find {a!r} in index.html")
    out = out.replace(a, b)
left = re.findall(r'(?:fetch\("|href="|src=")(?!\.\./|https?:|#|data:|\./index)[a-z][^"]*', out)
left = [x for x in left if not x.endswith("manifest.webmanifest")]
if left:
    sys.exit("make_demo: relative paths not handled: " + ", ".join(sorted(set(left))[:8]))
d = os.path.join(root, "demo")
os.makedirs(d, exist_ok=True)
open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
shutil.copy(os.path.join(root, "sw.js"), os.path.join(d, "sw.js"))
shutil.copy(os.path.join(root, "version.json"), os.path.join(d, "version.json"))
m = json.load(open(os.path.join(root, "manifest.webmanifest")))
m["name"] = "Rekko"
for ic in m.get("icons", []):
    ic["src"] = "../" + re.sub(r"icon-gk-(\d+)\.png\?v=\d+", r"icon-\1.png?v=11", ic["src"])
json.dump(m, open(os.path.join(d, "manifest.webmanifest"), "w"), indent=2)
open(os.path.join(d, "VERSION"), "w").write(f"Demo frozen from build {build}\n")
print(f"demo/ frozen from build {build}")
