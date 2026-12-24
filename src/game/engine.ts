import {
  calculateStars,
  clamp,
  computeBlocked,
  generateBoard,
  shuffleInPlace,
} from './board';
import type { LevelConfig } from './levels';
import type {
  BoardItem,
  GameAction,
  GameEvent,
  GameState,
  LoseReason,
  PropCounts,
  PropName,
  InvalidReason,
} from './types';

export const INITIAL_PROPS: PropCounts = {
  remove: 2,
  complete: 2,
  shuffle: 2,
};

export const MAX_TRAY = 7;
export const MAX_HOLDING = 3;
export const COMBO_WINDOW_SECONDS = 4;
export const REVIVE_TIME_BONUS = 40;
export const REVIVE_TRAY_BONUS = 15;

type EventInput =
  | Omit<Extract<GameEvent, { kind: 'pick' }>, 'id'>
  | Omit<Extract<GameEvent, { kind: 'match' }>, 'id'>
  | Omit<Extract<GameEvent, { kind: 'invalid' }>, 'id'>
  | Omit<Extract<GameEvent, { kind: 'prop' }>, 'id'>
  | Omit<Extract<GameEvent, { kind: 'return' }>, 'id'>
  | Omit<Extract<GameEvent, { kind: 'toss' }>, 'id'>
  | Omit<Extract<GameEvent, { kind: 'lose' }>, 'id'>
  | Omit<Extract<GameEvent, { kind: 'win' }>, 'id'>
  | Omit<Extract<GameEvent, { kind: 'revive' }>, 'id'>;

function emit(state: GameState, payload: EventInput): GameState {
  const id = state.eventSeq + 1;
  return { ...state, eventSeq: id, event: { ...payload, id } as GameEvent };
}

export function createGameState(
  level: LevelConfig,
  attempt = 0,
  options: { paused?: boolean } = {},
): GameState {
  return {
    levelId: level.id,
    attempt,
    items: generateBoard(level, attempt),
    tray: [],
    holding: [],
    timeLeft: level.time,
    timeTotal: level.time,
    props: { ...INITIAL_PROPS },
    status: 'playing',
    loseReason: null,
    paused: Boolean(options.paused),
    reviveUsed: false,
    matchedCount: 0,
    score: 0,
    combo: 0,
    lastMatchElapsed: -999,
    elapsed: 0,
    eventSeq: 0,
    event: null,
  };
}

function buildDraft(state: GameState): GameState {
  return {
    ...state,
    items: state.items.map((item) => ({ ...item })),
    tray: [...state.tray],
    holding: [...state.holding],
    props: { ...state.props },
  };
}

function typeOf(draft: GameState, uid: string): string {
  const item = draft.items.find((candidate) => candidate.uid === uid);
  if (!item) throw new Error(`Unknown item ${uid}`);
  return item.type;
}

function itemOf(draft: GameState, uid: string): BoardItem {
  const item = draft.items.find((candidate) => candidate.uid === uid);
  if (!item) throw new Error(`Unknown item ${uid}`);
  return item;
}

export function isLive(state: Pick<GameState, 'status' | 'paused'>): boolean {
  return state.status === 'playing' && !state.paused;
}

interface AddResult {
  slotIndex: number;
  matched: { type: string; uids: string[]; slotIndices: number[] } | null;
}

/**
 * Moves an item into the tray, grouped next to identical items. If this makes
 * three of a kind they are cleared immediately and removed from the tray.
 */
function addToTray(draft: GameState, uid: string): AddResult {
  const item = itemOf(draft, uid);
  item.status = 'tray';
  const type = item.type;
  let insertAt = draft.tray.length;
  for (let i = draft.tray.length - 1; i >= 0; i -= 1) {
    if (typeOf(draft, draft.tray[i]) === type) {
      insertAt = i + 1;
      break;
    }
  }
  draft.tray.splice(insertAt, 0, uid);

  const sameIndices: number[] = [];
  draft.tray.forEach((heldUid, index) => {
    if (typeOf(draft, heldUid) === type) sameIndices.push(index);
  });

  if (sameIndices.length < 3) {
    return { slotIndex: insertAt, matched: null };
  }

  const matchIndices = sameIndices.slice(0, 3);
  const matchUids = matchIndices.map((index) => draft.tray[index]);
  for (const index of [...matchIndices].sort((a, b) => b - a)) {
    draft.tray.splice(index, 1);
  }
  for (const matchUid of matchUids) {
    itemOf(draft, matchUid).status = 'cleared';
  }
  return {
    slotIndex: insertAt,
    matched: { type, uids: matchUids, slotIndices: matchIndices },
  };
}

