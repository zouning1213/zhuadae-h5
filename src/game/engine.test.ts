import { describe, expect, it } from 'vitest';
import { calculateStars, computeBlocked, generateBoardWithOrder } from './board';
import {
  MAX_HOLDING,
  MAX_TRAY,
  createGameState,
  gameReducer,
  planComplete,
} from './engine';
import { LEVELS, LEVEL_BY_ID, getNextLevelId, sceneOfLevel } from './levels';
import {
  DEFAULT_PROGRESS,
  applyWin,
  collectedGeese,
  isGooseUnlocked,
  isLevelUnlocked,
  nextRecommendedLevel,
  normalizeProgress,
  totalStars,
} from './progress';
import type { BoardItem, GameState, ItemStatus } from './types';

function click(state: GameState, uid: string): GameState {
  return gameReducer(state, { type: 'PICK', uid });
}

function manualState(
  entries: Array<[uid: string, type: string, status: ItemStatus]>,
  overrides: Partial<GameState> = {},
): GameState {
  const items: BoardItem[] = entries.map(([uid, type, status], index) => {
    const col = index % 5;
    const row = Math.floor(index / 5);
    return {
      uid,
      type,
      x: 120 + col * 175,
      y: 140 + row * 180,
      size: 100,
      rot: 0,
      z: index * 10,
      layer: 0,
      status,
    };
  });
  return {
    ...createGameState(LEVEL_BY_ID['1-1'], 0),
    items,
    tray: entries.filter(([, , status]) => status === 'tray').map(([uid]) => uid),
    holding: entries.filter(([, , status]) => status === 'holding').map(([uid]) => uid),
    ...overrides,
  };
}

describe('level catalog', () => {
  it('contains six scenes with two levels each and matching totals', () => {
    expect(sceneOfLevel(LEVELS[0]).name).toBe('果园篇');
    expect(LEVELS).toHaveLength(12);
    for (const level of LEVELS) {
      expect(level.typeIds).toHaveLength(level.stage === 1 ? 9 : 12);
      expect(new Set(level.typeIds).size).toBe(level.typeIds.length);
      expect(level.totalItems).toBe(level.typeIds.length * 3);
      expect(level.time).toBeGreaterThan(90);
    }
    expect(getNextLevelId('1-1')).toBe('1-2');
    expect(getNextLevelId('6-2')).toBeNull();
  });
});

describe('generated deals', () => {
  it('gives every type exactly three copies, and a construction order that clears the board', () => {
    for (const level of LEVELS) {
      for (let attempt = 0; attempt < 2; attempt += 1) {
        const { items, solvableOrder } = generateBoardWithOrder(level, attempt);
        expect(items).toHaveLength(level.totalItems);
        expect(solvableOrder).toHaveLength(level.totalItems);
        const counts = new Map<string, number>();
        for (const item of items) counts.set(item.type, (counts.get(item.type) ?? 0) + 1);
        for (const type of level.typeIds) expect(counts.get(type)).toBe(3);

        let state = createGameState(level, attempt);
        expect(state.items.map((item) => item.uid)).toEqual(items.map((item) => item.uid));
        for (let i = 0; i < solvableOrder.length; i += 1) {
          state = click(state, solvableOrder[i]);
          expect(state.event?.kind).not.toBe('invalid');
          expect(state.tray.length).toBeLessThanOrEqual(2);
          if ((i + 1) % 3 === 0) {
            expect(state.matchedCount).toBe(i + 1);
            if (i === solvableOrder.length - 1) {
              expect(state.event?.kind).toBe('win');
            } else {
              expect(state.event?.kind).toBe('match');
            }
          }
        }
        expect(state.status).toBe('won');
        expect(state.event?.kind).toBe('win');
        expect(state.tray).toHaveLength(0);
        expect(state.matchedCount).toBe(level.totalItems);
        expect(calculateStars(state)).toBe(3);
      }
    }
  }, 30000);

  it('rejects picking an item that is buried under higher items', () => {
    const level = LEVEL_BY_ID['1-2'];
    const state = createGameState(level, 0);
    const { blocked } = computeBlocked(state.items);
    const buriedUid = Object.keys(blocked).find((uid) => blocked[uid]);
    expect(buriedUid).toBeTruthy();
    const next = click(state, buriedUid as string);
    expect(next.tray).toHaveLength(0);
    expect(next.event).toMatchObject({ kind: 'invalid', reason: 'blocked', uid: buriedUid });
  });
});

