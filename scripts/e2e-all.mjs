import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const BASE = process.env.APP_URL || 'http://127.0.0.1:5173/';
const OUT = path.resolve('shots');
fs.mkdirSync(OUT, { recursive: true });
const LEVEL_IDS = ['1-1', '1-2', '2-1', '2-2', '3-1', '3-2', '4-1', '4-2', '5-1', '5-2', '6-1', '6-2'];

// Seed a fresh 0-star record for every level so all stages can be entered.
const seedCompleted = Object.fromEntries(
  LEVEL_IDS.map((id) => [id, { cleared: true, stars: 0, bestScore: 0, bestTimeLeft: 0, plays: 0 }]),
);
const seeded = {
  version: 1,
  completed: seedCompleted,
  totalCaught: 0,
  sound: false,
  music: false,
  haptics: false,
  reduceMotion: false,
  province: '广东',
  tutorialSeen: false,
  lastPlayed: null,
};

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
await context.addInitScript((s) => {
  if (!sessionStorage.getItem('seeded-once')) {
    localStorage.setItem('zhuadae_h5_progress_v1', JSON.stringify(s));
    sessionStorage.setItem('seeded-once', '1');
  }
}, seeded);
const page = await context.newPage();
const errors = [];
page.on('pageerror', (err) => errors.push(`pageerror: ${err.message}`));
page.on('console', (msg) => {
  if (msg.type() === 'error') errors.push(`console: ${msg.text()}`);
});

async function readState() {
  return page.evaluate(() => {
    const screen = document.querySelector('.game-screen');
    if (!screen) return null;
    const text = (sel) => document.querySelector(sel)?.textContent?.trim() ?? null;
    const num = (sel) => Number(document.querySelector(sel)?.textContent?.trim() ?? NaN);
    return {
      level: screen.dataset.level,
      status: screen.dataset.status,
      board: [...document.querySelectorAll('.board-item')].map((el) => ({
        uid: el.dataset.uid,
        type: el.dataset.type,
        blocked: el.dataset.blocked === 'true',
        z: Number(el.dataset.z),
      })),
      tray: [...document.querySelectorAll('.tray-item')].map((el) => ({ uid: el.dataset.uid, type: el.dataset.type })),
      holding: [...document.querySelectorAll('.holding-item')].map((el) => ({ uid: el.dataset.uid, type: el.dataset.type })),
      props: {
        remove: num('[data-testid="prop-remove"] em'),
        complete: num('[data-testid="prop-complete"] em'),
        shuffle: num('[data-testid="prop-shuffle"] em'),
      },
      timer: text('.game-timer span'),
      toast: text('.game-toast'),
      winModal: Boolean(document.querySelector('.win-overlay')),
      loseModal: Boolean(document.querySelector('.lose-overlay')),
      tutorialModal: Boolean(document.querySelector('.help-overlay.is-tutorial')),
      winText: text('.win-card'),
    };
  });
}

const count = (items) => {
  const result = new Map();
  for (const item of items) result.set(item.type, (result.get(item.type) ?? 0) + 1);
  return result;
};

function planFromBoard(state) {
  const trayCounts = count(state.tray);
  const free = 7 - state.tray.length;
  const grouped = new Map();
  for (const item of state.board.filter((i) => !i.blocked)) {
    const list = grouped.get(item.type) ?? [];
    list.push(item);
    grouped.set(item.type, list);
  }
  const candidates = [];
  for (const [type, items] of grouped.entries()) {
    const inTray = trayCounts.get(type) ?? 0;
    const needed = 3 - inTray;
    if (needed >= 1 && needed <= items.length && needed <= free) {
      items.sort((a, b) => b.z - a.z);
      candidates.push({ type, needed, inTray, uids: items.slice(0, needed).map((i) => i.uid) });
    }
  }
  candidates.sort((a, b) => a.needed - b.needed || b.inTray - a.inTray);
  return candidates[0] ?? null;
}

function planFromHolding(state) {
  const trayCounts = count(state.tray);
  const holdingCounts = count(state.holding);
  const free = 7 - state.tray.length;
  const candidates = [];
  for (const [type, heldCount] of holdingCounts.entries()) {
    const inTray = trayCounts.get(type) ?? 0;
    const total = inTray + heldCount;
    const needed = 3 - inTray;
    if (total >= 3 && needed >= 1 && needed <= heldCount && needed <= free + 2) {
      const uids = state.holding.filter((h) => h.type === type).slice(0, needed).map((h) => h.uid);
      candidates.push({ type, needed, inTray, uids });
    }
  }
  candidates.sort((a, b) => a.needed - b.needed);
  return candidates[0] ?? null;
}

async function pickByKeyboard(uid) {
  await page.locator(`.board-item[data-uid="${uid}"]`).focus();
  await page.keyboard.press('Enter');
  await page.waitForTimeout(95);
}

