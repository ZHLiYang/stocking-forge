[English](README.md) | 简体中文

# Stocking Forge

[![CI](https://github.com/ZHLiYang/stocking-forge/actions/workflows/ci.yml/badge.svg)](https://github.com/ZHLiYang/stocking-forge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA.md)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-purple.svg)](skills/stocking-forge/SKILL.md)

**▶ 在线预览 / Live preview：https://zhliyang.github.io/stocking-forge/** —— 浏览全部预设、预览长度/颜色/厚度/图案、一键复制动漫与写真双轨提示词。

> 一个结构化的 Agent Skill，用于设计和生成丝袜类 legwear——动漫插画与写真级时尚摄影两种渲染，共用一套参数体系。

**一个设计，两种渲染。** 只需描述一次丝袜（类型、长度、丹尼尔数、材质、图案、袜口、颜色），Stocking Forge 就能把它翻译成可直接用于模型的提示词：动漫模型用标签风（Illustrious / NoobAI / NovelAI 风格），写真模型用自然语言（Flux / SDXL / GPT Image 风格）。

这是一个面向插画师、角色设计师、cosplayer、VTuber 画师和丝袜电商的时尚 / 服装设计工具。所有示例角色均为原创成年角色（18+）。


| 预设 | 动漫版 | 写真版 |
|---|---|---|
| `black-sheer-lace-thighhigh`<br>黑色透肤蕾丝边过膝袜 | ![动漫版：黑色透肤蕾丝边过膝袜](examples/black-sheer-lace-thighhigh-anime.webp) | ![写真版：黑色透肤蕾丝边过膝袜](examples/black-sheer-lace-thighhigh-photo.webp) |
| `white-opaque-ribbed-overknee`<br>白色不透罗纹过膝袜 | ![动漫版：白色不透罗纹过膝袜](examples/white-opaque-ribbed-overknee-anime.webp) | ![写真版：白色不透罗纹过膝袜](examples/white-opaque-ribbed-overknee-photo.webp) |
| `diamond-fishnet-tights`<br>中号菱形网袜 | ![动漫版：中号菱形网袜](examples/diamond-fishnet-tights-anime.webp) | ![写真版：中号菱形网袜](examples/diamond-fishnet-tights-photo.webp) |
| `gradient-sunset-thighhigh`<br>落日渐变过膝袜 | ![动漫版：落日渐变过膝袜](examples/gradient-sunset-thighhigh-anime.webp) | ![写真版：落日渐变过膝袜](examples/gradient-sunset-thighhigh-photo.webp) |
| `back-seam-cuban-heel`<br>后竖线古巴跟复古袜 | ![动漫版：后竖线古巴跟复古袜](examples/back-seam-cuban-heel-anime.webp) | ![写真版：后竖线古巴跟复古袜](examples/back-seam-cuban-heel-photo.webp) |
| `argyle-knee-socks`<br>菱格纹中筒袜 | ![动漫版：菱格纹中筒袜](examples/argyle-knee-socks-anime.webp) | ![写真版：菱格纹中筒袜](examples/argyle-knee-socks-photo.webp) |

*同一预设（`black-sheer-lace-thighhigh`）的双轨渲染。参数、提示词与来源见 [examples/](examples/README.md)。*

## 为什么不只是一份提示词合集？

提示词合集一天就会被抄走。本项目建立在四层可积累的资产上：

1. **参数体系（taxonomy）**——中英双语的 legwear 参数系统，个别动漫社区术语在相关处注明。见 `skills/stocking-forge/references/taxonomy.md`。
2. **跨模型适配器**——同一个预设按不同模型家族翻译（动漫用标签风、写真用自然语言），包含负面提示词和已知失败模式。适配规则仍在用真实模型验证中，见下方状态说明。
3. **预设种子库**——82 个结构化预设规格（目录：[docs/preset-catalog.md](docs/preset-catalog.md)）；预设只有记录了模型、种子和测试图才获得 `tested` 条目，并按质量标准审核。
4. **贡献者飞轮（路线图）**——预设已可通过网页表单提交（不用会 Git）且作者署名永久保留；每月主题挑战为计划中，见 [docs/community.md](docs/community.md)。

## 快速开始

一行命令安装（skills CLI，支持 Claude Code / Cursor / Codex / Copilot 等 70+ agent）：

```bash
npx skills add ZHLiYang/stocking-forge
```

或手动安装：克隆本仓库，再把 skill 复制到你的 agent 的 skills 目录
（目标路径按你的 agent 调整，例如 `~/.agents/skills/`）：

```bash
git clone https://github.com/ZHLiYang/stocking-forge.git
cp -r stocking-forge/skills/stocking-forge ~/.agents/skills/
```

然后对 agent 说：*“用 stocking-forge 设计一款黑色透肤蕾丝边过膝袜，动漫风格”*——或者在仓库根目录直接运行提示词生成脚本（脚本在仓库里，不在复制过去的 skill 文件夹内）：

```bash
cd stocking-forge
python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style anime
python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style photo
```

## 仓库结构

```
skills/stocking-forge/
  SKILL.md                  # agent 指令（Agent Skills 开放标准）
  references/taxonomy.md    # 参数体系——核心资产
  references/anime.md       # 动漫渲染规则 + 失败模式
  references/photoreal.md   # 写真渲染规则 + 失败模式
  assets/presets.json       # 预设种子库（结构化数据）
  assets/presets.schema.json # presets.json 的 JSON Schema（10 轴契约）
scripts/build_prompt.py     # 确定性的预设 -> 提示词翻译器
examples/                   # 示例渲染（参数、提示词与来源）
docs/preset-catalog.md      # 82 个种子预设规格目录
docs/community.md           # 月度挑战与参与方式
tests/                      # 适配器测试（python3 -m unittest discover -s tests）
```

## 状态说明（v0.1）

如实说明项目现状：

- **已有：**参数体系、跨模型适配器（动漫+写真）、82 个结构化预设规格、
  6 对示例图（动漫+写真，生成时无可用种子，来源见
  [examples/](examples/README.md)）。
- **尚未：**82 个种子规格**全部未实测**（在记录带模型+种子的渲染之前
  `tested` 为空）；适配器输出尚未在 Illustrious/NoobAI/NovelAI/Flux/SDXL
  上做端到端验证。
- **路线图：**逐个预设补齐实测条目、扩充画廊、启动月度挑战
  （[docs/community.md](docs/community.md)）。

## 参与方式

不用会写代码。通过 **Preset submission（预设提交）** Issue 表单提交预设、参加每月主题挑战，或帮忙改进一处翻译。详见 `CONTRIBUTING.md`。每个被合并的预设都会在预设库和画廊中保留作者署名。

## 内容政策

只接受原创成年角色（18+）。不接受未成年人或未成年感角色、不接受校服向、不接受无授权的真人肖像，官方库不收版权角色。定位为时尚与服装设计，不接受露骨内容。详见 `CONTRIBUTING.md`。

## 许可证

代码与 skill 文本：MIT（见 `LICENSE`）。预设数据与画廊图片：CC BY 4.0（见 `LICENSE-DATA.md`）——署名要求让贡献者在预设被引用到任何地方时都能被看见。