describe('tray rules', () => {
  it('groups identical items, clears three as soon as the third arrives and counts combos', () => {
    const { solvableOrder, items } = generateBoardWithOrder(LEVEL_BY_ID['1-1'], 0);
    const typeOf = new Map(items.map((item) => [item.uid, item.type]));
    let state = createGameState(LEVEL_BY_ID['1-1'], 0);

    state = click(state, solvableOrder[0]);
    state = click(state, solvableOrder[1]);
    expect(state.tray).toHaveLength(2);
    expect(state.tray.every((uid) => typeOf.get(uid) === typeOf.get(solvableOrder[0]))).toBe(true);
    expect(state.matchedCount).toBe(0);

    state = click(state, solvableOrder[2]);
    expect(state.tray).toHaveLength(0);
    expect(state.matchedCount).toBe(3);
    expect(state.event).toMatchObject({ kind: 'match', combo: 1, scoreGain: 100 });
    expect(state.items.filter((item) => item.status === 'cleared')).toHaveLength(3);

    state = click(state, solvableOrder[3]);
    state = click(state, solvableOrder[4]);
    state = click(state, solvableOrder[5]);
    expect(state.event).toMatchObject({ kind: 'match', combo: 2, scoreGain: 130 });
    expect(state.matchedCount).toBe(6);
    expect(state.score).toBe(6 * 10 + 100 + 130);
  });

  it('does not lose when the seventh item completes a triple', () => {
    const state = manualState(
      [
        ['A1', 'apple', 'tray'],
        ['A2', 'apple', 'tray'],
        ['B1', 'banana', 'tray'],
        ['C1', 'carrot', 'tray'],
        ['D1', 'donut', 'tray'],
        ['E1', 'egg', 'tray'],
        ['A3', 'apple', 'board'],
      ],
      { props: { remove: 2, complete: 2, shuffle: 2 } },
    );
    const next = click(state, 'A3');
    expect(next.status).toBe('playing');
    expect(next.event?.kind).toBe('match');
    expect(next.tray).toHaveLength(4);
    expect(next.matchedCount).toBe(3);
  });

  it('loses when seven unmatched items fill the tray', () => {
    const state = manualState([
      ['A1', 'apple', 'tray'],
      ['B1', 'banana', 'tray'],
      ['C1', 'carrot', 'tray'],
      ['D1', 'donut', 'tray'],
      ['E1', 'egg', 'tray'],
      ['F1', 'fish', 'tray'],
      ['G1', 'grape', 'board'],
    ]);
    const next = click(state, 'G1');
    expect(next.tray).toHaveLength(MAX_TRAY);
    expect(next.status).toBe('lost');
    expect(next.loseReason).toBe('tray');
    expect(next.event).toMatchObject({ kind: 'lose', reason: 'tray' });
  });

  it('wins only after the board, tray and holding bar are all empty', () => {
    const state = manualState(
      [
        ['A1', 'apple', 'tray'],
        ['A2', 'apple', 'tray'],
        ['A3', 'apple', 'board'],
        ['B1', 'banana', 'holding'],
      ],
      { timeLeft: 80, timeTotal: 150 },
    );
    const afterTriple = click(state, 'A3');
    expect(afterTriple.status).toBe('playing');
    expect(afterTriple.event?.kind).toBe('match');
    const afterReturn = gameReducer(afterTriple, { type: 'RETURN_HOLD', uid: 'B1' });
    expect(afterReturn.status).toBe('playing');
    expect(afterReturn.tray).toHaveLength(1);

    const nearWin = manualState([
      ['A1', 'apple', 'tray'],
      ['A2', 'apple', 'tray'],
      ['A3', 'apple', 'board'],
    ]);
    const won = click(nearWin, 'A3');
    expect(won.status).toBe('won');
    expect(won.event).toMatchObject({ kind: 'win', stars: 3, timeBonus: 150 * 5 });
    // The first two apples were already in the tray, so only the third pick scores +10.
    expect(won.score).toBe(10 + 100 + 750);
  });
});

