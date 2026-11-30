// Network-first service worker: always tries the latest files, falls back to cache when offline.
const CACHE = 'portal-v1';
const FILES = ['./', 'index.html', 'css/style.css', 'js/config.js', 'js/data.js', 'js/data2.js', 'js/games.js', 'js/games2.js', 'js/tools.js', 'js/tools2.js', 'js/app.js', 'favicon.svg', 'manifest.json'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== CACHE).map(x => caches.delete(x)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); return r; }).catch(() => caches.match(e.request)));
});
