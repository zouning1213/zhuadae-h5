import { useCallback, useEffect, useRef, useState } from 'react';
import { CollectionOverlay } from './components/CollectionOverlay';
import { GameScreen } from './components/GameScreen';
import { HelpOverlay } from './components/HelpOverlay';
import { HomeScreen } from './components/HomeScreen';
import { GoosePortrait } from './components/GoosePortrait';
import { LevelSelect } from './components/LevelSelect';
import { Logo } from './components/Logo';
import { RankingOverlay } from './components/RankingOverlay';
import { SettingsOverlay } from './components/SettingsOverlay';
import { SkinOverlay } from './components/SkinOverlay';
import { LEVELS, LEVEL_BY_ID } from './game/levels';
import {
  activeSkinFor,
  applyWin,
  isGooseUnlocked,
  nextRecommendedLevel,
  normalizeProgress,
  type Progress,
} from './game/progress';
import type { SkinPack } from './game/skins';
import { tileFaceSrc } from './game/tiles';
import type { WinResult } from './game/types';
import { SkinContext } from './hooks/useSkin';
import { audio } from './lib/audio';
import { loadProgress, saveProgress } from './lib/storage';

type Screen =
  | { name: 'home' }
  | { name: 'levels' }
  | { name: 'game'; levelId: string; attempt: number };

type Overlay = 'collection' | 'ranking' | 'settings' | 'help' | 'skins' | null;

type SettingsPatch = Partial<
  Pick<Progress, 'sound' | 'music' | 'haptics' | 'reduceMotion' | 'province'>
>;

function requestMotionPermission(): void {
  try {
    const ctor = (
      window as unknown as {
        DeviceMotionEvent?: { requestPermission?: () => Promise<string> };
      }
    ).DeviceMotionEvent;
    if (ctor && typeof ctor.requestPermission === 'function') {
      void ctor.requestPermission().catch(() => undefined);
    }
  } catch {
    // Motion permission is optional; the on-screen toss button always works.
  }
}

