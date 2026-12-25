import {
  ArrowLeft,
  Clock,
  FolderInput,
  Lightbulb,
  Pause,
  RefreshCw,
  Shuffle,
  Wand2,
} from 'lucide-react';
import {
  useCallback,
  useEffect,
  useLayoutEffect,
  useMemo,
  useReducer,
  useRef,
  useState,
  type CSSProperties,
  type MouseEvent as ReactMouseEvent,
  type PointerEvent as ReactPointerEvent,
} from 'react';
import {
  BOARD_ASPECT,
  calculateStars,
  computeBlocked,
  findItemAt,
  itemArtScale,
} from '../game/board';
import { createGameState, gameReducer, isLive } from '../game/engine';
import { itemName, itemShortName, itemSrc } from '../game/items';
import {
  getNextLevelId,
  LEVEL_BY_ID,
  sceneOfLevel,
  type LevelConfig,
} from '../game/levels';
import { isGooseUnlocked, type Progress } from '../game/progress';
import { characterNoun, getCharacter } from '../game/skins';
import type {
  BoardItem,
  GameEvent,
  MatchEvent,
  PropName,
  WinResult,
} from '../game/types';
import { useSkin } from '../hooks/useSkin';
import { audio } from '../lib/audio';
import { formatTime } from '../lib/format';
import { HelpOverlay } from './HelpOverlay';
import { LoseModal, PauseModal, WinModal } from './GameModals';
import { GoosePortrait } from './GoosePortrait';

interface GameScreenProps {
  level: LevelConfig;
  attempt: number;
  progress: Progress;
  overlayOpen: boolean;
  onWin: (levelId: string, result: WinResult) => string[];
  onExitHome: () => void;
  onReplay: () => void;
  onNextLevel: (levelId: string) => void;
  onTutorialSeen: () => void;
  onOpenSettings: () => void;
}

interface PressRecord {
  pointerId: number;
  uid: string;
  startX: number;
  startY: number;
  timer: number;
  triggered: boolean;
}

const MAX_TRAY_SLOTS = 7;