describe('props', () => {
  it('移出 moves up to three items into the holding bar and back', () => {
    let state = manualState([
      ['A1', 'apple', 'tray'],
      ['B1', 'banana', 'tray'],
      ['C1', 'carrot', 'tray'],
      ['D1', 'donut', 'tray'],
    ]);
    state = gameReducer(state, { type: 'USE_PROP', prop: 'remove' });
    expect(state.tray).toEqual(['A1']);
    expect(state.holding).toEqual(['D1', 'C1', 'B1']);
    expect(state.props.remove).toBe(1);
    expect(state.event).toMatchObject({ kind: 'prop', prop: 'remove', uids: ['D1', 'C1', 'B1'] });

    state = gameReducer(state, { type: 'RETURN_HOLD', uid: 'C1' });
    expect(state.tray).toEqual(['A1', 'C1']);
    expect(state.holding).toEqual(['D1', 'B1']);
    expect(state.event).toMatchObject({ kind: 'return', uid: 'C1' });

    const full = manualState(
      [
        ['A1', 'apple', 'tray'],
        ['B1', 'banana', 'holding'],
        ['C1', 'carrot', 'holding'],
        ['D1', 'donut', 'holding'],
      ],
      { props: { remove: 2, complete: 2, shuffle: 2 } },
    );
    const next = gameReducer(full, { type: 'USE_PROP', prop: 'remove' });
    expect(next.event).toMatchObject({ kind: 'invalid', reason: 'holding-full' });
    expect(next.props.remove).toBe(2);
  });

  it('凑齐 finds the missing item(s) and completes a triple immediately', () => {
    let state = manualState([
      ['A1', 'apple', 'tray'],
      ['A2', 'apple', 'tray'],
      ['B1', 'banana', 'tray'],
      ['A3', 'apple', 'board'],
      ['B2', 'banana', 'board'],
      ['B3', 'banana', 'board'],
      ['X1', 'xigua', 'board'],
    ]);
    expect(planComplete(state)).toEqual({ type: 'apple', needed: 1, uids: ['A3'] });
    state = gameReducer(state, { type: 'USE_PROP', prop: 'complete' });
    expect(state.tray).toEqual(['B1']);
    expect(state.props.complete).toBe(1);
    expect(state.event).toMatchObject({ kind: 'match', itemType: 'apple', combo: 1 });
    expect(state.matchedCount).toBe(3);

    state = gameReducer(state, { type: 'USE_PROP', prop: 'complete' });
    expect(state.props.complete).toBe(0);
    expect(state.matchedCount).toBe(6);
    expect(state.tray).toHaveLength(0);
    expect(state.status).toBe('playing');

    const noneLeft = gameReducer(state, { type: 'USE_PROP', prop: 'complete' });
    expect(noneLeft.event).toMatchObject({ kind: 'invalid', reason: 'no-prop' });
  });

  it('凑齐 requires enough free slots for the missing pieces', () => {
    const entries: Array<[string, string, ItemStatus]> = [
      ['A1', 'apple', 'tray'],
      ['A2', 'apple', 'tray'],
      ['B1', 'banana', 'tray'],
      ['C1', 'carrot', 'tray'],
      ['D1', 'donut', 'tray'],
      ['E1', 'egg', 'tray'],
      ['A3', 'apple', 'board'],
      ['B2', 'banana', 'board'],
      ['B3', 'banana', 'board'],
      ['C2', 'carrot', 'board'],
      ['C3', 'carrot', 'board'],
    ];
    const state = manualState(entries);
    // Six of seven slots are used, so only a pair can be completed (one free slot).
    expect(planComplete(state)).toEqual({ type: 'apple', needed: 1, uids: ['A3'] });
  });

  it('打乱 preserves the remaining multiset and consumes a charge', () => {
    const state = createGameState(LEVEL_BY_ID['2-1'], 0);
    const before = state.items
      .filter((item) => item.status === 'board')
      .map((item) => item.type)
      .sort();
    const next = gameReducer(state, { type: 'USE_PROP', prop: 'shuffle' });
    const after = next.items
      .filter((item) => item.status === 'board')
      .map((item) => item.type)
      .sort();
    expect(after).toEqual(before);
    expect(next.props.shuffle).toBe(1);
    expect(next.event?.kind).toBe('prop');
  });
});

