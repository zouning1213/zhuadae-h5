import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const BASE = process.env.APP_URL || 'http://127.0.0.1:5173/';
const OUT = path.resolve('shots');
fs.mkdirSync(OUT, { recursive: true });
const STORE_KEY = 'zhuadae_h5_progress_v1';
const ids = ['1-1', '1-2', '2-1', '2-2', '3-1', '3-2', '4-1', '4-2', '5-1', '5-2', '6-1', '6-2'];
const completed = Object.fromEntries(ids.map((id) => [id, { cleared: true, stars: 3, bestScore: 5200, bestTimeLeft: 200, plays: 1 }]));
const fullSeed = {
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
  skinPack: 'panpan',
  activeSkinId: 'snow',
};

// Read dish names from the real item catalogue so this test cannot drift from the app.
const itemsSource = fs.readFileSync(path.resolve('src/game/items.ts'), 'utf8');
const ITEM_ROWS = [...itemsSource.matchAll(/^\s+([a-z_]+): \{ id: '\1', name: '([^']+)', short: '([^']+)', scale:/gm)];
const DISH_NAMES = Object.fromEntries(ITEM_ROWS.map((m) => [m[1], m[2]]));
const SHORT_NAMES = Object.fromEntries(ITEM_ROWS.map((m) => [m[1], m[3]]));
const OLD_FRUIT = ['红苹果', '香蕉', '草莓', '砂糖橘', '葡萄', '水蜜桃', '西瓜', '菠萝', '芒果', '柠檬', '猕猴桃', '樱桃', '胡萝卜', '西兰花'];
if (Object.keys(DISH_NAMES).length !== 68) throw new Error(`Could not read 68 dish names from items.ts (got ${Object.keys(DISH_NAMES).length})`);

const browser = await chromium.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
  headless: true,
  args: ['--autoplay-policy=no-user-gesture-required'],
});
const errors = [];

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
  await page.waitForTimeout(420);
  return { context, page };
}

async function openLevel(page, levelId) {
  await page.locator('.home-dock button', { hasText: '关卡' }).click();
  await page.waitForTimeout(300);
  await page.locator(`[data-level="${levelId}"]`).click();
  await page.waitForTimeout(600);
  if (await page.locator('.help-overlay.is-tutorial .help-cta').count()) {
    await page.locator('.help-cta').click();
    await page.waitForTimeout(450);
  }
}

async function readBoard(page) {
  return page.evaluate(() => ({
    level: document.querySelector('.game-screen')?.dataset.level,
    board: [...document.querySelectorAll('.board-item')].map((el) => {
      const img = el.querySelector('img');
      return {
        uid: el.dataset.uid,
        type: el.dataset.type,
        blocked: el.dataset.blocked === 'true',
        src: img?.getAttribute('src') ?? '',
        loaded: Boolean(img?.complete && img.naturalWidth > 0),
        label: el.getAttribute('aria-label') ?? '',
        tag: el.querySelector('.board-item-tag')?.textContent?.trim() ?? '',
        tagVisible: (() => {
          const tag = el.querySelector('.board-item-tag');
          if (!tag) return false;
          const style = getComputedStyle(tag);
          return style.visibility !== 'hidden' && Number.parseFloat(style.opacity || '1') > 0.5;
        })(),
      };
    }),
    trayTags: [...document.querySelectorAll('.tray-item')].map((el) => ({
      type: el.dataset.type,
      tag: el.querySelector('.tray-tag')?.textContent?.trim() ?? '',
      imgVisible: Boolean(el.querySelector('img')?.complete && el.querySelector('img').naturalWidth > 0),
    })),
    toast: document.querySelector('.game-toast')?.textContent?.trim() ?? null,
  }));
}