export function GameScreen({
  level,
  attempt,
  progress,
  overlayOpen,
  onWin,
  onExitHome,
  onReplay,
  onNextLevel,
  onTutorialSeen,
  onOpenSettings,
}: GameScreenProps) {
  const scene = sceneOfLevel(level);
  const { pack } = useSkin();
  const noun = characterNoun(pack);
  const [initialTutorial] = useState(() => level.id === '1-1' && !progress.tutorialSeen);
  const [tutorialOpen, setTutorialOpen] = useState(initialTutorial);
  const [state, dispatch] = useReducer(
    gameReducer,
    { level, attempt, paused: initialTutorial },
    (init) => createGameState(init.level, init.attempt, { paused: init.paused }),
  );

  const [pauseOpen, setPauseOpen] = useState(false);
  const [helpOpen, setHelpOpen] = useState(false);
  const [winSnapshot, setWinSnapshot] = useState<WinResult | null>(null);
  const [newGooseIds, setNewGooseIds] = useState<string[]>([]);
  const [peekUid, setPeekUid] = useState<string | null>(null);
  const [hoverUid, setHoverUid] = useState<string | null>(null);
  const [hintUids, setHintUids] = useState<string[]>([]);
  const [tossing, setTossing] = useState(false);
  const [shuffling, setShuffling] = useState(false);
  const [toast, setToast] = useState<{ id: number; text: string } | null>(null);

  const plateInnerRef = useRef<HTMLDivElement>(null);
  const screenRef = useRef<HTMLDivElement>(null);
  const trayRef = useRef<HTMLDivElement>(null);
  const fxLayerRef = useRef<HTMLDivElement>(null);
  const itemRefs = useRef(new Map<string, HTMLButtonElement>());
  const pressRef = useRef<PressRecord | null>(null);
  const suppressClickRef = useRef(false);
  const toastTimerRef = useRef<number | null>(null);
  const hintTimerRef = useRef<number | null>(null);
  const timeoutsRef = useRef<Set<number>>(new Set());
  const lastEventRef = useRef(0);
  const reportedWinRef = useRef(false);
  const prevTimeRef = useRef(state.timeLeft);
  const tossLockRef = useRef(false);
  const liveForShakeRef = useRef(false);
  const doTossRef = useRef<() => void>(() => undefined);

  const itemMap = useMemo(() => {
    const map = new Map<string, BoardItem>();
    for (const item of state.items) map.set(item.uid, item);
    return map;
  }, [state.items]);

  const { blocked } = useMemo(() => computeBlocked(state.items, BOARD_ASPECT), [state.items]);

  const boardItems = useMemo(
    () =>
      state.items
        .filter((item) => item.status === 'board')
        .sort((a, b) => a.z - b.z),
    [state.items],
  );

  const clearedCount = state.matchedCount;
  const progressPct = Math.min(100, Math.round((clearedCount / level.totalItems) * 100));
  const isLiveNow = isLive(state);
  const gameInteractive =
    isLiveNow &&
    !tutorialOpen &&
    !helpOpen &&
    !pauseOpen &&
    !overlayOpen &&
    !tossing &&
    !shuffling;
  const nextLevelId = getNextLevelId(level.id);
  const nextLevel = nextLevelId ? LEVEL_BY_ID[nextLevelId] : null;
  const rewardUnlocked = isGooseUnlocked(progress, scene.rewardGoose);
  const rewardName = getCharacter(scene.rewardGoose, pack).name;
  const peekItem = peekUid ? itemMap.get(peekUid) : null;
  const timerUrgent = state.timeLeft <= 15 && state.status === 'playing';
  const trayTight = state.tray.length >= 6;
  const modalOpen =
    tutorialOpen || pauseOpen || helpOpen || Boolean(winSnapshot) || state.status === 'lost';

  const later = useCallback((fn: () => void, ms: number): number => {
    const id = window.setTimeout(() => {
      timeoutsRef.current.delete(id);
      fn();
    }, ms);
    timeoutsRef.current.add(id);
    return id;
  }, []);

  const showToast = useCallback((text: string) => {
    setToast({ id: Date.now() + Math.random(), text });
    if (toastTimerRef.current) window.clearTimeout(toastTimerRef.current);
    toastTimerRef.current = window.setTimeout(() => setToast(null), 2000);
  }, []);

  const haptic = useCallback(
    (pattern: number | number[]) => {
      if (!progress.haptics) return;
      try {
        if (typeof navigator !== 'undefined' && typeof navigator.vibrate === 'function') {
          navigator.vibrate(pattern);
        }
      } catch {
        // Haptics are a progressive enhancement only.
      }
    },
    [progress.haptics],
  );

  const clearHint = useCallback(() => {
    if (hintTimerRef.current) {
      window.clearTimeout(hintTimerRef.current);
      hintTimerRef.current = null;
    }
    setHintUids([]);
  }, []);

  useEffect(() => {
    return () => {
      if (toastTimerRef.current) window.clearTimeout(toastTimerRef.current);
      if (hintTimerRef.current) window.clearTimeout(hintTimerRef.current);
      timeoutsRef.current.forEach((id) => window.clearTimeout(id));
      timeoutsRef.current.clear();
    };
  }, []);

  // While a pause / help / result dialog is open, take the game controls out
  // of the tab order so keyboard focus stays inside the dialog.
  useEffect(() => {
    const root = screenRef.current;
    if (!root) return;
    root
      .querySelectorAll<HTMLElement>('.game-header, .game-board-area, .bottom-dock')
      .forEach((element) => element.toggleAttribute('inert', modalOpen));
  }, [modalOpen]);

  // Countdown timer. It only advances while the game is live and visible.
  useEffect(() => {
    if (state.status !== 'playing' || state.paused) return;
    let last = performance.now();
    const interval = window.setInterval(() => {
      if (document.visibilityState === 'hidden') {
        last = performance.now();
        return;
      }
      const now = performance.now();
      const elapsedMs = now - last;
      if (elapsedMs >= 1000) {
        const seconds = Math.floor(elapsedMs / 1000);
        last += seconds * 1000;
        dispatch({ type: 'TICK', seconds });
      }
    }, 200);
    return () => window.clearInterval(interval);
  }, [state.status, state.paused]);

  // Keyboard shortcuts: Escape pauses / resumes. Help overlays own their Escape handling.
  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key !== 'Escape') return;
      if (overlayOpen) return;
      if (tutorialOpen || helpOpen) return;
      if (state.status !== 'playing') return;
      event.preventDefault();
      if (pauseOpen) {
        setPauseOpen(false);
        dispatch({ type: 'RESUME' });
        audio.play('click');
      } else {
        openPause();
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  });

  // Device motion: gentle front/back shakes trigger a toss on phones.
  useEffect(() => {
    if (typeof window === 'undefined' || !('DeviceMotionEvent' in window)) return;
    let hasPrev = false;
    let lastX = 0;
    let lastY = 0;
    let lastZ = 0;
    let lastShake = 0;
    const handleMotion = (event: DeviceMotionEvent) => {
      if (!liveForShakeRef.current) return;
      const acc = event.accelerationIncludingGravity ?? event.acceleration;
      if (!acc) return;
      const x = acc.x ?? 0;
      const y = acc.y ?? 0;
      const z = acc.z ?? 0;
      if (hasPrev) {
        const delta = Math.abs(x - lastX) + Math.abs(y - lastY) + Math.abs(z - lastZ);
        const now = performance.now();
        if (delta > 24 && now - lastShake > 1100) {
          lastShake = now;
          doTossRef.current();
        }
      }
      lastX = x;
      lastY = y;
      lastZ = z;
      hasPrev = true;
    };
    window.addEventListener('devicemotion', handleMotion);
    return () => window.removeEventListener('devicemotion', handleMotion);
  }, []);

  // Tick-tock cue for the final ten seconds.
  useEffect(() => {
    const previous = prevTimeRef.current;
    prevTimeRef.current = state.timeLeft;
    if (
      state.status === 'playing' &&
      !state.paused &&
      state.timeLeft < previous &&
      state.timeLeft > 0 &&
      state.timeLeft <= 10
    ) {
      audio.play('tick');
    }
  }, [state.timeLeft, state.status, state.paused]);

  // Report a win exactly once, before paint so the result modal has its data immediately.
  useLayoutEffect(() => {
    if (state.status !== 'won' || reportedWinRef.current) return;
    reportedWinRef.current = true;
    const result: WinResult = {
      levelId: level.id,
      stars: calculateStars(state),
      timeLeft: state.timeLeft,
      timeTotal: state.timeTotal,
      elapsed: state.elapsed,
      score: state.score,
      reviveUsed: state.reviveUsed,
      matchedCount: state.matchedCount,
    };
    const unlockedNow = onWin(level.id, result);
    setNewGooseIds(unlockedNow);
    setWinSnapshot(result);
  }, [state, level.id, onWin]);

  function spawnMatchFx(event: MatchEvent): void {
    if (progress.reduceMotion) return;
    const layer = fxLayerRef.current;
    const tray = trayRef.current;
    if (!layer || !tray) return;
    const layerRect = layer.getBoundingClientRect();
    const slots = tray.querySelectorAll<HTMLElement>('.tray-slot');
    const firstSlot = slots[Math.min(MAX_TRAY_SLOTS - 1, event.slotIndices[0] ?? 0)];

    event.slotIndices.forEach((slotIndex, index) => {
      const slot = slots[slotIndex] ?? firstSlot;
      if (!slot) return;
      const rect = slot.getBoundingClientRect();
      const ghost = document.createElement('div');
      ghost.className = 'fx-ghost';
      const img = document.createElement('img');
      img.src = itemSrc(event.itemType);
      img.alt = '';
      ghost.appendChild(img);
      const centerX = rect.left - layerRect.left + rect.width / 2;
      const centerY = rect.top - layerRect.top + rect.height / 2;
      ghost.style.left = `${centerX}px`;
      ghost.style.top = `${centerY}px`;
      layer.appendChild(ghost);
      const rotation = index === 0 ? -24 : index === 1 ? 20 : 4;
      const anim = ghost.animate(
        [
          { transform: 'translate(-50%, -50%) scale(0.86) rotate(0deg)', opacity: 1 },
          {
            transform: `translate(-50%, -${150 + index * 22}%) scale(1.38) rotate(${rotation}deg)`,
            opacity: 0,
          },
        ],
        {
          duration: 580,
          delay: index * 45,
          easing: 'cubic-bezier(.2,.72,.3,1)',
          fill: 'both',
        },
      );
      anim.onfinish = () => ghost.remove();
      anim.oncancel = () => ghost.remove();

      for (let sparkIndex = 0; sparkIndex < 3; sparkIndex += 1) {
        const spark = document.createElement('i');
        spark.className = 'fx-spark';
        const angle = (index * 60 + sparkIndex * 120 + 25) * (Math.PI / 180);
        const distance = 34 + sparkIndex * 15;
        spark.style.left = `${centerX}px`;
        spark.style.top = `${centerY}px`;
        spark.style.background = sparkIndex % 2 === 0 ? '#ffe354' : '#fff9d1';
        layer.appendChild(spark);
        const sparkAnim = spark.animate(
          [
            { transform: 'translate(-50%, -50%) scale(1)', opacity: 1 },
            {
              transform: `translate(calc(-50% + ${Math.cos(angle) * distance}px), calc(-50% + ${Math.sin(angle) * distance}px)) scale(0.2)`,
              opacity: 0,
            },
          ],
          { duration: 560, delay: 40 + index * 35, easing: 'cubic-bezier(.2,.7,.3,1)', fill: 'both' },
        );
        sparkAnim.onfinish = () => spark.remove();
        sparkAnim.oncancel = () => spark.remove();
      }
    });

    if (firstSlot) {
      const rect = firstSlot.getBoundingClientRect();
      const pop = document.createElement('div');
      pop.className = 'fx-score';
      pop.textContent =
        event.combo > 1 ? `连消 ×${event.combo}  +${event.scoreGain}` : `+${event.scoreGain}`;
      pop.style.left = `${rect.left - layerRect.left + rect.width / 2}px`;
      pop.style.top = `${rect.top - layerRect.top - 6}px`;
      layer.appendChild(pop);
      const anim = pop.animate(
        [
          { transform: 'translate(-50%, 0) scale(0.55)', opacity: 0 },
          { transform: 'translate(-50%, -24px) scale(1.08)', opacity: 1, offset: 0.28 },
          { transform: 'translate(-50%, -66px) scale(1)', opacity: 0 },
        ],
        { duration: 940, easing: 'cubic-bezier(.2,.8,.3,1)', fill: 'both' },
      );
      anim.onfinish = () => pop.remove();
      anim.oncancel = () => pop.remove();
    }
  }

  // Reacts to every reducer event with sound, haptics and lightweight effects.
  useEffect(() => {
    const event: GameEvent | null = state.event;
    if (!event || event.id === lastEventRef.current) return;
    lastEventRef.current = event.id;

    switch (event.kind) {
      case 'pick':
        audio.play('pick');
        haptic(8);
        break;
      case 'match':
        audio.play('match');
        haptic(28);
        spawnMatchFx(event);
        break;
      case 'return':
        audio.play('pick');
        haptic(8);
        break;
      case 'invalid': {
        if (event.reason === 'not-playing') break;
        audio.play('invalid');
        if (event.reason === 'blocked') {
          showToast('被压住啦，先拿走上面的物品');
        } else if (event.reason === 'no-prop') {
          showToast('这个道具已经用完啦，试试颠锅或重开');
        } else if (event.reason === 'holding-full') {
          showToast('暂存栏已经满啦，先把暂存物品放回卡槽');
        } else if (event.reason === 'tray-full') {
          showToast('卡槽满啦，先消除一组再放回吧');
        } else if (event.reason === 'no-plan') {
          showToast('现在凑不齐一组，试试颠锅或打乱吧');
        } else if (event.reason === 'no-board') {
          showToast('餐盘里已经没有物品啦');
        }
        break;
      }
      case 'prop': {
        audio.play('prop');
        if (event.prop === 'remove') {
          haptic(12);
          showToast(`已暂存 ${event.uids.length} 件，点暂存栏可放回`);
        } else if (event.prop === 'shuffle') {
          haptic(14);
          setShuffling(true);
          showToast('餐盘已经打乱重排');
          later(() => setShuffling(false), progress.reduceMotion ? 160 : 520);
        }
        break;
      }
      case 'toss':
        audio.play('toss');
        break;
      case 'revive':
        audio.play('revive');
        haptic(22);
        showToast(`复活成功！继续抓${noun}吧`);
        break;
      case 'win':
        audio.play('win');
        haptic([35, 45, 75]);
        break;
      case 'lose':
        audio.play('lose');
        haptic(85);
        break;
      default:
        break;
    }
  }, [state.event]);

  liveForShakeRef.current = gameInteractive && !tossLockRef.current;

  function getItemAtClient(clientX: number, clientY: number): BoardItem | null {
    const el = plateInnerRef.current;
    if (!el) return null;
    const rect = el.getBoundingClientRect();
    if (rect.width === 0 || rect.height === 0) return null;
    const nx = (clientX - rect.left) / rect.width;
    const ny = (clientY - rect.top) / rect.height;
    if (nx < 0 || nx > 1 || ny < 0 || ny > 1) return null;
    return findItemAt(state.items, nx, ny, BOARD_ASPECT);
  }

  function spawnFlyingClone(
    sourceUid: string,
    type: string,
    rot: number,
    slotIndex: number,
  ): void {
    if (progress.reduceMotion) return;
    const sourceEl = itemRefs.current.get(sourceUid);
    const trayEl = trayRef.current;
    if (!sourceEl || !trayEl) return;
    const source = sourceEl.getBoundingClientRect();
    const slot = trayEl.querySelectorAll<HTMLElement>('.tray-slot')[
      Math.min(MAX_TRAY_SLOTS - 1, Math.max(0, slotIndex))
    ];
    if (!slot) return;
    const target = slot.getBoundingClientRect();
    const size = Math.max(36, Math.min(source.width, source.height) * 0.86);
    const startLeft = source.left + (source.width - size) / 2;
    const startTop = source.top + (source.height - size) / 2;
    const clone = document.createElement('div');
    clone.className = 'flying-clone';
    clone.style.left = `${startLeft}px`;
    clone.style.top = `${startTop}px`;
    clone.style.width = `${size}px`;
    clone.style.height = `${size}px`;
    const img = document.createElement('img');
    img.src = itemSrc(type);
    img.alt = '';
    img.style.transform = `rotate(${rot}deg)`;
    clone.appendChild(img);
    document.body.appendChild(clone);
    const endLeft = target.left + (target.width - size * 0.68) / 2;
    const endTop = target.top + (target.height - size * 0.68) / 2;
    const anim = clone.animate(
      [
        { transform: 'translate(0, 0) scale(1) rotate(0deg)', opacity: 1 },
        {
          transform: `translate(${endLeft - startLeft}px, ${endTop - startTop}px) scale(0.68) rotate(${-rot * 0.35}deg)`,
          opacity: 0.88,
        },
      ],
      { duration: 290, easing: 'cubic-bezier(.22,.72,.3,1)', fill: 'both' },
    );
    anim.onfinish = () => clone.remove();
    anim.oncancel = () => clone.remove();
  }

  function handlePick(item: BoardItem): void {
    if (
      !isLive(state) ||
      tossing ||
      shuffling ||
      tutorialOpen ||
      helpOpen ||
      pauseOpen ||
      overlayOpen
    ) {
      return;
    }
    if (blocked[item.uid]) {
      audio.play('invalid');
      haptic(16);
      showToast('被压住啦，先拿走上面的物品');
      if (!progress.reduceMotion) {
        const el = itemRefs.current.get(item.uid)?.querySelector('img');
        if (el) {
          el.animate(
            [
              { transform: 'translateX(0) rotate(0deg)' },
              { transform: 'translateX(-5px) rotate(-3deg)' },
              { transform: 'translateX(5px) rotate(3deg)' },
              { transform: 'translateX(0) rotate(0deg)' },
            ],
            { duration: 250, easing: 'ease-in-out' },
          );
        }
      }
      return;
    }

    let slotIndex = state.tray.length;
    for (let i = state.tray.length - 1; i >= 0; i -= 1) {
      const held = itemMap.get(state.tray[i]);
      if (held?.type === item.type) {
        slotIndex = i + 1;
        break;
      }
    }
    spawnFlyingClone(item.uid, item.type, item.rot, slotIndex);
    clearHint();
    setPeekUid(null);
    setHoverUid(null);
    dispatch({ type: 'PICK', uid: item.uid });
  }

  function clearPeekPress(suppressClick: boolean): void {
    const record = pressRef.current;
    if (record) {
      window.clearTimeout(record.timer);
      if (record.triggered && suppressClick) {
        suppressClickRef.current = true;
        window.setTimeout(() => {
          suppressClickRef.current = false;
        }, 180);
      }
    }
    pressRef.current = null;
    setPeekUid(null);
  }

  function canInteract(): boolean {
    return (
      isLive(state) &&
      !tutorialOpen &&
      !helpOpen &&
      !pauseOpen &&
      !overlayOpen &&
      !tossing &&
      !shuffling
    );
  }

  function handlePlatePointerDown(event: ReactPointerEvent<HTMLDivElement>): void {
    if (event.pointerType === 'mouse' && event.button !== 0) return;
    if (!canInteract()) return;
    const item = getItemAtClient(event.clientX, event.clientY);
    if (!item) return;
    if (pressRef.current) window.clearTimeout(pressRef.current.timer);
    const record: PressRecord = {
      pointerId: event.pointerId,
      uid: item.uid,
      startX: event.clientX,
      startY: event.clientY,
      triggered: false,
      timer: window.setTimeout(() => {
        if (pressRef.current !== record) return;
        record.triggered = true;
        setPeekUid(item.uid);
        setHoverUid(null);
        haptic(12);
      }, 380),
    };
    pressRef.current = record;
  }

  function handlePlatePointerMove(event: ReactPointerEvent<HTMLDivElement>): void {
    const record = pressRef.current;
    if (record) {
      if (Math.hypot(event.clientX - record.startX, event.clientY - record.startY) > 12) {
        clearPeekPress(false);
      }
      return;
    }
    if (event.pointerType !== 'mouse' || !canInteract()) {
      if (hoverUid !== null) setHoverUid(null);
      return;
    }
    const item = getItemAtClient(event.clientX, event.clientY);
    const nextUid = item && !blocked[item.uid] ? item.uid : null;
    if (nextUid !== hoverUid) setHoverUid(nextUid);
  }

  function handlePlatePointerUp(): void {
    if (pressRef.current) clearPeekPress(true);
  }

  function handlePlatePointerCancel(): void {
    if (pressRef.current) clearPeekPress(false);
  }

  function handlePlatePointerLeave(): void {
    if (pressRef.current) clearPeekPress(false);
    if (hoverUid !== null) setHoverUid(null);
  }

  function handlePlateClick(event: ReactMouseEvent<HTMLDivElement>): void {
    if (suppressClickRef.current) {
      suppressClickRef.current = false;
      return;
    }
    if (!canInteract()) return;
    const item = getItemAtClient(event.clientX, event.clientY);
    if (!item) return;
    handlePick(item);
  }

  function handleProp(prop: PropName): void {
    if (!canInteract()) return;
    clearHint();
    clearPeekPress(false);
    setHoverUid(null);
    dispatch({ type: 'USE_PROP', prop });
  }

  function handleReturnHeld(uid: string): void {
    if (!canInteract()) return;
    clearHint();
    dispatch({ type: 'RETURN_HOLD', uid });
  }

  function handleHint(): void {
    if (!canInteract()) return;
    clearPeekPress(false);
    const free = MAX_TRAY_SLOTS - state.tray.length;
    if (free <= 0) return;
    const trayCounts = new Map<string, number>();
    for (const uid of state.tray) {
      const held = itemMap.get(uid);
      if (held) trayCounts.set(held.type, (trayCounts.get(held.type) ?? 0) + 1);
    }
    const accessibleByType = new Map<string, string[]>();
    for (const item of boardItems) {
      if (blocked[item.uid]) continue;
      const list = accessibleByType.get(item.type) ?? [];
      list.push(item.uid);
      accessibleByType.set(item.type, list);
    }
    const candidates: Array<{ type: string; needed: number; uids: string[] }> = [];
    for (const [type, uids] of accessibleByType.entries()) {
      const inTray = trayCounts.get(type) ?? 0;
      const needed = 3 - inTray;
      if (needed >= 1 && needed <= uids.length && needed <= free) {
        candidates.push({ type, needed, uids: uids.slice(0, needed) });
      }
    }
    if (candidates.length === 0) {
      audio.play('invalid');
      haptic(16);
      showToast('现在没有能直接凑齐的组合，试试颠锅或道具吧');
      return;
    }
    candidates.sort(
      (a, b) =>
        a.needed - b.needed ||
        (trayCounts.get(b.type) ?? 0) - (trayCounts.get(a.type) ?? 0),
    );
    const choice = candidates[0];
    clearHint();
    setHintUids(choice.uids);
    audio.play('star');
    haptic(10);
    showToast(`点亮了 ${choice.needed} 个「${itemName(choice.type)}」，点它们就能消除！`);
    hintTimerRef.current = window.setTimeout(() => {
      setHintUids([]);
      hintTimerRef.current = null;
    }, 2700);
  }

  function doToss(): void {
    if (!canInteract() || tossLockRef.current) return;
    if (!state.items.some((item) => item.status === 'board')) return;
    tossLockRef.current = true;
    clearHint();
    clearPeekPress(false);
    setHoverUid(null);
    setTossing(true);
    haptic(16);
    const reduce = progress.reduceMotion;
    later(
      () => {
        dispatch({ type: 'TOSS' });
      },
      reduce ? 0 : 170,
    );
    later(
      () => {
        tossLockRef.current = false;
        setTossing(false);
      },
      reduce ? 180 : 600,
    );
  }
  doTossRef.current = doToss;

  function closeTutorial(): void {
    setTutorialOpen(false);
    if (state.status === 'playing' && state.paused) dispatch({ type: 'RESUME' });
    onTutorialSeen();
    audio.play('click');
  }

  function openPause(): void {
    if (state.status !== 'playing' || tutorialOpen) return;
    clearPeekPress(false);
    setPeekUid(null);
    setHoverUid(null);
    clearHint();
    setHoverUid(null);
    if (!state.paused) dispatch({ type: 'PAUSE' });
    setPauseOpen(true);
    audio.play('click');
  }

  function resumeGame(): void {
    setPauseOpen(false);
    if (state.status === 'playing' && state.paused) dispatch({ type: 'RESUME' });
    audio.play('click');
  }

  function closeHelp(): void {
    setHelpOpen(false);
    audio.play('click');
  }

  function handleRevive(): void {
    audio.play('click');
    dispatch({ type: 'REVIVE' });
  }

  const screenStyle = {
    ['--cloth-a' as string]: scene.clothA,
    ['--cloth-b' as string]: scene.clothB,
    ['--wood-a' as string]: scene.woodA,
    ['--wood-b' as string]: scene.woodB,
    ['--scene-accent' as string]: scene.accent,
    ['--scene-deep' as string]: scene.accentDeep,
    ['--scene-soft' as string]: scene.soft,
  } as CSSProperties;

  return (
    <div
      ref={screenRef}
      className={`screen game-screen game-${scene.id} ${tossing ? 'is-tossing' : ''} ${
        shuffling ? 'is-shuffling' : ''
      }`}
      style={screenStyle}
      data-level={level.id}
      data-status={state.status}
    >
      <div className="game-wood" aria-hidden="true" />
      <div className="game-cloth" aria-hidden="true" />

      <header className="game-header">
        <div className="game-topline">
          <button type="button" className="game-round-btn" onClick={openPause} aria-label="暂停并返回">
            <ArrowLeft size={21} strokeWidth={3.2} />
          </button>
          <div className="game-title-pill">
            <span className="game-title-chapter">{scene.chapter}</span>
            <strong>
              {level.id} · {level.name}
            </strong>
          </div>
          <div
            className={`game-timer ${timerUrgent ? 'is-urgent' : ''}`}
            aria-label={`剩余时间 ${formatTime(state.timeLeft)}`}
          >
            <Clock size={15} strokeWidth={2.8} />
            <span>{formatTime(state.timeLeft)}</span>
          </div>
          <button
            type="button"
            className="game-round-btn game-pause-btn"
            onClick={openPause}
            aria-label="暂停游戏"
          >
            <Pause size={18} fill="currentColor" strokeWidth={2.6} />
          </button>
        </div>

        <div className="game-progress-row">
          <span className="progress-goose" aria-hidden="true">
            <GoosePortrait gooseId="snow" />
          </span>
          <div
            className="progress-track"
            role="progressbar"
            aria-label="本关消除进度"
            aria-valuemin={0}
            aria-valuemax={level.totalItems}
            aria-valuenow={clearedCount}
          >
            <span className="progress-fill" style={{ width: `${progressPct}%` }} />
            <span className="progress-shine" aria-hidden="true" />
          </div>
          <span className="progress-percent">{progressPct}%</span>
          <span
            className={`progress-reward ${rewardUnlocked ? 'is-unlocked' : ''}`}
            title={`通关奖励：${rewardName}`}
            aria-label={`通关奖励 ${rewardName}`}
          >
            <GoosePortrait gooseId={scene.rewardGoose} locked={!rewardUnlocked} />
          </span>
        </div>

        <div className="game-task">
          <span>
            本关任务：消除 <b>{level.totalItems}</b> 个物品
          </span>
          <em>
            {clearedCount}/{level.totalItems}
          </em>
        </div>
      </header>

      <main className="game-board-area">
        <img className="leaf-deco leaf-deco-left" src={itemSrc('leafy_green')} alt="" aria-hidden="true" />
        <img className="leaf-deco leaf-deco-right" src={itemSrc('leafy_green')} alt="" aria-hidden="true" />

        <div className="board-wrap">
          <div className="plate">
            <div
              ref={plateInnerRef}
              className={`plate-inner ${tossing ? 'is-tossing' : ''} ${
                shuffling ? 'is-shuffling' : ''
              }`}
              style={{ cursor: hoverUid ? 'pointer' : 'default' }}
              onClick={handlePlateClick}
              onPointerDown={handlePlatePointerDown}
              onPointerMove={handlePlatePointerMove}
              onPointerUp={handlePlatePointerUp}
              onPointerCancel={handlePlatePointerCancel}
              onPointerLeave={handlePlatePointerLeave}
              onContextMenu={(event) => event.preventDefault()}
              role="group"
              aria-label={`餐盘，还有 ${boardItems.length} 个物品`}
            >
              {boardItems.map((item) => {
                const isBlocked = Boolean(blocked[item.uid]);
                const isPeek = peekUid === item.uid;
                const isHint = hintUids.includes(item.uid);
                return (
                  <button
                    key={item.uid}
                    ref={(el) => {
                      if (el) itemRefs.current.set(item.uid, el);
                      else itemRefs.current.delete(item.uid);
                    }}
                    type="button"
                    className={`board-item ${isBlocked ? 'is-blocked' : ''} ${
                      hoverUid === item.uid ? 'is-hover' : ''
                    } ${isPeek ? 'is-peek' : ''} ${isHint ? 'is-hint' : ''}`}
                    style={{
                      left: `${item.x / 10}%`,
                      top: `${item.y / 10}%`,
                      width: `${item.size / 10}%`,
                      zIndex: isPeek ? 100000 : isHint ? 99990 : Math.round(item.z),
                      ['--rot' as string]: `${item.rot}deg`,
                      ['--art-scale' as string]: itemArtScale(item.type),
                    }}
                    data-testid="board-item"
                    data-uid={item.uid}
                    data-type={item.type}
                    data-blocked={isBlocked ? 'true' : 'false'}
                    data-z={item.z}
                    aria-label={`${itemName(item.type)}${isBlocked ? '，被压住了' : ''}`}
                    aria-disabled={isBlocked}
                    tabIndex={isBlocked || !gameInteractive ? -1 : 0}
                    onClick={(event) => event.stopPropagation()}
                    onKeyDown={(event) => {
                      if (event.key === 'Enter' || event.key === ' ') {
                        event.preventDefault();
                        if (!event.repeat) handlePick(item);
                      }
                    }}
                  >
                    <span className="board-item-art">
                      <img
                        src={itemSrc(item.type)}
                        alt=""
                        draggable={false}
                        onDragStart={(event) => event.preventDefault()}
                      />
                    </span>
                    <span className="board-item-tag" aria-hidden="true">
                      {itemShortName(item.type)}
                    </span>
                  </button>
                );
              })}
            </div>
            <div className="plate-gloss" aria-hidden="true" />
          </div>

          {peekItem && (
            <div className="peek-tag" role="status">
              <Lightbulb size={13} fill="currentColor" />
              透视中 · {itemName(peekItem.type)}
            </div>
          )}
        </div>

        <button
          type="button"
          className="toss-btn"
          onClick={doToss}
          disabled={!gameInteractive || boardItems.length === 0}
          aria-label="颠锅，把同款物品翻到最上面（手机可摇一摇）"
          title="颠锅：点一下或轻晃手机，同款会翻到最上面"
          data-testid="toss-button"
        >
          <span className="toss-btn-icon">
            <RefreshCw size={21} strokeWidth={2.8} />
          </span>
          <span className="toss-btn-label">颠锅</span>
        </button>
      </main>

      <div className="bottom-dock">
        {state.holding.length > 0 && (
          <div className="holding-bar" role="group" aria-label="暂存栏，点击物品可放回卡槽">
            <span className="holding-label">暂存</span>
            {state.holding.map((uid) => {
              const held = itemMap.get(uid);
              if (!held) return null;
              return (
                <button
                  key={uid}
                  type="button"
                  className="holding-item"
                  onClick={() => handleReturnHeld(uid)}
                  aria-label={`把${itemName(held.type)}放回卡槽`}
                  data-testid="holding-item"
                  data-uid={uid}
                  data-type={held.type}
                >
                  <img
                    src={itemSrc(held.type)}
                    alt=""
                    draggable={false}
                    style={{ transform: `scale(${itemArtScale(held.type)})` }}
                  />
                </button>
              );
            })}
            <small>点击放回</small>
          </div>
        )}

        <div className="props-row" role="group" aria-label="道具">
          <button
            type="button"
            className={`prop-btn prop-remove ${state.props.remove === 0 ? 'is-empty' : ''}`}
            onClick={() => handleProp('remove')}
            aria-label={`移出，剩余 ${state.props.remove} 次`}
            data-testid="prop-remove"
          >
            <span className="prop-icon">
              <FolderInput size={20} strokeWidth={2.6} />
            </span>
            <span className="prop-text">移出</span>
            <em>{state.props.remove}</em>
          </button>
          <button
            type="button"
            className={`prop-btn prop-complete ${state.props.complete === 0 ? 'is-empty' : ''}`}
            onClick={() => handleProp('complete')}
            aria-label={`凑齐，剩余 ${state.props.complete} 次`}
            data-testid="prop-complete"
          >
            <span className="prop-icon">
              <Wand2 size={20} strokeWidth={2.6} />
            </span>
            <span className="prop-text">凑齐</span>
            <em>{state.props.complete}</em>
          </button>
          <button
            type="button"
            className={`prop-btn prop-shuffle ${state.props.shuffle === 0 ? 'is-empty' : ''}`}
            onClick={() => handleProp('shuffle')}
            aria-label={`打乱，剩余 ${state.props.shuffle} 次`}
            data-testid="prop-shuffle"
          >
            <span className="prop-icon">
              <Shuffle size={20} strokeWidth={2.6} />
            </span>
            <span className="prop-text">打乱</span>
            <em>{state.props.shuffle}</em>
          </button>
          <button
            type="button"
            className={`prop-btn prop-hint ${hintUids.length > 0 ? 'is-active' : ''}`}
            onClick={handleHint}
            aria-label="提示，点亮可以直接凑齐的物品"
            data-testid="prop-hint"
          >
            <span className="prop-icon">
              <Lightbulb size={20} strokeWidth={2.6} />
            </span>
            <span className="prop-text">提示</span>
            <em>免费</em>
          </button>
        </div>

        <div className="tray-shell">
          <div
            ref={trayRef}
            className={`tray ${trayTight ? 'is-tight' : ''}`}
            role="group"
            aria-label={`物品卡槽，已占用 ${state.tray.length} 格，共 7 格`}
            data-testid="tray"
          >
            {Array.from({ length: MAX_TRAY_SLOTS }, (_, slotIndex) => {
              const uid = state.tray[slotIndex];
              const item = uid ? itemMap.get(uid) : undefined;
              return (
                <div
                  key={slotIndex}
                  className={`tray-slot ${item ? 'is-filled' : ''}`}
                  data-slot={slotIndex}
                >
                  {item && (
                    <div
                      key={item.uid}
                      className="tray-item"
                      data-type={item.type}
                      data-uid={item.uid}
                    >
                      <img
                        src={itemSrc(item.type)}
                        alt={itemName(item.type)}
                        draggable={false}
                        style={{ transform: `scale(${itemArtScale(item.type)})` }}
                      />
                      <span className="tray-tag" aria-hidden="true">
                        {itemShortName(item.type)}
                      </span>
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      </div>

      <div className="game-fx-layer" ref={fxLayerRef} aria-hidden="true" />
      {toast && (
        <div key={toast.id} className="game-toast" role="status" aria-live="polite">
          {toast.text}
        </div>
      )}

      {pauseOpen && state.status === 'playing' && !tutorialOpen && (
        <PauseModal
          level={level}
          timeLeft={state.timeLeft}
          clearedCount={clearedCount}
          onResume={resumeGame}
          onHelp={() => {
            setHelpOpen(true);
            audio.play('click');
          }}
          onSettings={onOpenSettings}
          onRestart={onReplay}
          onHome={onExitHome}
        />
      )}

      {winSnapshot && state.status === 'won' && (
        <WinModal
          level={level}
          scene={scene}
          result={winSnapshot}
          newGooseIds={newGooseIds}
          nextLevel={nextLevel}
          reduceMotion={progress.reduceMotion}
          onNext={() => nextLevel && onNextLevel(nextLevel.id)}
          onReplay={onReplay}
          onHome={onExitHome}
        />
      )}

      {state.status === 'lost' && (
        <LoseModal
          level={level}
          scene={scene}
          clearedCount={clearedCount}
          reason={state.loseReason ?? 'tray'}
          reviveUsed={state.reviveUsed}
          reduceMotion={progress.reduceMotion}
          onRevive={handleRevive}
          onRetry={onReplay}
          onHome={onExitHome}
        />
      )}

      {helpOpen && !tutorialOpen && <HelpOverlay onClose={closeHelp} />}
      {tutorialOpen && <HelpOverlay tutorial onClose={closeTutorial} />}
    </div>
  );
}
