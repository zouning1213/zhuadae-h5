/* 抓大鹅 H5 — offline cache service worker (same-origin, cache-first for assets). */
const CACHE_NAME = /*__CACHE_NAME__*/ 'zhuadae-h5-v1';
const PRECACHE = /*__PRECACHE__*/ [];
const SCOPE = new URL('./', self.registration.scope).href;
const CORE = Array.from(
  new Set([
    SCOPE,
    new URL('index.html', SCOPE).href,
    ...PRECACHE.map((relativePath) => new URL(relativePath, SCOPE).href),
  ]),
);

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches
      .open(CACHE_NAME)
      .then((cache) => cache.addAll(CORE))
      .then(() => self.skipWaiting()),
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) => Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))))
      .then(() => self.clients.claim()),
  );
});

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  if (request.mode === 'navigate') {
    event.respondWith(
      fetch(request)
        .then((response) => {
          if (response && response.ok) {
            const copy = response.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(request, copy)).catch(() => undefined);
          }
          return response;
        })
        .catch(async () => {
          const cache = await caches.open(CACHE_NAME);
          return (
            (await cache.match(request, { ignoreVary: true })) ??
            (await cache.match(SCOPE, { ignoreVary: true })) ??
            (await cache.match(new URL('index.html', SCOPE).href, { ignoreVary: true })) ??
            Response.error()
          );
        }),
    );
    return;
  }

  // Do not intercept partial media requests.
  if (request.headers.has('range')) return;

  event.respondWith(
    // ignoreVary is important for precached font files: Vite serves them with
    // `Vary: Origin`, while a worker-side precache fetch carries no Origin
    // header. The bytes are identical and same-origin, so match regardless.
    caches.match(request, { ignoreVary: true }).then((cached) => {
      if (cached) return cached;
      return fetch(request)
        .then((response) => {
          if (response && response.ok && response.type === 'basic') {
            const copy = response.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(request, copy)).catch(() => undefined);
          }
          return response;
        })
        .catch(() => cached ?? Response.error());
    }),
  );
});
