/* 抓大鹅 H5 — offline cache service worker (same-origin, cache-first for assets). */
const CACHE_NAME = /*__CACHE_NAME__*/ 'zhuadae-h5-e56d72f57f';
const PRECACHE = /*__PRECACHE__*/ ["assets/food/banana.webp","assets/food/beer_mug.webp","assets/food/bell_pepper.webp","assets/food/bento_box.webp","assets/food/bread.webp","assets/food/broccoli.webp","assets/food/bubble_tea.webp","assets/food/burrito.webp","assets/food/candy.webp","assets/food/carrot.webp","assets/food/cheese_wedge.webp","assets/food/cherries.webp","assets/food/chocolate_bar.webp","assets/food/cookie.webp","assets/food/cucumber.webp","assets/food/cupcake.webp","assets/food/custard.webp","assets/food/doughnut.webp","assets/food/dumpling.webp","assets/food/ear_of_corn.webp","assets/food/egg.webp","assets/food/eggplant.webp","assets/food/firecracker.webp","assets/food/fortune_cookie.webp","assets/food/french_fries.webp","assets/food/garlic.webp","assets/food/grapes.webp","assets/food/hamburger.webp","assets/food/honey_pot.webp","assets/food/hot_beverage.webp","assets/food/hot_dog.webp","assets/food/ice_cream.webp","assets/food/kiwi_fruit.webp","assets/food/leafy_green.webp","assets/food/lemon.webp","assets/food/lollipop.webp","assets/food/mango.webp","assets/food/moon_cake.webp","assets/food/mushroom.webp","assets/food/oden.webp","assets/food/onion.webp","assets/food/peach.webp","assets/food/pine_decoration.webp","assets/food/pineapple.webp","assets/food/pizza.webp","assets/food/pot_of_food.webp","assets/food/potato.webp","assets/food/poultry_leg.webp","assets/food/red_apple.webp","assets/food/red_envelope.webp","assets/food/red_paper_lantern.webp","assets/food/rice_ball.webp","assets/food/sake.webp","assets/food/shaved_ice.webp","assets/food/shortcake.webp","assets/food/shrimp.webp","assets/food/soft_ice_cream.webp","assets/food/spaghetti.webp","assets/food/squid.webp","assets/food/steaming_bowl.webp","assets/food/strawberry.webp","assets/food/sushi.webp","assets/food/taco.webp","assets/food/tangerine.webp","assets/food/teacup_without_handle.webp","assets/food/tomato.webp","assets/food/watermelon.webp","assets/food/wrapped_gift.webp","assets/geese/caicai.png","assets/geese/chacha.png","assets/geese/dachu.png","assets/geese/fuqi.png","assets/geese/guoguo.png","assets/geese/huangjin.png","assets/geese/mianhua.png","assets/geese/qishi.png","assets/geese/snow.png","assets/geese/xingxing.png","assets/geese/yeshi.png","assets/geese/yuhang.png","assets/index-B58zf8eu.css","assets/index-CM_mUE-I.js","assets/items/FLUENT-LICENSE.txt","assets/panpan/caicai.webp","assets/panpan/chacha.webp","assets/panpan/dachu.webp","assets/panpan/fuqi.webp","assets/panpan/guoguo.webp","assets/panpan/huangjin.webp","assets/panpan/mianhua.webp","assets/panpan/qishi.webp","assets/panpan/snow.webp","assets/panpan/xingxing.webp","assets/panpan/yeshi.webp","assets/panpan/yuhang.webp","assets/zcool-kuaile-100-400-normal-BxBccJy3.woff2","assets/zcool-kuaile-100-400-normal-DT340xgm.woff","assets/zcool-kuaile-101-400-normal-2dHfhqPf.woff","assets/zcool-kuaile-101-400-normal-CJkczpsk.woff2","assets/zcool-kuaile-102-400-normal-3Vhm7WtP.woff2","assets/zcool-kuaile-102-400-normal-DADdgUSZ.woff","assets/zcool-kuaile-103-400-normal-BR6lHykx.woff2","assets/zcool-kuaile-103-400-normal-W_G4HYGg.woff","assets/zcool-kuaile-104-400-normal-DBJLaQ6w.woff2","assets/zcool-kuaile-104-400-normal-eETCf1ID.woff","assets/zcool-kuaile-105-400-normal-5dPsQ_Vh.woff","assets/zcool-kuaile-105-400-normal-ChTsHNUa.woff2","assets/zcool-kuaile-106-400-normal-B9qDbALT.woff","assets/zcool-kuaile-106-400-normal-jdi_QeG6.woff2","assets/zcool-kuaile-107-400-normal-CbOra6zb.woff","assets/zcool-kuaile-107-400-normal-gg903oDB.woff2","assets/zcool-kuaile-108-400-normal-B0CRXOXP.woff","assets/zcool-kuaile-108-400-normal-CiK9HdSY.woff2","assets/zcool-kuaile-109-400-normal-Bm7SdK1E.woff2","assets/zcool-kuaile-109-400-normal-FnfdVUiT.woff","assets/zcool-kuaile-110-400-normal-CsLl4H9_.woff2","assets/zcool-kuaile-110-400-normal-ooQkVwm1.woff","assets/zcool-kuaile-111-400-normal-B-uRDcma.woff2","assets/zcool-kuaile-111-400-normal-BpsP6a9O.woff","assets/zcool-kuaile-112-400-normal-BKZPHbWA.woff","assets/zcool-kuaile-112-400-normal-FiqEDWBm.woff2","assets/zcool-kuaile-113-400-normal-BC_fqxlr.woff2","assets/zcool-kuaile-113-400-normal-BKbZp1Hg.woff","assets/zcool-kuaile-114-400-normal-8TWLX150.woff","assets/zcool-kuaile-114-400-normal-DGUQHsGn.woff2","assets/zcool-kuaile-115-400-normal-CMHNxkfh.woff","assets/zcool-kuaile-115-400-normal-u1-g17mI.woff2","assets/zcool-kuaile-116-400-normal-C239MJeK.woff","assets/zcool-kuaile-116-400-normal-_7vyGuHx.woff2","assets/zcool-kuaile-117-400-normal-Co0tPasY.woff","assets/zcool-kuaile-117-400-normal-D41GdqHn.woff2","assets/zcool-kuaile-118-400-normal-0Vm-XTnd.woff","assets/zcool-kuaile-118-400-normal-NwJh4KKv.woff2","assets/zcool-kuaile-119-400-normal-DB6XI3yj.woff","assets/zcool-kuaile-119-400-normal-Ds3qdl6y.woff2","assets/zcool-kuaile-22-400-normal-BLBcUHfe.woff","assets/zcool-kuaile-22-400-normal-Mer-UJ_n.woff2","assets/zcool-kuaile-23-400-normal-DZG4CD65.woff","assets/zcool-kuaile-23-400-normal-Hj5Yxesf.woff2","assets/zcool-kuaile-24-400-normal-B1qwcg9m.woff2","assets/zcool-kuaile-24-400-normal-CTY86l0s.woff","assets/zcool-kuaile-25-400-normal-DSdKaRTp.woff2","assets/zcool-kuaile-25-400-normal-yX-NWOnm.woff","assets/zcool-kuaile-26-400-normal-DTUktEwg.woff2","assets/zcool-kuaile-26-400-normal-DWWCT-1f.woff","assets/zcool-kuaile-27-400-normal-D1uQpAoH.woff2","assets/zcool-kuaile-27-400-normal-yOI3nk3V.woff","assets/zcool-kuaile-28-400-normal-BXEvDRJ6.woff2","assets/zcool-kuaile-28-400-normal-DbV-_7UQ.woff","assets/zcool-kuaile-29-400-normal-CW1Sn7MN.woff2","assets/zcool-kuaile-29-400-normal-DXiQBLQm.woff","assets/zcool-kuaile-31-400-normal-C1CdD7mW.woff2","assets/zcool-kuaile-31-400-normal-Dul11W6C.woff","assets/zcool-kuaile-32-400-normal-C37dYe5Q.woff","assets/zcool-kuaile-32-400-normal-Dwb-P_4T.woff2","assets/zcool-kuaile-33-400-normal-CLs-0l0E.woff2","assets/zcool-kuaile-33-400-normal-NtRBRRPJ.woff","assets/zcool-kuaile-34-400-normal-A8JIGSU6.woff2","assets/zcool-kuaile-34-400-normal-BZmt0Mbk.woff","assets/zcool-kuaile-35-400-normal-CdAnZwGp.woff","assets/zcool-kuaile-35-400-normal-D6XjT15M.woff2","assets/zcool-kuaile-37-400-normal-CBFKXWRr.woff","assets/zcool-kuaile-37-400-normal-ePkGbJmt.woff2","assets/zcool-kuaile-38-400-normal-CyjhE5KT.woff","assets/zcool-kuaile-38-400-normal-D1xuyREE.woff2","assets/zcool-kuaile-39-400-normal-CZIKY-Js.woff2","assets/zcool-kuaile-39-400-normal-DgWuOucp.woff","assets/zcool-kuaile-40-400-normal-CpkiAzOo.woff","assets/zcool-kuaile-40-400-normal-foFAaCKe.woff2","assets/zcool-kuaile-41-400-normal-DDW5I4rg.woff","assets/zcool-kuaile-41-400-normal-PPamxRep.woff2","assets/zcool-kuaile-42-400-normal-BDjhbECE.woff","assets/zcool-kuaile-42-400-normal-BmRVYIQV.woff2","assets/zcool-kuaile-43-400-normal-BEf_TKNf.woff","assets/zcool-kuaile-43-400-normal-Bm_4UXAf.woff2","assets/zcool-kuaile-44-400-normal-DDEAuVVK.woff","assets/zcool-kuaile-44-400-normal-Di1MDLru.woff2","assets/zcool-kuaile-45-400-normal-BT5Xkmyt.woff2","assets/zcool-kuaile-45-400-normal-_wn4uxns.woff","assets/zcool-kuaile-47-400-normal-C3zrcd2u.woff","assets/zcool-kuaile-47-400-normal-DvfLBxSH.woff2","assets/zcool-kuaile-48-400-normal-D9KmvXMO.woff","assets/zcool-kuaile-48-400-normal-DM2RypDi.woff2","assets/zcool-kuaile-49-400-normal-DiEb1a-z.woff","assets/zcool-kuaile-49-400-normal-sYhNOQOn.woff2","assets/zcool-kuaile-5-400-normal-D8A6wKhf.woff","assets/zcool-kuaile-5-400-normal-z9NWNxVV.woff2","assets/zcool-kuaile-50-400-normal-B2nq1jjk.woff","assets/zcool-kuaile-50-400-normal-DkA9smUu.woff2","assets/zcool-kuaile-51-400-normal-DjDvRUUV.woff","assets/zcool-kuaile-51-400-normal-TPDH6Hwp.woff2","assets/zcool-kuaile-52-400-normal-CHPVzyzg.woff","assets/zcool-kuaile-52-400-normal-qaZ6APHw.woff2","assets/zcool-kuaile-53-400-normal-BqlDpf_1.woff","assets/zcool-kuaile-53-400-normal-CwBYYZF8.woff2","assets/zcool-kuaile-54-400-normal-B6kpUktq.woff2","assets/zcool-kuaile-54-400-normal-Df9dv7il.woff","assets/zcool-kuaile-55-400-normal-Cmrf4S6W.woff","assets/zcool-kuaile-55-400-normal-DQbdIbTT.woff2","assets/zcool-kuaile-56-400-normal-B1LzJGks.woff2","assets/zcool-kuaile-56-400-normal-DrJopeRS.woff","assets/zcool-kuaile-57-400-normal-BcAvUUYz.woff","assets/zcool-kuaile-57-400-normal-CLGhTxGb.woff2","assets/zcool-kuaile-58-400-normal-Cb2x7CfJ.woff","assets/zcool-kuaile-58-400-normal-DfsP7M43.woff2","assets/zcool-kuaile-59-400-normal-BFNeoVZb.woff2","assets/zcool-kuaile-59-400-normal-D5bDpLWH.woff","assets/zcool-kuaile-60-400-normal-BiX5I4y-.woff2","assets/zcool-kuaile-60-400-normal-DNBbFViY.woff","assets/zcool-kuaile-61-400-normal-CQ5dPtlB.woff2","assets/zcool-kuaile-61-400-normal-dWNvWgjf.woff","assets/zcool-kuaile-62-400-normal-Cnc9hsrV.woff","assets/zcool-kuaile-62-400-normal-tj4GlpZA.woff2","assets/zcool-kuaile-63-400-normal-D_Z9XUba.woff","assets/zcool-kuaile-63-400-normal-ICDMnxWM.woff2","assets/zcool-kuaile-64-400-normal-B6xlKsGg.woff2","assets/zcool-kuaile-64-400-normal-CxeTwuZ_.woff","assets/zcool-kuaile-65-400-normal-CNHL8oEW.woff2","assets/zcool-kuaile-65-400-normal-do0jRF-a.woff","assets/zcool-kuaile-66-400-normal-CmgA3Ozp.woff2","assets/zcool-kuaile-66-400-normal-D3pNlX6o.woff","assets/zcool-kuaile-67-400-normal-6A_2EmJa.woff","assets/zcool-kuaile-67-400-normal-D_a_8FrB.woff2","assets/zcool-kuaile-68-400-normal-Cx3fV-kW.woff","assets/zcool-kuaile-68-400-normal-RNrSKUP1.woff2","assets/zcool-kuaile-69-400-normal-Bna-phDG.woff2","assets/zcool-kuaile-69-400-normal-DhHrPMrA.woff","assets/zcool-kuaile-70-400-normal-Ca61nUrl.woff2","assets/zcool-kuaile-70-400-normal-DaGNkzNi.woff","assets/zcool-kuaile-71-400-normal-DHioFpkB.woff","assets/zcool-kuaile-71-400-normal-qM1KqyIv.woff2","assets/zcool-kuaile-72-400-normal-4ihB778G.woff","assets/zcool-kuaile-72-400-normal-Ce2eyk5n.woff2","assets/zcool-kuaile-73-400-normal-BMJhbEq8.woff","assets/zcool-kuaile-73-400-normal-CZeul1nv.woff2","assets/zcool-kuaile-74-400-normal-AFGaA26r.woff","assets/zcool-kuaile-74-400-normal-DTTi0gWm.woff2","assets/zcool-kuaile-75-400-normal-BSQps3xh.woff2","assets/zcool-kuaile-75-400-normal-DFKX5PGC.woff","assets/zcool-kuaile-76-400-normal-BsYw4PZJ.woff","assets/zcool-kuaile-76-400-normal-CCuJd9yp.woff2","assets/zcool-kuaile-77-400-normal-CuKnAgmk.woff","assets/zcool-kuaile-77-400-normal-DIr6-KOM.woff2","assets/zcool-kuaile-78-400-normal-CiKHT26A.woff","assets/zcool-kuaile-78-400-normal-D6frKXfD.woff2","assets/zcool-kuaile-79-400-normal-C1dxTRIa.woff","assets/zcool-kuaile-79-400-normal-PYqGaHL2.woff2","assets/zcool-kuaile-80-400-normal--kh96pbJ.woff2","assets/zcool-kuaile-80-400-normal-DFbKpkQm.woff","assets/zcool-kuaile-81-400-normal-BGMi9kBE.woff2","assets/zcool-kuaile-81-400-normal-yJmPhhEA.woff","assets/zcool-kuaile-82-400-normal-BMWsEvWX.woff2","assets/zcool-kuaile-82-400-normal-_duX0f-K.woff","assets/zcool-kuaile-83-400-normal-B2wkiFHA.woff2","assets/zcool-kuaile-83-400-normal-Dsl_YSFO.woff","assets/zcool-kuaile-84-400-normal-C1FjH7bK.woff2","assets/zcool-kuaile-84-400-normal-i_6nJfJ2.woff","assets/zcool-kuaile-latin-400-normal-CVXjA4UX.woff2","assets/zcool-kuaile-latin-400-normal-CWhmaTEa.woff","icons/apple-touch-icon.png","icons/favicon-64.png","icons/icon-192.png","icons/icon-512.png","icons/icon-maskable-512.png","icons/icon.svg","index.html","manifest.webmanifest"];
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
