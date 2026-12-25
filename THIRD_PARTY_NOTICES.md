# 第三方素材与许可说明

本项目为原创代码实现，使用了以下开放许可素材、用户提供的照片素材与软件。完整许可文本同时保留在各依赖包及 `public/assets/items/FLUENT-LICENSE.txt` 中。

## 1. 烧烤 × 油焖大虾原创插画牌面

- 位置：`public/assets/bbq/<item-id>.svg`（68 张 512×512 原创矢量插画，34 道烧烤 + 34 道大虾菜），生成器为 [`scripts/bbq_art.py`](scripts/bbq_art.py)。
- 来源：全部由本项目用代码在 SVG 中绘制（路径、渐变、滤镜、装饰元素），**未使用任何外部照片、图库、AI 生成图片或第三方食物插画**。菜名均为通用菜式名称，不对应任何品牌或门店。
- 许可：作为本项目原创美术，按根目录 `LICENSE` 的 MIT 许可提供。之前版本的 `public/assets/items-hd/`（Fluent 水果高清处理图）已移除，当前牌面不包含也不加载它。

## 2. 盼盼换肤照片素材（用户提供）

- 来源：本项目用户提供的 7 张个人照片（原始文件 `.tools/panpan-input/p01.jpg` … `p07.jpg`，为保护隐私**不提交到 Git 仓库**）。
- 生成产物：`public/assets/panpan/*.webp`（12 张 720×720 贴纸化头像），处理脚本见 `scripts/make_panpan.py`。
  - **7 款基础看板**：源自 7 张原照片中的各 1 张，进行人脸居中裁切、去除状态栏/界面遮挡/黑块/生成水印区域（以裁切排除）、竖图柔边模糊补边、轻度对比度/色彩/锐度校色。
  - **5 款星星成就造型**（星星盼盼 / 棉花糖盼盼 / 骑士盼盼 / 宇航盼盼 / 黄金盼盼）：不包含新拍摄或外部生成的人脸；均由上述原照片再次裁切（更近景或不同取景）、色彩分级、柔光叠加及 SVG 贴纸装饰合成，用于补足 12 个图鉴槽位。
  - 圆圈外框、蝴蝶结、樱桃、奶油杯、霓虹、福袋、圆框眼镜、云朵、盾牌、星球、皇冠等装饰均为本项目原创 SVG/CSS，在运行时叠加。
- 权利与使用：照片及基于照片的处理产物归原照片权利人所有；本项目仅在用户明确要求下用于《抓盼盼》H5 及对应公开 GitHub 仓库 / GitHub Pages 展示。除该用途外，不得将照片或处理产物用于其他宣传、训练、再分发或商业用途；如撤销公开，请同时从 Git 历史和部署分支中清理并重新发布。
- 其中一张原照片为带有「豆包AI生成」标识的插画风格图片，由用户提供；仓库中仅保留裁切并去除水印区域后的游戏内头像，未对其来源或第三方权利作额外保证。

## 3. Microsoft Fluent Emoji（3D 素材）

- 来源：<https://github.com/microsoft/fluentui-emoji>
- 许可：MIT License，Copyright (c) Microsoft Corporation
- 使用位置：
  - `public/assets/items/*.png`：Fluent 3D 食材、日用品、节庆与夜市物品原始源图，共 68 个物品（另保留 `swan.png` 作为生成源及 `duck.png`、`goose.png` 参考素材）。v1.4.0 起牌面已全部换成原创的烧烤/大虾插画，这些 PNG 仅作历史素材源与许可存证保留，**当前游戏不再加载也不在 Service Worker 预缓存中**。
  - `public/assets/geese/*.png`：由 Fluent 3D 天鹅重新着色生成的 12 个「经典鹅村」皮肤变体（可在「换肤衣橱」切换，非默认皮肤）。
- 完整 MIT 许可文本见 `public/assets/items/FLUENT-LICENSE.txt`。
- 本项目界面、Logo、大鹅饰品、食物排布、盼盼换肤贴纸装饰与动效均为原创实现，不代表 Microsoft 或 Fluent 项目对本项目的认可。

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
- Sharp（Apache-2.0）
- Playwright Core（Apache-2.0）
- Python Pillow（HPND License，仅用于离线照片/素材处理脚本）

以上工具仅用于开发、构建、素材预处理与测试，不改变其各自许可。

## 7. 关于参考对象与品牌

- 玩法参考对象：微信小游戏《抓大鹅》及同类堆叠三消休闲游戏。本项目与青岛蓝飞互娱科技股份有限公司及《抓大鹅》官方无关联、无授权合作关系，也未使用其官方代码、图片、音频、商标素材或接口。
- 本项目最初以玩法研究/致敬名称「抓大鹅 H5」上线，现已根据用户要求将**游戏品牌、PWA 名称、图标与界面文案更名为《抓盼盼》**，仓库路径 `zhuadae-h5` 仅为保持原线上链接稳定而沿用；《抓大鹅》名称仅用于说明玩法参考对象。
- 若公开或商业运营，请自行核实「抓盼盼」名称、照片人物肖像及相关宣传素材的第三方权利，并取得相应授权。
- 本项目原创部分（代码、界面、SVG 绘制、文案、音效与合成音乐、盼盼装饰框）按根目录 `LICENSE` 的 MIT 许可提供；用户照片素材不包含在该 MIT 授权内。
