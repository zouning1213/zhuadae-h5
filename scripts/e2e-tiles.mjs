import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const BASE = process.env.APP_URL || 'http://127.0.0.1:5173/';
const OUT = path.resolve('shots');
fs.mkdirSync(OUT, { recursive: true });
const STORE_KEY = 'zhuadae_h5_progress_v1';
const TILE_TYPES = ['red_apple', 'banana', 'strawberry', 'tangerine', 'grapes', 'peach', 'watermelon', 'pineapple', 'mango', 'lemon', 'kiwi_fruit', 'cherries'];
const PHOTO_NAMES = ['软糯盼盼', '元气盼盼', '莓莓盼盼', '干饭盼盼', '绿裙盼盼', '捧花盼盼', '火锅盼盼', '围裙盼盼', '自拍盼盼', '草帽盼盼', '嗦面盼盼', '发带盼盼'];
const FRUIT_NAMES = ['红苹果', '香蕉', '草莓', '砂糖橘', '葡萄', '水蜜桃', '西瓜', '菠萝', '芒果', '柠檬', '猕猴桃', '樱桃'];
const ids = ['1-1', '1-2', '2-1', '2-2', '3-1', '3-2', '4-1', '4-2', '5-1', '5-2', '6-1', '6-2'];
const completed = Object.fromEntries(ids.map((id) => [id, { cleared: true, stars: 3, bestScore: 5200, bestTimeLeft: 200, plays: 1 }]));

const fullSeed = (skinPack) => ({
  version: 1,
  completed,
  totalCaught: 12,
  sound: false,
  music: false,
  haptics: false,
  reduceMotion: false,
  province: '广东',
  tutorialSeen: true,
  lastPlayed: '6-2',
  skinPack,
  activeSkinId: 'snow',
});

const browser = await chromium.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: true,
  args: ['--autoplay-policy=no-user-gesture-required'],
});
const errors = [];
const log = (...args) => console.log(...args);

async function makePage(seed) {
  const context = await browser.newContext({
    viewport: { width: 390, height: 844 },
    deviceScaleFactor: 2,
    isMobile: true,
    hasTouch: true,
    locale: 'zh-CN',
  });
  if (seed) {
    await context.addInitScript(
      ({ key, value }) => {
        if (!localStorage.getItem(key)) localStorage.setItem(key, JSON.stringify(value));
      },
      { key: STORE_KEY, value: seed },
    );
  }
  const page = await context.newPage();
  page.on('pageerror', (err) => errors.push(`pageerror: ${err.message}`));
  page.on('console', (msg) => {
    if (msg.type() === 'error') errors.push(`console: ${msg.text()}`);
  });
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(450);
  return { context, page };
}

async function openLevel(page, levelId) {
  await page.locator('.home-dock button', { hasText: '关卡' }).click();
  await page.waitForTimeout(320);
  await page.locator(`[data-level="${levelId}"]`).click();
  await page.waitForTimeout(700);
  if (await page.locator('.help-overlay.is-tutorial .help-cta').count()) {
    await page.locator('.help-cta').click();
    await page.waitForTimeout(450);
  }
}

async function readBoard(page) {
  return page.evaluate(() => {
    const board = [...document.querySelectorAll('.board-item')].map((el) => {
      const img = el.querySelector('img');
      return {
        uid: el.dataset.uid,
        type: el.dataset.type,
        blocked: el.dataset.blocked === 'true',
        hinted: el.classList.contains('is-hint'),
        src: img?.getAttribute('src') ?? '',
        loaded: Boolean(img?.complete && img.naturalWidth > 0),
        label: el.getAttribute('aria-label'),
      };
    });
    return {
      level: document.querySelector('.game-screen')?.dataset.level,
      board,
      tray: [...document.querySelectorAll('.tray-item')].map((el) => ({
        type: el.dataset.type,
        src: el.querySelector('img')?.getAttribute('src') ?? '',
      })),
      toast: document.querySelector('.game-toast')?.textContent?.trim() ?? null,
      timer: document.querySelector('.game-timer span')?.textContent?.trim() ?? null,
    };
  });
}

