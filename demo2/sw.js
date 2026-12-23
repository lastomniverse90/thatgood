// Keeps Rekko opening without a connection. The page is always fetched fresh from the network
// (bypassing the browser's own cache) and served from the cache only when offline. Covers are
// cached once per URL; a new ?v= on their URLs replaces them.
const CACHE = "thatgood-v3";
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k !== CACHE) await caches.delete(k);
  await self.clients.claim();
})()));
self.addEventListener("fetch", e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== "GET" || u.origin !== location.origin) return;
  const cover = u.pathname.includes("/covers/") || u.pathname.includes("/demo2/a/");
  e.respondWith((async () => {
    const c = await caches.open(CACHE);
    if (cover) {
      const hit = await c.match(r); if (hit) return hit;
      const res = await fetch(r, { cache: "no-cache" }); if (res.ok) c.put(r, res.clone()); return res;
    }
    try {
      const res = await fetch(r, { cache: "no-store" });
      if (res.ok && !u.search) c.put(r, res.clone());
      return res;
    } catch {
      return (await c.match(r, { ignoreSearch: true })) ?? (await c.match("./")) ?? Response.error();
    }
  })());
});
