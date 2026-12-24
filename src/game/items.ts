export interface ItemDef {
  id: string;
  name: string;
  scale: number;
}

export const ITEM_DEFS: Record<string, ItemDef> = {
  // 果园
  red_apple: { id: 'red_apple', name: '红苹果', scale: 1.0 },
  banana: { id: 'banana', name: '香蕉', scale: 1.04 },
  strawberry: { id: 'strawberry', name: '草莓', scale: 0.94 },
  tangerine: { id: 'tangerine', name: '砂糖橘', scale: 0.98 },
  grapes: { id: 'grapes', name: '葡萄', scale: 1.0 },
  peach: { id: 'peach', name: '水蜜桃', scale: 1.02 },
  watermelon: { id: 'watermelon', name: '西瓜', scale: 1.04 },
  pineapple: { id: 'pineapple', name: '菠萝', scale: 1.08 },
  mango: { id: 'mango', name: '芒果', scale: 1.02 },
  lemon: { id: 'lemon', name: '柠檬', scale: 0.96 },
  kiwi_fruit: { id: 'kiwi_fruit', name: '猕猴桃', scale: 0.96 },
  cherries: { id: 'cherries', name: '樱桃', scale: 0.94 },

  // 菜园
  carrot: { id: 'carrot', name: '胡萝卜', scale: 1.05 },
  broccoli: { id: 'broccoli', name: '西兰花', scale: 1.0 },
  ear_of_corn: { id: 'ear_of_corn', name: '玉米', scale: 1.06 },
  eggplant: { id: 'eggplant', name: '茄子', scale: 1.04 },
  cucumber: { id: 'cucumber', name: '黄瓜', scale: 1.02 },
  leafy_green: { id: 'leafy_green', name: '生菜', scale: 0.98 },
  bell_pepper: { id: 'bell_pepper', name: '青椒', scale: 1.0 },
  potato: { id: 'potato', name: '土豆', scale: 0.96 },
  mushroom: { id: 'mushroom', name: '蘑菇', scale: 0.94 },
  tomato: { id: 'tomato', name: '番茄', scale: 1.0 },
  onion: { id: 'onion', name: '洋葱', scale: 1.0 },
  garlic: { id: 'garlic', name: '大蒜', scale: 0.94 },

  // 下午茶
  doughnut: { id: 'doughnut', name: '甜甜圈', scale: 1.0 },
  cookie: { id: 'cookie', name: '曲奇', scale: 0.96 },
  cupcake: { id: 'cupcake', name: '纸杯蛋糕', scale: 1.0 },
  shortcake: { id: 'shortcake', name: '草莓蛋糕', scale: 1.04 },
  ice_cream: { id: 'ice_cream', name: '冰淇淋', scale: 1.0 },
  soft_ice_cream: { id: 'soft_ice_cream', name: '甜筒', scale: 0.98 },
  lollipop: { id: 'lollipop', name: '棒棒糖', scale: 1.0 },
  candy: { id: 'candy', name: '糖果', scale: 0.94 },
  chocolate_bar: { id: 'chocolate_bar', name: '巧克力', scale: 0.98 },
  shaved_ice: { id: 'shaved_ice', name: '刨冰', scale: 1.02 },
  custard: { id: 'custard', name: '焦糖布丁', scale: 0.94 },
  bubble_tea: { id: 'bubble_tea', name: '珍珠奶茶', scale: 1.06 },

  // 深夜食堂
  sushi: { id: 'sushi', name: '寿司', scale: 1.0 },
  dumpling: { id: 'dumpling', name: '饺子', scale: 1.0 },
  rice_ball: { id: 'rice_ball', name: '饭团', scale: 1.0 },
  bento_box: { id: 'bento_box', name: '便当', scale: 1.08 },
  steaming_bowl: { id: 'steaming_bowl', name: '拉面', scale: 1.06 },
  spaghetti: { id: 'spaghetti', name: '意面', scale: 1.04 },
  pot_of_food: { id: 'pot_of_food', name: '小火锅', scale: 1.1 },
  oden: { id: 'oden', name: '关东煮', scale: 1.06 },
  fortune_cookie: { id: 'fortune_cookie', name: '幸运签饼', scale: 0.96 },
  egg: { id: 'egg', name: '鸡蛋', scale: 0.9 },
  bread: { id: 'bread', name: '吐司', scale: 1.04 },
  cheese_wedge: { id: 'cheese_wedge', name: '奶酪', scale: 1.0 },

  // 年货
  red_envelope: { id: 'red_envelope', name: '红包', scale: 1.0 },
  firecracker: { id: 'firecracker', name: '烟花棒', scale: 0.94 },
  wrapped_gift: { id: 'wrapped_gift', name: '礼物盒', scale: 1.06 },
  pine_decoration: { id: 'pine_decoration', name: '松竹盆栽', scale: 1.06 },
  moon_cake: { id: 'moon_cake', name: '月饼', scale: 1.0 },
  honey_pot: { id: 'honey_pot', name: '蜂蜜罐', scale: 1.0 },
  teacup_without_handle: { id: 'teacup_without_handle', name: '热茶杯', scale: 1.04 },
  hot_beverage: { id: 'hot_beverage', name: '热咖啡', scale: 1.04 },
  red_paper_lantern: { id: 'red_paper_lantern', name: '红灯笼', scale: 1.04 },

  // 夜市
  hamburger: { id: 'hamburger', name: '汉堡', scale: 1.06 },
  hot_dog: { id: 'hot_dog', name: '热狗', scale: 1.08 },
  pizza: { id: 'pizza', name: '披萨', scale: 1.06 },
  french_fries: { id: 'french_fries', name: '薯条', scale: 1.04 },
  taco: { id: 'taco', name: '塔可', scale: 1.04 },
  burrito: { id: 'burrito', name: '卷饼', scale: 1.06 },
  poultry_leg: { id: 'poultry_leg', name: '烤鸡腿', scale: 1.04 },
  beer_mug: { id: 'beer_mug', name: '啤酒', scale: 1.06 },
  sake: { id: 'sake', name: '清酒', scale: 1.02 },
  shrimp: { id: 'shrimp', name: '大虾', scale: 1.04 },
  squid: { id: 'squid', name: '鱿鱼', scale: 1.04 },
};

export function assetUrl(path: string): string {
  const base = import.meta.env.BASE_URL || '/';
  return `${base}${path.replace(/^\/+/, '')}`;
}

export function itemSrc(type: string): string {
  return assetUrl(`assets/items/${type}.png`);
}

export function itemName(type: string): string {
  return ITEM_DEFS[type]?.name ?? type;
}
