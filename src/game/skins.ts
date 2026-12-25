import { GOOSE_BY_ID, type AccessoryKind, type GooseUnlock } from './geese';
import { assetUrl } from './items';
import { SCENES } from './levels';

export type SkinPack = 'panpan' | 'classic';

export const DEFAULT_SKIN_PACK: SkinPack = 'panpan';
export const DEFAULT_ACTIVE_SKIN = 'snow';

export function isSkinPack(value: unknown): value is SkinPack {
  return value === 'panpan' || value === 'classic';
}

export interface SkinPackInfo {
  id: SkinPack;
  name: string;
  shortName: string;
  subtitle: string;
  description: string;
  accent: string;
  accent2: string;
  badge: string;
}

export const SKIN_PACKS: Record<SkinPack, SkinPackInfo> = {
  panpan: {
    id: 'panpan',
    name: '盼盼限定',
    shortName: '盼盼',
    subtitle: '照片造型 · 果园篇照片牌面',
    description:
      '以盼盼的照片裁切、校色并搭配贴纸装饰，共 12 款看板造型；果园篇的 12 种水果牌面也同步换成 12 张盼盼生活照。',
    accent: '#ff7eae',
    accent2: '#ffd35e',
    badge: '默认皮肤',
  },
  classic: {
    id: 'classic',
    name: '经典鹅村',
    shortName: '大鹅',
    subtitle: '经典 3D 大鹅 · 12 只图鉴',
    description: '保留最初的 3D 大白鹅、场景限定鹅与 3D 水果牌面，随时可以切回盼盼限定皮肤。',
    accent: '#49b9ff',
    accent2: '#8ee768',
    badge: '经典皮肤',
  },
};

export const SKIN_PACK_LIST: SkinPackInfo[] = [SKIN_PACKS.panpan, SKIN_PACKS.classic];

export type PanpanDecor =
  | 'bow'
  | 'cherry'
  | 'sprout'
  | 'tea'
  | 'neon'
  | 'lucky'
  | 'specs'
  | 'star'
  | 'cloud'
  | 'knight'
  | 'astro'
  | 'crown';

export interface PanpanLook {
  id: string;
  name: string;
  tagline: string;
  rarity: string;
  accent: string;
  accent2: string;
  decor: PanpanDecor;
  source: 'photo' | 'derived';
  sourcePhoto: number;
}

/**
 * Twelve Panpan outfits, keyed by the same ids as the classic goose roster so
 * unlocks, stars, scenes and saved progress work identically in both skin packs.
 */
