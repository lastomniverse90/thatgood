"""Builds the Home Screen web app from page.html and albums.json.

  python3 build.py                 index.html, data/albums-<hash>.js and version.json (what is published)
  python3 build.py --inline FILE   the same app as one file with the albums inside it (for tests)

The album list is its own file, named after its contents, so a phone keeps it until the albums really change.
The app opens from the copy on the phone (sw.js) and the script added at the end here looks for a newer build
in the background: it reads the tiny version.json first and only downloads the page when there is something new."""
import hashlib, json, pathlib, re, sys
here = pathlib.Path(__file__).parent
s = (here / "page.html").read_text()
raw = (here / "albums.json").read_text().strip()
inline = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--inline" else None
head = """<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Rekko">
<meta name="theme-color" content="#000000">
<link rel="apple-touch-icon" href="icon-gk-180.png?v=12">
<meta name="description" content="Album picks that learn your taste.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Rekko">
<meta property="og:title" content="Rekko">
<meta property="og:description" content="Album picks that learn your taste.">
<meta property="og:image" content="https://lastomniverse90.github.io/thatgood/icon-gk-512.png">
<meta name="twitter:card" content="summary">
<link rel="icon" href="icon-gk-192.png?v=12">
<link rel="manifest" href="manifest.webmanifest">"""
old = '<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">'
assert old in s and s.count("const RAW = __DATA__;") == 1
build = re.search(r"const BUILD = (\d+);", s).group(1)
if inline:
    s = s.replace(old, head).replace("__DATA__", raw.replace("<", "\\u003c"))
else:
    js = "window.__RAW=JSON.parse('" + raw.replace("\\", "\\\\").replace("'", "\\'").replace("\n", "\\n").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029") + "')"
    name = "albums-" + hashlib.sha256(js.encode()).hexdigest()[:12] + ".js"
    (here / "data" / name).write_text(js)
    # keep the last few lists, for phones still on an older page
    log = here / "data" / "albums-files.json"
    names = [name] + [n for n in (json.loads(log.read_text()) if log.exists() else []) if n != name]
    log.write_text(json.dumps(names[:4]))
    for f in (here / "data").glob("albums-*.js"):
        if f.name not in names[:4]: f.unlink()
    s = s.replace(old, head + f'\n<link rel="preload" as="script" href="data/{name}">').replace("const RAW = __DATA__;", "const RAW = window.__RAW; window.__RAW = null;")
    i = s.rindex("<script", 0, s.index("const RAW = "))
    s = s[:i] + f'<script src="data/{name}" onerror="noAlbums()"></script>\n' + s[i:]
    s = s.replace('<script>(() => { const el = document.getElementById("splash");', '''<script>const noAlbums = () => { const d = document.createElement("button"); d.textContent = "Couldn't load Rekko. Tap to try again."; d.style.cssText = "position:fixed;inset:0;z-index:10000;border:0;background:#000;color:#fff;font:600 17px/1.4 -apple-system,sans-serif"; d.onclick = () => location.reload(); document.body.appendChild(d); addEventListener("online", () => location.reload()); };</script>
<script>(() => { const el = document.getElementById("splash");''', 1)
    assert "const noAlbums" in s
    (here / "version.json").write_text('{"b":%s}\n' % build)