export default function App() {
  const [progress, setProgress] = useState<Progress>(() => loadProgress());
  const progressRef = useRef(progress);
  const [screen, setScreen] = useState<Screen>({ name: 'home' });
  const [overlay, setOverlay] = useState<Overlay>(null);

  const commitProgress = useCallback((updater: (current: Progress) => Progress) => {
    const next = updater(progressRef.current);
    progressRef.current = next;
    setProgress(next);
    saveProgress(next);
    audio.configure({ sound: next.sound, music: next.music });
  }, []);

  useEffect(() => {
    audio.configure({ sound: progress.sound, music: progress.music });
    const unlock = () => audio.unlock();
    window.addEventListener('pointerdown', unlock);
    window.addEventListener('keydown', unlock);
    return () => {
      window.removeEventListener('pointerdown', unlock);
      window.removeEventListener('keydown', unlock);
    };
    // Runs once: later setting changes call audio.configure through commitProgress.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  // Keep keyboard focus inside the active dialog while an App-level overlay
  // is open; the underlying screen is inert until the overlay closes.
  useEffect(() => {
    const screenElement = document.querySelector('.app-frame > .screen');
    if (!screenElement) return;
    if (overlay) screenElement.setAttribute('inert', '');
    else screenElement.removeAttribute('inert');
  }, [overlay, screen]);

  const startLevel = useCallback((levelId: string) => {
    audio.unlock();
    requestMotionPermission();
    setOverlay(null);
    setScreen({ name: 'game', levelId, attempt: 0 });
  }, []);

  const handleStart = useCallback(() => {
    const target = nextRecommendedLevel(progressRef.current);
    startLevel(target.id);
  }, [startLevel]);

  const handleWin = useCallback((_levelId: string, result: WinResult): string[] => {
    const { progress: next, newGooseIds } = applyWin(progressRef.current, result);
    progressRef.current = next;
    setProgress(next);
    saveProgress(next);
    return newGooseIds;
  }, []);

  const handleTutorialSeen = useCallback(() => {
    if (progressRef.current.tutorialSeen) return;
    commitProgress((current) => ({ ...current, tutorialSeen: true }));
  }, [commitProgress]);

  const handleReplay = useCallback(() => {
    setScreen((current) =>
      current.name === 'game' ? { ...current, attempt: current.attempt + 1 } : current,
    );
  }, []);

  const handleNextLevel = useCallback(
    (levelId: string) => {
      if (!LEVEL_BY_ID[levelId]) return;
      startLevel(levelId);
    },
    [startLevel],
  );

  const handleExitHome = useCallback(() => {
    setOverlay(null);
    setScreen({ name: 'home' });
  }, []);

  const handleUpdateSettings = useCallback(
    (patch: SettingsPatch) => {
      commitProgress((current) => ({ ...current, ...patch }));
      if (patch.music === true || patch.sound === true) audio.unlock();
    },
    [commitProgress],
  );

  const handleToggleSound = useCallback(() => {
    let enabled = false;
    commitProgress((current) => {
      enabled = !current.sound;
      return { ...current, sound: enabled };
    });
    if (enabled) audio.unlock();
  }, [commitProgress]);

  const handleSelectPack = useCallback(
    (pack: SkinPack) => {
      commitProgress((current) =>
        current.skinPack === pack ? current : { ...current, skinPack: pack },
      );
    },
    [commitProgress],
  );

  const handleSelectActiveSkin = useCallback(
    (skinId: string) => {
      if (!isGooseUnlocked(progressRef.current, skinId)) return;
      commitProgress((current) =>
        current.activeSkinId === skinId ? current : { ...current, activeSkinId: skinId },
      );
    },
    [commitProgress],
  );

  const handleReset = useCallback(() => {
    const current = progressRef.current;
    const fresh = normalizeProgress(null);
    const preserved: Progress = {
      ...fresh,
      sound: current.sound,
      music: current.music,
      haptics: current.haptics,
      reduceMotion: current.reduceMotion,
      province: current.province,
    };
    progressRef.current = preserved;
    setProgress(preserved);
    saveProgress(preserved);
    audio.configure({ sound: preserved.sound, music: preserved.music });
    setOverlay(null);
    setScreen({ name: 'home' });
  }, []);

  const gameLevel =
    screen.name === 'game' ? (LEVEL_BY_ID[screen.levelId] ?? LEVELS[0]) : null;
  const activeLookId = activeSkinFor(progress);

  return (
    <SkinContext.Provider value={{ pack: progress.skinPack, activeSkinId: activeLookId }}>
      <div className="app-stage">
      <aside className="desk-panel desk-left" aria-hidden="true">
        <div className="desk-logo-wrap">
          <Logo compact className="desk-logo" />
        </div>
        <p className="desk-eyebrow">3D 堆叠三消 · 盼盼换肤 H5</p>
        <h1 className="desk-headline">
          三个一样的，
          <br />
          <span>通通消掉！</span>
        </h1>
        <p className="desk-lead">
          点物品进卡槽，凑齐三个自动消除。清空整盘，点亮十二款盼盼限定造型。
        </p>
        <ul className="desk-features">
          <li>
            <span className="desk-feature-num">01</span>
            <div>
              <b>七格卡槽，步步为营</b>
              <small>优先消掉顶层大件，记得留 2～3 个空格保命。</small>
            </div>
          </li>
          <li>
            <span className="desk-feature-num">02</span>
            <div>
              <b>摇一摇颠锅，长按透视</b>
              <small>手机轻晃或点「颠锅」，同款翻到最上面；长按看清被压住的物品。</small>
            </div>
          </li>
          <li>
            <span className="desk-feature-num">03</span>
            <div>
              <b>十二款盼盼造型，随心换肤</b>
              <small>六款场景限定、五款星星成就与初始看板，一键切换看板与经典大鹅皮肤。</small>
            </div>
          </li>
        </ul>
        <div className="desk-hint">
          <span className="desk-hint-dot" />
          手机竖屏体验最佳 · 电脑也可直接点击游玩
        </div>
      </aside>

      <main
        className={`app-frame ${overlay ? 'has-overlay' : ''} ${
          progress.reduceMotion ? 'reduce-motion' : ''
        }`}
        id="app-frame"
      >
        {screen.name === 'home' && (
          <HomeScreen
            progress={progress}
            onStart={handleStart}
            onOpenLevels={() => setScreen({ name: 'levels' })}
            onOpenCollection={() => setOverlay('collection')}
            onOpenRanking={() => setOverlay('ranking')}
            onOpenHelp={() => setOverlay('help')}
            onOpenSettings={() => setOverlay('settings')}
            onOpenSkins={() => setOverlay('skins')}
            onToggleSound={handleToggleSound}
          />
        )}
        {screen.name === 'levels' && (
          <LevelSelect
            progress={progress}
            onBack={() => setScreen({ name: 'home' })}
            onPick={startLevel}
          />
        )}
        {screen.name === 'game' && gameLevel && (
          <GameScreen
            key={`${screen.levelId}-${screen.attempt}`}
            level={gameLevel}
            attempt={screen.attempt}
            progress={progress}
            overlayOpen={overlay !== null}
            onWin={handleWin}
            onExitHome={handleExitHome}
            onReplay={handleReplay}
            onNextLevel={handleNextLevel}
            onTutorialSeen={handleTutorialSeen}
            onOpenSettings={() => setOverlay('settings')}
          />
        )}

        {overlay === 'collection' && (
          <CollectionOverlay progress={progress} onClose={() => setOverlay(null)} />
        )}
        {overlay === 'ranking' && (
          <RankingOverlay progress={progress} onClose={() => setOverlay(null)} />
        )}
        {overlay === 'settings' && (
          <SettingsOverlay
            progress={progress}
            onClose={() => setOverlay(null)}
            onUpdate={handleUpdateSettings}
            onReset={handleReset}
            onOpenHelp={() => setOverlay('help')}
            onOpenSkins={() => setOverlay('skins')}
          />
        )}
        {overlay === 'help' && <HelpOverlay onClose={() => setOverlay(null)} />}
        {overlay === 'skins' && (
          <SkinOverlay
            progress={progress}
            onClose={() => setOverlay(null)}
            onSelectPack={handleSelectPack}
            onSelectActive={handleSelectActiveSkin}
          />
        )}
      </main>

      <aside className="desk-panel desk-right" aria-hidden="true">
        <div className="desk-collage">
          <span className="desk-collage-halo" />
          <img
            className="desk-item desk-item-apple"
            src={tileFaceSrc('red_apple', progress.skinPack, 'orchard')}
            alt=""
          />
          <img
            className="desk-item desk-item-strawberry"
            src={tileFaceSrc('strawberry', progress.skinPack, 'orchard')}
            alt=""
          />
          <img
            className="desk-item desk-item-lemon"
            src={tileFaceSrc('lemon', progress.skinPack, 'orchard')}
            alt=""
          />
          <img
            className="desk-item desk-item-grape"
            src={tileFaceSrc('grapes', progress.skinPack, 'orchard')}
            alt=""
          />
          <img
            className="desk-item desk-item-peach"
            src={tileFaceSrc('peach', progress.skinPack, 'orchard')}
            alt=""
          />
          <span className="desk-goose">
            <GoosePortrait gooseId={activeLookId} />
          </span>
        </div>
        <div className="desk-tip-card">
          <span className="desk-tip-tag">抓盼盼小贴士</span>
          <h2>拿不准？先长按看看</h2>
          <p>
            按住任意物品约半秒，它会放大并浮到最上层，看清轮廓再松手。被压住的物品要先拿走上面的才会变亮。
          </p>
          <div className="desk-tip-foot">
            <span>每局道具各 2 次</span>
            <span>每局限复活 1 次</span>
          </div>
        </div>
      </aside>
      </div>
    </SkinContext.Provider>
  );
}
