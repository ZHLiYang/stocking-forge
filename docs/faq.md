# FAQ / 新手常见问题

Beginner troubleshooting for legwear generation, distilled from the
failure modes in `skills/stocking-forge/references/anime.md` and
`photoreal.md`. Each answer shows a before/after prompt fragment.
Original adult characters (18+) only, on every track.

丝袜生成新手排障，提炼自 `references/anime.md` 与 `photoreal.md`
的失败模式。每问给出修改前/后的提示词片段。所有轨道均仅原创成年
角色（18+）。

Honesty note on tags: some anime tags below are **descriptive tags**
coined by this project, not verified standard Danbooru vocabulary —
they are marked *(descriptive)*. They keep design intent readable and
help natural-language-capable models; purely tag-trained models may
weight them weakly. See `references/anime.md` for the full list.

标签诚实说明：下方部分动漫标签是本项目自创的**描述性标签**，未经
Danbooru 标准词表验证，文中以 *(描述性)* 标注。它们能保住设计意图
可读性、对自然语言模型有效；纯标签模型可能权重很弱。完整清单见
`references/anime.md`。

---

## 1. My pattern melts into the skin / 图案糊进皮肤了

The pattern tag is too weak against skin shading, or the background is
busy. Repeat the pattern tag, keep the background simple, and negate
the melting explicitly.

图案标签压不过皮肤阴影，或背景太杂。重复图案标签、背景保持简单、
并把「糊」写进负面。

Anime — before / 修改前：

```
thighhighs, polka_dot_legwear (descriptive), detailed_background
```

Anime — after / 修改后：

```
thighhighs, polka_dot_legwear, white_polka_dots (descriptive),
symmetrical, full_body, simple_background
Negative: pattern_melting_into_skin (descriptive), asymmetric_trim
(descriptive)
```

Photoreal — before / 修改前：

```
"sheer polka-dot pantyhose in a busy cafe scene"
```

Photoreal — after / 修改后：

```
"sheer pantyhose with small, evenly spaced white polka dots, dots
following the curve of the leg without distortion, plain studio
background, soft window light"
Avoid: warped pattern, melted pattern
```

## 2. The two top bands sit at different heights / 袜口高度不对称

Banded styles (over-knee / mid-thigh) need symmetry stated explicitly;
models default to editorial asymmetry. This applies to banded styles
only — ankle socks, pantyhose waistbands and leg warmers do not get
top-band wording.

带袜口的款式（过膝/大腿中部）必须明说对称，模型默认偏杂志式不对称。
仅适用于带袜口款式——短袜、连裤袜腰头、袜套不加袜口措辞。

Anime — before / 修改前：

```
thighhighs, black_legwear, lace_top
```

Anime — after / 修改后：

```
thighhighs, black_legwear, lace_top, skindentation,
matching_trim_height (descriptive), symmetrical, full_body
Negative: asymmetric_trim (descriptive)
```

Photoreal — before / 修改前：

```
"black lace-top thigh-highs, one leg bent, dynamic pose"
```

Photoreal — after / 修改后：

```
"black lace-top thigh-highs, both lace bands at exactly matching
mid-thigh height, standing pose with both feet down, full-length
framing"
Avoid: asymmetric trim, uneven stocking heights
```

## 3. My fishnet mesh warps and stretches unevenly / 网袜网眼变形

Mesh needs a stated scale and a simple pose; without a scale the model
invents one per leg. Also keep texture wording consistent: fishnet
closes with "crisp, even netting", never "fine knit texture" in the
same prompt.

网眼需要注明比例并配简单姿势，不写比例模型会给两条腿各编一个。
纹理措辞也要一致：网袜用「crisp, even netting（均匀网面）」
收尾，同一提示词里不要再写「细腻针织纹理」。

Anime — before / 修改前：

```
pantyhose, fishnet_legwear, dynamic_pose
```

Anime — after / 修改后：

```
pantyhose, fishnet_legwear, black_legwear, symmetrical, full_body,
simple_background
Negative: pattern_melting_into_skin (descriptive), extra_legs
(descriptive), fused_legs (descriptive)
```

Note: anime fishnet-density tags (small/medium/large mesh) are not yet
verified standard terms in this project — density control on the anime
track is still an open contribution area (see the good-first-issue on
fishnet tag mapping).

注：动漫轨的网袜密度标签（小/中/大网眼）尚未验证为标准词，密度
控制仍是开放贡献方向（见网袜标签映射的 good first issue）。

Photoreal — before / 修改前：

```
"fishnet tights, fine knit texture, legs crossed"
```

Photoreal — after / 修改后：

```
"black fishnet tights, even diamond mesh, medium ~8mm diamonds,
pattern following the curve of the leg without distortion, crisp, even
netting under gentle tension, standing pose, plain studio background"
Avoid: warped pattern, uneven mesh
```