function countStatus(draft: GameState, status: BoardItem['status']): number {
  let count = 0;
  for (const item of draft.items) if (item.status === status) count += 1;
  return count;
}

function registerMatch(
  draft: GameState,
  base: GameState,
): number {
  draft.matchedCount += 3;
  const continuesCombo =
    base.matchedCount > 0 && draft.elapsed - base.lastMatchElapsed <= COMBO_WINDOW_SECONDS;
  draft.combo = continuesCombo ? base.combo + 1 : 1;
  draft.lastMatchElapsed = draft.elapsed;
  const gain = 100 + (draft.combo - 1) * 30;
  draft.score += gain;
  return gain;
}

function allCleared(draft: GameState): boolean {
  return (
    countStatus(draft, 'board') === 0 &&
    draft.tray.length === 0 &&
    draft.holding.length === 0
  );
}

function finishWin(draft: GameState): GameState {
  const timeBonus = Math.max(0, draft.timeLeft) * 5;
  draft.score += timeBonus;
  draft.status = 'won';
  draft.paused = false;
  return emit(draft, {
    kind: 'win',
    stars: calculateStars(draft),
    scoreGain: timeBonus,
    timeBonus,
  });
}

function finishLose(draft: GameState, reason: LoseReason): GameState {
  draft.status = 'lost';
  draft.loseReason = reason;
  draft.paused = false;
  return emit(draft, { kind: 'lose', reason });
}

function finishTrayResolution(
  draft: GameState,
  base: GameState,
  matched: { type: string; uids: string[]; slotIndices: number[] } | null,
  noMatchEvent: EventInput,
): GameState {
  if (matched) {
    const scoreGain = registerMatch(draft, base);
    if (allCleared(draft)) return finishWin(draft);
    return emit(draft, {
      kind: 'match',
      itemType: matched.type,
      uids: matched.uids,
      slotIndices: matched.slotIndices,
      combo: draft.combo,
      scoreGain,
    });
  }

  if (draft.tray.length >= MAX_TRAY) return finishLose(draft, 'tray');
  if (allCleared(draft)) return finishWin(draft);
  return emit(draft, noMatchEvent);
}

function invalid(state: GameState, reason: InvalidReason, uid?: string): GameState {
  return emit(state, uid ? { kind: 'invalid', reason, uid } : { kind: 'invalid', reason });
}

function handlePick(state: GameState, uid: string): GameState {
  if (!isLive(state)) return invalid(state, 'not-playing', uid);
  const item = state.items.find((candidate) => candidate.uid === uid);
  if (!item || item.status !== 'board') return invalid(state, 'blocked', uid);
  const { blocked } = computeBlocked(state.items);
  if (blocked[uid]) return invalid(state, 'blocked', uid);

  const draft = buildDraft(state);
  draft.score += 10;
  const result = addToTray(draft, uid);
  return finishTrayResolution(draft, state, result.matched, {
    kind: 'pick',
    uid,
    itemType: item.type,
    slotIndex: result.slotIndex,
  });
}

function handleReturnHold(state: GameState, uid: string): GameState {
  if (!isLive(state)) return invalid(state, 'not-playing', uid);
  if (!state.holding.includes(uid)) return invalid(state, 'not-playing', uid);
  if (state.tray.length >= MAX_TRAY) return invalid(state, 'tray-full', uid);

  const draft = buildDraft(state);
  draft.holding = draft.holding.filter((heldUid) => heldUid !== uid);
  const item = itemOf(draft, uid);
  const result = addToTray(draft, uid);
  return finishTrayResolution(draft, state, result.matched, {
    kind: 'return',
    uid,
    itemType: item.type,
  });
}

export interface CompletePlan {
  type: string;
  needed: number;
  uids: string[];
}

export function planComplete(state: GameState): CompletePlan | null {
  const free = MAX_TRAY - state.tray.length;
  if (free <= 0) return null;
  const trayCounts = new Map<string, number>();
  for (const uid of state.tray) {
    const item = state.items.find((candidate) => candidate.uid === uid);
    if (item) trayCounts.set(item.type, (trayCounts.get(item.type) ?? 0) + 1);
  }
  const boardByType = new Map<string, BoardItem[]>();
  for (const item of state.items) {
    if (item.status !== 'board') continue;
    const list = boardByType.get(item.type) ?? [];
    list.push(item);
    boardByType.set(item.type, list);
  }

  const trayCandidates = [...trayCounts.entries()]
    .filter(([, count]) => count > 0 && count < 3)
    .sort((a, b) => b[1] - a[1]);
  for (const [type, count] of trayCandidates) {
    const needed = 3 - count;
    const available = boardByType.get(type) ?? [];
    if (needed <= free && available.length >= needed) {
      const ordered = [...available].sort((a, b) => b.z - a.z);
      return { type, needed, uids: ordered.slice(0, needed).map((item) => item.uid) };
    }
  }

  for (const [type, available] of boardByType.entries()) {
    if ((trayCounts.get(type) ?? 0) > 0) continue;
    if (free >= 3 && available.length >= 3) {
      const ordered = [...available].sort((a, b) => b.z - a.z);
      return { type, needed: 3, uids: ordered.slice(0, 3).map((item) => item.uid) };
    }
  }
  return null;
}

