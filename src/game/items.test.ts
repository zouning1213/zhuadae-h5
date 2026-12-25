import { existsSync, readFileSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { ITEM_DEFS, itemName, itemSrc } from './items';

const ART_DIR = join(process.cwd(), 'public', 'assets', 'bbq');

describe('original BBQ and braised-prawn dish artwork', () => {
  it('ships one original 512px SVG for each of the 68 item definitions', () => {
    const ids = Object.keys(ITEM_DEFS);
    expect(ids).toHaveLength(68);
    const files = readdirSync(ART_DIR).filter((name) => name.endsWith('.svg')).sort();
    expect(files).toEqual(ids.map((id) => `${id}.svg`).sort());
    for (const id of ids) {
      const file = join(ART_DIR, `${id}.svg`);
      expect(existsSync(file)).toBe(true);
      const svg = readFileSync(file, 'utf8');
      expect(svg.startsWith('<svg ')).toBe(true);
      expect(svg).toContain('viewBox="0 0 512 512"');
      expect(svg).toContain('</svg>');
      // Original vector art only — no raster embeds, no external references.
      expect(svg).not.toMatch(/<image\b/i);
      expect(svg).not.toContain('href=');
      expect(svg.length).toBeGreaterThan(4_000);
    }
  });

  it('routes every tile image through the new vector art set', () => {
    for (const [id, def] of Object.entries(ITEM_DEFS)) {
      expect(itemSrc(id)).toContain(`/assets/bbq/${id}.svg`);
      expect(itemName(id)).toBe(def.name);
    }
  });

  it('has 34 BBQ dishes and 34 prawn dishes with 68 unique display names', () => {
    const names = Object.values(ITEM_DEFS).map((def) => def.name);
    expect(new Set(names).size).toBe(68);
    expect(names.filter((name) => name.includes('虾'))).toHaveLength(34);
    expect(names.filter((name) => !name.includes('虾'))).toHaveLength(34);
    expect(ITEM_DEFS.red_apple.name).toBe('蜜汁烤鸡翅');
    expect(ITEM_DEFS.strawberry.name).toBe('孜然羊肉串');
    expect(ITEM_DEFS.pizza.name).toBe('油焖大虾');
    expect(ITEM_DEFS.shrimp.name).toBe('虾滑');
  });
});
