#!/usr/bin/env python3
"""Build demo2/ (/thatgood/demo2/): the current app wearing the Blade Runner skin.

Same features and same album data as the main app (../); only the look and feel differ (tools/demo2/).
Saves under its own "demo2:" keys on the phone.
Usage: python3 tools/make_demo2.py   (from the repo root, after build.py)
"""
import json, os, re, shutil, subprocess, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skin = os.path.join(root, "tools", "demo2"); d = os.path.join(root, "demo2")
# paused: while tools/demo2/PAUSED exists, demo2/ stays exactly as it was last published. Delete that file to resume
if os.path.exists(os.path.join(skin, "PAUSED")): print("demo2/ is paused, left as it is"); sys.exit(0)
os.makedirs(os.path.join(d, "a"), exist_ok=True)
page = os.path.join(d, "index.html")
subprocess.run([sys.executable, os.path.join(skin, "build.py"), os.path.join(root, "index.html"), page], check=True)
out = open(page, encoding="utf-8").read(); build = re.search(r"const BUILD = (\d+)", out).group(1)
for a, b in [("`covers/", "`../covers/"), ("/^(covers\\/", "/^(\\.\\.\\/covers\\/"), ('fetch("data/', 'fetch("../data/'), ('"data/users/"', '"../data/users/"'), ('"extra.json"', '"../extra.json"'), ('"newrel.json"', '"../newrel.json"'), ('href="icon-', 'href="../icon-')]:
    if a not in out: sys.exit(f"make_demo2: expected to find {a!r}")
    out = out.replace(a, b)
left = [x for x in re.findall(r'(?:fetch\("|href="|src=")(?!\.\./|https?:|#|data:|\./index|a/)[a-z][^"]*', out) if not x.endswith("manifest.webmanifest")]
if left: sys.exit("make_demo2: relative paths not handled: " + ", ".join(sorted(set(left))[:8]))
# the parts are kept on the phone after the first visit; a changed part gets a new ?v= and is fetched again
import hashlib
for f in os.listdir(os.path.join(skin, "a")): out = out.replace("a/" + f, f"a/{f}?v=" + hashlib.md5(open(os.path.join(skin, "a", f), "rb").read()).hexdigest()[:6])
open(page, "w", encoding="utf-8").write(out)
for f in os.listdir(os.path.join(skin, "a")): shutil.copy(os.path.join(skin, "a", f), os.path.join(d, "a", f))
sw = open(os.path.join(root, "sw.js")).read(); key = 'u.pathname.includes("/covers/")'
if sw.count(key) != 1: sys.exit("make_demo2: sw.js changed")
open(os.path.join(d, "sw.js"), "w").write(sw.replace(key, key + ' || u.pathname.includes("/demo2/a/")'))
m = json.load(open(os.path.join(root, "manifest.webmanifest"))); m["name"] = m["short_name"] = "Rekko 2"
m["background_color"] = m["theme_color"] = "#5d3408"
if "id" in m: m["id"] = "/thatgood/demo2/"
for ic in m.get("icons", []): ic["src"] = "../" + ic["src"]
json.dump(m, open(os.path.join(d, "manifest.webmanifest"), "w"), indent=2)
open(os.path.join(d, "VERSION"), "w").write(f"Demo 2 built from build {build}\n")
print(f"demo2/ built from build {build}")
