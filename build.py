"""Builds index.html, the Home Screen web app, from page.html and albums.json.
page.html is shared with the claude.ai version of the app; this adds what a standalone
Home Screen app needs: full-screen launch, its icon and name, and offline support."""
import pathlib
here = pathlib.Path(__file__).parent
s = (here / "page.html").read_text()
data = (here / "albums.json").read_text().replace("<", "\\u003c")
head = """<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="THATGOOD">
<meta name="theme-color" content="#000000">
<link rel="apple-touch-icon" href="icon-180.png?v=10">
<link rel="icon" href="icon-192.png?v=10">
<link rel="manifest" href="manifest.webmanifest">"""
old = '<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">'
assert old in s
s = s.replace(old, head).replace("__DATA__", data)
import re
build = re.search(r"const BUILD = (\d+);", s).group(1)
# Updates: the service worker always asks the network first, and whenever the app comes back to the
# front it checks for a newer build and reloads once to show it.
s = s.replace("</body>", """<script>
window.THATGOOD_BUILD = %s;
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js", { updateViaCache: "none" }).then(r => r.update()).catch(() => {});
const checkUpdate = async () => { try {
  const t = await (await fetch("./index.html?u=" + Date.now(), { cache: "no-store" })).text(), m = t.match(/const BUILD = (\\d+);/);
  if (m && +m[1] > window.THATGOOD_BUILD && sessionStorage.getItem("thatgood-reloaded") !== m[1]) { sessionStorage.setItem("thatgood-reloaded", m[1]); location.reload(); }
} catch {} };
document.addEventListener("visibilitychange", () => { if (!document.hidden) checkUpdate(); });
checkUpdate();
</script>
</body>""" % build, 1)
(here / "index.html").write_text(s)
print("index.html", len(s), "bytes")