function handleUseProp(state: GameState, prop: PropName): GameState {
  if (!isLive(state)) return invalid(state, 'not-playing');
  if (state.props[prop] <= 0) return invalid(state, 'no-prop');

  if (prop === 'remove') {
    const capacity = MAX_HOLDING - state.holding.length;
    if (capacity <= 0) return invalid(state, 'holding-full');
    if (state.tray.length === 0) return invalid(state, 'no-plan');

    const draft = buildDraft(state);
    const moveCount = Math.min(3, capacity, draft.tray.length);
    const moved: string[] = [];
    for (let i = 0; i < moveCount; i += 1) {
      const uid = draft.tray.pop();
      if (!uid) break;
      itemOf(draft, uid).status = 'holding';
      draft.holding.push(uid);
      moved.push(uid);
    }
    draft.props.remove -= 1;
    return emit(draft, { kind: 'prop', prop: 'remove', uids: moved });
  }

  if (prop === 'complete') {
    const plan = planComplete(state);
    if (!plan) return invalid(state, 'no-plan');
    const draft = buildDraft(state);
    draft.props.complete -= 1;
    let matched: AddResult['matched'] = null;
    for (const uid of plan.uids) {
      const result = addToTray(draft, uid);
      if (result.matched) matched = result.matched;
    }
    if (!matched) {
      // The plan is built to finish a triple; keep the state consistent if an
      // unexpected board was supplied by a caller.
      return finishTrayResolution(draft, state, null, {
        kind: 'prop',
        prop: 'complete',
        uids: plan.uids,
        itemType: plan.type,
      });
    }
    return finishTrayResolution(draft, state, matched, {
      kind: 'prop',
      prop: 'complete',
      uids: plan.uids,
      itemType: plan.type,
    });
  }

  // shuffle
  const active = state.items.filter((item) => item.status === 'board');
  if (active.length === 0) return invalid(state, 'no-board');
  const draft = buildDraft(state);
  const types = draft.items
    .filter((item) => item.status === 'board')
    .map((item) => item.type);
  for (let i = types.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [types[i], types[j]] = [types[j], types[i]];
  }
  let cursor = 0;
  for (const item of draft.items) {
    if (item.status !== 'board') continue;
    item.type = types[cursor];
    cursor += 1;
  }
  draft.props.shuffle -= 1;
  return emit(draft, {
    kind: 'prop',
    prop: 'shuffle',
    uids: active.map((item) => item.uid),
  });
}

function chooseFeaturedType(state: GameState): string {
  const countByType = new Map<string, { board: number; waiting: number }>();
  for (const item of state.items) {
    const entry = countByType.get(item.type) ?? { board: 0, waiting: 0 };
    if (item.status === 'board') entry.board += 1;
    if (item.status === 'tray' || item.status === 'holding') entry.waiting += 1;
    countByType.set(item.type, entry);
  }
  const candidates = [...countByType.entries()].filter(([, entry]) => entry.board > 0);
  let bestScore = -1;
  let bestTypes: string[] = [];
  for (const [type, entry] of candidates) {
    const waitScore = entry.waiting >= 2 ? 100 : entry.waiting === 1 ? 45 : 0;
    const score = waitScore + entry.board * 3 + (entry.waiting > 0 ? 8 : 0);
    if (score > bestScore) {
      bestScore = score;
      bestTypes = [type];
    } else if (score === bestScore) {
      bestTypes.push(type);
    }
  }
  return bestTypes[Math.floor(Math.random() * bestTypes.length)];
}