describe('颠锅 (toss)', () => {
  it('brings a matching type to the top so it can be collected right away', () => {
    const { items } = generateBoardWithOrder(LEVEL_BY_ID['1-2'], 1);
    let state = createGameState(LEVEL_BY_ID['1-2'], 1);
    expect(state.items.map((item) => item.uid)).toEqual(items.map((item) => item.uid));
    state = gameReducer(state, { type: 'TOSS' });
    const event = state.event;
    expect(event?.kind).toBe('toss');
    if (!event || event.kind !== 'toss') throw new Error('expected toss event');
    const featured = state.items.filter((item) => item.type === event.featuredType && item.status === 'board');
    expect(event.uids.sort()).toEqual(featured.map((item) => item.uid).sort());
    const topThree = [...state.items]
      .filter((item) => item.status === 'board')
      .sort((a, b) => b.z - a.z)
      .slice(0, featured.length)
      .map((item) => item.uid)
      .sort();
    expect(featured.map((item) => item.uid).sort()).toEqual(topThree);

    for (const uid of event.uids) {
      state = click(state, uid);
      expect(state.event?.kind).not.toBe('invalid');
    }
    expect(state.event?.kind).toBe('match');
  });

  it('prefers a type that already has two copies waiting in the tray and leaves it pickable', () => {
    const state = manualState(
      [
        ['A1', 'apple', 'tray'],
        ['A2', 'apple', 'tray'],
        ['A3', 'apple', 'board'],
        ['B1', 'banana', 'board'],
        ['B2', 'banana', 'board'],
        ['B3', 'banana', 'board'],
        ['C1', 'carrot', 'board'],
      ],
      { props: { remove: 2, complete: 2, shuffle: 2 } },
    );
    const tossed = gameReducer(state, { type: 'TOSS' });
    expect(tossed.event).toMatchObject({ kind: 'toss', featuredType: 'apple', uids: ['A3'] });
    const picked = click(tossed, 'A3');
    expect(picked.event?.kind).toBe('match');
    expect(picked.items.find((item) => item.uid === 'A3')?.status).toBe('cleared');
  });
});

describe('time, pause, revive', () => {
  it('pauses the countdown and loses when time runs out', () => {
    let state = createGameState(LEVEL_BY_ID['1-1'], 0);
    expect(state.timeLeft).toBe(LEVEL_BY_ID['1-1'].time);
    state = gameReducer(state, { type: 'TICK', seconds: 100 });
    expect(state.timeLeft).toBe(50);
    state = gameReducer(state, { type: 'PAUSE' });
    expect(state.paused).toBe(true);
    const paused = gameReducer(state, { type: 'TICK', seconds: 20 });
    expect(paused.timeLeft).toBe(50);
    const pickedWhilePaused = click(paused, paused.items.find((item) => item.status === 'board')!.uid);
    expect(pickedWhilePaused.event).toMatchObject({ kind: 'invalid', reason: 'not-playing' });
    state = gameReducer(state, { type: 'RESUME' });
    state = gameReducer(state, { type: 'TICK', seconds: 49 });
    expect(state.status).toBe('playing');
    state = gameReducer(state, { type: 'TICK', seconds: 1 });
    expect(state.status).toBe('lost');
    expect(state.loseReason).toBe('time');
    expect(state.timeLeft).toBe(0);
    expect(state.event).toMatchObject({ kind: 'lose', reason: 'time' });
  });

  it('revives once from tray overflow, moving three items out of the tray', () => {
    const lost = click(
      manualState([
        ['A1', 'apple', 'tray'],
        ['B1', 'banana', 'tray'],
        ['C1', 'carrot', 'tray'],
        ['D1', 'donut', 'tray'],
        ['E1', 'egg', 'tray'],
        ['F1', 'fish', 'tray'],
        ['G1', 'grape', 'board'],
      ]),
      'G1',
    );
    expect(lost.status).toBe('lost');
    const revived = gameReducer(lost, { type: 'REVIVE' });
    expect(revived.status).toBe('playing');
    expect(revived.reviveUsed).toBe(true);
    expect(revived.tray).toHaveLength(4);
    expect(revived.holding).toHaveLength(MAX_HOLDING);
    expect(revived.holding).toEqual(['G1', 'F1', 'E1']);
    expect(revived.timeLeft).toBe(165);
    expect(revived.event).toMatchObject({ kind: 'revive', reason: 'tray' });

    const second = gameReducer(revived, { type: 'REVIVE' });
    expect(second).toBe(revived);
  });

  it('revives once from a timeout with bonus time, and star ratings reflect time and revive use', () => {
    let state = createGameState(LEVEL_BY_ID['1-1'], 0);
    state = gameReducer(state, { type: 'TICK', seconds: state.timeTotal });
    expect(state.status).toBe('lost');
    expect(state.loseReason).toBe('time');
    const revived = gameReducer(state, { type: 'REVIVE' });
    expect(revived.status).toBe('playing');
    expect(revived.timeLeft).toBe(40);
    expect(revived.reviveUsed).toBe(true);

    expect(calculateStars({ timeLeft: 100, timeTotal: 150, reviveUsed: false })).toBe(3);
    expect(calculateStars({ timeLeft: 60, timeTotal: 150, reviveUsed: false })).toBe(2);
    expect(calculateStars({ timeLeft: 20, timeTotal: 150, reviveUsed: false })).toBe(1);
    expect(calculateStars({ timeLeft: 100, timeTotal: 150, reviveUsed: true })).toBe(2);
    expect(calculateStars({ timeLeft: 30, timeTotal: 150, reviveUsed: true })).toBe(1);
  });
});

