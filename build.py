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
  const CN = "thatgood-v3", PAGE = new URL("./", location.href.split(/[?#]/)[0]).href, MARK = PAGE + "__build"; let busy = false, ready = 0, used = false; const t0 = Date.now();
  addEventListener("pointerdown", () => { used = true; }, { capture: true, passive: true, once: true });
  const kept = async c => { const m = await c.match(MARK); return m ? +(await m.text()) || 0 : 0; };
  // download the new page, and the album list if it changed, then swap both in together
  const get = async (c, want) => { const r = await fetch(PAGE + "?u=" + Date.now(), { cache: "no-store" }); if (!r.ok) return 0; const t = await r.text(), b = +(t.match(/const BUILD = (\\d+);/) || [])[1], d = (t.match(/<script src="([^"]*albums-[0-9a-f]+\\.js)"/) || [])[1];
    if (b !== want || !d || !/<\\/html>\\s*$/.test(t)) return 0; const du = new URL(d, PAGE).href; if (!(await c.match(du))) { const x = await fetch(du); if (!x.ok) return 0; await c.put(du, x); }
    await c.put(PAGE, new Response(t, { headers: { "content-type": "text/html; charset=utf-8" } })); await c.put(MARK, new Response(String(b)));
    let refs = ""; const ks = await c.keys(); for (const k of ks) if (k.url.endsWith("/")) refs += ((await (await c.match(k)).text()).match(/albums-[0-9a-f]+\\.js/g) || []).join();
    for (const k of ks) { const n = (k.url.match(/albums-[0-9a-f]+\\.js/) || [])[0]; if (n && !refs.includes(n)) await c.delete(k); } return b; };
  const swap = () => { const ae = document.activeElement; if (!ready || document.hidden || document.getElementById("onb") || (ae && /INPUT|TEXTAREA/.test(ae.tagName)) || sessionStorage.getItem("thatgood-reloaded") === String(ready)) return; sessionStorage.setItem("thatgood-reloaded", ready); sessionStorage.setItem("thatgood-fresh", "1"); location.reload(); };
  const check = async () => { if (busy) return; busy = true; try { const v = +(await (await fetch(PAGE + "version.json?u=" + Date.now(), { cache: "no-store" })).json()).b, c = await caches.open(CN); let h = await kept(c);
      if (v >= window.THATGOOD_BUILD && h !== v) h = await get(c, v);
      if (h > window.THATGOOD_BUILD) { ready = h; if (!used && Date.now() - t0 < 15000) swap(); } } catch {} busy = false; };
  document.addEventListener("visibilitychange", () => { if (document.hidden) return; if (ready) swap(); else check(); });
  /* after the opening, so it never lands on the animation */ const first = () => document.getElementById("splash") || performance.now() < (window.__spEnd || 0) + 1500 ? setTimeout(first, 250) : check(); addEventListener("load", () => setTimeout(first, 900)); })();
</script>
</body>""" % build
s = s.replace("</body>", up, 1)
if inline:
    pathlib.Path(inline).write_text(s); print(inline, len(s), "bytes")
else:
    (here / "index.html").write_text(s); print("index.html", len(s), "bytes,", name, len(js), "bytes")
