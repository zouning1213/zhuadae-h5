import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const BASE = process.env.APP_URL || 'http://127.0.0.1:5173/';
const OUT = path.resolve('shots');
fs.mkdirSync(OUT, { recursive: true });

const allLevelIds = [
  '1-1', '1-2', '2-1', '2-2', '3-1', '3-2', '4-1', '4-2', '5-1', '5-2', '6-1', '6-2',
];
const completed = Object.fromEntries(
  allLevelIds.map((id) => [id, { cleared: true, stars: 1, bestScore: 1000, bestTimeLeft: 10, plays: 1 }]),
);
const seededProgress = {
  version: 1,
  completed,
  totalCaught: 12,
  sound: true,
  music: true,
  haptics: true,
  reduceMotion: false,
  province: '广东',
  tutorialSeen: true,
  lastPlayed: '6-2',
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
await context.addInitScript((seed) => {
  localStorage.setItem('zhuadae_h5_progress_v1', JSON.stringify(seed));
}, seededProgress);
const page = await context.newPage();
const errors = [];
page.on('pageerror', (err) => errors.push(`pageerror: ${err.message}`));
page.on('console', (msg) => {
  if (msg.type() === 'error') errors.push(`console: ${msg.text()}`);
});
const log = (...args) => console.log(...args);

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
      holdingBar: Boolean(document.querySelector('.holding-bar')),
      props: {
        remove: num('[data-testid="prop-remove"] em'),
        complete: num('[data-testid="prop-complete"] em'),
        shuffle: num('[data-testid="prop-shuffle"] em'),
      },
      timer: text('.game-timer span'),
      toast: text('.game-toast'),
      hintCount: document.querySelectorAll('.board-item.is-hint').length,
      loseModal: Boolean(document.querySelector('.lose-overlay')),
      winModal: Boolean(document.querySelector('.win-overlay')),
      pauseModal: Boolean(document.querySelector('.pause-overlay')),
      reviveBtn: Boolean(document.querySelector('.btn-revive')),
      reviveUsedNote: text('.revive-used-note'),
      settingsOverlay: Boolean(document.querySelector('.settings-card')),
      helpOverlay: Boolean(document.querySelector('.help-overlay')),
      tutorialModal: Boolean(document.querySelector('.help-overlay.is-tutorial')),
      sheetKicker: text('.sheet-kicker'),
    };
  });
}

const count = (items) => {
  const m = new Map();
  for (const i of items) m.set(i.type, (m.get(i.type) ?? 0) + 1);
  return m;
};

async function pickKeyboard(uid) {
  await page.locator(`.board-item[data-uid="${uid}"]`).focus();
  await page.keyboard.press('Enter');
  await page.waitForTimeout(140);
}

async function forceLose() {
  let stats = { tosses: 0, picks: 0 };
  for (let step = 0; step < 80; step += 1) {
    const state = await readState();
    if (!state || state.status !== 'playing') return [state, stats];
    if (state.tray.length === 7 || state.loseModal) return [state, stats];
    const tray = count(state.tray);
    const available = state.board.filter((i) => !i.blocked);
    const zero = available.filter((i) => (tray.get(i.type) ?? 0) === 0);
    const one = available.filter((i) => (tray.get(i.type) ?? 0) === 1);
    const pool = zero.length ? zero : one;
    if (pool.length) {
      pool.sort((a, b) => b.z - a.z);
      await pickKeyboard(pool[0].uid);
      stats.picks += 1;
    } else {
      await page.locator('[data-testid="toss-button"]').click();
      await page.waitForTimeout(760);
      stats.tosses += 1;
    }
  }
  throw new Error('forceLose did not finish');
}

async function startLevel(id) {
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  await page.locator('.home-dock button', { hasText: '关卡' }).click();
  await page.waitForTimeout(300);
  await page.locator(`[data-level="${id}"]`).click();
  await page.waitForTimeout(650);
  const st = await readState();
  if (!st || st.level !== id) throw new Error(`Failed to start ${id}`);
  if (st.tutorialModal) {
    await page.locator('.help-cta').click();
    await page.waitForTimeout(350);
  }
}

