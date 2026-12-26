# 第三方素材与许可说明

本项目为原创代码实现，使用了以下第三方素材、用户提供的照片、开放许可图标/字体与软件。完整许可文本同时保留在各依赖包及 `public/assets/items/FLUENT-LICENSE.txt` 中。

## 1. TheMealDB 真实菜品摄影（68 张）

- 来源：[TheMealDB](https://www.themealdb.com) 的公开 API 与其菜品图片库（`https://www.themealdb.com/images/media/meals/...`）。菜品通过官方 `lookup.php?i=<idMeal>` / 分类接口选取，**不是本项目拍摄的原创照片，也不是 AI 生成图片**。
- 本版本使用：68 道互不重复的菜品（`idMeal` 全不同）；每道菜的中文名、短名、英文原名、分类、来源页面、图片 URL 记录于 [`scripts/food_photos.json`](scripts/food_photos.json)。处理脚本为 [`scripts/make_food_photos.py`](scripts/make_food_photos.py)，下载脚本为 [`scripts/fetch_food_photos.py`](scripts/fetch_food_photos.py)。
- 输出素材：`public/assets/food/<item-id>.webp`，512×512 透明背景圆形照片贴纸（共 68 张，约 4.9 MB）：将官方 700×700 菜品图居中裁方、非常轻度的对比度/色彩/亮度/锐度统一、圆形裁切，加烘焙的奶油色贴纸边与金色细描边。
- 权利与许可说明：
  - TheMealDB 是第三方众包菜谱/照片网站，照片版权归其各自贡献者/权利人；**本项目不主张对这些照片拥有版权，也不将其纳入项目 MIT 许可**。
  - 本项目按 TheMealDB 官方 [Terms of Use](https://www.themealdb.com/terms_of_use.php) 使用官方 API 内容，并在设置页页脚与本文档署名「菜品照片来自 TheMealDB（themealdb.com）」。TheMealDB 免费 API 面向开发/教育用途；其上架应用商店需付费订阅、商业发行或再分发须自行核对并遵守 TheMealDB 当时有效的条款。
  - `scripts/food_photos.json` 中未将任何一张图片标记为已验证 Creative Commons；如权利人要求删除或替换某张照片，请从 `food_photos.json` 与 `public/assets/food/` 移除对应项并重新部署。
  - 原始下载 JPEG 存于本地 `.tools/mealdb/selected/`（`.gitignore` 已排除），不提交到仓库；仓库只提交裁切后的游戏内 WebP。
- 版式归属：菜品牌面的圆形照片贴纸、奶油金边、上下牌面 UI 与中文菜名/标签为本项目实现；菜品本身为 TheMealDB 的摄影作品。

## 2. 盼盼换肤照片素材（用户提供）

- 来源：本项目用户提供的 7 张个人照片（原始文件 `.tools/panpan-input/p01.jpg` … `p07.jpg`，为保护隐私**不提交到 Git 仓库**）。
- 生成产物：`public/assets/panpan/*.webp`（12 张 720×720 贴纸化头像），处理脚本见 `scripts/make_panpan.py`。
  - **7 款基础看板**：源自 7 张原照片中的各 1 张，进行人脸居中裁切、去除状态栏/界面遮挡/黑块/生成水印区域（以裁切排除）、竖图柔边模糊补边、轻度对比度/色彩/锐度校色。
  - **5 款星星成就造型**（星星盼盼 / 棉花糖盼盼 / 骑士盼盼 / 宇航盼盼 / 黄金盼盼）：不包含新拍摄或外部生成的人脸；均由上述原照片再次裁切（更近景或不同取景）、色彩分级、柔光叠加及 SVG 贴纸装饰合成，用于补足 12 个图鉴槽位。
  - 圆圈外框、蝴蝶结、樱桃、奶油杯、霓虹、福袋、圆框眼镜、云朵、盾牌、星球、皇冠等装饰均为本项目原创 SVG/CSS，在运行时叠加。
- 权利与使用：照片及基于照片的处理产物归原照片权利人所有；本项目仅在用户明确要求下用于《抓盼盼》H5 及对应公开 GitHub 仓库 / GitHub Pages 展示。除该用途外，不得将照片或处理产物用于其他宣传、训练、再分发或商业用途；如撤销公开，请同时从 Git 历史和部署分支中清理并重新发布。
- 其中一张原照片为带有「豆包AI生成」标识的插画风格图片，由用户提供；仓库中仅保留裁切并去除水印区域后的游戏内头像，未对其来源或第三方权利作额外保证。

## 3. Microsoft Fluent Emoji（3D 鹅与源图存档）

- 来源：<https://github.com/microsoft/fluentui-emoji>
- 许可：MIT License，Copyright (c) Microsoft Corporation
- 使用位置：
  - `public/assets/geese/*.png`：由 Fluent 3D 天鹅重新着色生成的 12 个「经典鹅村」皮肤变体（可在「换肤衣橱」切换，非默认皮肤）。
  - `public/assets/items/*.png`：Fluent 3D 食物/物品原始源图存档（68 个物品，另保留 `swan.png` 作为生成源及 `duck.png`、`goose.png` 参考素材）。**v2.0.0 起游戏牌面已全部改为真实菜品照片，不再加载这些 PNG**，它们只作为历史素材源与 MIT 许可存证保留。
- 完整 MIT 许可文本见 `public/assets/items/FLUENT-LICENSE.txt`。
- 本项目界面、Logo、大鹅饰品、盼盼换肤贴纸装饰与动效均为原创实现，不代表 Microsoft 或 Fluent 项目对本项目的认可。

## 4. ZCOOL KuaiLe（站酷快乐体）

- 来源：<https://github.com/googlefonts/zcool-kuaile>，通过 npm 包 `@fontsource/zcool-kuaile` 引入。
- 许可：SIL Open Font License, Version 1.1
- Copyright 2018 The ZCOOL KuaiLe Project Authors
- 使用位置：中文 Logo（抓盼盼）、标题、按钮等展示字体。许可全文在 `node_modules/@fontsource/zcool-kuaile/LICENSE`，随 @fontsource 分片字体一起分发。

## 5. Lucide Icons

- 来源：<https://lucide.dev/>，通过 npm 包 `lucide-react` 引入。
- 许可：ISC License（部分衍生图标为 MIT），Copyright (c) Lucide Contributors。
- 使用位置：按钮、道具、设置、换肤衣橱、帮助与结果面板的线性图标。

## 6. 开发与构建工具

- React / React DOM（MIT）
- Vite（MIT）
- TypeScript（Apache-2.0）
- Vitest（MIT）
- Sharp（Apache-2.0；图标生成、素材/截图辅助）
- Playwright Core（Apache-2.0）
- Python Pillow、numpy（仅用于离线照片/素材处理脚本）

以上工具仅用于开发、构建、素材预处理与测试，不改变其各自许可。

## 7. 关于参考对象与品牌

- 玩法参考对象：微信小游戏《抓大鹅》及同类堆叠三消休闲游戏。本项目与青岛蓝飞互娱科技股份有限公司及《抓大鹅》官方无关联、无授权合作关系，也未使用其官方代码、图片、音频、商标素材或接口。
- 本项目最初以玩法研究/致敬名称「抓大鹅 H5」上线，现已根据用户要求将**游戏品牌、PWA 名称、图标与界面文案更名为《抓盼盼》**，仓库路径 `zhuadae-h5` 仅为保持原线上链接稳定而沿用；《抓大鹅》名称仅用于说明玩法参考对象。
- 若公开或商业运营，请自行核实「抓盼盼」名称、照片人物肖像、TheMealDB 菜品摄影及相关宣传素材的第三方权利，并取得相应授权。
- 本项目原创部分（代码、界面、SVG 绘制、文案、音效与合成音乐、盼盼装饰框）按根目录 `LICENSE` 的 MIT 许可提供；用户照片素材与 TheMealDB 摄影不包含在该 MIT 授权内。
