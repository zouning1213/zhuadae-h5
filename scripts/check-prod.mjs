import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const BASE = process.env.APP_URL || 'http://127.0.0.1:4173/';
const OUT = path.resolve('shots');
fs.mkdirSync(OUT, { recursive: true });
const browser = await chromium.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: true,
  args: ['--autoplay-policy=no-user-gesture-required'],
});
const context = await browser.newContext({
  viewport: { width: 390, height: 844 },
  deviceScaleFactor: 2,
  isMobile: true,
  hasTouch: true,
  locale: 'zh-CN',
});
const page = await context.newPage();
const errors = [];
const failed = [];
page.on('pageerror', (err) => errors.push(`pageerror: ${err.message}`));
page.on('console', (msg) => {
  if (msg.type() === 'error') errors.push(`console: ${msg.text()}`);
});
page.on('requestfailed', (req) => failed.push(`${req.url()} :: ${req.failure()?.errorText}`));

try {
  const responses = {};
  page.on('response', (resp) => {
    if (/\/(manifest\.webmanifest|sw\.js|icons\/.*)$/.test(new URL(resp.url()).pathname)) {
      responses[new URL(resp.url()).pathname] = resp.status();
    }
  });
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const swReady = await page.evaluate(async () => {
    if (!('serviceWorker' in navigator)) return { supported: false };
    const reg = await Promise.race([
      navigator.serviceWorker.ready,
      new Promise((resolve) => setTimeout(() => resolve(null), 30000)),
    ]);
    return {
      supported: true,
      scope: reg?.scope ?? null,
      active: reg?.active?.state ?? null,
      scriptURL: reg?.active?.scriptURL ?? null,
    };
  });
  console.log('SW_READY', JSON.stringify(swReady));
  console.log('PWA_RESPONSES', JSON.stringify(responses));

  // Reload online so the active worker controls the page and caches runtime assets.
  await page.reload({ waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  const swControlled = await page.evaluate(() => Boolean(navigator.serviceWorker.controller));
  const cacheInfo = await page.evaluate(async () => {
    const names = await caches.keys();
    const cache = names.length ? await caches.open(names[0]) : null;
    const keys = cache ? await cache.keys() : [];
    return { names, count: keys.length, sample: keys.slice(0, 8).map((r) => r.url) };
  });
  console.log('SW_CONTROLLED', swControlled, 'CACHE', JSON.stringify(cacheInfo));
  const panpanCached = await page.evaluate(async () => {
    const names = await caches.keys();
    const cache = names.length ? await caches.open(names[0]) : null;
    const keys = cache ? (await cache.keys()).map((request) => request.url) : [];
    const looks = ['snow', 'guoguo', 'caicai', 'chacha', 'dachu', 'fuqi', 'yeshi', 'xingxing', 'mianhua', 'qishi', 'yuhang', 'huangjin'];
    return looks.filter((id) => keys.some((url) => url.endsWith(`/assets/panpan/${id}.webp`)));
  });
  console.log('PANPAN_PRECACHED', panpanCached.length, '/12');
  if (panpanCached.length !== 12) throw new Error('Panpan WebP portraits were not all precached');
  const tilesCached = await page.evaluate(async () => {
    const names = await caches.keys();
    const cache = names.length ? await caches.open(names[0]) : null;
    const keys = cache ? (await cache.keys()).map((request) => request.url) : [];
    const fruits = ['red_apple', 'banana', 'strawberry', 'tangerine', 'grapes', 'peach', 'watermelon', 'pineapple', 'mango', 'lemon', 'kiwi_fruit', 'cherries'];
    return fruits.filter((type) => keys.some((url) => url.endsWith(`/assets/tiles/${type}.webp`)));
  });
  console.log('TILE_PRECACHED', tilesCached.length, '/12');
  if (tilesCached.length !== 12) throw new Error('Orchard photo tile faces were not all precached');
  await page.screenshot({ path: path.join(OUT, 'prod-home.png') });

  // Manifest sanity from the browser.
  const manifest = await page.evaluate(async () => {
    const link = document.querySelector('link[rel="manifest"]');
    if (!link) return null;
    const response = await fetch(link.href);
    return response.ok ? await response.json() : { status: response.status };
  });
  console.log('MANIFEST', JSON.stringify({ name: manifest?.name, short: manifest?.short_name, display: manifest?.display, icons: manifest?.icons?.length }));

  // Play offline: go offline, reload the page from SW cache, then enter level 1-1.
  await context.setOffline(true);
  await page.reload({ waitUntil: 'domcontentloaded', timeout: 20000 });
  await page.waitForTimeout(900);
  const offlineHome = await page.evaluate(() => {
    const logo = document.querySelector('.home-logo');
    const imgs = [...document.querySelectorAll('.home-screen img')];
    return {
      home: Boolean(document.querySelector('.home-screen')),
      logo: Boolean(logo),
      images: imgs.length,
      loaded: imgs.filter((img) => img.complete && img.naturalWidth > 0).length,
      title: document.title,
    };
  });
  console.log('OFFLINE_HOME', JSON.stringify(offlineHome));
  if (!offlineHome.home || offlineHome.loaded < offlineHome.images) throw new Error('Offline home did not load from cache');
  await page.screenshot({ path: path.join(OUT, 'prod-offline-home.png') });
  // Skin studio should open from cache and show every photo look offline.
  await page.locator('.round-icon-skin').click();
  await page.waitForTimeout(500);
  const offlineSkin = await page.evaluate(() => {
    const imgs = [...document.querySelectorAll('.skin-panel img')];
    return {
      cards: document.querySelectorAll('.skin-look-card').length,
      images: imgs.length,
      loaded: imgs.filter((img) => img.complete && img.naturalWidth > 0).length,
    };
  });
  console.log('OFFLINE_SKIN_STUDIO', JSON.stringify(offlineSkin));
  if (offlineSkin.cards !== 12 || offlineSkin.images < 12) throw new Error('Offline skin studio incomplete');
  await page.screenshot({ path: path.join(OUT, 'prod-offline-skins.png') });
  await page.locator('.skin-panel .sheet-close').click();
  await page.waitForTimeout(300);
  await page.locator('.btn-play').click();
  await page.waitForTimeout(500);
  if (await page.locator('.help-cta').count()) {
    await page.locator('.help-cta').click();
    await page.waitForTimeout(500);
  }
  const offlineGame = await page.evaluate(() => {
    const items = [...document.querySelectorAll('.board-item img')];
    const broken = items.filter((img) => !(img.complete && img.naturalWidth > 0));
    return {
      boardItems: items.length,
      loaded: items.length - broken.length,
      broken: broken.map((img) => img.src.split('/').pop()),
      status: document.querySelector('.game-screen')?.dataset.status,
    };
  });
  console.log('OFFLINE_GAME', JSON.stringify(offlineGame));
  if (offlineGame.boardItems !== 27 || offlineGame.loaded !== 27) throw new Error('Offline level images incomplete');
  await page.waitForTimeout(400);
  await page.screenshot({ path: path.join(OUT, 'prod-offline-game.png') });

  console.log('FAILED_REQUESTS', JSON.stringify(failed.filter((f) => !f.includes('ERR_INTERNET_DISCONNECTED'))));
  console.log('ERRORS', JSON.stringify(errors));
  if (errors.length) process.exitCode = 1;
} catch (err) {
  console.error('PROD_CHECK_FAILED', err);
  console.error('ERRORS', JSON.stringify(errors));
  console.error('FAILED', JSON.stringify(failed));
  await page.screenshot({ path: path.join(OUT, 'prod-fail.png') }).catch(() => undefined);
  process.exitCode = 1;
} finally {
  await browser.close();
}
