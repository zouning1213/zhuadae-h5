import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { GEESE } from './geese';
import { applyWin, activeSkinFor, isGooseUnlocked, normalizeProgress } from './progress';
import {
  DEFAULT_ACTIVE_SKIN,
  DEFAULT_SKIN_PACK,
  PANPAN_LOOKS,
  SKIN_PACKS,
  SKIN_PACK_LIST,
  characterName,
  characterNoun,
  characterUnlockHint,
  getCharacter,
  isSkinPack,
} from './skins';

describe('Panpan skin pack', () => {
  it('provides one Panpan look per collectible slot with unique names', () => {
    const ids = GEESE.map((goose) => goose.id);
    expect(Object.keys(PANPAN_LOOKS).sort()).toEqual([...ids].sort());
    const looks = ids.map((id) => PANPAN_LOOKS[id]);
    expect(new Set(looks.map((look) => look.name)).size).toBe(12);
    expect(looks.filter((look) => look.source === 'photo')).toHaveLength(7);
    expect(looks.filter((look) => look.source === 'derived')).toHaveLength(5);
    for (const look of looks) {
      expect(look.name).toMatch(/盼盼/);
      expect(look.sourcePhoto).toBeGreaterThanOrEqual(1);
      expect(look.sourcePhoto).toBeLessThanOrEqual(7);
      expect(look.tagline.length).toBeGreaterThan(5);
      expect(look.accent).toMatch(/^#[0-9a-f]{6}$/i);
    }
  });

  it('ships every processed portrait as a local webp asset', () => {
    for (const id of Object.keys(PANPAN_LOOKS)) {
      const file = join(process.cwd(), 'public', 'assets', 'panpan', `${id}.webp`);
      expect(existsSync(file), `missing ${file}`).toBe(true);
    }
  });

  it('keeps the classic goose pack as an optional skin and maps names by pack', () => {
    expect(SKIN_PACK_LIST.map((pack) => pack.id)).toEqual(['panpan', 'classic']);
    expect(SKIN_PACKS.panpan.name).toBe('盼盼限定');
    expect(SKIN_PACKS.classic.name).toBe('经典鹅村');
    expect(characterNoun('panpan')).toBe('盼盼');
    expect(characterNoun('classic')).toBe('大鹅');

    const panpan = getCharacter('guoguo', 'panpan');
    expect(panpan.name).toBe('樱桃盼盼');
    expect(panpan.image).toMatch(/assets\/panpan\/guoguo\.webp$/);
    expect(panpan.decor).toBe('cherry');
    expect(panpan.unlock).toEqual({ kind: 'scene', sceneIndex: 1 });

    const classic = getCharacter('guoguo', 'classic');
    expect(classic.name).toBe('果果鹅');
    expect(classic.accessory).toBe('leaf');
    expect(classic.image).toBeUndefined();

    expect(characterName('snow', 'panpan')).toBe('比耶盼盼');
    expect(characterName('unknown-id', 'classic')).toBe('小白鹅');
    expect(getCharacter('unknown-id', 'panpan').id).toBe('snow');
  });

  it('describes unlocks for both packs without duplicating rules', () => {
    const fresh = normalizeProgress(null);
    expect(characterUnlockHint('snow', 'panpan', fresh)).toBe('初始看板');
    expect(characterUnlockHint('snow', 'classic', fresh)).toBe('初始伙伴');
    expect(characterUnlockHint('guoguo', 'panpan', fresh)).toBe('通关果园篇第 2 关');
    expect(characterUnlockHint('xingxing', 'panpan', fresh)).toBe('集齐 4 颗星（0/4）');

    // One cleared 1-1 with 3 stars: scene reward still locked, 4-star look not yet.
    const partial = applyWin(fresh, {
      levelId: '1-1',
      stars: 3,
      timeLeft: 100,
      timeTotal: 150,
      elapsed: 50,
      score: 1200,
      reviveUsed: false,
      matchedCount: 27,
    }).progress;
    expect(characterUnlockHint('xingxing', 'panpan', partial)).toBe('集齐 4 颗星（3/4）');

    // Clearing 1-2 unlocks both the scene look and the 4-star achievement look.
    const more = applyWin(partial, {
      levelId: '1-2',
      stars: 3,
      timeLeft: 120,
      timeTotal: 210,
      elapsed: 90,
      score: 2400,
      reviveUsed: false,
      matchedCount: 36,
    }).progress;
    expect(isGooseUnlocked(more, 'guoguo')).toBe(true);
    expect(isGooseUnlocked(more, 'xingxing')).toBe(true);
    expect(more.skinPack).toBe('panpan');
  });
});

describe('skin progress persistence', () => {
  it('defaults old saves to the Panpan pack and starter look', () => {
    expect(DEFAULT_SKIN_PACK).toBe('panpan');
    expect(DEFAULT_ACTIVE_SKIN).toBe('snow');
    const legacy = normalizeProgress({ completed: {}, totalCaught: 4, sound: false });
    expect(legacy.skinPack).toBe('panpan');
    expect(legacy.activeSkinId).toBe('snow');
    expect(legacy.totalCaught).toBe(4);
    expect(legacy.sound).toBe(false);
  });

  it('persists valid choices and sanitizes invalid ones', () => {
    const classic = normalizeProgress({ skinPack: 'classic', activeSkinId: 'huangjin' });
    expect(classic.skinPack).toBe('classic');
    expect(classic.activeSkinId).toBe('huangjin');

    const broken = normalizeProgress({ skinPack: 'neon-hack', activeSkinId: 'not-a-skin' });
    expect(broken.skinPack).toBe('panpan');
    expect(broken.activeSkinId).toBe('snow');
    expect(isSkinPack('panpan')).toBe(true);
    expect(isSkinPack('classic')).toBe(true);
    expect(isSkinPack('other')).toBe(false);
  });

  it('falls back to the starter look if the chosen look is locked', () => {
    const fresh = normalizeProgress({ activeSkinId: 'huangjin' });
    expect(activeSkinFor(fresh)).toBe('snow');
    const unlocked = normalizeProgress({
      activeSkinId: 'snow',
      completed: {
        '1-1': { cleared: true, stars: 3, bestScore: 1, bestTimeLeft: 1, plays: 1 },
      },
    });
    // 3 stars alone does not unlock the 4-star look.
    expect(activeSkinFor({ ...unlocked, activeSkinId: 'xingxing' })).toBe('snow');
    expect(activeSkinFor({ ...unlocked, activeSkinId: 'guoguo' })).toBe('snow');
  });
});
