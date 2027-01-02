const VERSION = "scs-rules-v2027.01.02.v1";
const CHARTS = ["charts/af2-16.webp", "charts/afb-8.webp", "charts/ard-1.webp", "charts/ard-2.webp", "charts/bas-16.webp", "charts/dod-52.webp", "charts/dod-tec.webp", "charts/fj-1.webp", "charts/fj-2.webp", "charts/hoc-16.webp", "charts/ic-1.webp", "charts/ic-2.webp", "charts/ic-50.webp", "charts/ic-51.webp", "charts/ins-20.webp", "charts/ins-pa1.webp", "charts/ins-pa2.webp", "charts/ins-pa3.webp", "charts/ins-pa4.webp", "charts/ins-tec.webp", "charts/k44-8.webp", "charts/na-28.webp", "charts/opm-23.webp", "charts/opm-24.webp", "charts/pb-12.webp", "charts/rom-16.webp", "charts/ros-8.webp", "charts/sp2-1.webp", "charts/sp2-2.webp", "charts/yk-16.webp"];
const CORE = ["./", "index.html", "manifest.webmanifest", "solo.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png"].concat(CHARTS);
self.addEventListener("install", e => { e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;
  if (e.request.mode === "navigate") { e.respondWith(fetch(e.request).then(r => { const cp = r.clone(); caches.open(VERSION).then(c => c.put("index.html", cp)); return r; }).catch(() => caches.match("index.html"))); return; }
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request).then(r => { if (r.ok) { const cp = r.clone(); caches.open(VERSION).then(c => c.put(e.request, cp)); } return r; })));
});
