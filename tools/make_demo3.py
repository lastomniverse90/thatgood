"""Build demo3/ : the live app in the dusk layout (tools/demo3/). Run only when Demo 3 should move to the current build."""
import json, os, re, shutil, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(root, "tools", "demo3"))
from skin import skin, REV
src, out = os.path.join(root, "demo"), os.path.join(root, "demo3")
os.makedirs(out, exist_ok=True)
s = open(os.path.join(src, "index.html"), encoding="utf-8").read()
m = re.search(r"const BUILD = (\d+)", s)
b = int(m.group(1)) * 100 + REV  # its own numbering: build, then skin revision
old = m.group(1)
assert s.count(f"window.THATGOOD_BUILD = {old};") == 1
s = skin(s).replace(m.group(0), f"const BUILD = {b}", 1).replace(f"window.THATGOOD_BUILD = {old};", f"window.THATGOOD_BUILD = {b};")
# its own copy of the album list: main's file goes away when the albums change, and this page may stay on an older build
al = re.search(r'src="\.\./data/(albums-[0-9a-f]+\.js)"', s).group(1)
os.makedirs(os.path.join(out, "data"), exist_ok=True)
for f in os.listdir(os.path.join(out, "data")):
    if re.fullmatch(r"albums-[0-9a-f]+\.js", f) and f != al:
        os.remove(os.path.join(out, "data", f))
shutil.copy(os.path.join(root, "data", al), os.path.join(out, "data"))
s = s.replace(f"../data/{al}", f"data/{al}")
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(s)
shutil.copy(os.path.join(src, "sw.js"), out)
json.dump({"b": b}, open(os.path.join(out, "version.json"), "w"))
mf = next(f for f in os.listdir(src) if f.startswith("manifest"))
j = json.load(open(os.path.join(src, mf), encoding="utf-8"))
j["name"] = j["short_name"] = "Rekko 3"
j["background_color"] = j["theme_color"] = "#081329"
json.dump(j, open(os.path.join(out, mf), "w", encoding="utf-8"), ensure_ascii=False)
open(os.path.join(out, "VERSION"), "w").write(str(b))
print("demo3", b, len(s))