up = """<script>
window.THATGOOD_BUILD = %s;
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js", { updateViaCache: "none" }).then(r => r.update()).catch(() => {});
(() => { if (!("caches" in window)) return;
  const CN = "thatgood-v3", PAGE = new URL("./", location.href.split(/[?#]/)[0]).href, MARK = PAGE + "__build"; let busy = false, ready = 0;
  const kept = async c => { const m = await c.match(MARK); return m ? +(await m.text()) || 0 : 0; };
  // download the new page, and the album list if it changed, then swap both in together
  const get = async (c, want) => { const r = await fetch(PAGE + "?u=" + Date.now(), { cache: "no-store" }); if (!r.ok) return 0; const t = await r.text(), b = +(t.match(/const BUILD = (\\d+);/) || [])[1], d = (t.match(/<script src="([^"]*albums-[0-9a-f]+\\.js)"/) || [])[1];
    if (b !== want || !d || !/<\\/html>\\s*$/.test(t)) return 0; const du = new URL(d, PAGE).href; if (!(await c.match(du))) { const x = await fetch(du); if (!x.ok) return 0; await c.put(du, x); }
    await c.put(PAGE, new Response(t, { headers: { "content-type": "text/html; charset=utf-8" } })); await c.put(MARK, new Response(String(b)));
    let refs = ""; const ks = await c.keys(); for (const k of ks) if (k.url.endsWith("/")) refs += ((await (await c.match(k)).text()).match(/albums-[0-9a-f]+\\.js/g) || []).join();
    for (const k of ks) { const n = (k.url.match(/albums-[0-9a-f]+\\.js/) || [])[0]; if (n && !refs.includes(n)) await c.delete(k); } return b; };
  /* Build 496: a new build shows at once. The check starts with the opening animation, which waits for the download and then carries on in the new build.
     Later on (the app was already open, or just came back) it changes over as soon as nothing is being touched; the page, the scroll and an open album all come back */
  const busyNow = () => { const ae = document.activeElement; return document.hidden || !!document.getElementById("onb") || !!(ae && /INPUT|TEXTAREA/.test(ae.tagName)) || !!document.querySelector("#q")?.value; };
  const go = how => { if (!ready || sessionStorage.getItem("thatgood-reloaded") === String(ready)) return false; sessionStorage.setItem("thatgood-reloaded", ready); sessionStorage.setItem("thatgood-fresh", how); location.reload(); return true; };
  let touch = 0; for (const ev of ["pointerdown", "pointermove", "scroll", "keydown"]) addEventListener(ev, () => { touch = Date.now(); }, { capture: true, passive: true });
  const opening = () => { const e = document.getElementById("splash"); return !!e && !e.classList.contains("fly") && !e.classList.contains("out") && !document.getElementById("onb"); };
  let cT = 0; const calm = () => { clearTimeout(cT); if (!ready) return; if (document.getElementById("splash") || performance.now() < (window.__spEnd || 0) + 1200 || busyNow() || Date.now() - touch < 3500) return void (cT = setTimeout(calm, 500)); go("1"); };
  const swap = () => { if (!busyNow()) go("1"); };
  const take = async v => { if (busy || !(v > window.THATGOOD_BUILD)) return; if (ready === v) return void calm(); busy = true; const op = opening(); if (op) window.__upw = performance.now();
    try { const c = await caches.open(CN); let h = await kept(c); if (h !== v) h = await get(c, v); if (h > window.THATGOOD_BUILD) ready = h; } catch {} busy = false;
    if (ready && op && opening() && go("2")) return; window.__upw = 0; if (ready) calm(); };
  const ask = () => fetch(PAGE + "version.json?u=" + Date.now(), { cache: "no-store" }).then(r => r.json()).then(j => +j.b || 0).catch(() => 0);
  const mark = async v => { /* the very first visit: keep a copy of this same build for the next open */ if (v !== window.THATGOOD_BUILD || busy) return; busy = true; try { const c = await caches.open(CN); if (await kept(c) !== v) await get(c, v); } catch {} busy = false; };
  (window.__ver || ask()).then(take);
  document.addEventListener("visibilitychange", () => { if (document.hidden) return; if (ready) return swap(); ask().then(take); });
  setInterval(() => { if (!document.hidden && !ready) ask().then(take); }, 60000);
  /* after the opening, so it never lands on the animation */ const first = () => document.getElementById("splash") || performance.now() < (window.__spEnd || 0) + 1500 ? setTimeout(first, 250) : ask().then(v => { take(v); mark(v); }); addEventListener("load", () => setTimeout(first, 900)); })();
</script>
</body>""" % build
s = s.replace("</body>", up, 1)
if inline:
    pathlib.Path(inline).write_text(s); print(inline, len(s), "bytes")
else:
    (here / "index.html").write_text(s); print("index.html", len(s), "bytes,", name, len(js), "bytes")