async function playLevel() {
  let steps = 0;
  let tossStreak = 0;
  while (steps < 360) {
    const state = await readState();
    if (!state) throw new Error('No game');
    if (state.status !== 'playing') return { state, steps };
    const boardPlan = planFromBoard(state);
    if (boardPlan) {
      for (const uid of boardPlan.uids) {
        await pickByKeyboard(uid);
      }
      steps += 1;
      tossStreak = 0;
      continue;
    }
    const holdPlan = planFromHolding(state);
    if (holdPlan) {
      for (const uid of holdPlan.uids) {
        await page.locator(`.holding-item[data-uid="${uid}"]`).click();
        await page.waitForTimeout(120);
      }
      steps += 1;
      tossStreak = 0;
      continue;
    }
    const free = 7 - state.tray.length;
    if (state.props.complete > 0 && free >= 1) {
      const before = JSON.stringify({ tray: state.tray, props: state.props });
      await page.locator('[data-testid="prop-complete"]').click();
      await page.waitForTimeout(300);
      const after = await readState();
      if (before !== JSON.stringify({ tray: after.tray, props: after.props })) {
        steps += 1;
        tossStreak = 0;
        continue;
      }
    }
    if ((state.tray.length >= 5 || free <= 2) && state.props.remove > 0 && state.holding.length < 3) {
      await page.locator('[data-testid="prop-remove"]').click();
      await page.waitForTimeout(250);
      steps += 1;
      tossStreak = 0;
      continue;
    }
    if (state.props.shuffle > 0 && (tossStreak >= 2 || state.tray.length >= 5)) {
      await page.locator('[data-testid="prop-shuffle"]').click();
      await page.waitForTimeout(420);
      steps += 1;
      tossStreak = 0;
      continue;
    }
    await page.locator('[data-testid="toss-button"]').click();
    await page.waitForTimeout(580);
    steps += 1;
    tossStreak += 1;
    const afterToss = await readState();
    if (afterToss.status !== 'playing') return { state: afterToss, steps };
    if (planFromBoard(afterToss) || planFromHolding(afterToss)) continue;

    // Setup move.
    const trayCounts = count(afterToss.tray);
    const avail = afterToss.board.filter((i) => !i.blocked);
    const availCounts = count(avail);
    const inTray = avail.filter((i) => (trayCounts.get(i.type) ?? 0) >= 1);
    let pool = inTray.length ? inTray : avail.filter((i) => (availCounts.get(i.type) ?? 0) >= 2);
    if (!pool.length) pool = avail;
    pool.sort((a, b) => {
      const ta = (trayCounts.get(a.type) ?? 0) * 10 + (availCounts.get(a.type) ?? 0);
      const tb = (trayCounts.get(b.type) ?? 0) * 10 + (availCounts.get(b.type) ?? 0);
      return tb - ta || b.z - a.z;
    });
    if (pool.length && afterToss.tray.length + 1 < 7) {
      await pickByKeyboard(pool[0].uid);
      tossStreak = 0;
    }
  }
  throw new Error('playLevel exceeded steps');
}

const results = [];
try {
  for (const levelId of LEVEL_IDS) {
    await page.goto(BASE, { waitUntil: 'domcontentloaded' });
    await page.waitForTimeout(400);
    await page.locator('.home-dock button', { hasText: '关卡' }).click();
    await page.waitForTimeout(300);
    const pill = page.locator(`[data-level="${levelId}"]`);
    const disabled = await pill.isDisabled();
    if (disabled) throw new Error(`Level ${levelId} is disabled in seeded state`);
    await pill.click();
    await page.waitForTimeout(620);
    let st = await readState();
    if (st.tutorialModal) {
      await page.locator('.help-cta').click();
      await page.waitForTimeout(350);
    }
    await page.waitForTimeout(350);
    await page.screenshot({ path: path.join(OUT, `theme-${levelId}.png`) });
    const start = await readState();
    const startInfo = {
      level: levelId,
      items: start.board.length,
      blocked: start.board.filter((i) => i.blocked).length,
      types: [...new Set(start.board.map((i) => i.type))].length,
      timer: start.timer,
    };
    const { state: finished, steps } = await playLevel();
    await page.waitForTimeout(500);
    if (finished.status !== 'won' || !finished.winModal) {
      await page.screenshot({ path: path.join(OUT, `theme-fail-${levelId}.png`) });
      throw new Error(`Level ${levelId} ended with ${finished.status}`);
    }
    await page.screenshot({ path: path.join(OUT, `theme-win-${levelId}.png`) });
    const summary = {
      ...startInfo,
      steps,
      won: finished.status === 'won',
      stars: (finished.winText?.match(/★/g) ?? []).length,
      caption: finished.winText?.slice(0, 100),
    };
    results.push(summary);
    console.log('LEVEL_PASS', JSON.stringify(summary));
  }
  console.log('ALL_LEVELS_PASSED', results.length);
  console.log('ERRORS', JSON.stringify(errors));
  if (errors.length) process.exitCode = 1;
} catch (err) {
  console.error('ALL_FAILED', err);
  console.error('STATE', JSON.stringify(await readState().catch(() => null)));
  console.error('ERRORS', JSON.stringify(errors));
  process.exitCode = 1;
} finally {
  await browser.close();
}
