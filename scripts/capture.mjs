import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const BASE = process.env.APP_URL || 'http://127.0.0.1:5173/';
const CHROME = process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const OUT = path.resolve('shots');
fs.mkdirSync(OUT, { recursive: true });

const browser = await chromium.launch({
  executablePath: CHROME,
  headless: true,
  args: ['--autoplay-policy=no-user-gesture-required', '--force-device-scale-factor=1'],
});

const errors = [];
async function makePage(viewport, mobile) {
  const context = await browser.newContext({
    viewport,
    deviceScaleFactor: mobile ? 2 : 1,
    isMobile: mobile,
    hasTouch: mobile,
    locale: 'zh-CN',
    colorScheme: 'light',
  });
  const page = await context.newPage();
  page.on('pageerror', (err) => errors.push(`pageerror: ${err.message}`));
  page.on('console', (msg) => {
    if (msg.type() === 'error') errors.push(`console: ${msg.text()}`);
  });
  return { context, page };
}

async function settle(page) {
  await page.waitForLoadState('networkidle');
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(450);
}

async function captureMobile() {
  const { context, page } = await makePage({ width: 390, height: 844 }, true);
  await page.goto(BASE);
  await settle(page);
  await page.screenshot({ path: path.join(OUT, 'm01-home.png') });
  const homeMetrics = await page.evaluate(() => {
    const frame = document.querySelector('.app-frame').getBoundingClientRect();
    const panel = document.querySelector('.home-panel').getBoundingClientRect();
    const stage = document.querySelector('.home-stage').getBoundingClientRect();
    return {
      frame: [frame.x, frame.y, frame.width, frame.height],
      stage: [stage.y, stage.height],
      panel: [panel.y, panel.height],
      scrollHeight: document.documentElement.scrollHeight,
      innerHeight: window.innerHeight,
    };
  });
  console.log('MOBILE_HOME', JSON.stringify(homeMetrics));

  await page.locator('.home-dock button', { hasText: '关卡' }).click();
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(OUT, 'm02-levels.png') });

  await page.locator('.back-btn').click();
  await page.waitForTimeout(300);
  await page.locator('.home-dock button', { hasText: '收集' }).click();
  await page.waitForTimeout(450);
  await page.screenshot({ path: path.join(OUT, 'm03-collection.png') });
  await page.locator('.clipboard-close').click();
  await page.waitForTimeout(250);

  await page.locator('.home-dock button', { hasText: '排名' }).click();
  await page.waitForTimeout(450);
  await page.screenshot({ path: path.join(OUT, 'm04-ranking.png') });
  await page.locator('.clipboard-close').click();
  await page.waitForTimeout(250);

  await page.locator('.home-dock button', { hasText: '玩法' }).click();
  await page.waitForTimeout(450);
  await page.screenshot({ path: path.join(OUT, 'm05-help.png') });
  await page.locator('.help-cta').click();
  await page.waitForTimeout(250);

  await page.locator('.topbar-actions button[aria-label="设置"]').click();
  await page.waitForTimeout(450);
  await page.screenshot({ path: path.join(OUT, 'm06-settings.png') });
  await page.locator('.sheet-close').click();
  await page.waitForTimeout(250);

  await page.locator('.round-icon-skin').click();
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(OUT, 'm06b-skins.png') });
  await page.locator('.skin-panel .sheet-close').click();
  await page.waitForTimeout(300);

  await page.locator('.btn-play').click();
  await page.waitForTimeout(600);
  await page.screenshot({ path: path.join(OUT, 'm07-tutorial.png') });
  await page.locator('.help-cta').click();
  await page.waitForTimeout(700);
  await page.screenshot({ path: path.join(OUT, 'm08-game.png') });

  const gameMetrics = await page.evaluate(() => {
    const pick = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return null;
      const r = el.getBoundingClientRect();
      return [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)];
    };
    return {
      frame: pick('.app-frame'),
      header: pick('.game-header'),
      cloth: pick('.game-cloth'),
      boardArea: pick('.game-board-area'),
      plate: pick('.plate'),
      toss: pick('.toss-btn'),
      props: pick('.props-row'),
      tray: pick('.tray'),
      dock: pick('.bottom-dock'),
      items: document.querySelectorAll('.board-item').length,
      blocked: document.querySelectorAll('.board-item.is-blocked').length,
      bodyScroll: [document.documentElement.scrollHeight, window.innerHeight],
    };
  });
  console.log('MOBILE_GAME', JSON.stringify(gameMetrics));
  await context.close();
}

async function captureDesktop() {
  const { context, page } = await makePage({ width: 1440, height: 900 }, false);
  await page.goto(BASE);
  await settle(page);
  await page.screenshot({ path: path.join(OUT, 'd01-home.png') });
  await page.locator('.round-icon-skin').click();
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(OUT, 'd01b-skins.png') });
  await page.locator('.skin-panel .sheet-close').click();
  await page.waitForTimeout(300);
  await page.locator('.btn-play').click();
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(OUT, 'd02-tutorial.png') });
  await page.locator('.help-cta').click();
  await page.waitForTimeout(600);
  await page.screenshot({ path: path.join(OUT, 'd03-game.png') });
  await context.close();
}

try {
  await captureMobile();
  await captureDesktop();
  console.log('ERRORS', JSON.stringify(errors, null, 2));
} finally {
  await browser.close();
}
