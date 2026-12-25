export interface SceneConfig {
  id: string;
  index: number;
  name: string;
  chapter: string;
  tagline: string;
  rewardGoose: string;
  accent: string;
  accentDeep: string;
  soft: string;
  clothA: string;
  clothB: string;
  woodA: string;
  woodB: string;
  items: string[];
  stageNames: [string, string];
  times: [number, number];
  difficulty: string;
}

export const SCENES: SceneConfig[] = [
  {
    id: 'orchard',
    index: 1,
    name: '果园篇',
    chapter: '第 1 章',
    tagline: '果香四溢的丰收季',
    rewardGoose: 'guoguo',
    accent: '#ff8a2a',
    accentDeep: '#c74c06',
    soft: '#fff0d2',
    clothA: '#e84a3c',
    clothB: '#fff3dc',
    woodA: '#e9c088',
    woodB: '#d39a57',
    stageNames: ['田园果盘', '果园盛宴'],
    times: [150, 210],
    difficulty: '轻松',
    items: [
      'red_apple',
      'banana',
      'strawberry',
      'tangerine',
      'grapes',
      'peach',
      'watermelon',
      'pineapple',
      'mango',
      'lemon',
      'kiwi_fruit',
      'cherries',
    ],
  },
  {
    id: 'veggie',
    index: 2,
    name: '菜园篇',
    chapter: '第 2 章',
    tagline: '水灵灵的菜园大丰收',
    rewardGoose: 'caicai',
    accent: '#5fbd4f',
    accentDeep: '#2b7c34',
    soft: '#eaf8d8',
    clothA: '#4cae5a',
    clothB: '#f5ffea',
    woodA: '#ebd29f',
    woodB: '#c8a469',
    stageNames: ['菜园小炒', '菜园大丰收'],
    times: [140, 195],
    difficulty: '入门',
    items: [
      'carrot',
      'broccoli',
      'ear_of_corn',
      'eggplant',
      'cucumber',
      'leafy_green',
      'bell_pepper',
      'potato',
      'tomato',
      'mushroom',
      'onion',
      'garlic',
    ],
  },
  {
    id: 'tea',
    index: 3,
    name: '下午茶篇',
    chapter: '第 3 章',
    tagline: '甜甜的午后，给心情加点糖',
    rewardGoose: 'chacha',
    accent: '#f06b9f',
    accentDeep: '#bb306e',
    soft: '#fff0f6',
    clothA: '#f48bb0',
    clothB: '#fff7fa',
    woodA: '#f1d1b1',
    woodB: '#cfa27c',
    stageNames: ['甜蜜下午茶', '甜品派对'],
    times: [135, 185],
    difficulty: '进阶',
    items: [
      'doughnut',
      'cookie',
      'cupcake',
      'shortcake',
      'ice_cream',
      'soft_ice_cream',
      'lollipop',
      'candy',
      'chocolate_bar',
      'shaved_ice',
      'custard',
      'bubble_tea',
    ],
  },
  {
    id: 'diner',
    index: 4,
    name: '深夜食堂篇',
    chapter: '第 4 章',
    tagline: '热气腾腾，专治深夜嘴馋',
    rewardGoose: 'dachu',
    accent: '#ef9a2e',
    accentDeep: '#9d4912',
    soft: '#fff2da',
    clothA: '#f0ae2f',
    clothB: '#fff8e5',
    woodA: '#c89b69',
    woodB: '#a57648',
    stageNames: ['深夜小灶', '深夜食堂'],
    times: [130, 175],
    difficulty: '熟练',
    items: [
      'sushi',
      'dumpling',
      'rice_ball',
      'bento_box',
      'steaming_bowl',
      'spaghetti',
      'pot_of_food',
      'oden',
      'fortune_cookie',
      'egg',
      'bread',
      'cheese_wedge',
    ],
  },
  {
    id: 'festive',
    index: 5,
    name: '年货篇',
    chapter: '第 5 章',
    tagline: '红红火火，把福气装进口袋',
    rewardGoose: 'fuqi',
    accent: '#e23c33',
    accentDeep: '#9c1917',
    soft: '#fff0d8',
    clothA: '#d83b32',
    clothB: '#fff1d8',
    woodA: '#d9a468',
    woodB: '#ad7441',
    stageNames: ['年货小铺', '年货大集'],
    times: [125, 170],
    difficulty: '挑战',
    items: [
      'red_envelope',
      'firecracker',
      'wrapped_gift',
      'pine_decoration',
      'moon_cake',
      'tangerine',
      'candy',
      'honey_pot',
      'teacup_without_handle',
      'hot_beverage',
      'red_paper_lantern',
      'dumpling',
    ],
  },
  {
    id: 'night',
    index: 6,
    name: '夜市篇',
    chapter: '第 6 章',
    tagline: '霓虹闪烁，夜市大排档开张',
    rewardGoose: 'yeshi',
    accent: '#ff8a3d',
    accentDeep: '#bf4a10',
    soft: '#eaf9ff',
    clothA: '#2f6f85',
    clothB: '#e9fbff',
    woodA: '#4d5968',
    woodB: '#2f3a49',
    stageNames: ['夜市小摊', '夜市大排档'],
    times: [120, 165],
    difficulty: '大师',
    items: [
      'hamburger',
      'hot_dog',
      'pizza',
      'french_fries',
      'taco',
      'burrito',
      'poultry_leg',
      'beer_mug',
      'sake',
      'shrimp',
      'squid',
      'rice_ball',
    ],
  },
];

