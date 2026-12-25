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

async function fetchAndCache(cache, url) {
  for (let attempt = 0; attempt < 3; attempt += 1) {
    try {
      const response = await fetch(url, { cache: 'no-store' });
      if (response && response.ok) {
        await cache.put(url, response);
        return true;
      }
    } catch {
      // Retry below; one flaky asset must not abort the whole install.
    }
    if (attempt < 2) {
      await new Promise((resolve) => setTimeout(resolve, 250 * (attempt + 1)));
    }
  }
  return false;
}

async function precacheAll() {
  const cache = await caches.open(CACHE_NAME);
  const queue = [...CORE];
  // A small worker pool is gentle on mobile connections and CDNs; a single
  // cache.addAll() with 250+ URLs can be throttled and reject as a whole.
  const worker = async () => {
    while (queue.length > 0) {
      const url = queue.shift();
      if (url) await fetchAndCache(cache, url);
    }
  };
  await Promise.all(Array.from({ length: 6 }, () => worker()));
}

self.addEventListener('install', (event) => {
  event.waitUntil(precacheAll().then(() => self.skipWaiting()));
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
