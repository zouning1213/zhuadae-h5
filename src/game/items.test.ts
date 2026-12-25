import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { ITEM_DEFS, itemSrc } from './items';

const HD_DIR = join(process.cwd(), 'public', 'assets', 'items-hd');

describe('HD item artwork', () => {
  it('ships one HD WebP for every one of the 68 item definitions', () => {
    const ids = Object.keys(ITEM_DEFS);
    expect(ids).toHaveLength(68);
    const files = readdirSync(HD_DIR).filter((name) => name.endsWith('.webp')).sort();
    expect(files).toEqual(ids.map((id) => `${id}.webp`).sort());
    for (const id of ids) {
      const file = join(HD_DIR, `${id}.webp`);
      expect(existsSync(file)).toBe(true);
      const bytes = readFileSync(file);
      expect(bytes.subarray(0, 4).toString('ascii')).toBe('RIFF');
      expect(bytes.subarray(8, 12).toString('ascii')).toBe('WEBP');
      expect(bytes.length).toBeGreaterThan(6_000);
    }
  });

  it('routes every item image through the HD set', () => {
    for (const id of Object.keys(ITEM_DEFS)) {
      expect(itemSrc(id)).toContain(`/assets/items-hd/${id}.webp`);
      expect(itemSrc(id)).not.toContain('/assets/items/');
    }
  });

  it('restores all twelve orchard fruit names and images', () => {
    const orchard = ['red_apple', 'banana', 'strawberry', 'tangerine', 'grapes', 'peach', 'watermelon', 'pineapple', 'mango', 'lemon', 'kiwi_fruit', 'cherries'];
    expect(orchard.map((id) => ITEM_DEFS[id].name)).toEqual([
      '红苹果', '香蕉', '草莓', '砂糖橘', '葡萄', '水蜜桃', '西瓜', '菠萝', '芒果', '柠檬', '猕猴桃', '樱桃',
    ]);
    expect(orchard.every((id) => itemSrc(id).endsWith(`/assets/items-hd/${id}.webp`))).toBe(true);
  });
});
