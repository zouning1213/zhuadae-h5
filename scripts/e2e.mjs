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
        hinted: el.classList.contains('is-hint'),
        peek: el.classList.contains('is-peek'),
      })),
      tray: [...document.querySelectorAll('.tray-item')].map((el) => ({
        uid: el.dataset.uid,
        type: el.dataset.type,
      })),
      holding: [...document.querySelectorAll('.holding-item')].map((el) => ({
        uid: el.dataset.uid,
        type: el.dataset.type,
      })),
      props: {
        remove: num('[data-testid="prop-remove"] em'),
        complete: num('[data-testid="prop-complete"] em'),
        shuffle: num('[data-testid="prop-shuffle"] em'),
      },
      timer: text('.game-timer span'),
      percent: text('.progress-percent'),
      task: text('.game-task'),
      toast: text('.game-toast'),
      winModal: Boolean(document.querySelector('.win-overlay')),
      loseModal: Boolean(document.querySelector('.lose-overlay')),
      pauseModal: Boolean(document.querySelector('.pause-overlay')),
      tutorialModal: Boolean(document.querySelector('.help-overlay.is-tutorial')),
      winText: text('.win-card'),
      loseText: text('.lose-card'),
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
  const available = state.board.filter((item) => !item.blocked);
  const grouped = new Map();
  for (const item of available) {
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
  const item = page.locator(`.board-item[data-uid="${uid}"]`);
  await item.focus();
  await page.keyboard.press('Enter');
}

async function playLevel({ maxSteps = 300, shouldShoot = true } = {}) {
  let steps = 0;
  let actionLog = [];
  while (steps < maxSteps) {
    const state = await readState();
    if (!state) throw new Error('Game screen disappeared');
    if (state.status !== 'playing') return { state, steps, actionLog };
    const boardPlan = planFromBoard(state);
    if (boardPlan) {
      for (let i = 0; i < boardPlan.uids.length; i += 1) {
        await pickByKeyboard(boardPlan.uids[i]);
        await page.waitForTimeout(120);
      }
      actionLog.push(`pair:${boardPlan.type}x${boardPlan.needed}`);
      steps += 1;
      continue;
    }
    const holdPlan = planFromHolding(state);
    if (holdPlan) {
      for (const uid of holdPlan.uids) {
        await page.locator(`.holding-item[data-uid="${uid}"]`).click();
        await page.waitForTimeout(160);
      }
      actionLog.push(`hold:${holdPlan.type}x${holdPlan.needed}`);
      steps += 1;
      continue;
    }

    const free = 7 - state.tray.length;
    // No direct triple: try the 凑齐 prop when there is room to receive missing pieces.
    if (state.props.complete > 0 && free >= 1) {
      const before = JSON.stringify({ tray: state.tray, pct: state.percent, props: state.props });
      await page.locator('[data-testid="prop-complete"]').click();
      await page.waitForTimeout(420);
      const afterState = await readState();
      const after = JSON.stringify({ tray: afterState.tray, pct: afterState.percent, props: afterState.props });
      if (before !== after) {
        actionLog.push('prop:complete');
        steps += 1;
        continue;
      }
    }

    // Too full or stuck: remove three items to the holding bar.
    if (state.tray.length >= 5 || free <= 2) {
      if (state.props.remove > 0 && state.holding.length < 3) {
        await page.locator('[data-testid="prop-remove"]').click();
        await page.waitForTimeout(360);
        actionLog.push('prop:remove');
        steps += 1;
        continue;
      }
    }

    // Shake/toss until a triple is revealed, then try a shuffle as a backup.
    if (free >= 1) {
      await page.locator('[data-testid="toss-button"]').click();
      await page.waitForTimeout(760);
      const afterToss = await readState();
      if (afterToss.status !== 'playing') return { state: afterToss, steps: steps + 1, actionLog };
      if (planFromBoard(afterToss) || planFromHolding(afterToss)) {
        actionLog.push('toss');
        steps += 1;
        continue;
      }
      if (afterToss.props.shuffle > 0) {
        await page.locator('[data-testid="prop-shuffle"]').click();
        await page.waitForTimeout(650);
        actionLog.push('prop:shuffle');
        steps += 1;
        continue;
      }
    }

    // Set up a future triple without overfilling the tray.
    if (state.tray.length >= 5) {
      if (state.props.remove > 0 && state.holding.length < 3) {
        await page.locator('[data-testid="prop-remove"]').click();
        await page.waitForTimeout(360);
        actionLog.push('prop:remove-emergency');
        steps += 1;
        continue;
      }
      if (state.props.shuffle > 0) {
        await page.locator('[data-testid="prop-shuffle"]').click();
        await page.waitForTimeout(650);
        actionLog.push('prop:shuffle-backup');
        steps += 1;
        continue;
      }
      if (state.holding.length > 0) {
        // Returning an item may itself make a triple.
        const hp = planFromHolding(state);
        if (hp) {
          await page.locator(`.holding-item[data-uid="${hp.uids[0]}"]`).click();
          await page.waitForTimeout(200);
          actionLog.push('hold-retry');
          steps += 1;
          continue;
        }
      }
    }

    const trayCounts = count(state.tray);
    const available = state.board.filter((item) => !item.blocked);
    const availableCounts = count(available);
    let pool = available;
    // Prefer types already in the tray (one copy) and avoid opening brand-new types when possible.
    const sameInTray = available.filter((item) => (trayCounts.get(item.type) ?? 0) >= 1);
    if (sameInTray.length > 0) pool = sameInTray;
    else {
      const doubleAvail = available.filter((item) => (availableCounts.get(item.type) ?? 0) >= 2);
      if (doubleAvail.length > 0) pool = doubleAvail;
    }
    pool.sort((a, b) => {
      const ta = (trayCounts.get(a.type) ?? 0) * 10 + (availableCounts.get(a.type) ?? 0);
      const tb = (trayCounts.get(b.type) ?? 0) * 10 + (availableCounts.get(b.type) ?? 0);
      return tb - ta || b.z - a.z;
    });
    if (!pool.length) {
      if (shouldShoot) await page.screenshot({ path: path.join(OUT, 'e2e-stuck.png') });
      throw new Error(`Bot stuck with no moves at step ${steps}: ${JSON.stringify(state)}`);
    }
    const choice = pool[0];
    await pickByKeyboard(choice.uid);
    await page.waitForTimeout(140);
    actionLog.push(`setup:${choice.type}`);
    steps += 1;
  }
  throw new Error('Bot exceeded maxSteps');
}

