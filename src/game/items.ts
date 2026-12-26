export interface ItemDef {
  id: string;
  name: string;
  /** Short upright label shown on board tiles and in the tray. */
  short: string;
  scale: number;
}

export const ITEM_DEFS: Record<string, ItemDef> = {
  // 果园
  red_apple: { id: 'red_apple', name: '苹果杏仁挞', short: '苹果挞', scale: 1.0 },
  banana: { id: 'banana', name: '日式炸鸡块', short: '炸鸡块', scale: 1.04 },
  strawberry: { id: 'strawberry', name: '鱼籽寿司', short: '寿司', scale: 0.94 },
  tangerine: { id: 'tangerine', name: '草莓挞', short: '草莓挞', scale: 0.98 },
  grapes: { id: 'grapes', name: '香辣笔管面', short: '笔管面', scale: 1.0 },
  peach: { id: 'peach', name: '勃艮第炖牛肉', short: '炖牛肉', scale: 1.02 },
  watermelon: { id: 'watermelon', name: '泰式绿咖喱', short: '绿咖喱', scale: 1.04 },
  pineapple: { id: 'pineapple', name: '泰式炒河粉', short: '泰式河粉', scale: 1.08 },
  mango: { id: 'mango', name: '巧克力蛋糕', short: '黑巧蛋糕', scale: 1.02 },
  lemon: { id: 'lemon', name: '三文鱼牛油果沙拉', short: '三文鱼', scale: 0.96 },
  kiwi_fruit: { id: 'kiwi_fruit', name: '坦都里烤鸡', short: '印度烤鸡', scale: 0.96 },
  cherries: { id: 'cherries', name: '香蕉松饼', short: '香蕉松饼', scale: 0.94 },

  // 菜园
  carrot: { id: 'carrot', name: '普罗旺斯炖菜', short: '法式炖菜', scale: 1.05 },
  broccoli: { id: 'broccoli', name: '西兰花蓝纹奶酪汤', short: '西兰花汤', scale: 1.0 },
  ear_of_corn: { id: 'ear_of_corn', name: '青柠炭烤玉米', short: '烤玉米', scale: 1.06 },
  eggplant: { id: 'eggplant', name: '藜麦黑豆酿彩椒', short: '酿彩椒', scale: 1.04 },
  cucumber: { id: 'cucumber', name: '尼斯吞拿鱼沙拉', short: '尼斯沙拉', scale: 1.02 },
  leafy_green: { id: 'leafy_green', name: '法拉费皮塔饼', short: '皮塔饼', scale: 0.98 },
  bell_pepper: { id: 'bell_pepper', name: '北非番茄炖蛋', short: '北非蛋', scale: 1.0 },
  potato: { id: 'potato', name: '西班牙土豆蛋饼', short: '土豆蛋饼', scale: 0.96 },
  mushroom: { id: 'mushroom', name: '栗子蘑菇意面卷', short: '蘑菇卷', scale: 0.94 },
  tomato: { id: 'tomato', name: '番茄炒蛋', short: '番茄炒蛋', scale: 1.0 },
  onion: { id: 'onion', name: '法式洋葱汤', short: '洋葱汤', scale: 1.0 },
  garlic: { id: 'garlic', name: '西班牙蒜油虾', short: '蒜油虾', scale: 0.94 },

  // 下午茶
  doughnut: { id: 'doughnut', name: '巧克力吉事果', short: '吉事果', scale: 1.0 },
  cookie: { id: 'cookie', name: '树莓布朗尼', short: '布朗尼', scale: 0.96 },
  cupcake: { id: 'cupcake', name: '开心果蛋糕', short: '开心果糕', scale: 1.0 },
  shortcake: { id: 'shortcake', name: '伊顿莓果奶油', short: '莓果奶油', scale: 1.04 },
  ice_cream: { id: 'ice_cream', name: '朗姆葡萄冰淇淋', short: '朗姆冰', scale: 1.0 },
  soft_ice_cream: { id: 'soft_ice_cream', name: '焦糖布丁', short: '焦糖布丁', scale: 0.98 },
  lollipop: { id: 'lollipop', name: '开心果果仁蜜饼', short: '果仁蜜饼', scale: 1.0 },
  candy: { id: 'candy', name: '纽约芝士蛋糕', short: '芝士蛋糕', scale: 0.94 },
  chocolate_bar: { id: 'chocolate_bar', name: '巧克力舒芙蕾', short: '舒芙蕾', scale: 0.98 },
  shaved_ice: { id: 'shaved_ice', name: '芒果奶冻杯', short: '芒果奶冻', scale: 1.02 },
  custard: { id: 'custard', name: '白巧焦糖布蕾', short: '焦糖布蕾', scale: 0.94 },
  bubble_tea: { id: 'bubble_tea', name: '树莓慕斯杯', short: '树莓慕斯', scale: 1.06 },

  // 深夜食堂
  sushi: { id: 'sushi', name: '越南牛肉河粉', short: '牛肉河粉', scale: 1.0 },
  dumpling: { id: 'dumpling', name: '鲜肉馄饨', short: '馄饨', scale: 1.0 },
  rice_ball: { id: 'rice_ball', name: '椰浆饭', short: '椰浆饭', scale: 1.0 },
  bento_box: { id: 'bento_box', name: '咖喱炸鸡排饭', short: '咖喱鸡排', scale: 1.08 },
  steaming_bowl: { id: 'steaming_bowl', name: '溏心蛋拉面', short: '溏心蛋面', scale: 1.06 },
  spaghetti: { id: 'spaghetti', name: '卡邦尼意面', short: '卡邦尼', scale: 1.04 },
  pot_of_food: { id: 'pot_of_food', name: '冬阴功虾汤', short: '冬阴功汤', scale: 1.1 },
  oden: { id: 'oden', name: '叻沙大虾面', short: '叻沙虾面', scale: 1.06 },
  fortune_cookie: { id: 'fortune_cookie', name: '越南米纸虾卷', short: '米纸虾卷', scale: 0.96 },
  egg: { id: 'egg', name: '英式早餐', short: '英式早餐', scale: 0.9 },
  bread: { id: 'bread', name: '布里火腿酥', short: '布里酥', scale: 1.04 },
  cheese_wedge: { id: 'cheese_wedge', name: '意式肉酱千层面', short: '千层面', scale: 1.0 },

  // 年货
  red_envelope: { id: 'red_envelope', name: '惠灵顿牛排', short: '惠灵顿', scale: 1.0 },
  firecracker: { id: 'firecracker', name: '西班牙海鲜饭', short: '海鲜饭', scale: 0.94 },
  wrapped_gift: { id: 'wrapped_gift', name: '阿根廷牛肉饺', short: '牛肉饺', scale: 1.06 },
  pine_decoration: { id: 'pine_decoration', name: '英式周日烤肉', short: '周日烤肉', scale: 1.06 },
  moon_cake: { id: 'moon_cake', name: '库纳法奶酪酥', short: '库纳法', scale: 1.0 },
  honey_pot: { id: 'honey_pot', name: '蜜汁照烧三文鱼', short: '照烧鱼', scale: 1.0 },
  teacup_without_handle: { id: 'teacup_without_handle', name: '芒果奶昔', short: '芒果奶昔', scale: 1.04 },
  hot_beverage: { id: 'hot_beverage', name: '太妃糖布丁', short: '太妃布丁', scale: 1.04 },
  red_paper_lantern: { id: 'red_paper_lantern', name: '菠萝咕咾肉', short: '咕咾肉', scale: 1.04 },

  // 夜市
  hamburger: { id: 'hamburger', name: '双层牛肉汉堡', short: '牛肉汉堡', scale: 1.06 },
  hot_dog: { id: 'hot_dog', name: '阿根廷烤肠包', short: '烤肠包', scale: 1.08 },
  pizza: { id: 'pizza', name: '玛格丽特披萨', short: '披萨', scale: 1.06 },
  french_fries: { id: 'french_fries', name: '肉汁奶酪薯条', short: '肉汁薯条', scale: 1.04 },
  taco: { id: 'taco', name: '香煎鱼塔可', short: '鱼塔可', scale: 1.04 },
  burrito: { id: 'burrito', name: '鸡肉酸奶卷饼', short: '鸡肉卷饼', scale: 1.06 },
  poultry_leg: { id: 'poultry_leg', name: '皮里皮里烤鸡', short: '辣烤鸡', scale: 1.04 },
  beer_mug: { id: 'beer_mug', name: '土耳其烤土豆', short: '烤土豆', scale: 1.06 },
  sake: { id: 'sake', name: '沙嗲肉串', short: '沙嗲串', scale: 1.02 },
  shrimp: { id: 'shrimp', name: '宫保虾球', short: '宫保虾', scale: 1.04 },
  squid: { id: 'squid', name: '酥炸鱿鱼圈', short: '炸鱿鱼', scale: 1.04 },
};

export function assetUrl(path: string): string {
  const base = import.meta.env.BASE_URL || '/';
  return `${base}${path.replace(/^\/+/, '')}`;
}

export function itemSrc(type: string): string {
  // Real dish photographs from TheMealDB (curated, attributed in Settings and
  // THIRD_PARTY_NOTICES.md), processed into circular 512px WebP stickers by
  // scripts/make_food_photos.py.
  return assetUrl(`assets/food/${type}.webp`);
}

export function itemName(type: string): string {
  return ITEM_DEFS[type]?.name ?? type;
}

export function itemShortName(type: string): string {
  return ITEM_DEFS[type]?.short ?? itemName(type);
}
