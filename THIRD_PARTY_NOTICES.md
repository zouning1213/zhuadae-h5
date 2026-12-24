# 第三方素材与许可说明

本项目为原创代码实现，使用了以下开放许可素材与软件。完整许可文本同时保留在各依赖包及 `public/assets/items/FLUENT-LICENSE.txt` 中。

## 1. Microsoft Fluent Emoji（3D 素材）

- 来源：<https://github.com/microsoft/fluentui-emoji>
- 许可：MIT License，Copyright (c) Microsoft Corporation
- 使用位置：
  - `public/assets/items/*.png`：3D 食材、日用品、节庆与夜市物品，共 68 个物品（另保留 `swan.png` 作为生成源及 `duck.png`、`goose.png` 参考素材）。
  - `public/assets/geese/*.png`：由 `public/assets/items/swan.png`（Fluent 3D 天鹅）通过 `scripts/make_geese.py` 保留喙部/眼睛、重新着色与打光生成的 12 个收集大鹅变体。
- 完整 MIT 许可文本见 `public/assets/items/FLUENT-LICENSE.txt`。
- 本项目的界面、Logo、大鹅饰品、食物排布与动效均为原创实现，不代表 Microsoft 或 Fluent 项目对本项目的认可。

## 2. ZCOOL KuaiLe（站酷快乐体）

- 来源：<https://github.com/googlefonts/zcool-kuaile>，通过 npm 包 `@fontsource/zcool-kuaile` 引入。
- 许可：SIL Open Font License, Version 1.1
- Copyright 2018 The ZCOOL KuaiLe Project Authors
- 使用位置：中文 Logo、标题、按钮等展示字体。许可全文在 `node_modules/@fontsource/zcool-kuaile/LICENSE`，随 @fontsource 分片字体一起分发。

## 3. Lucide Icons

- 来源：<https://lucide.dev/>，通过 npm 包 `lucide-react` 引入。
- 许可：ISC License（部分衍生图标为 MIT），Copyright (c) Lucide Contributors。
- 使用位置：按钮、道具、设置、帮助与结果面板的线性图标。

## 4. 开发与构建工具

- React / React DOM（MIT）
- Vite（MIT）
- TypeScript（Apache-2.0）
- Vitest（MIT）
- Sharp（Apache-2.0）
- Playwright Core（Apache-2.0）

以上工具仅用于开发、构建、素材预处理与测试，不改变其各自许可。

## 5. 关于参考对象

- 玩法参考对象：微信小游戏《抓大鹅》及同类堆叠三消休闲游戏。本项目与青岛蓝飞互娱科技股份有限公司及《抓大鹅》官方无关联、无授权合作关系，也未使用其官方代码、图片、音频、商标素材或接口。
- 「抓大鹅」名称仅用于说明玩法参考对象。若公开或商业运营，请自行核实名称、角色形象与相关宣传素材的第三方权利，必要时更换名称/品牌或取得相应授权。
- 本项目原创部分（代码、界面、SVG 绘制、文案、音效与合成音乐）按根目录 `LICENSE` 的 MIT 许可提供。