function handleToss(state: GameState): GameState {
  if (!isLive(state)) return invalid(state, 'not-playing');
  const active = state.items.filter((item) => item.status === 'board');
  if (active.length === 0) return invalid(state, 'no-board');

  const featuredType = chooseFeaturedType(state);
  const draft = buildDraft(state);
  const draftActive = draft.items.filter((item) => item.status === 'board');
  const featured = draftActive.filter((item) => item.type === featuredType);
  const others = draftActive.filter((item) => item.type !== featuredType);

  // Nudge every item slightly, keeping all hit circles inside the board.
  for (const item of draftActive) {
    item.x = Math.round(clamp(item.x + (Math.random() * 2 - 1) * 28, 140, 860) * 10) / 10;
    item.y = Math.round(clamp(item.y + (Math.random() * 2 - 1) * 28, 150, 860) * 10) / 10;
    item.rot = Math.round(clamp(item.rot + (Math.random() * 2 - 1) * 9, -40, 40));
  }

  // Bring the featured items to the top of the pile so shaking is useful.
  const zValues = draftActive.map((item) => item.z).sort((a, b) => a - b);
  const featuredZ = zValues.slice(zValues.length - featured.length).sort((a, b) => a - b);
  const otherZ = shuffleInPlace(zValues.slice(0, zValues.length - featured.length), Math.random);
  featured.sort((a, b) => a.uid.localeCompare(b.uid));
  featured.forEach((item, index) => {
    item.z = featuredZ[index] ?? item.z;
  });
  others
    .sort((a, b) => a.uid.localeCompare(b.uid))
    .forEach((item, index) => {
      item.z = otherZ[index] ?? item.z;
    });

  return emit(draft, {
    kind: 'toss',
    featuredType,
    uids: featured.map((item) => item.uid),
  });
}

function rescueTrayWithRevive(draft: GameState): void {
  let movedToTray = 0;
  while (movedToTray < 3 && draft.holding.length < MAX_HOLDING && draft.tray.length > 0) {
    const uid = draft.tray.pop();
    if (!uid) break;
    itemOf(draft, uid).status = 'holding';
    draft.holding.push(uid);
    movedToTray += 1;
  }
  // If the holding bar is already full, put the remaining items back on top
  // of the pile instead.
  const maxBoardZ = draft.items
    .filter((item) => item.status === 'board')
    .reduce((max, item) => Math.max(max, item.z), 0);
  let lifted = 0;
  while (movedToTray < 3 && draft.tray.length > 0) {
    const uid = draft.tray.pop();
    if (!uid) break;
    const item = itemOf(draft, uid);
    item.status = 'board';
    item.z = maxBoardZ + 10 * (lifted + 1);
    item.x = clamp(item.x + (Math.random() * 2 - 1) * 45, 170, 830);
    item.y = clamp(item.y + (Math.random() * 2 - 1) * 45, 180, 830);
    lifted += 1;
    movedToTray += 1;
  }
}

function handleRevive(state: GameState): GameState {
  if (state.status !== 'lost' || state.reviveUsed) return state;
  const reason = state.loseReason;
  const draft = buildDraft(state);
  draft.reviveUsed = true;
  draft.status = 'playing';
  draft.paused = false;
  draft.loseReason = null;

  if (draft.tray.length >= MAX_TRAY) {
    rescueTrayWithRevive(draft);
  }
  const bonus = reason === 'time' ? REVIVE_TIME_BONUS : REVIVE_TRAY_BONUS;
  // Revive genuinely adds time even when the player wiped out early in the
  // countdown. Cap only at the original limit plus a small revive allowance.
  const revivedTime = Math.max(0, draft.timeLeft) + bonus;
  draft.timeLeft = Math.max(1, Math.min(draft.timeTotal + 45, revivedTime));

  return emit(draft, { kind: 'revive', reason });
}

export function gameReducer(state: GameState, action: GameAction): GameState {
  switch (action.type) {
    case 'TICK': {
      if (!isLive(state)) return state;
      const seconds = action.seconds ?? 1;
      if (seconds <= 0) return state;
      const nextTime = Math.max(0, state.timeLeft - seconds);
      if (nextTime <= 0) {
        const draft: GameState = { ...state, timeLeft: 0, elapsed: state.elapsed + seconds };
        return finishLose(draft, 'time');
      }
      return { ...state, timeLeft: nextTime, elapsed: state.elapsed + seconds };
    }
    case 'PICK':
      return handlePick(state, action.uid);
    case 'USE_PROP':
      return handleUseProp(state, action.prop);
    case 'RETURN_HOLD':
      return handleReturnHold(state, action.uid);
    case 'TOSS':
      return handleToss(state);
    case 'PAUSE':
      return state.status === 'playing' && !state.paused ? { ...state, paused: true } : state;
    case 'RESUME':
      return state.status === 'playing' && state.paused ? { ...state, paused: false } : state;
    case 'REVIVE':
      return handleRevive(state);
    default:
      return state;
  }
}

export function countByStatus(state: GameState) {
  const result = { board: 0, tray: state.tray.length, holding: state.holding.length, cleared: 0 };
  for (const item of state.items) {
    if (item.status === 'board') result.board += 1;
    else if (item.status === 'cleared') result.cleared += 1;
  }
  return result;
}