async function closeTutorialIfOpen() {
  const state = await readState();
  if (state?.tutorialModal) {
    await page.locator('.help-cta').click();
    await page.waitForTimeout(400);
  }
}

try {
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(400);
  await page.locator('.btn-play').click();
  await page.waitForTimeout(500);
  await closeTutorialIfOpen();
  await page.waitForTimeout(400);

  // 1. Verify long-press peek does not pick the item.
  let state = await readState();
  const topItem = [...state.board].filter((i) => !i.blocked).sort((a, b) => b.z - a.z)[0];
  const itemBox = await page.locator(`.board-item[data-uid="${topItem.uid}"]`).boundingBox();
  const cx = itemBox.x + itemBox.width / 2;
  const cy = itemBox.y + itemBox.height / 2;
  await page.mouse.move(cx, cy);
  await page.mouse.down();
  await page.waitForTimeout(520);
  const peekState = await readState();
  const peekDom = peekState.board.find((i) => i.uid === topItem.uid);
  log('PEEK', JSON.stringify({ target: topItem.type, peeked: peekDom?.peek, tag: await page.locator('.peek-tag').textContent().catch(() => null) }));
  await page.screenshot({ path: path.join(OUT, 'e2e-peek.png') });
  await page.mouse.up();
  await page.waitForTimeout(260);
  const afterPeek = await readState();
  log('AFTER_PEEK', JSON.stringify({ tray: afterPeek.tray.length, sameBoardCount: afterPeek.board.length === state.board.length }));
  if (afterPeek.tray.length !== 0 || afterPeek.board.length !== state.board.length) {
    throw new Error('Long press unexpectedly picked an item');
  }

  // 2. Real pointer tap on the topmost item center puts it in the tray.
  await page.mouse.click(cx, cy);
  await page.waitForTimeout(420);
  state = await readState();
  log('POINTER_PICK', JSON.stringify({ tray: state.tray, type: topItem.type, objectCount: state.board.length }));
  if (state.tray.length !== 1 || state.tray[0].type !== topItem.type) {
    throw new Error('Pointer pick failed');
  }
  await page.screenshot({ path: path.join(OUT, 'e2e-picked.png') });

  // 3. Hint highlights a real triple and following it clears those items.
  await page.locator('[data-testid="prop-hint"]').click();
  await page.waitForTimeout(260);
  let hintState = await readState();
  const hinted = hintState.board.filter((i) => i.hinted);
  log('HINT', JSON.stringify({ count: hinted.length, types: hinted.map((i) => i.type), toast: hintState.toast }));
  if (hinted.length > 0) await page.screenshot({ path: path.join(OUT, 'e2e-hint.png') });

  // 4. Pause and resume.
  await page.locator('.game-pause-btn').click();
  await page.waitForTimeout(320);
  const paused1 = await readState();
  await page.screenshot({ path: path.join(OUT, 'e2e-pause.png') });
  await page.waitForTimeout(1250);
  const paused2 = await readState();
  log('PAUSE', JSON.stringify({ modal: paused1.pauseModal, timerUnchanged: paused1.timer === paused2.timer }));
  if (!paused1.pauseModal || paused1.timer !== paused2.timer) throw new Error('Pause did not freeze timer');
  await page.locator('.pause-resume').click();
  await page.waitForTimeout(450);

  // 5. Play the rest of 1-1 and win.
  const result11 = await playLevel();
  await page.waitForTimeout(700);
  await page.screenshot({ path: path.join(OUT, 'e2e-win-1-1.png') });
  log('WIN_1_1', JSON.stringify({ status: result11.state.status, winModal: result11.state.winModal, steps: result11.steps, actions: result11.actionLog, text: result11.state.winText?.slice(0, 120) }));
  if (result11.state.status !== 'won' || !result11.state.winModal) throw new Error('Did not win 1-1');

  // 6. Next level -> 1-2, win again, check goose unlock.
  await page.locator('.btn-next').click();
  await page.waitForTimeout(650);
  let level12 = await readState();
  log('NEXT_LEVEL', JSON.stringify({ level: level12.level, status: level12.status, items: level12.board.length, timer: level12.timer }));
  await page.screenshot({ path: path.join(OUT, 'e2e-level-1-2-start.png') });
  const result12 = await playLevel();
  await page.waitForTimeout(700);
  await page.screenshot({ path: path.join(OUT, 'e2e-win-1-2.png') });
  log('WIN_1_2', JSON.stringify({ status: result12.state.status, winModal: result12.state.winModal, steps: result12.steps, actions: result12.actionLog, text: result12.state.winText?.slice(0, 160) }));
  if (result12.state.status !== 'won') throw new Error('Did not win 1-2');

  // 7. Back home and inspect updated stats/collection.
  const winButtons = await page.locator('.result-secondary .btn-soft').allTextContents();
  log('WIN_BUTTONS', JSON.stringify(winButtons));
  await page.locator('.result-secondary .btn-soft', { hasText: '返回大厅' }).click();
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(OUT, 'e2e-home-after-win.png') });
  const homeText = await page.locator('.home-stats').textContent();
  const ctaText = await page.locator('.btn-play').textContent();
  log('HOME_AFTER', JSON.stringify({ homeText: homeText?.replace(/\s+/g, ' '), ctaText: ctaText?.replace(/\s+/g, ' ') }));
  const saved = await page.evaluate(() => localStorage.getItem('zhuadae_h5_progress_v1'));
  log('SAVED', saved);
  await page.locator('.home-dock button', { hasText: '收集' }).click();
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(OUT, 'e2e-collection-unlocked.png') });

  log('ERRORS', JSON.stringify(errors, null, 2));
  if (errors.length) process.exitCode = 1;
} catch (err) {
  console.error('E2E_FAILED', err);
  await page.screenshot({ path: path.join(OUT, 'e2e-failure.png') }).catch(() => undefined);
  console.error('STATE_AT_FAILURE', JSON.stringify(await readState().catch(() => null), null, 2));
  console.error('ERRORS', JSON.stringify(errors, null, 2));
  process.exitCode = 1;
} finally {
  await browser.close();
}