describe('progress and collection', () => {
  it('unlocks levels sequentially and collects scene and star geese', () => {
    let progress = { ...DEFAULT_PROGRESS };
    expect(isLevelUnlocked(progress, LEVEL_BY_ID['1-1'])).toBe(true);
    expect(isLevelUnlocked(progress, LEVEL_BY_ID['1-2'])).toBe(false);
    expect(nextRecommendedLevel(progress).id).toBe('1-1');
    expect(collectedGeese(progress)).toEqual(['snow']);

    let result = applyWin(progress, {
      levelId: '1-1',
      stars: 3,
      timeLeft: 110,
      timeTotal: 150,
      elapsed: 40,
      score: 1400,
      reviveUsed: false,
      matchedCount: 27,
    });
    progress = result.progress;
    expect(result.newGooseIds).toEqual([]);
    expect(progress.totalCaught).toBe(1);
    expect(isLevelUnlocked(progress, LEVEL_BY_ID['1-2'])).toBe(true);
    expect(nextRecommendedLevel(progress).id).toBe('1-2');

    result = applyWin(progress, {
      levelId: '1-2',
      stars: 3,
      timeLeft: 120,
      timeTotal: 210,
      elapsed: 90,
      score: 2000,
      reviveUsed: false,
      matchedCount: 36,
    });
    progress = result.progress;
    expect(result.newGooseIds).toEqual(['guoguo', 'xingxing']);
    expect(isGooseUnlocked(progress, 'guoguo')).toBe(true);
    expect(isLevelUnlocked(progress, LEVEL_BY_ID['2-1'])).toBe(true);
    expect(totalStars(progress)).toBe(6);

    // Replaying with fewer stars keeps the best star count.
    const replay = applyWin(progress, {
      levelId: '1-1',
      stars: 1,
      timeLeft: 5,
      timeTotal: 150,
      elapsed: 145,
      score: 100,
      reviveUsed: true,
      matchedCount: 27,
    });
    expect(replay.progress.completed['1-1'].stars).toBe(3);
    expect(replay.newGooseIds).toEqual([]);
    expect(replay.progress.totalCaught).toBe(progress.totalCaught + 1);
  });

  it('sanitizes stored progress safely', () => {
    expect(normalizeProgress(null)).toEqual(DEFAULT_PROGRESS);
    const corrupted = normalizeProgress({
      completed: { '1-1': { cleared: true, stars: 99, bestScore: -5 }, 'bad': {} },
      totalCaught: -3,
      province: '不存在',
      sound: false,
    });
    expect(corrupted.completed['1-1']).toMatchObject({
      cleared: true,
      stars: 3,
      bestScore: 0,
      plays: 0,
    });
    expect(corrupted.completed['bad']).toBeUndefined();
    expect(corrupted.totalCaught).toBe(0);
    expect(corrupted.province).toBe('广东');
    expect(corrupted.sound).toBe(false);
  });
});