try {
  // Fresh account: all hero artwork is themed, then 1-1 board + hint + tray.
  const fresh = await makePage(null);
  const hero = await fresh.page.evaluate(() => ({
    plate: [...document.querySelectorAll('.hero-plate-inner img')].map((img) => img.getAttribute('src')),
    floats: [...document.querySelectorAll('.hero-float img')].map((img) => img.getAttribute('src')),
    loaded: [...document.querySelectorAll('.home-stage img')].every((img) => img.complete && img.naturalWidth > 0),
  }));
  console.log('HERO_THEME', JSON.stringify({ plate: hero.plate.length, floats: hero.floats.length, allTheme: [...hero.plate, ...hero.floats].every((src) => src.includes('/assets/bbq/') && src.endsWith('.svg')), loaded: hero.loaded }));
  if (hero.plate.length !== 11 || hero.floats.length !== 2 || ![...hero.plate, ...hero.floats].every((src) => src.includes('/assets/bbq/') && src.endsWith('.svg')) || !hero.loaded) {
    throw new Error('Fresh home hero art did not use the themed SVG dish artwork');
  }
  await fresh.page.screenshot({ path: path.join(OUT, 'dishes-home-fresh.png') });
  await fresh.page.locator('.btn-play').click();
  await fresh.page.waitForTimeout(550);
  await fresh.page.locator('.help-cta').click();
  await fresh.page.waitForTimeout(600);
  let state = await readBoard(fresh.page);
  const types = [...new Set(state.board.map((item) => item.type))].sort();
  console.log('STAGE_1_1', JSON.stringify({
    items: state.board.length,
    types: types.length,
    allSvg: state.board.every((item) => item.src.includes('/assets/bbq/') && item.src.endsWith(`/assets/bbq/${item.type}.svg`)),
    loaded: state.board.every((item) => item.loaded),
    allTagged: state.board.every((item) => item.tag === SHORT_NAMES[item.type] && item.tag.length >= 2 && item.tag.length <= 4),
    visibleTagsOnlyOnTop: state.board.every((item) => item.tagVisible === !item.blocked),
    sampleLabel: state.board.find((item) => item.type === 'red_apple')?.label,
  }));
  if (state.level !== '1-1' || state.board.length !== 27 || types.length !== 9) throw new Error('1-1 did not have 27 tiles / 9 unique dishes');
  if (!state.board.every((item) => item.src.includes('/assets/bbq/') && item.src.endsWith(`/assets/bbq/${item.type}.svg`) && item.loaded)) throw new Error('1-1 board is not fully using original dish SVG art');
  if (!state.board.every((item) => item.tagVisible === !item.blocked)) throw new Error('Dish labels should be shown only on selectable top tiles');
  for (const item of state.board) {
    if (!item.label.startsWith(DISH_NAMES[item.type])) throw new Error(`Aria label mismatch for ${item.type}: ${item.label}`);
    if (item.tag !== SHORT_NAMES[item.type]) throw new Error(`Board tag mismatch for ${item.type}: ${item.tag}`);
  }
  await fresh.page.locator('[data-testid="prop-hint"]').click();
  await fresh.page.waitForTimeout(330);
  state = await readBoard(fresh.page);
  console.log('STAGE_1_1_HINT', JSON.stringify({ toast: state.toast }));
  if (!state.toast || !Object.values(DISH_NAMES).some((name) => state.toast.includes(name)) || OLD_FRUIT.some((name) => state.toast.includes(name))) {
    throw new Error('Hint toast did not use the new dish names');
  }
  await fresh.page.screenshot({ path: path.join(OUT, 'dishes-board-1-1.png') });
  // Pick a non-hinted tile to see the themed image in the tray as well.
  const pick = state.board.find((item) => !item.label.includes('被压住了'));
  if (pick) {
    await fresh.page.locator(`.board-item[data-uid="${pick.uid}"]`).focus();
    await fresh.page.keyboard.press('Enter');
    await fresh.page.waitForTimeout(330);
    state = await readBoard(fresh.page);
    const tray = await fresh.page.evaluate(() => [...document.querySelectorAll('.tray-item')].map((el) => ({
      type: el.dataset.type,
      src: el.querySelector('img')?.getAttribute('src') ?? '',
      tag: el.querySelector('.tray-tag')?.textContent?.trim() ?? '',
      tagVisible: (() => {
        const tag = el.querySelector('.tray-tag');
        if (!tag) return false;
        const box = tag.getBoundingClientRect();
        return box.width > 8 && box.height > 7;
      })(),
      imgVisible: Boolean(el.querySelector('img')?.complete && el.querySelector('img').naturalWidth > 0),
    })));
    console.log('TRAY_ART', JSON.stringify({ count: tray.length, allTheme: tray.every((t) => t.src.includes('/assets/bbq/') && t.src.endsWith('.svg') && t.imgVisible), allTagged: tray.every((t) => t.tag === SHORT_NAMES[t.type] && t.tagVisible), tags: tray.map((t) => t.tag) }));
    if (!tray.length || !tray.every((t) => t.src.includes('/assets/bbq/') && t.src.endsWith('.svg') && t.imgVisible)) throw new Error('Tray did not render themed dish art');
    if (!tray.every((t) => t.tag === SHORT_NAMES[t.type] && t.tagVisible)) throw new Error('Tray dish labels are missing or not visible');
    await fresh.page.screenshot({ path: path.join(OUT, 'dishes-board-1-1-tray.png') });
  }
  await fresh.context.close();

  // Full save: every theme's stage-2 board (12 dishes, 36 tiles) uses the new art + names.
  const full = await makePage(fullSeed);
  for (const levelId of ['1-2', '2-2', '3-2', '4-2', '5-2', '6-2']) {
    await full.page.goto(BASE, { waitUntil: 'networkidle' });
    await full.page.waitForTimeout(300);
    await openLevel(full.page, levelId);
    state = await readBoard(full.page);
    const uniq = [...new Set(state.board.map((item) => item.type))];
    const ok = state.level === levelId && state.board.length === 36 && uniq.length === 12 &&
      state.board.every((item) => item.src.includes('/assets/bbq/') && item.src.endsWith(`/assets/bbq/${item.type}.svg`) && item.loaded &&
        item.label.startsWith(DISH_NAMES[item.type]) && item.tag === SHORT_NAMES[item.type] && item.tagVisible === !item.blocked);
    console.log('THEME_BOARD', JSON.stringify({ level: levelId, items: state.board.length, unique: uniq.length, name: DISH_NAMES[uniq[0]], ok }));
    if (!ok) throw new Error(`Level ${levelId} board is not fully themed or has wrong labels`);
    if (levelId === '6-2') await full.page.screenshot({ path: path.join(OUT, 'dishes-board-6-2.png') });
    await full.page.locator('[data-testid="prop-hint"]').click();
    await full.page.waitForTimeout(300);
    state = await readBoard(full.page);
    console.log('THEME_HINT', JSON.stringify({ level: levelId, toast: state.toast }));
    if (!state.toast || !Object.values(DISH_NAMES).some((name) => state.toast.includes(name))) throw new Error(`Level ${levelId} hint toast missing dish name`);
  }
  // Reproduce the "the tray all looks like the same prawn" complaint: collect five
  // different big-prawn-family dishes into the tray and check every slot's label.
  await full.page.goto(BASE, { waitUntil: 'networkidle' });
  await full.page.waitForTimeout(300);
  await openLevel(full.page, '1-2');
  const preferred = ['lemon', 'peach', 'cherries', 'mango', 'pineapple', 'banana'];
  const taken = [];
  for (let step = 0; step < 8; step += 1) {
    state = await readBoard(full.page);
    const free = state.board.filter((item) => !item.blocked && !taken.includes(item.type));
    if (free.length === 0) break;
    const next = preferred.map((type) => free.find((item) => item.type === type)).find(Boolean) ?? free[0];
    taken.push(next.type);
    await full.page.locator(`.board-item[data-uid="${next.uid}"]`).focus();
    await full.page.keyboard.press('Enter');
    await full.page.waitForTimeout(380);
    if (taken.length >= 5) break;
  }
  state = await readBoard(full.page);
  const trayTags = state.trayTags.map((t) => t.tag);
  console.log('LABELLED_TRAY', JSON.stringify({ picked: taken, tags: trayTags }));
  if (state.trayTags.length !== 5 || new Set(trayTags).size !== 5) throw new Error(`Expected five distinct labelled dishes in tray, got ${JSON.stringify(trayTags)}`);
  if (!state.trayTags.every((t) => t.imgVisible && t.tag === SHORT_NAMES[t.type])) throw new Error('Tray dish labels do not match the items');
  await full.page.waitForTimeout(350);
  await full.page.screenshot({ path: path.join(OUT, 'labels-tray-prawn.png') });
  // Level select previews should also show dish art for all six chapters.
  await full.page.goto(BASE, { waitUntil: 'networkidle' });
  await full.page.waitForTimeout(300);
  await full.page.locator('.home-dock button', { hasText: '关卡' }).click();
  await full.page.waitForTimeout(400);
  const sceneArts = await full.page.evaluate(() => [...document.querySelectorAll('.scene-art-a, .scene-art-b, .scene-art-c')].map((img) => img.getAttribute('src')));
  console.log('LEVEL_SELECT_ART', JSON.stringify({ count: sceneArts.length, allTheme: sceneArts.every((src) => src.includes('/assets/bbq/') && src.endsWith('.svg')) }));
  if (sceneArts.length !== 18 || !sceneArts.every((src) => src.includes('/assets/bbq/') && src.endsWith('.svg'))) throw new Error('Level select scene art is not fully themed');
  await full.page.screenshot({ path: path.join(OUT, 'dishes-levels.png') });
  await full.context.close();

  console.log('ERRORS', JSON.stringify(errors));
  if (errors.length) process.exitCode = 1;
} catch (err) {
  console.error('DISHES_E2E_FAILED', err);
  console.error('ERRORS', JSON.stringify(errors));
  process.exitCode = 1;
} finally {
  await browser.close();
}
