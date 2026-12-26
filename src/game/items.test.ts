import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { ITEM_DEFS, itemName, itemShortName, itemSrc } from './items';

const FOOD_DIR = join(process.cwd(), 'public', 'assets', 'food');
const MANIFEST = JSON.parse(readFileSync(join(process.cwd(), 'scripts', 'food_photos.json'), 'utf8')) as {
  items: Record<string, { id: string; name: string; short: string; dishEn: string; mealId: string; mealUrl: string; image: string }>;
};

describe('real dish photo tiles', () => {
  it('ships one circular WebP dish photo for each of the 68 item definitions', () => {
    const ids = Object.keys(ITEM_DEFS);
    expect(ids).toHaveLength(68);
    const files = readdirSync(FOOD_DIR).filter((name) => name.endsWith('.webp')).sort();
    expect(files).toEqual(ids.map((id) => `${id}.webp`).sort());
    for (const id of ids) {
      const file = join(FOOD_DIR, `${id}.webp`);
      expect(existsSync(file)).toBe(true);
      const bytes = readFileSync(file);
      expect(bytes.subarray(0, 4).toString('ascii')).toBe('RIFF');
      expect(bytes.subarray(8, 12).toString('ascii')).toBe('WEBP');
      expect(bytes.length).toBeGreaterThan(12_000);
    }
  });

  it('routes every tile through the real dish photo set', () => {
    for (const [id, def] of Object.entries(ITEM_DEFS)) {
      expect(itemSrc(id)).toContain(`/assets/food/${id}.webp`);
      expect(itemSrc(id)).not.toContain('/assets/bbq/');
      expect(itemName(id)).toBe(def.name);
    }
  });

  it('maps 68 distinct item definitions to 68 unique source dishes and names', () => {
    const names = Object.values(ITEM_DEFS).map((def) => def.name);
    expect(new Set(names).size).toBe(68);
    const dishes = Object.values(MANIFEST.items);
    expect(dishes).toHaveLength(68);
    expect(new Set(dishes.map((dish) => dish.mealId)).size).toBe(68);
    expect(new Set(dishes.map((dish) => dish.dishEn)).size).toBe(68);
    expect(ITEM_DEFS.red_apple.name).toBe('苹果杏仁挞');
    expect(ITEM_DEFS.banana.name).toBe('日式炸鸡块');
    expect(ITEM_DEFS.pizza.name).toBe('玛格丽特披萨');
    expect(ITEM_DEFS.squid.name).toBe('酥炸鱿鱼圈');
    expect(ITEM_DEFS.shrimp.name).toBe('宫保虾球');
  });

  it('gives every item a unique short tag of two to four characters', () => {
    const entries = Object.entries(ITEM_DEFS);
    expect(entries).toHaveLength(68);
    const shorts = entries.map(([, def]) => def.short);
    expect(new Set(shorts).size).toBe(68);
    for (const [id, def] of entries) {
      expect(def.short.length).toBeGreaterThanOrEqual(2);
      expect(def.short.length).toBeLessThanOrEqual(4);
      expect(itemShortName(id)).toBe(def.short);
      expect(MANIFEST.items[id].short).toBe(def.short);
      expect(MANIFEST.items[id].name).toBe(def.name);
    }
    expect(itemShortName('red_apple')).toBe('苹果挞');
    expect(itemShortName('banana')).toBe('炸鸡块');
    expect(itemShortName('pizza')).toBe('披萨');
    expect(itemShortName('shrimp')).toBe('宫保虾');
  });
});
