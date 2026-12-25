import { GEESE } from './geese';
import { LEVELS, LEVEL_BY_ID, type LevelConfig } from './levels';
import {
  DEFAULT_ACTIVE_SKIN,
  DEFAULT_SKIN_PACK,
  PANPAN_LOOKS,
  isSkinPack,
  type SkinPack,
} from './skins';
import type { WinResult } from './types';

export interface LevelRecord {
  cleared: boolean;
  stars: number;
  bestScore: number;
  bestTimeLeft: number;
  plays: number;
}

export interface Progress {
  version: 1;
  completed: Record<string, LevelRecord>;
  totalCaught: number;
  sound: boolean;
  music: boolean;
  haptics: boolean;
  reduceMotion: boolean;
  province: string;
  tutorialSeen: boolean;
  lastPlayed: string | null;
  /** Active character art pack (盼盼限定 by default; classic geese optional). */
  skinPack: SkinPack;
  /** Collectible character used as the home / pause display look. */
  activeSkinId: string;
}

export const PROVINCES = [
  '广东',
  '山东',
  '江苏',
  '浙江',
  '河南',
  '四川',
  '河北',
  '湖南',
  '安徽',
  '福建',
  '湖北',
  '广西',
  '陕西',
  '重庆',
  '北京',
  '上海',
];

export const DEFAULT_PROGRESS: Progress = {
  version: 1,
  completed: {},
  totalCaught: 0,
  sound: true,
  music: true,
  haptics: true,
  reduceMotion: false,
  province: '广东',
  tutorialSeen: false,
  lastPlayed: null,
  skinPack: DEFAULT_SKIN_PACK,
  activeSkinId: DEFAULT_ACTIVE_SKIN,
};

export function totalStars(progress: Progress): number {
  return Object.values(progress.completed).reduce((sum, record) => sum + record.stars, 0);
}

export function recordFor(progress: Progress, levelId: string): LevelRecord | undefined {
  return progress.completed[levelId];
}

export function isLevelCompleted(progress: Progress, levelId: string): boolean {
  return Boolean(progress.completed[levelId]?.cleared);
}

export function isLevelUnlocked(progress: Progress, level: LevelConfig): boolean {
  if (!level.previousLevelId) return true;
  return isLevelCompleted(progress, level.previousLevelId);
}

export function starsForScene(progress: Progress, sceneIndex: number): number {
  return [1, 2].reduce(
    (sum, stage) => sum + (progress.completed[`${sceneIndex}-${stage}`]?.stars ?? 0),
    0,
  );
}

export function clearedLevelsCount(progress: Progress): number {
  return LEVELS.filter((level) => isLevelCompleted(progress, level.id)).length;
}

export function isGooseUnlocked(progress: Progress, gooseId: string): boolean {
  const goose = GEESE.find((candidate) => candidate.id === gooseId);
  if (!goose) return false;
  if (goose.unlock.kind === 'starter') return true;
  if (goose.unlock.kind === 'scene') {
    return isLevelCompleted(progress, `${goose.unlock.sceneIndex}-2`);
  }
  return totalStars(progress) >= goose.unlock.stars;
}

export function collectedGeese(progress: Progress): string[] {
  return GEESE.filter((goose) => isGooseUnlocked(progress, goose.id)).map((goose) => goose.id);
}

/** The display look currently chosen for the home stage (falls back to the starter look). */
export function activeSkinFor(progress: Progress): string {
  return isGooseUnlocked(progress, progress.activeSkinId) ? progress.activeSkinId : DEFAULT_ACTIVE_SKIN;
}

export function nextRecommendedLevel(progress: Progress): LevelConfig {
  const pending = LEVELS.find(
    (level) => isLevelUnlocked(progress, level) && !isLevelCompleted(progress, level.id),
  );
  return pending ?? LEVELS[LEVELS.length - 1];
}

export function playerLevel(progress: Progress): number {
  return 1 + Math.floor(totalStars(progress) / 3);
}

export function applyWin(
  progress: Progress,
  result: WinResult,
): { progress: Progress; newGooseIds: string[] } {
  const level = LEVEL_BY_ID[result.levelId];
  if (!level) return { progress, newGooseIds: [] };
  const previous = progress.completed[result.levelId];
  const record: LevelRecord = {
    cleared: true,
    stars: Math.max(previous?.stars ?? 0, result.stars),
    bestScore: Math.max(previous?.bestScore ?? 0, result.score),
    bestTimeLeft: Math.max(previous?.bestTimeLeft ?? 0, result.timeLeft),
    plays: (previous?.plays ?? 0) + 1,
  };
  const updated: Progress = {
    ...progress,
    completed: { ...progress.completed, [result.levelId]: record },
    totalCaught: progress.totalCaught + 1,
    lastPlayed: result.levelId,
  };
  const before = new Set(collectedGeese(progress));
  const newGooseIds = collectedGeese(updated).filter((id) => !before.has(id));
  return { progress: updated, newGooseIds };
}

export function normalizeProgress(raw: unknown): Progress {
  if (!raw || typeof raw !== 'object') return { ...DEFAULT_PROGRESS };
  const value = raw as Partial<Progress>;
  const completed: Record<string, LevelRecord> = {};
  if (value.completed && typeof value.completed === 'object') {
    for (const level of LEVELS) {
      const record = (value.completed as Record<string, unknown>)[level.id];
      if (!record || typeof record !== 'object') continue;
      const r = record as Partial<LevelRecord>;
      completed[level.id] = {
        cleared: Boolean(r.cleared),
        stars: Math.max(0, Math.min(3, Math.round(Number(r.stars) || 0))),
        bestScore: Math.max(0, Math.round(Number(r.bestScore) || 0)),
        bestTimeLeft: Math.max(0, Math.round(Number(r.bestTimeLeft) || 0)),
        plays: Math.max(0, Math.round(Number(r.plays) || 0)),
      };
    }
  }
  return {
    version: 1,
    completed,
    totalCaught: Math.max(0, Math.round(Number(value.totalCaught) || 0)),
    sound: value.sound !== false,
    music: value.music !== false,
    haptics: value.haptics !== false,
    reduceMotion: value.reduceMotion === true,
    province: PROVINCES.includes(String(value.province)) ? String(value.province) : DEFAULT_PROGRESS.province,
    tutorialSeen: value.tutorialSeen === true,
    lastPlayed: typeof value.lastPlayed === 'string' && LEVEL_BY_ID[value.lastPlayed] ? value.lastPlayed : null,
    skinPack: isSkinPack(value.skinPack) ? value.skinPack : DEFAULT_SKIN_PACK,
    activeSkinId:
      typeof value.activeSkinId === 'string' && PANPAN_LOOKS[value.activeSkinId]
        ? value.activeSkinId
        : DEFAULT_ACTIVE_SKIN,
  };
}
