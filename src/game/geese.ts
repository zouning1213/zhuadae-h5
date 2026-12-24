export type AccessoryKind =
  | 'scarf'
  | 'leaf'
  | 'sprout'
  | 'bow'
  | 'chef'
  | 'lucky'
  | 'shades'
  | 'star'
  | 'flower'
  | 'helmet'
  | 'astro'
  | 'crown';

export type GooseUnlock =
  | { kind: 'starter' }
  | { kind: 'scene'; sceneIndex: number }
  | { kind: 'stars'; stars: number };

export interface GooseDef {
  id: string;
  name: string;
  tagline: string;
  rarity: string;
  accent: string;
  accessory: AccessoryKind;
  unlock: GooseUnlock;
}

export const GEESE: GooseDef[] = [
  {
    id: 'snow',
    name: '小白鹅',
    tagline: '鹅村的大明星，正在努力被抓走',
    rarity: '初始伙伴',
    accent: '#7ac9ff',
    accessory: 'scarf',
    unlock: { kind: 'starter' },
  },
  {
    id: 'guoguo',
    name: '果果鹅',
    tagline: '果园限定 · 浑身都是甜果香',
    rarity: '场景限定',
    accent: '#ff9a3e',
    accessory: 'leaf',
    unlock: { kind: 'scene', sceneIndex: 1 },
  },
  {
    id: 'caicai',
    name: '菜菜鹅',
    tagline: '菜园限定 · 青青翠翠好营养',
    rarity: '场景限定',
    accent: '#7acf63',
    accessory: 'sprout',
    unlock: { kind: 'scene', sceneIndex: 2 },
  },
  {
    id: 'chacha',
    name: '茶茶鹅',
    tagline: '下午茶限定 · 甜美值拉满',
    rarity: '场景限定',
    accent: '#ff8fbe',
    accessory: 'bow',
    unlock: { kind: 'scene', sceneIndex: 3 },
  },
  {
    id: 'dachu',
    name: '大厨鹅',
    tagline: '食堂限定 · 深夜掌勺一把手',
    rarity: '场景限定',
    accent: '#ffb85c',
    accessory: 'chef',
    unlock: { kind: 'scene', sceneIndex: 4 },
  },
  {
    id: 'fuqi',
    name: '福气鹅',
    tagline: '年货限定 · 把好运都送给你',
    rarity: '场景限定',
    accent: '#ff5f50',
    accessory: 'lucky',
    unlock: { kind: 'scene', sceneIndex: 5 },
  },
  {
    id: 'yeshi',
    name: '夜市鹅',
    tagline: '夜市限定 · 整条街最靓的鹅',
    rarity: '场景限定',
    accent: '#8a7cf5',
    accessory: 'shades',
    unlock: { kind: 'scene', sceneIndex: 6 },
  },
  {
    id: 'xingxing',
    name: '星星鹅',
    tagline: '收集 4 颗通关星星解锁',
    rarity: '闪耀珍藏',
    accent: '#ffd447',
    accessory: 'star',
    unlock: { kind: 'stars', stars: 4 },
  },
  {
    id: 'mianhua',
    name: '棉花糖鹅',
    tagline: '收集 8 颗通关星星解锁',
    rarity: '甜蜜珍藏',
    accent: '#ffb4d4',
    accessory: 'flower',
    unlock: { kind: 'stars', stars: 8 },
  },
  {
    id: 'qishi',
    name: '骑士鹅',
    tagline: '收集 12 颗通关星星解锁',
    rarity: '勇气珍藏',
    accent: '#6fa8ff',
    accessory: 'helmet',
    unlock: { kind: 'stars', stars: 12 },
  },
  {
    id: 'yuhang',
    name: '宇航鹅',
    tagline: '收集 18 颗通关星星解锁',
    rarity: '星际珍藏',
    accent: '#6fdfd6',
    accessory: 'astro',
    unlock: { kind: 'stars', stars: 18 },
  },
  {
    id: 'huangjin',
    name: '黄金鹅',
    tagline: '收集 24 颗通关星星解锁',
    rarity: '传说珍藏',
    accent: '#ffc928',
    accessory: 'crown',
    unlock: { kind: 'stars', stars: 24 },
  },
];

export const GOOSE_BY_ID: Record<string, GooseDef> = Object.fromEntries(
  GEESE.map((goose) => [goose.id, goose]),
);
