import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';

const BASE = process.env.APP_URL || 'http://127.0.0.1:5173/';
const OUT = path.resolve('shots');
fs.mkdirSync(OUT, { recursive: true });
const STORE_KEY = 'zhuadae_h5_progress_v1';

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
  return { context, page };
}

const log = (...args) => console.log(...args);

async function load(page) {
  await page.goto(BASE, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(450);
}

async function readHome(page) {
  return page.evaluate(() => ({
    title: document.title,
    logoLabel: document.querySelector('.home-logo')?.getAttribute('aria-label'),
    heroClass: document.querySelector('.hero-goose')?.className,
    heroName: document.querySelector('.hero-goose-name')?.textContent?.trim(),
    heroPanpan: Boolean(document.querySelector('.hero-goose .panpan-portrait')),
    heroSkin: document.querySelector('.hero-goose .goose-portrait')?.getAttribute('data-skin'),
    heroPack: document.querySelector('.hero-goose .goose-portrait')?.getAttribute('data-pack'),
    decor: [...document.querySelectorAll('.hero-goose .pp-decor')].length,
    heroHasCherry: Boolean(document.querySelector('.hero-goose .pp-decor-cherry')),
    heroHasCrown: Boolean(document.querySelector('.hero-goose .pp-decor-crown')),
    playerName: document.querySelector('.hero-goose-name')?.textContent?.trim(),
    stats: document.querySelector('.home-stats')?.textContent?.replace(/\s+/g, ' ').trim(),
    cta: document.querySelector('.btn-play-copy')?.textContent?.replace(/\s+/g, ' ').trim(),
    topbar: document.querySelector('.player-meta')?.textContent?.replace(/\s+/g, ' ').trim(),
    tagline: document.querySelector('.home-tagline')?.textContent?.replace(/\s+/g, ' ').trim(),
    saved: JSON.parse(localStorage.getItem('zhuadae_h5_progress_v1') || '{}'),
  }));
}

async function readSkinOverlay(page) {
  return page.evaluate(() => {
    const txt = (sel) => document.querySelector(sel)?.textContent?.replace(/\s+/g, ' ').trim() ?? null;
    return {
      open: Boolean(document.querySelector('.skin-overlay')),
      selectedPack: txt('.skin-pack-card.is-selected'),
      previewSkin: document.querySelector('.skin-showcase-portrait')?.getAttribute('data-skin'),
      previewPack: document.querySelector('.skin-showcase-portrait')?.getAttribute('data-pack'),
      heading: txt('.skin-showcase-copy h3'),
      tagline: txt('.skin-showcase-copy p'),
      unlockedCount: document.querySelectorAll('.skin-look-card.is-unlocked').length,
      lockedCount: document.querySelectorAll('.skin-look-card.is-locked').length,
      activeCard: document.querySelector('.skin-look-card.is-active')?.getAttribute('data-skin-id'),
      notice: txt('.skin-note'),
      cards: document.querySelectorAll('.skin-look-card').length,
    };
  });
}

try {
  // ── A. Fresh account: default Panpan pack, locked preview, classic switch ──
  const a = await makePage(null);
  await load(a.page);
  let home = await readHome(a.page);
  log('FRESH_HOME', JSON.stringify({ title: home.title, logo: home.logoLabel, hero: home.heroName, heroClass: home.heroClass, heroSkin: home.heroSkin, decor: home.decor, player: home.topbar, stats: home.stats, cta: home.cta, tagline: home.tagline }));
  if (home.title !== '抓盼盼 · 欢乐消除 H5' || home.logoLabel !== '抓盼盼' || home.heroName !== '比耶盼盼' || !home.heroClass.includes('is-panpan') || home.heroSkin !== 'snow') {
    throw new Error('Fresh Panpan home is not configured as expected');
  }
  if (!home.heroHasCherry && home.decor < 1) throw new Error('Panpan decorative sticker missing on hero');
  await a.page.screenshot({ path: path.join(OUT, 'panpan-fresh-home.png') });

  await a.page.locator('.round-icon-skin').click();
  await a.page.waitForTimeout(420);
  let ov = await readSkinOverlay(a.page);
  log('FRESH_SKIN', JSON.stringify({ ...ov, cards: ov.cards }));
  if (!ov.open || ov.cards !== 12 || ov.unlockedCount !== 1 || ov.lockedCount !== 11 || ov.activeCard !== 'snow' || !ov.selectedPack.includes('盼盼限定') || ov.previewSkin !== 'snow') {
    throw new Error('Fresh skin overlay state mismatch');
  }
  await a.page.screenshot({ path: path.join(OUT, 'panpan-skin-fresh.png') });
  await a.page.locator('.skin-look-card[data-skin-id="guoguo"]').click();
  await a.page.waitForTimeout(180);
  const lockedNotice = await readSkinOverlay(a.page);
  log('LOCKED_CLICK', JSON.stringify({ notice: lockedNotice.notice, active: lockedNotice.activeCard, heading: lockedNotice.heading }));
  if (!lockedNotice.notice.includes('果园篇') || lockedNotice.activeCard !== 'snow') throw new Error('Locked look notice did not appear');
  await a.page.screenshot({ path: path.join(OUT, 'panpan-skin-notice.png') });

  // Switch to classic pack, close with Escape and verify persisted choice + hero.
  await a.page.locator('.skin-pack-card').nth(1).click();
  await a.page.waitForTimeout(300);
  ov = await readSkinOverlay(a.page);
  log('CLASSIC_PACK', JSON.stringify({ selected: ov.selectedPack, heading: ov.heading, previewPack: ov.previewPack, unlocked: ov.unlockedCount }));
  if (!ov.selectedPack.includes('经典鹅村') || ov.heading !== '小白鹅' || ov.unlockedCount !== 1) throw new Error('Classic pack preview mismatch');
  await a.page.keyboard.press('Escape');
  await a.page.waitForTimeout(350);
  home = await readHome(a.page);
  log('CLASSIC_HOME', JSON.stringify({ heroClass: home.heroClass, heroName: home.heroName, heroPack: home.heroPack, heroPanpan: home.heroPanpan, stats: home.stats, savedPack: home.saved.skinPack, savedActive: home.saved.activeSkinId }));
  if (!home.heroClass.includes('is-classic') || home.heroName !== '小白鹅' || home.heroPack !== 'classic' || home.heroPanpan || home.saved.skinPack !== 'classic') {
    throw new Error('Classic pack did not apply on home');
  }
  await a.page.screenshot({ path: path.join(OUT, 'panpan-home-classic.png') });

  // Reload: choice persists; switch back to Panpan via the hero 换肤 button.
  await a.page.reload({ waitUntil: 'networkidle' });
  await a.page.waitForTimeout(450);
  home = await readHome(a.page);
  if (!home.heroClass.includes('is-classic') || home.heroName !== '小白鹅') throw new Error('Classic pack did not persist across reload');
  await a.page.locator('.hero-skin-btn').click();
  await a.page.waitForTimeout(350);
  await a.page.locator('.skin-pack-card').nth(0).click();
  await a.page.waitForTimeout(280);
  ov = await readSkinOverlay(a.page);
  if (!ov.selectedPack.includes('盼盼限定') || ov.heading !== '比耶盼盼') throw new Error('Could not switch back to Panpan pack');
  await a.page.locator('.skin-panel .sheet-close').click();
  await a.page.waitForTimeout(350);
  home = await readHome(a.page);
  log('BACK_TO_PANPAN', JSON.stringify({ heroClass: home.heroClass, heroName: home.heroName, savedPack: home.saved.skinPack, savedActive: home.saved.activeSkinId }));
  if (!home.heroClass.includes('is-panpan') || home.heroName !== '比耶盼盼' || home.saved.skinPack !== 'panpan') throw new Error('Did not switch back to Panpan');
  await a.context.close();

  // ── B. Fully unlocked account: switch display look and verify everywhere ─
  const ids = ['1-1', '1-2', '2-1', '2-2', '3-1', '3-2', '4-1', '4-2', '5-1', '5-2', '6-1', '6-2'];
  const completed = Object.fromEntries(
    ids.map((id) => [id, { cleared: true, stars: 3, bestScore: 5200, bestTimeLeft: 200, plays: 1 }]),
  );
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
  const b = await makePage(fullSeed);
  await load(b.page);
  home = await readHome(b.page);
  log('FULL_HOME', JSON.stringify({ stats: home.stats, hero: home.heroName }));
  if (!home.stats.includes('12/12') || !home.stats.includes('36/36')) throw new Error('Seeded full progress not loaded');
  await b.page.locator('.round-icon-skin').click();
  await b.page.waitForTimeout(450);
  ov = await readSkinOverlay(b.page);
  log('FULL_SKIN', JSON.stringify({ unlocked: ov.unlockedCount, locked: ov.lockedCount, active: ov.activeCard, heading: ov.heading }));
  if (ov.unlockedCount !== 12 || ov.lockedCount !== 0) throw new Error('Fully unlocked account should show 12 unlocked looks');
  await b.page.screenshot({ path: path.join(OUT, 'panpan-skin-all-unlocked.png') });

  await b.page.locator('.skin-look-card[data-skin-id="guoguo"]').click();
  await b.page.waitForTimeout(260);
  ov = await readSkinOverlay(b.page);
  log('SELECT_GUOGUO', JSON.stringify({ active: ov.activeCard, heading: ov.heading, notice: ov.notice }));
  if (ov.activeCard !== 'guoguo' || ov.heading !== '樱桃盼盼') throw new Error('Could not set 樱桃盼盼 as active look');
  await b.page.screenshot({ path: path.join(OUT, 'panpan-skin-selected.png') });
  await b.page.locator('.skin-panel .sheet-close').click();
  await b.page.waitForTimeout(400);
  home = await readHome(b.page);
  log('HOME_GUOGUO', JSON.stringify({ hero: home.heroName, cherry: home.heroHasCherry, heroClass: home.heroClass, savedActive: home.saved.activeSkinId }));
  if (home.heroName !== '樱桃盼盼' || !home.heroHasCherry || home.saved.activeSkinId !== 'guoguo') throw new Error('Home did not update to 樱桃盼盼');
  await b.page.screenshot({ path: path.join(OUT, 'panpan-home-guoguo.png') });

  // Classic pack with same id → classic 果果鹅 unlocked.
  await b.page.locator('.hero-skin-btn').click();
  await b.page.waitForTimeout(300);
  await b.page.locator('.skin-pack-card').nth(1).click();
  await b.page.waitForTimeout(320);
  ov = await readSkinOverlay(b.page);
  log('CLASSIC_GUOGUO', JSON.stringify({ heading: ov.heading, previewPack: ov.previewPack, unlocked: ov.unlockedCount }));
  if (ov.heading !== '果果鹅' || ov.previewPack !== 'classic' || ov.unlockedCount !== 12) throw new Error('Classic pack did not map active id to 果果鹅');
  await b.page.locator('.skin-panel .sheet-close').click();
  await b.page.waitForTimeout(400);
  home = await readHome(b.page);
  if (home.heroName !== '果果鹅' || home.heroHasCherry || home.heroPack !== 'classic') throw new Error('Classic hero mapping failed');
  await b.page.screenshot({ path: path.join(OUT, 'panpan-home-guoguo-classic.png') });

  // Switch back to Panpan and pick the golden 24★ look.
  await b.page.locator('.hero-skin-btn').click();
  await b.page.waitForTimeout(300);
  await b.page.locator('.skin-pack-card').nth(0).click();
  await b.page.waitForTimeout(300);
  await b.page.locator('.skin-look-card[data-skin-id="huangjin"]').click();
  await b.page.waitForTimeout(300);
  ov = await readSkinOverlay(b.page);
  log('SELECT_GOLD', JSON.stringify({ active: ov.activeCard, heading: ov.heading, unlocked: ov.unlockedCount }));
  if (ov.activeCard !== 'huangjin' || ov.heading !== '黄金盼盼') throw new Error('Could not select 黄金盼盼');
  await b.page.screenshot({ path: path.join(OUT, 'panpan-skin-gold.png') });
  await b.page.locator('.skin-panel .sheet-close').click();
  await b.page.waitForTimeout(450);
  home = await readHome(b.page);
  log('HOME_GOLD', JSON.stringify({ hero: home.heroName, crown: home.heroHasCrown, saved: [home.saved.skinPack, home.saved.activeSkinId] }));
  if (home.heroName !== '黄金盼盼' || !home.heroHasCrown || home.saved.activeSkinId !== 'huangjin' || home.saved.skinPack !== 'panpan') throw new Error('Home did not switch to 黄金盼盼');
  await b.page.screenshot({ path: path.join(OUT, 'panpan-home-gold.png') });

  // Persistence after reload and active look inside game pause modal.
  await b.page.reload({ waitUntil: 'networkidle' });
  await b.page.evaluate(() => document.fonts.ready);
  await b.page.waitForTimeout(450);
  home = await readHome(b.page);
  if (home.heroName !== '黄金盼盼' || !home.heroHasCrown) throw new Error('Active skin did not persist across reload');
  await b.page.locator('.btn-play').click();
  await b.page.waitForTimeout(700);
  const inGame = await b.page.evaluate(() => ({ level: document.querySelector('.game-screen')?.dataset.level, tutorial: Boolean(document.querySelector('.help-overlay.is-tutorial')) }));
  log('REPLAY_LAST', JSON.stringify(inGame));
  if (inGame.tutorial) await b.page.locator('.help-cta').click();
  await b.page.waitForTimeout(450);
  await b.page.locator('.game-pause-btn').click();
  await b.page.waitForTimeout(350);
  const pauseInfo = await b.page.evaluate(() => ({
    pause: Boolean(document.querySelector('.pause-overlay')),
    skin: document.querySelector('.pause-goose .goose-portrait')?.getAttribute('data-skin'),
    pack: document.querySelector('.pause-goose .goose-portrait')?.getAttribute('data-pack'),
    crown: Boolean(document.querySelector('.pause-goose .pp-decor-crown')),
  }));
  log('PAUSE_ACTIVE_SKIN', JSON.stringify(pauseInfo));
  if (!pauseInfo.pause || pauseInfo.skin !== 'huangjin' || pauseInfo.pack !== 'panpan' || !pauseInfo.crown) {
    throw new Error('Pause modal did not show the selected Panpan look');
  }
  await b.page.screenshot({ path: path.join(OUT, 'panpan-pause-gold.png') });
  await b.context.close();

  log('ERRORS', JSON.stringify(errors));
  if (errors.length) process.exitCode = 1;
} catch (err) {
  console.error('SKIN_E2E_FAILED', err);
  console.error('ERRORS', JSON.stringify(errors));
  process.exitCode = 1;
} finally {
  await browser.close();
}
