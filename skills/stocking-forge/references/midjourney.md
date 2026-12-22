# Midjourney track / Midjourney 适配

How the shared spec maps to Midjourney's prompt style. Midjourney is a
natural-language model with strong aesthetic priors: it reads a scene
description plus `--` parameters, not Danbooru tags and not camera-spec
sentences. Only stable, long-standing parameter usage is documented
here; version-specific behaviour changes often, so check Midjourney's
own docs for the current `--v` value rather than copying one from here.

共享规格如何映射到 Midjourney 的提示词风格。Midjourney 是自然语言
模型且自带很强的审美先验：它读的是场景描述加 `--` 参数，不是
Danbooru 标签，也不是相机参数句。这里只记录长期稳定的参数用法；
版本相关行为变化频繁，当前 `--v` 取值请查 Midjourney 官方文档，
不要从本文抄。

Original adult character/model, fashion/costume-design framing, as on
every track. 与所有轨道一致：原创成年角色/模特，时尚/服装设计定位。

## Prompt construction / 提示词结构

Order: subject + outfit -> legwear spec in plain words (type, length,
denier tier, material/finish, colour + undertone, pattern, trim, seam,
toe/heel, fastening) -> setting/lighting mood -> parameters.

顺序：主体+穿搭 -> 用平实语言写丝袜规格（类型、长度、丹尼尔档位、
材质、颜色+冷暖、图案、袜口、接缝、袜头/袜跟、固定方式）->
场景/光线氛围 -> 参数。

Mapping rules / 映射规则：

- **Denier -> words, not numbers.** Midjourney does not reliably honour
  "15-denier" as a quantity. Translate the tier into appearance words
  using the visual guide in `taxonomy.md`: 5D "barely-there sheer",
  15D "sheer, skin tone softly visible through the nylon", 30D
  "semi-sheer", 60D "semi-opaque", 110D+ "opaque knit". Keep the number
  in the spec for other tracks; do not rely on it here.
  **丹尼尔数译成观感词，不靠数字。** Midjourney 对「15-denier」
  这类数量词不敏感。按 `taxonomy.md` 视觉对照表把档位译成外观描述：
  5D「近乎无形的极透」、15D「透肤，肤色柔和透出」、30D「半透」、
  60D「半哑光」、110D+「不透针织」。数字保留在规格里供其他轨道用，
  本轨道不要指望它生效。
- **Colour + undertone stays.** "cool black", "warm coffee brown",
  "ivory off-white" — undertone words survive Midjourney's colour
  grading better than bare colour names.
  **颜色+冷暖保留。** 「冷调黑」「暖调咖啡棕」「象牙米白」比裸色名
  更能扛住 Midjourney 的调色。
- **Pattern scale in relative words.** "small diamond fishnet mesh",
  "wide argyle diamonds", "fine vertical ribs" — relative scale words
  work; millimetre measurements mostly do not.
  **图案比例用相对词。** 「小号菱形网眼」「大菱格」「细竖罗纹」
  有效；毫米数基本无效。
- **Symmetry stated explicitly.** "both stockings at exactly matching
  height, symmetrical" — Midjourney defaults to editorial asymmetry.
  **对称要明说。** 「两只袜子高度完全一致、对称」，因为 Midjourney
  默认偏杂志式不对称构图。
- **No tag syntax.** Underscore tags (`thighhighs`, `black_legwear`)
  are noise here; write "black thigh-high stockings".
  **不用标签语法。** 下划线标签在这里是噪声，写成自然语言。

## Parameters / 参数（通用稳定用法）