export interface LevelConfig {
  id: string;
  sceneId: string;
  sceneIndex: number;
  stage: 1 | 2;
  name: string;
  typeIds: string[];
  layers: number;
  time: number;
  totalItems: number;
  rewardGoose: string | null;
  previousLevelId: string | null;
  difficulty: string;
  surfaceBias: number;
}

export const LEVELS: LevelConfig[] = SCENES.flatMap((scene) => {
  const firstId = `${scene.index}-1`;
  const secondId = `${scene.index}-2`;
  const prevScene = SCENES.find((s) => s.index === scene.index - 1);
  const prevSecondId = prevScene ? `${prevScene.index}-2` : null;
  return [
    {
      id: firstId,
      sceneId: scene.id,
      sceneIndex: scene.index,
      stage: 1 as const,
      name: scene.stageNames[0],
      typeIds: scene.items.slice(0, 9),
      layers: 4,
      time: scene.times[0],
      totalItems: 27,
      rewardGoose: null,
      previousLevelId: prevSecondId,
      difficulty: scene.difficulty,
      surfaceBias: scene.index === 1 ? 1 : 0.72,
    },
    {
      id: secondId,
      sceneId: scene.id,
      sceneIndex: scene.index,
      stage: 2 as const,
      name: scene.stageNames[1],
      typeIds: scene.items.slice(0, 12),
      layers: 5,
      time: scene.times[1],
      totalItems: 36,
      rewardGoose: scene.rewardGoose,
      previousLevelId: firstId,
      difficulty: scene.difficulty,
      surfaceBias: 0.42,
    },
  ];
});

export const LEVEL_BY_ID: Record<string, LevelConfig> = Object.fromEntries(
  LEVELS.map((level) => [level.id, level]),
);

export const SCENE_BY_ID: Record<string, SceneConfig> = Object.fromEntries(
  SCENES.map((scene) => [scene.id, scene]),
);

export function sceneOfLevel(level: LevelConfig): SceneConfig {
  return SCENE_BY_ID[level.sceneId];
}

export function getNextLevelId(levelId: string): string | null {
  const index = LEVELS.findIndex((level) => level.id === levelId);
  if (index < 0 || index === LEVELS.length - 1) return null;
  return LEVELS[index + 1].id;
}

export function sceneLevels(sceneIndex: number): [LevelConfig, LevelConfig] {
  return [LEVEL_BY_ID[`${sceneIndex}-1`], LEVEL_BY_ID[`${sceneIndex}-2`]];
}