try {
  // ── Flow 1: lose, revive, lose again, retry ─────────────────────────────
  await startLevel('1-2');
  await page.waitForTimeout(380);
  let [lost, loseStats] = await forceLose();
  log('LOSE_1', JSON.stringify({ status: lost.status, loseModal: lost.loseModal, tray: lost.tray.length, reviveBtn: lost.reviveBtn, stats: loseStats }));
  if (lost.status !== 'lost' || !lost.loseModal || !lost.reviveBtn) throw new Error('Expected first loss with revive available');
  await page.waitForTimeout(350);
  await page.screenshot({ path: path.join(OUT, 'flow-01-lose.png') });

  const timerBefore = Number(lost.timer.split(':')[0]) * 60 + Number(lost.timer.split(':')[1]);
  await page.locator('.btn-revive').click();
  await page.waitForTimeout(520);
  let revived = await readState();
  const timerAfter = Number(revived.timer.split(':')[0]) * 60 + Number(revived.timer.split(':')[1]);
  log('REVIVED', JSON.stringify({ status: revived.status, loseModal: revived.loseModal, tray: revived.tray.map((t) => t.type), holding: revived.holding.map((t) => t.type), holdingBar: revived.holdingBar, timerBefore, timerAfter }));
  if (revived.status !== 'playing' || revived.loseModal || revived.tray.length !== 4 || revived.holding.length !== 3) {
    throw new Error('Revive did not restore the game as expected');
  }
  if (timerAfter < timerBefore) throw new Error('Revive did not add time');
  await page.screenshot({ path: path.join(OUT, 'flow-02-revived.png') });

  const [lost2] = await forceLose();
  await page.waitForTimeout(380);
  const lose2 = await readState();
  log('LOSE_2', JSON.stringify({ status: lose2.status, loseModal: lose2.loseModal, reviveBtn: lose2.reviveBtn, note: lose2.reviveUsedNote }));
  if (lose2.status !== 'lost' || lose2.reviveBtn || !lose2.reviveUsedNote) throw new Error('Second loss should not offer revive');
  await page.screenshot({ path: path.join(OUT, 'flow-03-lose-used.png') });
  await page.locator('.lose-retry-primary').click();
  await page.waitForTimeout(600);
  const retried = await readState();
  log('RETRY', JSON.stringify({ status: retried.status, tray: retried.tray.length, holding: retried.holding.length, props: retried.props }));
  if (retried.status !== 'playing' || retried.tray.length !== 0 || retried.holding.length !== 0) throw new Error('Retry did not reset the level');

  // ── Flow 2: touch tap, remove & return, shuffle, toss, hint ─────────────
  const top = [...retried.board].filter((i) => !i.blocked).sort((a, b) => b.z - a.z)[0];
  const box = await page.locator(`.board-item[data-uid="${top.uid}"]`).boundingBox();
  await page.touchscreen.tap(box.x + box.width / 2, box.y + box.height / 2);
  await page.waitForTimeout(450);
  const afterTap = await readState();
  log('TOUCH_TAP', JSON.stringify({ tray: afterTap.tray, picked: top.type }));
  if (afterTap.tray.length !== 1 || afterTap.tray[0].type !== top.type) throw new Error('Touch tap did not pick the item');

  // Add two more distinct, non-triple items.
  let safety = 0;
  while (safety < 12) {
    safety += 1;
    const s = await readState();
    const tray = count(s.tray);
    const candidates = s.board.filter((i) => !i.blocked && (tray.get(i.type) ?? 0) === 0);
    if (candidates.length && s.tray.length < 3) {
      candidates.sort((a, b) => b.z - a.z);
      await pickKeyboard(candidates[0].uid);
    } else if (s.tray.length < 3) {
      const avail = s.board.filter((i) => !i.blocked && (tray.get(i.type) ?? 0) < 2);
      if (avail.length) await pickKeyboard(avail[0].uid);
    }
    if ((await readState()).tray.length >= 3) break;
  }
  const beforeRemove = await readState();
  await page.locator('[data-testid="prop-remove"]').click();
  await page.waitForTimeout(420);
  const afterRemove = await readState();
  log('REMOVE', JSON.stringify({ trayBefore: beforeRemove.tray.length, trayAfter: afterRemove.tray.length, holding: afterRemove.holding.map((h) => h.type), props: afterRemove.props, toast: afterRemove.toast }));
  if (afterRemove.holding.length !== 3 || afterRemove.tray.length !== beforeRemove.tray.length - 3 || afterRemove.props.remove !== 1) {
    throw new Error('Remove prop failed');
  }
  await page.screenshot({ path: path.join(OUT, 'flow-04-holding.png') });
  const firstHeld = afterRemove.holding[0];
  await page.locator(`.holding-item[data-uid="${firstHeld.uid}"]`).click();
  await page.waitForTimeout(260);
  const afterReturn = await readState();
  log('RETURN_HOLD', JSON.stringify({ tray: afterReturn.tray.length, holding: afterReturn.holding.length }));
  if (afterReturn.tray.length !== 1 || afterReturn.holding.length !== 2) throw new Error('Returning a held item failed');

  const beforeShuffle = await readState();
  const mapBefore = Object.fromEntries(beforeShuffle.board.map((i) => [i.uid, i.type]));
  const typeBagBefore = beforeShuffle.board.map((i) => i.type).sort();
  await page.locator('[data-testid="prop-shuffle"]').click();
  await page.waitForTimeout(170);
  await page.screenshot({ path: path.join(OUT, 'flow-05-shuffling.png') });
  await page.waitForTimeout(650);
  const afterShuffle = await readState();
  const mapAfter = Object.fromEntries(afterShuffle.board.map((i) => [i.uid, i.type]));
  const typeBagAfter = afterShuffle.board.map((i) => i.type).sort();
  const changed = Object.keys(mapBefore).some((uid) => mapAfter[uid] !== mapBefore[uid]);
  log('SHUFFLE', JSON.stringify({ changed, bagEqual: JSON.stringify(typeBagBefore) === JSON.stringify(typeBagAfter), props: afterShuffle.props, toast: afterShuffle.toast }));
  if (!changed || JSON.stringify(typeBagBefore) !== JSON.stringify(typeBagAfter) || afterShuffle.props.shuffle !== 1) {
    throw new Error('Shuffle prop failed');
  }

  await page.locator('[data-testid="toss-button"]').click();
  await page.waitForTimeout(280);
  await page.screenshot({ path: path.join(OUT, 'flow-06-tossing.png') });
  await page.waitForTimeout(620);
  const afterToss = await readState();
  log('TOSS', JSON.stringify({ status: afterToss.status, boardCount: afterToss.board.length, blocked: afterToss.board.filter((b) => b.blocked).length, unblocked: afterToss.board.filter((b) => !b.blocked).length }));
  if (afterToss.status !== 'playing' || afterToss.board.length !== afterShuffle.board.length) throw new Error('Toss broke the board');

  await page.locator('[data-testid="prop-hint"]').click();
  await page.waitForTimeout(300);
  const hint = await readState();
  log('HINT_AFTER_TOSS', JSON.stringify({ count: hint.hintCount, toast: hint.toast }));
  if (hint.hintCount === 0) await page.screenshot({ path: path.join(OUT, 'flow-07-hint-none.png') });

  // ── Flow 3: pause modal, settings & help overlays stack correctly ───────
  await page.locator('.game-pause-btn').click();
  await page.waitForTimeout(320);
  let s = await readState();
  if (!s.pauseModal) throw new Error('Pause modal did not open');
  await page.locator('.pause-tool', { hasText: '设置' }).click();
  await page.waitForTimeout(420);
  s = await readState();
  log('PAUSE_SETTINGS', JSON.stringify({ settings: s.settingsOverlay, kicker: s.sheetKicker }));
  if (!s.settingsOverlay) throw new Error('Settings overlay did not open from pause');
  await page.locator('.sheet-close').click();
  await page.waitForTimeout(300);
  s = await readState();
  if (!s.pauseModal || s.settingsOverlay) throw new Error('Pause modal should remain after closing settings');
  await page.locator('.pause-tool', { hasText: '玩法说明' }).click();
  await page.waitForTimeout(420);
  s = await readState();
  log('PAUSE_HELP', JSON.stringify({ help: s.helpOverlay, kicker: s.sheetKicker }));
  if (!s.helpOverlay) throw new Error('Help overlay did not open from pause');
  await page.locator('.help-cta').click();
  await page.waitForTimeout(300);
  s = await readState();
  if (!s.pauseModal || s.helpOverlay) throw new Error('Pause modal should remain after closing help');
  await page.locator('.pause-resume').click();
  await page.waitForTimeout(350);
  s = await readState();
  if (s.pauseModal || s.status !== 'playing') throw new Error('Resume from pause failed');

  // ── Flow 4: settings toggles, reduce motion & reset progress ────────────
  await page.locator('.game-pause-btn').click();
  await page.waitForTimeout(300);
  await page.locator('.pause-links button', { hasText: '返回大厅' }).click();
  await page.waitForTimeout(500);
  if (!(await page.locator('.home-screen').count())) throw new Error('Did not return to home');

  await page.locator('.topbar-actions button[aria-label="设置"]').click();
  await page.waitForTimeout(400);
  // Toggle reduced motion, music off, province change.
  await page.locator('.toggle[aria-label="减少动态效果"]').click();
  await page.locator('.toggle[aria-label="背景音乐"]').click();
  await page.locator('.province-row select').selectOption('四川');
  await page.waitForTimeout(250);
  const prefs = await page.evaluate(() => JSON.parse(localStorage.getItem('zhuadae_h5_progress_v1')));
  log('PREFS', JSON.stringify({ reduceMotion: prefs.reduceMotion, music: prefs.music, province: prefs.province }));
  if (!prefs.reduceMotion || prefs.music || prefs.province !== '四川') throw new Error('Settings did not persist');
  await page.screenshot({ path: path.join(OUT, 'flow-08-settings-toggled.png') });

  // Reset with custom confirmation.
  await page.locator('.setting-link-danger').click();
  await page.waitForTimeout(200);
  await page.screenshot({ path: path.join(OUT, 'flow-09-reset-confirm.png') });
  await page.locator('.reset-actions .btn-danger').click();
  await page.waitForTimeout(500);
  const resetState = await page.evaluate(() => JSON.parse(localStorage.getItem('zhuadae_h5_progress_v1')));
  const homeStats = await page.locator('.home-stats').textContent();
  log('RESET', JSON.stringify({ completed: Object.keys(resetState.completed).length, totalCaught: resetState.totalCaught, province: resetState.province, reduceMotion: resetState.reduceMotion, sound: resetState.sound, homeStats: homeStats?.replace(/\s+/g, ' ') }));
  if (Object.keys(resetState.completed).length !== 0 || resetState.totalCaught !== 0 || resetState.province !== '四川' || !resetState.reduceMotion) {
    throw new Error('Reset progress behavior was wrong');
  }
  await page.screenshot({ path: path.join(OUT, 'flow-10-home-reset.png') });

  // After reset the tutorial should return on 1-1 and locked stages show as locked.
  await page.locator('.home-dock button', { hasText: '关卡' }).click();
  await page.waitForTimeout(350);
  const lockedCount = await page.locator('.stage-pill:disabled').count();
  log('LEVELS_LOCKED_AFTER_RESET', lockedCount);
  await page.screenshot({ path: path.join(OUT, 'flow-11-levels-after-reset.png') });
  await page.locator('[data-level="1-1"]').click();
  await page.waitForTimeout(550);
  const tut = await readState();
  log('TUTORIAL_RETURNS', JSON.stringify({ tutorial: tut.tutorialModal, timer: tut.timer, kicker: tut.sheetKicker }));
  if (!tut.tutorialModal) throw new Error('Tutorial did not return after reset');

  log('ERRORS', JSON.stringify(errors, null, 2));
  if (errors.length) process.exitCode = 1;
} catch (err) {
  console.error('FLOW_FAILED', err);
  await page.screenshot({ path: path.join(OUT, 'flow-failure.png') }).catch(() => undefined);
  console.error('STATE', JSON.stringify(await readState().catch(() => null), null, 2));
  console.error('ERRORS', JSON.stringify(errors, null, 2));
  process.exitCode = 1;
} finally {
  await browser.close();
}