export const PANPAN_LOOKS: Record<string, PanpanLook> = {
  snow: {
    id: 'snow',
    name: '比耶盼盼',
    tagline: '初始看板 · 元气比耶，今天也要开心呀',
    rarity: '初始看板',
    accent: '#ff86b5',
    accent2: '#ffe06c',
    decor: 'bow',
    source: 'photo',
    sourcePhoto: 4,
  },
  guoguo: {
    id: 'guoguo',
    name: '樱桃盼盼',
    tagline: '果园限定 · 樱桃小衫，甜度刚刚好',
    rarity: '场景限定',
    accent: '#ff6577',
    accent2: '#ffd56b',
    decor: 'cherry',
    source: 'photo',
    sourcePhoto: 3,
  },
  caicai: {
    id: 'caicai',
    name: '青柠盼盼',
    tagline: '菜园限定 · 雨后青草香与小花刺绣',
    rarity: '场景限定',
    accent: '#5fce72',
    accent2: '#e1f57e',
    decor: 'sprout',
    source: 'photo',
    sourcePhoto: 2,
  },
  chacha: {
    id: 'chacha',
    name: '奶盖盼盼',
    tagline: '下午茶限定 · 奶油色系，温柔又治愈',
    rarity: '场景限定',
    accent: '#f5a54b',
    accent2: '#ffe6a2',
    decor: 'tea',
    source: 'photo',
    sourcePhoto: 5,
  },
  dachu: {
    id: 'dachu',
    name: '霓虹盼盼',
    tagline: '食堂限定 · 紫色霓虹下最亮的星',
    rarity: '场景限定',
    accent: '#9b6dff',
    accent2: '#ff82df',
    decor: 'neon',
    source: 'photo',
    sourcePhoto: 1,
  },
  fuqi: {
    id: 'fuqi',
    name: '蓝绒盼盼',
    tagline: '年货限定 · 毛绒绒外套，把温暖穿身上',
    rarity: '场景限定',
    accent: '#4a9fff',
    accent2: '#ffe062',
    decor: 'lucky',
    source: 'photo',
    sourcePhoto: 6,
  },
  yeshi: {
    id: 'yeshi',
    name: '酷盖盼盼',
    tagline: '夜市限定 · 圆框眼镜，文艺感拉满',
    rarity: '场景限定',
    accent: '#3ab9b2',
    accent2: '#ffbf5a',
    decor: 'specs',
    source: 'photo',
    sourcePhoto: 7,
  },
  xingxing: {
    id: 'xingxing',
    name: '星星盼盼',
    tagline: '星耀成就 · 收集 4 颗星星点亮',
    rarity: '星耀珍藏',
    accent: '#ffb62c',
    accent2: '#fff18e',
    decor: 'star',
    source: 'derived',
    sourcePhoto: 4,
  },
  mianhua: {
    id: 'mianhua',
    name: '棉花糖盼盼',
    tagline: '甜蜜成就 · 收集 8 颗星点亮',
    rarity: '甜蜜珍藏',
    accent: '#ffa3cf',
    accent2: '#b6e4ff',
    decor: 'cloud',
    source: 'derived',
    sourcePhoto: 5,
  },
  qishi: {
    id: 'qishi',
    name: '骑士盼盼',
    tagline: '勇气成就 · 收集 12 颗星点亮',
    rarity: '勇气珍藏',
    accent: '#6d9df4',
    accent2: '#ffd467',
    decor: 'knight',
    source: 'derived',
    sourcePhoto: 7,
  },
  yuhang: {
    id: 'yuhang',
    name: '宇航盼盼',
    tagline: '星际成就 · 收集 18 颗星点亮',
    rarity: '星际珍藏',
    accent: '#607dff',
    accent2: '#7df1e6',
    decor: 'astro',
    source: 'derived',
    sourcePhoto: 6,
  },
  huangjin: {
    id: 'huangjin',
    name: '黄金盼盼',
    tagline: '传说成就 · 收集 24 颗星点亮',
    rarity: '传说珍藏',
    accent: '#ffc431',
    accent2: '#fff4a8',
    decor: 'crown',
    source: 'derived',
    sourcePhoto: 1,
  },
};

export interface CharacterDef {
  id: string;
  pack: SkinPack;
  name: string;
  tagline: string;
  rarity: string;
  accent: string;
  accent2: string;
  unlock: GooseUnlock;
  accessory?: AccessoryKind;
  decor?: PanpanDecor;
  image?: string;
  source?: 'photo' | 'derived';
  sourcePhoto?: number;
}

export function getCharacter(id: string, pack: SkinPack): CharacterDef {
  const fallbackId = GOOSE_BY_ID[id] ? id : 'snow';
  const classic = GOOSE_BY_ID[fallbackId];
  if (pack === 'classic') {
    return {
      id: fallbackId,
      pack,
      name: classic.name,
      tagline: classic.tagline,
      rarity: classic.rarity,
      accent: classic.accent,
      accent2: classic.accent,
      unlock: classic.unlock,
      accessory: classic.accessory,
    };
  }
  const look = PANPAN_LOOKS[fallbackId] ?? PANPAN_LOOKS.snow;
  return {
    id: fallbackId,
    pack,
    name: look.name,
    tagline: look.tagline,
    rarity: look.rarity,
    accent: look.accent,
    accent2: look.accent2,
    unlock: classic.unlock,
    decor: look.decor,
    image: assetUrl(`assets/panpan/${fallbackId}.webp`),
    source: look.source,
    sourcePhoto: look.sourcePhoto,
  };
}

export function characterName(id: string, pack: SkinPack): string {
  return getCharacter(id, pack).name;
}

export function characterNoun(pack: SkinPack): string {
  return pack === 'panpan' ? '盼盼' : '大鹅';
}

export function characterUnlockHint(id: string, pack: SkinPack, progress: { completed: Record<string, { stars: number }> }): string {
  const character = getCharacter(id, pack);
  const unlock = character.unlock;
  if (unlock.kind === 'starter') return pack === 'panpan' ? '初始看板' : '初始伙伴';
  if (unlock.kind === 'scene') {
    const scene = SCENES.find((item) => item.index === unlock.sceneIndex);
    return `通关${scene?.name ?? '场景'}第 2 关`;
  }
  const owned = Object.values(progress.completed).reduce((sum, record) => sum + (record.stars || 0), 0);
  return `集齐 ${unlock.stars} 颗星（${Math.min(owned, unlock.stars)}/${unlock.stars}）`;
}