try {
  // ── A. Fresh Panpan account: orchard teaching stage uses 9 photo tiles ───
  const a = await makePage(null);
  const hero = await a.page.evaluate(() => ({
    plate: [...document.querySelectorAll('.hero-plate-inner img')].map((img) => img.getAttribute('src')),
    floats: [...document.querySelectorAll('.hero-float img')].map((img) => img.getAttribute('src')),
    loaded: [...document.querySelectorAll('.home-stage img')].every((img) => img.complete && img.naturalWidth > 0),
  }));
  log('FRESH_HERO_TILES', JSON.stringify({ plate: hero.plate.length, floats: hero.floats.length, allTileArt: [...hero.plate, ...hero.floats].every((src) => src.includes('/assets/tiles/')), loaded: hero.loaded }));
  if (hero.plate.length !== 11 || hero.floats.length !== 2 || ![...hero.plate, ...hero.floats].every((src) => src.includes('/assets/tiles/')) || !hero.loaded) {
    throw new Error('Fresh Panpan home plate/floats did not use photo tile assets');
  }
  await a.page.screenshot({ path: path.join(OUT, 'tiles-home-fresh.png') });
  await a.page.locator('.btn-play').click();
  await a.page.waitForTimeout(600);
  await a.page.locator('.help-cta').click();
  await a.page.waitForTimeout(650);
  let state = await readBoard(a.page);
  const typesA = [...new Set(state.board.map((item) => item.type))].sort();
  const expectedA = [...TILE_TYPES.slice(0, 9)].sort();
  log('STAGE_1_1', JSON.stringify({
    level: state.level,
    items: state.board.length,
    types: typesA,
    tileSrc: state.board.every((item) => item.src.endsWith(`/assets/tiles/${item.type}.webp`)),
    loaded: state.board.every((item) => item.loaded),
    sampleLabel: state.board.find((item) => item.type === 'red_apple')?.label,
  }));
  if (state.level !== '1-1' || state.board.length !== 27 || JSON.stringify(typesA) !== JSON.stringify(expectedA)) throw new Error('1-1 tile types mismatch');
  if (!state.board.every((item) => item.src.endsWith(`/assets/tiles/${item.type}.webp`) && item.loaded)) throw new Error('1-1 board is not entirely photo tile art');
  if (!state.board.find((item) => item.type === 'red_apple')?.label?.startsWith('软糯盼盼')) throw new Error('1-1 tile label did not switch to photo name');

  await a.page.locator('[data-testid="prop-hint"]').click();
  await a.page.waitForTimeout(360);
  state = await readBoard(a.page);
  const hintedA = state.board.filter((item) => item.hinted);
  log('STAGE_1_1_HINT', JSON.stringify({ hinted: hintedA.length, types: [...new Set(hintedA.map((i) => i.type))], labels: [...new Set(hintedA.map((i) => i.label))], toast: state.toast }));
  if (hintedA.length === 0 || !state.toast || !PHOTO_NAMES.some((name) => state.toast.includes(name)) || FRUIT_NAMES.some((name) => state.toast.includes(name))) {
    throw new Error('Hint on photo tile board did not use a photo look name');
  }
  await a.page.screenshot({ path: path.join(OUT, 'tiles-board-1-1.png') });

  // Follow the hinted triple, then pick one extra tile so the tray visibly shows a photo tile.
  const hintUids = hintedA.map((item) => item.uid);
  for (const uid of hintUids) {
    await a.page.locator(`.board-item[data-uid="${uid}"]`).focus();
    await a.page.keyboard.press('Enter');
    await a.page.waitForTimeout(140);
  }
  state = await readBoard(a.page);
  const pick = state.board.find((item) => !item.blocked);
  await a.page.locator(`.board-item[data-uid="${pick.uid}"]`).focus();
  await a.page.keyboard.press('Enter');
  await a.page.waitForTimeout(380);
  state = await readBoard(a.page);
  log('TRAY_TILE', JSON.stringify({ tray: state.tray, tileSrc: state.tray.every((t) => t.src.endsWith(`/assets/tiles/${t.type}.webp`)) }));
  if (state.tray.length !== 1 || !state.tray[0].src.includes('/assets/tiles/')) throw new Error('Tray did not receive photo tile art');
  await a.page.screenshot({ path: path.join(OUT, 'tiles-board-1-1-tray.png') });
  await a.context.close();

  // ── B. Full Panpan save: orchard 1-2 uses all 12; veggie stays 3D ───────
  const b = await makePage(fullSeed('panpan'));
  await openLevel(b.page, '1-2');
  state = await readBoard(b.page);
  const typesB = [...new Set(state.board.map((item) => item.type))].sort();
  log('STAGE_1_2', JSON.stringify({
    level: state.level,
    items: state.board.length,
    uniqueTypes: typesB.length,
    tileSrc: state.board.every((item) => item.src.endsWith(`/assets/tiles/${item.type}.webp`)),
    loaded: state.board.every((item) => item.loaded),
  }));
  if (state.level !== '1-2' || state.board.length !== 36 || typesB.length !== 12 || !state.board.every((item) => item.src.endsWith(`/assets/tiles/${item.type}.webp`) && item.loaded)) {
    throw new Error('1-2 orchard board did not show all 12 photo tiles');
  }
  await b.page.locator('[data-testid="prop-hint"]').click();
  await b.page.waitForTimeout(360);
  state = await readBoard(b.page);
  log('STAGE_1_2_HINT', JSON.stringify({ toast: state.toast, labels: [...new Set(state.board.filter((i) => i.hinted).map((i) => i.label))] }));
  if (!state.toast || !PHOTO_NAMES.some((name) => state.toast.includes(name))) throw new Error('1-2 hint toast missing photo name');
  await b.page.screenshot({ path: path.join(OUT, 'tiles-board-1-2.png') });

  await b.page.goto(BASE, { waitUntil: 'networkidle' });
  await b.page.evaluate(() => document.fonts.ready);
  await b.page.waitForTimeout(400);
  await openLevel(b.page, '2-1');
  state = await readBoard(b.page);
  log('STAGE_2_1', JSON.stringify({
    level: state.level,
    items: state.board.length,
    usesOriginalItems: state.board.every((item) => item.src.includes('/assets/items/') && item.src.endsWith(`/assets/items/${item.type}.png`)),
    usesTiles: state.board.some((item) => item.src.includes('/assets/tiles/')),
  }));
  if (state.level !== '2-1' || state.board.length !== 27 || !state.board.every((item) => item.src.includes('/assets/items/') && !item.src.includes('/assets/tiles/'))) {
    throw new Error('Veggie scene should keep original 3D ingredient tiles');
  }
  await b.page.screenshot({ path: path.join(OUT, 'tiles-board-2-1-veggie.png') });
  await b.context.close();

  // ── C. Classic goose pack restores the original 3D fruit tiles ───────────
  const c = await makePage(fullSeed('classic'));
  const classicHero = await c.page.evaluate(() => ({
    plate: [...document.querySelectorAll('.hero-plate-inner img')].map((img) => img.getAttribute('src')),
    floats: [...document.querySelectorAll('.hero-float img')].map((img) => img.getAttribute('src')),
  }));
  log('CLASSIC_HERO_ART', JSON.stringify({ allOriginal: [...classicHero.plate, ...classicHero.floats].every((src) => src.includes('/assets/items/')), plate: classicHero.plate.length }));
  if (![...classicHero.plate, ...classicHero.floats].every((src) => src.includes('/assets/items/'))) throw new Error('Classic pack home should use original 3D fruit art');
  await openLevel(c.page, '1-1');
  state = await readBoard(c.page);
  log('CLASSIC_STAGE_1_1', JSON.stringify({
    items: state.board.length,
    allOriginal: state.board.every((item) => item.src.includes('/assets/items/') && item.src.endsWith(`/assets/items/${item.type}.png`)),
    usesTiles: state.board.some((item) => item.src.includes('/assets/tiles/')),
    sampleLabel: state.board.find((item) => item.type === 'red_apple')?.label,
  }));
  if (state.board.length !== 27 || !state.board.every((item) => item.src.includes('/assets/items/') && item.src.endsWith(`/assets/items/${item.type}.png`))) {
    throw new Error('Classic pack did not restore original orchard fruit tiles');
  }
  if (!state.board.find((item) => item.type === 'red_apple')?.label?.startsWith('红苹果')) throw new Error('Classic orchard aria label should be 红苹果');
  await c.page.locator('[data-testid="prop-hint"]').click();
  await c.page.waitForTimeout(360);
  state = await readBoard(c.page);
  log('CLASSIC_HINT', JSON.stringify({ toast: state.toast }));
  if (!state.toast || !FRUIT_NAMES.some((name) => state.toast.includes(name))) throw new Error('Classic hint toast should use fruit names');
  await c.page.screenshot({ path: path.join(OUT, 'tiles-board-1-1-classic.png') });
  await c.context.close();

  log('ERRORS', JSON.stringify(errors));
  if (errors.length) process.exitCode = 1;
} catch (err) {
  console.error('TILES_E2E_FAILED', err);
  console.error('ERRORS', JSON.stringify(errors));
  process.exitCode = 1;
} finally {
  await browser.close();
}
