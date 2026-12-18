"""Builds index.html, the Home Screen web app, from page.html and albums.json.
page.html is shared with the claude.ai version of the app; this adds what a standalone
Home Screen app needs: full-screen launch, its icon and name, and offline support."""
import pathlib
here = pathlib.Path(__file__).parent
s = (here / "page.html").read_text()
data = (here / "albums.json").read_text().replace("<", "\\u003c")
head = """<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="THATGOOD">
<meta name="theme-color" content="#0e0f11">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">
<link rel="manifest" href="manifest.webmanifest">"""
old = '<meta name="viewport" content="width=device-width, initial-scale=1">'
assert old in s
s = s.replace(old, head).replace("__DATA__", data)
s = s.replace("</body>", '<script>if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});</script>\n</body>', 1)
(here / "index.html").write_text(s)
print("index.html", len(s), "bytes")
