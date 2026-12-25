import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const BASE = process.env.APP_URL || 'http://127.0.0.1:5173/';
const OUT = path.resolve('shots');
fs.mkdirSync(OUT, { recursive: true });
const browser = await chromium.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: true,
});
const viewports = [
  { name: '360x640', width: 360, height: 640, mobile: true },
  { name: '375x667', width: 375, height: 667, mobile: true },
  { name: '390x844', width: 390, height: 844, mobile: true },
  { name: '430x932', width: 430, height: 932, mobile: true },
  { name: '320x568', width: 320, height: 568, mobile: true },
  { name: '768x1024', width: 768, height: 1024, mobile: false },
  { name: '1366x768', width: 1366, height: 768, mobile: false },
];

for (const vp of viewports) {
  const context = await browser.newContext({
    viewport: { width: vp.width, height: vp.height },
    deviceScaleFactor: 1,
    isMobile: vp.mobile,
    hasTouch: vp.mobile,
    locale: 'zh-CN',
  });
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(350);
  const home = await page.evaluate(() => {
    const rect = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return null;
      const r = el.getBoundingClientRect();
      return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), bottom: Math.round(r.bottom), right: Math.round(r.right) };
    };
    const screen = document.querySelector('.home-screen');
    return {
      frame: rect('.app-frame'), screen: rect('.home-screen'), panel: rect('.home-panel'), stage: rect('.home-stage'),
      screenScroll: [screen.scrollWidth, screen.scrollHeight, screen.clientWidth, screen.clientHeight],
      logo: rect('.home-logo'), cta: rect('.btn-play'),
    };
  });
  await page.screenshot({ path: path.join(OUT, `responsive-home-${vp.name}.png`) });
  await page.locator('.round-icon-skin').click();
  await page.waitForTimeout(400);
  const skin = await page.evaluate(() => {
    const r = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return null;
      const b = el.getBoundingClientRect();
      return { x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height), bottom: Math.round(b.bottom), right: Math.round(b.right) };
    };
    const body = document.querySelector('.skin-body');
    const panel = document.querySelector('.skin-panel');
    return {
      panel: r('.skin-panel'),
      packs: r('.skin-packs'),
      showcase: r('.skin-showcase'),
      grid: r('.skin-grid'),
      note: r('.skin-note'),
      bodyScroll: body ? [body.scrollHeight, body.clientHeight, body.scrollWidth, body.clientWidth] : null,
      panelOverflowX: panel ? panel.scrollWidth > panel.clientWidth + 1 : null,
    };
  });
  await page.screenshot({ path: path.join(OUT, `responsive-skins-${vp.name}.png`) });
  await page.locator('.skin-panel .sheet-close').click();
  await page.waitForTimeout(300);
  await page.locator('.btn-play').click();
  await page.waitForTimeout(350);
  if (await page.locator('.help-cta').count()) {
    await page.locator('.help-cta').click();
    await page.waitForTimeout(400);
  }
  const game = await page.evaluate(() => {
    const rect = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return null;
      const r = el.getBoundingClientRect();
      return { x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height), bottom: Math.round(r.bottom), right: Math.round(r.right) };
    };
    const screen = document.querySelector('.game-screen');
    const plateInner = document.querySelector('.plate-inner');
    return {
      frame: rect('.app-frame'), header: rect('.game-header'), cloth: rect('.game-cloth'), plate: rect('.plate'),
      plateInner: rect('.plate-inner'), toss: rect('.toss-btn'), props: rect('.props-row'), tray: rect('.tray'),
      screenScroll: [screen.scrollWidth, screen.scrollHeight, screen.clientWidth, screen.clientHeight],
      plateInnerRatio: plateInner ? +(plateInner.getBoundingClientRect().height / plateInner.getBoundingClientRect().width).toFixed(3) : null,
      traySlots: [...document.querySelectorAll('.tray-slot')].map((el) => { const r = el.getBoundingClientRect(); return Math.round(r.width); }),
    };
  });
  await page.screenshot({ path: path.join(OUT, `responsive-game-${vp.name}.png`) });
  console.log(vp.name, JSON.stringify({ home, skin, game, errors }));
  await context.close();
}
await browser.close();