| Parameter | Use for legwear / 丝袜场景用法 |
|---|---|
| `--ar 3:4` or taller (`--ar 2:3`) | Portrait framing so full legs and trim height are visible and symmetry can be checked. / 竖幅构图，保证整腿与袜口高度可见、可核对称。 |
| `--style raw` | Reduces Midjourney's default beautification/grading; fabric colour and denier tier stay closer to the spec. Recommended default for spec work. / 减弱默认美化与调色，面料颜色与透度更贴规格。规格类工作推荐默认开启。 |
| `--v <current>` | Pin the model version you tested with and record it with the seed; do not float versions mid-project. Check current values in Midjourney docs. / 固定你实测过的模型版本并与种子一起记录；项目中途不要换版本。当前取值查官方文档。 |
| `--seed <n>` | Record with every kept rendering (required for a preset's `tested` entry). / 每张保留的图都要记录（预设 `tested` 条目必填）。 |
| `--chaos` low (e.g. `--chaos 5`) | Small variation for exploration; high chaos breaks pattern continuity and trim symmetry first. / 低值用于探索变化；高值最先破坏图案连续性与袜口对称。 |
| `--no <words>` | Negative concepts: `--no bare legs, plastic shine, latex, asymmetric stockings, extra legs`. Keep the list short; long `--no` lists get ignored. / 负面概念，列表保持短，长列表会被忽略。 |

## Worked example / 完整示例

Spec (library preset `black-sheer-lace-thighhigh`): thigh-highs,
mid-thigh, 15D sheer, matte nylon, black (cool undertone), solid,
floral lace top band, no seam, sheer toe, stay-up silicone band.

规格（库中预设 `black-sheer-lace-thighhigh`）：过膝袜、大腿中部、
15D 透肤、哑光尼龙、黑色（冷调）、纯色、花卉蕾丝袜口、无缝、
透趾、硅胶防滑自立。

Midjourney prompt:

```
fashion editorial photograph of an adult model in an elegant dark
knee-length dress, wearing cool black sheer thigh-high stockings with a
floral lace top band at mid-thigh, skin tone softly visible through the
matte nylon, both stockings at exactly matching height, symmetrical,
full-length standing pose, plain studio background, soft window light
--ar 2:3 --style raw --chaos 5 --no bare legs, plastic shine, latex,
asymmetric stockings, extra legs
```

Record the `--v` version and `--seed` from the job you keep; without
them the rendering is an example, not a `tested` entry.

保留的图要记录 `--v` 版本与 `--seed`；没有这两项只是示例图，
不能进 `tested` 条目。

## Failure modes / 失败模式

- **Beautification drift**: default styling lightens sheer black toward
  grey and smooths knit texture away. Counter with `--style raw` plus
  "deep cool black, fine knit texture".
  **美化漂移**：默认风格会把透肤黑提亮成灰、抹掉针织纹理。用
  `--style raw` 加「深冷调黑、细腻针织纹理」对抗。
- **Bare-leg look** at 5D–15D: the fabric vanishes. Counter with the
  lace band / top band described explicitly and "sheer nylon over skin"
  wording; if it persists, render one tier up (30D words) and note the
  substitution.
  **裸腿感**（5D–15D）：面料消失。明写袜口/蕾丝边加「皮肤上的透肤
  尼龙」；仍不行就升一档用 30D 措辞并注明替换。
- **Pattern melting / warping** (fishnet, argyle, polka dot): keep the
  pose simple and frontal, state pattern scale in relative words, keep
  `--chaos` low. Midjourney is weaker than tag models at exact pattern
  repeat; treat pattern presets as approximate here.
  **图案糊/变形**（网袜、菱格、波点）：姿势简单正面、图案比例用
  相对词、`--chaos` 调低。Midjourney 的精确图案重复弱于标签模型，
  图案类预设在本轨道只能算近似。
- **Asymmetric trim heights**: state matching height explicitly (see
  above); editorial poses with one leg bent will still break it — use a
  standing, both-feet-down pose for spec checks.
  **袜口高度不对称**：明写高度一致；单腿弯曲的杂志姿势仍会破坏，
  核规格时用双脚落地的站姿。
- **Plastic/latex shine** on matte specs: `--no plastic shine, latex`
  plus "matte nylon" in the prompt. Glossy specs conversely need
  "subtle oil-sheen highlight along the shin" or the shine is graded
  away.
  **塑料/乳胶光泽**（哑光规格）：`--no plastic shine, latex` 加
  「哑光尼龙」。反之油亮规格要写「小腿迎面骨处淡淡油亮高光」，
  否则光泽会被调掉。
- **Back seam wandering**: seams are hard for Midjourney; describe
  "straight seam running down the centre back of each leg" and use a
  back three-quarter view. Expect several rerolls.
  **后竖线跑偏**：接缝对 Midjourney 很难，写「每条腿正后方一条笔直
  竖线」并用背面三七分视角；做好多次重抽的准备。
