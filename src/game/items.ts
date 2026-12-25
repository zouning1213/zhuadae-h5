export interface ItemDef {
  id: string;
  name: string;
  /** Short upright label shown on board tiles and in the tray. */
  short: string;
  scale: number;
}

export const ITEM_DEFS: Record<string, ItemDef> = {
  // 果园
  red_apple: { id: 'red_apple', name: '蜜汁烤鸡翅', short: '蜜汁翅', scale: 1.0 },
  banana: { id: 'banana', name: '红焖大虾', short: '红焖虾', scale: 1.04 },
  strawberry: { id: 'strawberry', name: '孜然羊肉串', short: '羊肉串', scale: 0.94 },
  tangerine: { id: 'tangerine', name: '蒜蓉烤茄子', short: '烤茄子', scale: 0.98 },
  grapes: { id: 'grapes', name: '炭烤五花肉串', short: '五花肉串', scale: 1.0 },
  peach: { id: 'peach', name: '香辣大虾', short: '香辣虾', scale: 1.02 },
  watermelon: { id: 'watermelon', name: '奥尔良烤翅', short: '奥尔良翅', scale: 1.04 },
  pineapple: { id: 'pineapple', name: '蒜蓉开背虾', short: '开背虾', scale: 1.08 },
  mango: { id: 'mango', name: '黄金虾球', short: '黄金虾球', scale: 1.02 },
  lemon: { id: 'lemon', name: '椒盐大虾', short: '椒盐虾', scale: 0.96 },
  kiwi_fruit: { id: 'kiwi_fruit', name: '黑椒牛肉串', short: '牛肉串', scale: 0.96 },
  cherries: { id: 'cherries', name: '十三香小龙虾', short: '十三香虾', scale: 0.94 },

  // 菜园
  carrot: { id: 'carrot', name: '烤玉米', short: '烤玉米', scale: 1.05 },
  broccoli: { id: 'broccoli', name: '粉丝蒸虾', short: '粉丝虾', scale: 1.0 },
  ear_of_corn: { id: 'ear_of_corn', name: '烤韭菜', short: '烤韭菜', scale: 1.06 },
  eggplant: { id: 'eggplant', name: '虾仁滑蛋', short: '滑蛋虾', scale: 1.04 },
  cucumber: { id: 'cucumber', name: '烤香菇串', short: '香菇串', scale: 1.02 },
  leafy_green: { id: 'leafy_green', name: '蒜蓉烤生蚝', short: '烤生蚝', scale: 0.98 },
  bell_pepper: { id: 'bell_pepper', name: '香辣烤虾串', short: '香辣虾串', scale: 1.0 },
  potato: { id: 'potato', name: '烤土豆片', short: '土豆片', scale: 0.96 },
  mushroom: { id: 'mushroom', name: '虾仁炒饭', short: '虾仁炒饭', scale: 0.94 },
  tomato: { id: 'tomato', name: '烤年糕串', short: '年糕串', scale: 1.0 },
  onion: { id: 'onion', name: '芝士焗大虾', short: '芝士虾', scale: 1.0 },
  garlic: { id: 'garlic', name: '蒜蓉金针菇', short: '金针菇', scale: 0.94 },

  // 下午茶
  doughnut: { id: 'doughnut', name: '奥尔良烤鸡腿', short: '奥尔良腿', scale: 1.0 },
  cookie: { id: 'cookie', name: '香辣烤鸡翅', short: '香辣翅', scale: 0.96 },
  cupcake: { id: 'cupcake', name: '烤面筋串', short: '烤面筋', scale: 1.0 },
  shortcake: { id: 'shortcake', name: '香煎虾饼', short: '香煎虾饼', scale: 1.04 },
  ice_cream: { id: 'ice_cream', name: '烤棉花糖', short: '棉花糖', scale: 1.0 },
  soft_ice_cream: { id: 'soft_ice_cream', name: '虾仁蒸蛋', short: '虾仁蒸蛋', scale: 0.98 },
  lollipop: { id: 'lollipop', name: '烤馒头片', short: '馒头片', scale: 1.0 },
  candy: { id: 'candy', name: '烤淀粉肠', short: '淀粉肠', scale: 0.94 },
  chocolate_bar: { id: 'chocolate_bar', name: '烤豆腐干', short: '豆腐干', scale: 0.98 },
  shaved_ice: { id: 'shaved_ice', name: '三色虾仁', short: '三色虾仁', scale: 1.02 },
  custard: { id: 'custard', name: '烤红薯', short: '烤红薯', scale: 0.94 },
  bubble_tea: { id: 'bubble_tea', name: '虾仁豆腐', short: '虾仁豆腐', scale: 1.06 },

  // 深夜食堂
  sushi: { id: 'sushi', name: '烤多春鱼', short: '多春鱼', scale: 1.0 },
  dumpling: { id: 'dumpling', name: '白灼基围虾', short: '白灼虾', scale: 1.0 },
  rice_ball: { id: 'rice_ball', name: '虾仁炒面', short: '虾仁炒面', scale: 1.0 },
  bento_box: { id: 'bento_box', name: '炭烤鸡腿', short: '炭烤鸡腿', scale: 1.08 },
  steaming_bowl: { id: 'steaming_bowl', name: '啤酒焖虾', short: '啤酒虾', scale: 1.06 },
  spaghetti: { id: 'spaghetti', name: '铁板鱿鱼', short: '铁板鱿鱼', scale: 1.04 },
  pot_of_food: { id: 'pot_of_food', name: '鲜虾粉丝煲', short: '鲜虾煲', scale: 1.1 },
  oden: { id: 'oden', name: '烤鸡胗串', short: '鸡胗串', scale: 1.06 },
  fortune_cookie: { id: 'fortune_cookie', name: '虾仁馄饨', short: '虾仁馄饨', scale: 0.96 },
  egg: { id: 'egg', name: '烤藕片', short: '烤藕片', scale: 0.9 },
  bread: { id: 'bread', name: '烤吐司', short: '烤吐司', scale: 1.04 },
  cheese_wedge: { id: 'cheese_wedge', name: '虾饺', short: '虾饺', scale: 1.0 },

  // 年货
  red_envelope: { id: 'red_envelope', name: '麻辣小龙虾', short: '麻辣龙虾', scale: 1.0 },
  firecracker: { id: 'firecracker', name: '烤鸡脆骨串', short: '脆骨串', scale: 0.94 },
  wrapped_gift: { id: 'wrapped_gift', name: '烤热狗肠', short: '热狗肠', scale: 1.06 },
  pine_decoration: { id: 'pine_decoration', name: '蒜蓉烤扇贝', short: '烤扇贝', scale: 1.06 },
  moon_cake: { id: 'moon_cake', name: '月亮虾饼', short: '月亮虾饼', scale: 1.0 },
  honey_pot: { id: 'honey_pot', name: '蜜汁烤排骨', short: '蜜汁排骨', scale: 1.0 },
  teacup_without_handle: { id: 'teacup_without_handle', name: '番茄虾仁', short: '番茄虾仁', scale: 1.04 },
  hot_beverage: { id: 'hot_beverage', name: '红柳羊肉串', short: '红柳串', scale: 1.04 },
  red_paper_lantern: { id: 'red_paper_lantern', name: '葱油大虾', short: '葱油虾', scale: 1.04 },

  // 夜市
  hamburger: { id: 'hamburger', name: '烤鱿鱼须', short: '鱿鱼须', scale: 1.06 },
  hot_dog: { id: 'hot_dog', name: '烤秋刀鱼', short: '秋刀鱼', scale: 1.08 },
  pizza: { id: 'pizza', name: '油焖大虾', short: '油焖大虾', scale: 1.06 },
  french_fries: { id: 'french_fries', name: '糖醋大虾', short: '糖醋虾', scale: 1.04 },
  taco: { id: 'taco', name: '蒜香大虾', short: '蒜香虾', scale: 1.04 },
  burrito: { id: 'burrito', name: '蒜蓉小龙虾', short: '蒜蓉龙虾', scale: 1.06 },
  poultry_leg: { id: 'poultry_leg', name: '蒜香烤虾串', short: '蒜香虾串', scale: 1.04 },
  beer_mug: { id: 'beer_mug', name: '椒麻烤虾串', short: '椒麻虾串', scale: 1.06 },
  sake: { id: 'sake', name: '西兰花虾仁', short: '西兰花虾', scale: 1.02 },
  shrimp: { id: 'shrimp', name: '虾滑', short: '虾滑', scale: 1.04 },
  squid: { id: 'squid', name: '虾丸', short: '虾丸', scale: 1.04 },
};

export function assetUrl(path: string): string {
  const base = import.meta.env.BASE_URL || '/';
  return `${base}${path.replace(/^\/+/, '')}`;
}

export function itemSrc(type: string): string {
  // Original vector dish artwork for the BBQ × braised-prawn theme,
  // generated by scripts/bbq_art.py (68 distinct SVG stickers).
  return assetUrl(`assets/bbq/${type}.svg`);
}

export function itemName(type: string): string {
  return ITEM_DEFS[type]?.name ?? type;
}

export function itemShortName(type: string): string {
  return ITEM_DEFS[type]?.short ?? itemName(type);
}
