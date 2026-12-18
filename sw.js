// Keeps THATGOOD opening without a connection: pages are fetched fresh when online and served from the cache when not.
const CACHE = "thatgood-v2";
self.addEventListener("install", e => self.skipWaiting());
self.addEventListener("activate", e => e.waitUntil((async () => { for (const k of await caches.keys()) if (k !== CACHE) await caches.delete(k); await self.clients.claim(); })()));
self.addEventListener("fetch", e => {
  const r = e.request; if (r.method !== "GET" || new URL(r.url).origin !== location.origin) return;
  const cover = new URL(r.url).pathname.includes("/covers/");
  e.respondWith((async () => { const c = await caches.open(CACHE);
    if (cover) { const hit = await c.match(r); if (hit) return hit; const res = await fetch(r); if (res.ok) c.put(r, res.clone()); return res; }
    try { const res = await fetch(r); if (res.ok) c.put(r, res.clone()); return res; } catch { return (await c.match(r)) ?? (await c.match("./")) ?? Response.error(); } })());
});