## 4. The denier looks wrong — sheer turns opaque (or disappears) / 丹尼尔不对：透肤变不透（或消失）

Opacity drifts both ways. Sheer designs must negate opaque; opaque
designs must negate see-through. On the photoreal track, state denier
and skin interaction together — "transparent" alone produces plastic
or bare skin. Pick the tier from the visual guide in
`references/taxonomy.md`.

透明度两个方向都会漂。透肤设计要负面掉不透，不透设计要负面掉透视。
写真轨把丹尼尔数与透肤关系一起写——只写「透明」会出塑料感或裸肤。
档位对照见 `references/taxonomy.md` 视觉对照表。

Anime — before / 修改前（15D sheer design rendered opaque / 15D 透肤被画成不透）：

```
thighhighs, black_legwear
```

Anime — after / 修改后：

```
thighhighs, black_legwear, sheer_legwear
Negative: opaque_legwear
```

(And the reverse for opaque designs: `opaque_legwear` positive,
`see-through_legwear` *(descriptive)* in the negative. 不透设计反之：
正向 `opaque_legwear`，负面 `see-through_legwear` *(描述性)*。)

Photoreal — before / 修改前（bare-leg look / 裸腿感）：

```
"transparent black stockings"
```

Photoreal — after / 修改后：

```
"15-denier sheer black nylon thigh-highs, skin tone softly visible
through the fabric, deep black colour, fine even knit texture, matte
finish, no plastic shine"
Avoid: bare-leg look, grey washed-out colour, latex, vinyl
```

## 5. My back seam wanders off-centre / 后竖线歪了

Seam position must be stated and preserved: back seam runs down the
back, centred; side seam runs along the outer leg. Use a back
three-quarter view so the seam is visible at all, and expect rerolls —
seams are a known hard case on every track.

接缝位置必须明说并保持：后竖线在正后方居中，侧线沿腿外侧。用背面
三七分视角让竖线可见，并做好重抽准备——接缝在所有轨道都是已知难点。

Anime — before / 修改前：

```
thighhighs, seamed_legwear, front_view
```

Anime — after / 修改后：

```
thighhighs, seamed_legwear, back_seam (descriptive), cuban_heel
(descriptive), symmetrical, full_body, simple_background
Negative: asymmetric_trim (descriptive)
```

Photoreal — before / 修改前：

```
"seamed stockings, front view"
```

Photoreal — after / 修改后：

```
"black sheer garter stockings viewed from behind at a three-quarter
angle, a straight back seam running down the centre back of each leg,
perfectly centred, Cuban heel, garter straps, full-length framing"
Avoid: crooked seam, off-centre seam, opaque fabric
```

## 6. The colour keeps shifting (black turns grey, nude looks wrong) / 颜色跑偏（黑变灰、肤色不对）

Two causes: missing undertone, and finish words fighting the colour.
State colour + undertone (cool/warm), add colour depth for sheer
blacks, and negate plastic shine on matte specs — shine lightens
colour. For nude shades, state the shade tier matched to the model's
skin tone; bare "nude" is meaningless across models. See the
colour-name glossary in `references/taxonomy.md`.

两个原因：没写冷暖、面料光泽词与颜色打架。写颜色+冷暖，透肤黑加
颜色深度，哑光规格负面掉塑料光泽（光泽会提亮颜色）。肤色系要注明
与模特肤色匹配的深浅档位，只写「肤色」在不同模型上毫无意义。色名
对照见 `references/taxonomy.md`。

Anime — before / 修改前：

```
pantyhose, black_legwear, shiny_legwear
```

Anime — after / 修改后（matte sheer black / 哑光透肤黑）：

```
pantyhose, black_legwear, sheer_legwear
Negative: glossy, latex_shine (descriptive), plastic_shine
(descriptive), opaque_legwear
```

(Glossy/oil-shine designs keep their shine — never negate a design's
own finish. 油亮设计保留自身光泽，不要负面掉设计本身的面料效果。)

Photoreal — before / 修改前：

```
"nude pantyhose" / "black stockings"
```

Photoreal — after / 修改后：

```
"medium nude sheer pantyhose matched to the model's skin tone,
15-denier, skin tone softly visible through the fabric"
"deep cool-black sheer thigh-highs, colour stays deep and even, matte
finish, no plastic shine"
Avoid: grey washed-out colour, uneven colour, latex, vinyl
```

---

Still stuck? Open a Discussion with your spec, both prompts, model and
seed — pattern continuity, trim symmetry and denier behaviour are
exactly what the monthly challenge reviews.

还是解决不了？带上你的规格、双轨提示词、模型与种子到 Discussions
提问——图案连续性、袜口对称、丹尼尔表现正是月度挑战评审的维度。
