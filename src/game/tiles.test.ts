import { existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { SCENE_BY_ID } from './levels';
import {
  PANPAN_TILES,
  PANPAN_TILE_LIST,
  hasPanpanTileFaces,
  panpanTileFor,
  tileFaceName,
  tileFaceScale,
  tileFaceSrc,
} from './tiles';

const orchard = SCENE_BY_ID.orchard;

describe('Panpan orchard photo tile set', () => {
  it('maps every orchard fruit type to one unique photo look', () => {
    expect(Object.keys(PANPAN_TILES)).toEqual(orchard.items);
    expect(orchard.items).toHaveLength(12);
    expect(PANPAN_TILE_LIST).toHaveLength(12);
    expect(new Set(Object.values(PANPAN_TILES).map((look) => look.name)).size).toBe(12);
    expect(new Set(Object.values(PANPAN_TILES).map((look) => look.sourcePage)).size).toBe(12);
    for (const look of Object.values(PANPAN_TILES)) {
      expect(look.name).toMatch(/盼盼$/);
      expect(look.sourcePage).toBeGreaterThanOrEqual(1);
      expect(look.sourcePage).toBeLessThanOrEqual(27);
      expect(look.accent).toMatch(/^#[0-9a-f]{6}$/i);
      expect(look.accent2).toMatch(/^#[0-9a-f]{6}$/i);
    }
  });

  it('ships exactly twelve transparent 512px WebP stickers', () => {
    const dir = join(process.cwd(), 'public', 'assets', 'tiles');
    const files = readdirSync(dir).filter((name) => name.endsWith('.webp')).sort();
    expect(files).toEqual(orchard.items.map((type) => `${type}.webp`).sort());
    for (const type of orchard.items) {
      expect(existsSync(join(dir, `${type}.webp`))).toBe(true);
    }
  });

  it('uses photo tiles only for orchard + Panpan pack', () => {
    expect(hasPanpanTileFaces('panpan', 'orchard')).toBe(true);
    expect(hasPanpanTileFaces('classic', 'orchard')).toBe(false);
    expect(hasPanpanTileFaces('panpan', 'veggie')).toBe(false);
    expect(panpanTileFor('red_apple', 'panpan', 'orchard')?.name).toBe('软糯盼盼');
    expect(panpanTileFor('carrot', 'panpan', 'orchard')).toBeNull();

    expect(tileFaceSrc('red_apple', 'panpan', 'orchard')).toMatch(/assets\/tiles\/red_apple\.webp$/);
    expect(tileFaceName('red_apple', 'panpan', 'orchard')).toBe('软糯盼盼');
    expect(tileFaceScale('red_apple', 'panpan', 'orchard')).toBe(1);
    expect(tileFaceScale('pot_of_food', 'panpan', 'orchard')).toBe(1.1);

    // Classic pack restores the original Fluent 3D fruit artwork and names.
    expect(tileFaceSrc('red_apple', 'classic', 'orchard')).toMatch(/assets\/items\/red_apple\.png$/);
    expect(tileFaceName('red_apple', 'classic', 'orchard')).toBe('红苹果');
    expect(tileFaceScale('red_apple', 'classic', 'orchard')).toBe(1);

    // Other themes keep their original 3D ingredients even in the Panpan pack.
    expect(tileFaceSrc('carrot', 'panpan', 'veggie')).toMatch(/assets\/items\/carrot\.png$/);
    expect(tileFaceName('carrot', 'panpan', 'veggie')).toBe('胡萝卜');
    expect(tileFaceSrc('sushi', 'panpan', 'diner')).toMatch(/assets\/items\/sushi\.png$/);
  });

  it('covers the nine-type teaching stage and adds the remaining three in 1-2', () => {
    const firstNine = orchard.items.slice(0, 9);
    const lastThree = orchard.items.slice(9);
    expect(firstNine).toEqual([
      'red_apple',
      'banana',
      'strawberry',
      'tangerine',
      'grapes',
      'peach',
      'watermelon',
      'pineapple',
      'mango',
    ]);
    expect(lastThree).toEqual(['lemon', 'kiwi_fruit', 'cherries']);
    for (const type of orchard.items) {
      expect(tileFaceSrc(type, 'panpan', 'orchard')).toContain(`/assets/tiles/${type}.webp`);
    }
  });
});
