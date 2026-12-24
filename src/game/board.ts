import { ITEM_DEFS } from './items';
import type { BoardItem, BoardPlacement, GameState } from './types';
import type { LevelConfig as LevelConfigType } from './levels';

/** The board's inner height divided by its inner width (~370×430 plate). */
export const BOARD_ASPECT = 1.173;
/** Hit circle radius as a fraction of an item's square box. */
export const HIT_FRACTION = 0.38;
/** An item becomes unclickable once more than this share of its hit circle is covered. */
export const COVERAGE_BLOCK_THRESHOLD = 0.5;

export type Rng = () => number;

export function mulberry32(seed: number): Rng {
  let a = seed >>> 0;
  return () => {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function hashString(text: string): number {
  let hash = 2166136261;
  for (let i = 0; i < text.length; i += 1) {
    hash ^= text.charCodeAt(i);
    hash = Math.imul(hash, 16777619);
  }
  return hash >>> 0;
}

export function shuffleInPlace<T>(list: T[], rng: Rng): T[] {
  for (let i = list.length - 1; i > 0; i -= 1) {
    const j = Math.floor(rng() * (i + 1));
    [list[i], list[j]] = [list[j], list[i]];
  }
  return list;
}

export function clamp(value: number, min: number, max: number): number {
  return Math.min(max, Math.max(min, value));
}

// A deterministic set of 37 sample points inside the unit disk. The same sample
// set drives generation, lock checks and the solver-order guarantee.
const SAMPLE_OFFSETS: ReadonlyArray<readonly [number, number]> = (() => {
  const points: Array<readonly [number, number]> = [[0, 0]];
  const rings: Array<[number, number]> = [
    [0.45, 6],
    [0.72, 12],
    [0.95, 18],
  ];
  for (const [radius, count] of rings) {
    for (let i = 0; i < count; i += 1) {
      const angle = (i / count) * Math.PI * 2 + radius;
      points.push([Math.cos(angle) * radius, Math.sin(angle) * radius]);
    }
  }
  return points;
})();

export interface Geometry {
  x: number;
  y: number;
  size: number;
  z: number;
}

function computeFlags(geoms: Geometry[], aspect: number = BOARD_ASPECT) {
  const blocked: boolean[] = new Array(geoms.length).fill(false);
  const coverage: number[] = new Array(geoms.length).fill(0);
  for (let i = 0; i < geoms.length; i += 1) {
    const a = geoms[i];
    const ax = a.x / 1000;
    const ay = (a.y / 1000) * aspect;
    const ar = (a.size / 1000) * HIT_FRACTION;
    let covered = 0;
    for (const [ox, oy] of SAMPLE_OFFSETS) {
      const px = ax + ox * ar;
      const py = ay + oy * ar;
      let hit = false;
      for (let j = 0; j < geoms.length; j += 1) {
        if (j === i) continue;
        const b = geoms[j];
        if (b.z <= a.z) continue;
        const bx = b.x / 1000;
        const by = (b.y / 1000) * aspect;
        const br = (b.size / 1000) * HIT_FRACTION;
        const dx = px - bx;
        const dy = py - by;
        if (dx * dx + dy * dy < br * br) {
          hit = true;
          break;
        }
      }
      if (hit) covered += 1;
    }
    coverage[i] = covered / SAMPLE_OFFSETS.length;
    blocked[i] = coverage[i] > COVERAGE_BLOCK_THRESHOLD;
  }
  return { blocked, coverage };
}

/** Computes which currently-on-board items are covered by higher items. */
export function computeBlocked(
  items: ReadonlyArray<Pick<BoardItem, 'uid' | 'x' | 'y' | 'size' | 'z' | 'status'>>,
  aspect: number = BOARD_ASPECT,
  includeCoverage = false,
): { blocked: Record<string, boolean>; coverage: Record<string, number> } {
  const active = items.filter((item) => item.status === 'board');
  const flags = computeFlags(active, aspect);
  const blocked: Record<string, boolean> = {};
  const coverage: Record<string, number> = {};
  active.forEach((item, index) => {
    blocked[item.uid] = flags.blocked[index];
    if (includeCoverage) coverage[item.uid] = flags.coverage[index];
  });
  return { blocked, coverage };
}

/**
 * Board generation uses items with temporary uids so geometry checks can be
 * reused by the assignment search.
 */
function computeGeometryBlocked<T extends Geometry>(geoms: T[], aspect: number = BOARD_ASPECT) {
  return computeFlags(geoms, aspect).blocked;
}

function makeLayerCounts(total: number, layers: number): number[] {
  if (total === 27 && layers === 4) return [9, 8, 6, 4];
  if (total === 36 && layers === 5) return [10, 9, 8, 5, 4];
  if (total === 36 && layers === 4) return [11, 10, 8, 7];
  const counts: number[] = [];
  const weights = Array.from({ length: layers }, (_, i) => 1.2 - (i / Math.max(1, layers - 1)) * 0.46);
  const sum = weights.reduce((acc, weight) => acc + weight, 0);
  let assigned = 0;
  for (let i = 0; i < layers; i += 1) {
    const count = i === layers - 1 ? total - assigned : Math.max(2, Math.floor((total * weights[i]) / sum));
    counts.push(count);
    assigned += count;
  }
  return counts;
}

function gridFor(count: number): { cols: number; rows: number } {
  if (count <= 9) return { cols: 3, rows: 3 };
  return { cols: 4, rows: 3 };
}

function makePlacements(level: LevelConfigType, rng: Rng): BoardPlacement[] {
  const total = level.typeIds.length * 3;
  const layerCounts = makeLayerCounts(total, level.layers);
  const base = total <= 27 ? 250 : 236;
  const placements: BoardPlacement[] = [];
  let orderInLayer = 0;

  for (let layer = 0; layer < level.layers; layer += 1) {
    const count = layerCounts[layer];
    const t = level.layers === 1 ? 0 : layer / (level.layers - 1);
    // Edge-aligned grids spread every layer across the whole plate so the
    // platter looks generously piled instead of clustering in the middle.
    const rx = 328 - 10 * t;
    const ry = 298 - 8 * t;
    const { cols, rows } = gridFor(count);
    const cells: Array<[number, number]> = [];
    for (let row = 0; row < rows; row += 1) {
      for (let col = 0; col < cols; col += 1) cells.push([col, row]);
    }
    shuffleInPlace(cells, rng);
    let chosen = cells.slice(0, count);
    // Keep the middle of the platter populated on every 3x3 layer so no
    // awkward empty hole opens up in the middle of the pile.
    if (cols === 3 && rows === 3 && count >= 4 && count < 9) {
      const center = cells.find(([col, row]) => col === 1 && row === 1);
      if (center && !chosen.some(([col, row]) => col === 1 && row === 1)) {
        chosen = [chosen[0], center, ...chosen.slice(2)];
      }
    }
    const cellW = cols > 1 ? (2 * rx) / (cols - 1) : 2 * rx;
    const cellH = rows > 1 ? (2 * ry) / (rows - 1) : 2 * ry;
    const jitterX = cellW * 0.2;
    const jitterY = cellH * 0.2;
    const layerShiftX = (rng() * 2 - 1) * 22;
    const layerShiftY = (rng() * 2 - 1) * 18;

    orderInLayer = 0;
    for (const [col, row] of chosen) {
      const fx = cols > 1 ? col / (cols - 1) : 0.5;
      const fy = rows > 1 ? row / (rows - 1) : 0.5;
      const x = clamp(
        500 - rx + fx * 2 * rx + (rng() * 2 - 1) * jitterX + layerShiftX,
        142,
        858,
      );
      const y = clamp(
        500 - ry + fy * 2 * ry + (rng() * 2 - 1) * jitterY + layerShiftY,
        150,
        850,
      );
      const size = base * (0.95 + rng() * 0.11);
      const z = layer * 10000 + orderInLayer * 13 + Math.floor(rng() * 9);
      placements.push({
        x: Math.round(x * 10) / 10,
        y: Math.round(y * 10) / 10,
        size: Math.round(size * 10) / 10,
        rot: Math.round((rng() * 2 - 1) * 34),
        z,
        layer,
      });
      orderInLayer += 1;
    }
  }

  return placements;
}

/**
 * Produces an order in which all placements can be picked without ever being
 * blocked. Types assigned in triples along this order guarantee a solvable deal
 * using at most two tray slots at a time.
 */
function geometricRemovalOrder(
  placements: BoardPlacement[],
  rng: Rng,
  surfaceBias: number,
): number[] {
  const order: number[] = [];
  const remaining = placements.map((_, index) => index);

  while (remaining.length > 0) {
    const geoms = remaining.map((index) => placements[index]);
    const flags = computeGeometryBlocked(geoms);
    let availableLocal = geoms.map((_, local) => local).filter((local) => !flags[local]);
    if (availableLocal.length === 0) {
      let best = 0;
      for (let i = 1; i < geoms.length; i += 1) {
        if (geoms[i].z > geoms[best].z) best = i;
      }
      availableLocal = [best];
    }

    let pickLocal: number;
    if (rng() < surfaceBias) {
      const highestLayer = Math.max(...availableLocal.map((local) => geoms[local].layer));
      const top = availableLocal.filter((local) => geoms[local].layer === highestLayer);
      pickLocal = top[Math.floor(rng() * top.length)];
    } else {
      pickLocal = availableLocal[Math.floor(rng() * availableLocal.length)];
    }
    const placementIndex = remaining[pickLocal];
    order.push(placementIndex);
    remaining.splice(pickLocal, 1);
  }

  return order;
}

export function generateBoardWithOrder(
  level: LevelConfigType,
  attempt: number,
): { items: BoardItem[]; solvableOrder: string[] } {
  const rng = mulberry32(hashString(`${level.id}:${attempt}:zhuadae`) ^ 0x9e3779b9);
  const placements = makePlacements(level, rng);
  const order = geometricRemovalOrder(placements, rng, level.surfaceBias);
  const types = shuffleInPlace([...level.typeIds], rng);
  const typeAtPlacement: Array<string | undefined> = new Array(placements.length).fill(undefined);

  for (let triple = 0; triple < types.length; triple += 1) {
    for (let k = 0; k < 3; k += 1) {
      typeAtPlacement[order[triple * 3 + k]] = types[triple];
    }
  }

  const items: BoardItem[] = placements.map((placement, index) => {
    const type = typeAtPlacement[index];
    if (!type) throw new Error('Board generation failed to assign every placement');
    return {
      uid: `p${index}`,
      type,
      x: placement.x,
      y: placement.y,
      size: placement.size,
      rot: placement.rot,
      z: placement.z,
      layer: placement.layer,
      status: 'board',
    };
  });

  items.sort((a, b) => a.z - b.z);
  return {
    items,
    solvableOrder: order.map((placementIndex) => `p${placementIndex}`),
  };
}

export function generateBoard(level: LevelConfigType, attempt: number): BoardItem[] {
  return generateBoardWithOrder(level, attempt).items;
}

/** Finds the topmost on-board item under a point given in inner-board fractions (0..1). */
export function findItemAt(
  items: ReadonlyArray<BoardItem>,
  nx: number,
  ny: number,
  aspect: number = BOARD_ASPECT,
): BoardItem | null {
  const px = nx;
  const py = ny * aspect;
  const sorted = items.filter((item) => item.status === 'board').sort((a, b) => b.z - a.z);
  for (const item of sorted) {
    const ix = item.x / 1000;
    const iy = (item.y / 1000) * aspect;
    const r = (item.size / 1000) * HIT_FRACTION;
    const dx = px - ix;
    const dy = py - iy;
    if (dx * dx + dy * dy <= r * r) return item;
  }
  return null;
}

/** Returns the item's hit-circle center and radius in inner-board fractions. */
export function itemHitCircle(item: Pick<BoardItem, 'x' | 'y' | 'size'>) {
  return {
    nx: item.x / 1000,
    ny: item.y / 1000,
    radiusX: (item.size / 1000) * HIT_FRACTION,
    radiusY: ((item.size / 1000) * HIT_FRACTION) / BOARD_ASPECT,
  };
}

export function calculateStars(
  state: Pick<GameState, 'timeLeft' | 'timeTotal' | 'reviveUsed'>,
): number {
  const ratio = state.timeLeft / Math.max(1, state.timeTotal);
  if (!state.reviveUsed && ratio >= 0.45) return 3;
  if (!state.reviveUsed && ratio >= 0.2) return 2;
  if (state.reviveUsed && ratio >= 0.5) return 2;
  return 1;
}

/** Visual scale applied to the item's art inside its fixed hit box. */
export function itemArtScale(type: string): number {
  return ITEM_DEFS[type]?.scale ?? 1;
}

export function starsThresholdLabel(): string {
  return '剩余时间≥45%且未复活得 3 星，≥20% 得 2 星';
}

export function levelTypeCheck(level: LevelConfigType): boolean {
  return new Set(level.typeIds).size === level.typeIds.length && level.totalItems === level.typeIds.length * 3;
}
