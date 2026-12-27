// Rekko opens from the copy kept on this phone, so it starts at once and works without a connection.
// The page itself looks for a newer build in the background and swaps the copy (see build.py).
//   the page            the kept copy once the page has marked it complete; until then, the network
//   data/albums-*.js    kept: the name changes when the albums do
//   data/*.json         the kept copy now, a fresh one for next time
//   covers              kept; a new ?v= replaces them
//   everything else     the network, or the kept copy without a connection
const CACHE = "thatgood-v3";
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k !== CACHE) await caches.delete(k);
  await self.clients.claim();
})()));
self.addEventListener("fetch", e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== "GET" || u.origin !== location.origin) return;
  const keep = u.pathname.includes("/covers/") || /\/data\/albums-[0-9a-f]+\.js$/.test(u.pathname), soon = /\/data\/[^/]+\.json$/.test(u.pathname) && !u.search;
  const page = r.mode === "navigate" ? u.origin + u.pathname.replace(/index\.html$/, "") : null;
  e.respondWith((async () => {
    const c = await caches.open(CACHE), hit = async (k, o) => { try { return await c.match(k, o); } catch { return undefined; } };
    if (page && (!u.search || /^\?add=[^&]*$/.test(u.search))) { const [p, m] = await Promise.all([hit(page), hit(page + "__build")]); if (p && m) return p; }
    if (keep) {
      const h = await hit(r); if (h) return h;
      const res = await fetch(r); if (res.ok) e.waitUntil(c.put(r, res.clone()).catch(() => {})); return res;
    }
    if (soon) {
      const h = await hit(r), net = fetch(r, { cache: "no-cache" }).then(async res => { if (res.ok) await c.put(r, res.clone()); return res; });
      if (h) { e.waitUntil(net.catch(() => {})); return h; } return net;
    }
    try {
      const res = await fetch(r, { cache: "no-store" });
      if (res.ok && !u.search && !(page && await hit(page + "__build"))) e.waitUntil(c.put(page ?? r, res.clone()).catch(() => {}));
      return res;
    } catch {
      return (await hit(page ?? r)) ?? (await hit(r, { ignoreSearch: true })) ?? (await hit("./")) ?? Response.error();
    }
  })());
});
