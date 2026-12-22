# Community / 社区

Stocking Forge is a fashion / costume-design tool. This page explains how to
take part, how the monthly challenge works, and how moderation works.
Stocking Forge 是时尚 / 服装设计工具。本页说明参与方式、月度挑战规则与
版主巡查规则。

Current state (v0.1): 40 structured preset specs, all still untested
(`tested` empty), six example pairs in [examples/](../examples/README.md).
The most useful contribution right now is a tested rendering.
现状（v0.1）：40 个结构化预设规格，全部未实测，示例图 6 对。现在最有
价值的贡献是给预设补实测渲染。

## Ways to take part / 参与方式

1. **Submit a preset (no Git needed)** — use the Preset submission issue
   form: parameters from the taxonomy, one test image, model + seed.
   Merged presets keep the author's name permanently.
   **提交预设（不用会 Git）**——用 Issue 表单填参数、贴测试图、注明模型
   与种子；合并后作者署名永久保留。
2. **Add a tested rendering to a seed spec** — pick an untested preset from
   [preset-catalog.md](preset-catalog.md), render it (anime or photoreal),
   and submit image + model + seed. This is the fastest way to make the
   library trustworthy.
   **给种子规格补实测**——从目录挑一个未实测预设出图（动漫或写真任一
   轨），提交图片+模型+种子。
3. **Improve the adapters** — fix a translation rule, record a failure mode
   you actually hit, or improve a term translation.
   **改进适配器**——修一条翻译规则、记录一个真实遇到的失败模式、或改进
   术语翻译。

## Monthly challenge / 月度挑战

Theme for the first challenge: **"One design, two renderings"** — the same
spec rendered in anime style and photoreal style.
首期主题：**「一个设计，两种渲染」**——同一规格分别出动漫版与写真版。

- Post in the challenge Discussion (once Discussions are enabled on the
  repository) with: the spec (taxonomy parameters), both images, and the
  model + seed for each image.
  在挑战 Discussion 帖中投稿：参数、两张图、每张图的模型与种子
  （仓库开启 Discussions 后进行）。
- Entries must follow the content policy below.
  投稿须遵守下方内容政策。
- Community votes shortlist entries; maintainers do a final quality review
  (spec completeness, pattern continuity, trim symmetry, honest metadata).
  社区投票初选，维护者做最终质量复核（参数完整、图案连续、袜口对称、
  元数据如实）。
- Rewards: winning presets join the official library with permanent author
  credit, are featured in the README gallery for a month, and are named in
  the release notes.
  奖励：获奖预设进入官方库并永久署名、在 README 画廊展示一个月、在
  发布说明中致谢。
- Later themes rotate (e.g. lace, gradients, winter knits) and are announced
  in Discussions.
  后续主题轮换（如蕾丝、渐变、冬日针织），在 Discussions 公布。

## Good first issues / 新手任务方向

Look for the `good first issue` label. Directions that match the current
state of the library:

- Add the first tested rendering for an existing seed spec — for example
  the burgundy velvet pantyhose, the polka-dot sheer pantyhose, or the
  argyle knee socks already in the catalog (specs exist; tested renderings
  do not yet).
  给已有种子规格补首个实测，例如目录中已有的酒红天鹅绒连裤袜、波点
  透肤连裤袜、菱格中筒袜（规格已有，实测未有）。
- Record a real failure mode (pattern warping, colour loss, trim asymmetry)
  with the prompt that caused it and the fix that worked.
  记录一个真实失败模式（图案变形、颜色丢失、袜口不对称），附触发提示词
  与有效修复。
- Check adapter output for a preset against its spec and report mismatches.
  核对某预设的适配器输出与规格是否一致，报告不一致处。
- Improve EN/中文 term translations in the taxonomy.
  改进参数体系的中英术语翻译。
- Add alt text / captions for gallery images.
  给画廊图片补 alt 文本与说明。

## Content policy & moderation / 内容政策与版主巡查

- Original adult characters only (18+). No minors or minor-looking
  characters, no school-uniform framing, no real-person likeness without
  consent, no copyrighted characters in the official library, no explicit
  content. Fashion / costume-design framing only.
  只接受原创成年角色（18+）。不接受未成年人或未成年感角色、不接受校服
  向、不接受无授权真人肖像，官方库不收版权角色，不接受露骨内容。仅限
  时尚 / 服装设计定位。
- Maintainers patrol Issues and Discussions. Posts that break the policy
  are removed; repeat violations lead to a block. If you see a violation,
  report it to a maintainer instead of engaging.
  维护者巡查 Issues 与 Discussions。违规帖子会被移除，屡犯将被封禁。
  发现违规请报告维护者，不要自行争执。
- Metadata honesty is part of the policy: do not invent model names, seeds
  or test results. "Untested" is an acceptable state; fabricated metadata
  is not.
  元数据诚实也是政策的一部分：不要编造模型名、种子或测试结果。可以
  未实测，不能造假。

## Tested Wall / 实测墙

The preview site's Tested Wall is data-driven from
[`docs/tested-wall.json`](tested-wall.json): each entry records
`preset_id`, `style` (`anime`/`photo`), `origin`
(`official`/`community`), `model`, `seed`, `image_url`, `author`,
`date` and `source_url`. The initial entries are the six official
example pairs from [examples/](../examples/README.md), badged as
official examples — the generation tool did not expose a model name or
seed, so both are recorded as unknown and are **not** copied into
presets' `tested` fields. There are no community entries yet; the wall
shows the collecting state honestly rather than fabricating submissions.

预览站「实测墙」由 [`docs/tested-wall.json`](tested-wall.json) 数据驱动：
每条记录含 `preset_id`、`style`（anime/photo）、`origin`
（official/community）、`model`、`seed`、`image_url`、`author`、`date`、
`source_url`。初始条目是 [examples/](../examples/README.md) 的 6 对官方
示例，明确标记为官方示例——生成工具未暴露模型名与种子，如实记为未知，
且**不**写入预设的 `tested` 字段。目前尚无社区投稿，墙上如实显示征集
状态，不编造投稿。

Adding a reviewed community entry / 新增社区投稿流程：

1. Submission via [Discussion #1](https://github.com/ZHLiYang/stocking-forge/discussions/1)
   or good-first-issues
   [#2](https://github.com/ZHLiYang/stocking-forge/issues/2) /
   [#3](https://github.com/ZHLiYang/stocking-forge/issues/3) /
   [#4](https://github.com/ZHLiYang/stocking-forge/issues/4), with image,
   real model name, real seed and author credit, licensed CC BY 4.0.
   经 Discussion #1 或新手任务 #2–#4 投稿，附图片、真实模型名、真实
   种子与作者署名，CC BY 4.0 授权。
2. Maintainer review (content policy + honest, complete metadata).
   维护者审核（内容政策+元数据如实完整）。
3. Save the image under `examples/` (preferred) or keep a stable
   external URL; append an entry with `origin: "community"` to
   `docs/tested-wall.json`. 图片存入 `examples/`（优先）或保留稳定
   外链；在 `docs/tested-wall.json` 追加 `origin: "community"` 条目。
4. Backfill the preset's `tested` array in
   `skills/stocking-forge/assets/presets.json` (only when model + seed
   are real). 回填该预设在 presets.json 中的 `tested`（仅当模型+种子
   为真实值）。
5. Rebuild the preview site so `index.html` embeds the new entries,
   validate, commit and upload. 重新构建预览站使 `index.html` 内嵌新
   条目，验证后提交上传。
