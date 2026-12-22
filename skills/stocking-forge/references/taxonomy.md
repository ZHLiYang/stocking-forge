# Legwear taxonomy / 丝袜参数体系

The shared parameter system. Every preset and every prompt is an instance of
this schema. Terms are bilingual EN / 中文; a few anime-community terms are
noted where relevant (there is no Japanese term column yet — contributions
welcome).

## Axes

| Axis | Values (examples) | 中文 |
|---|---|---|
| type | pantyhose, thigh-highs, knee-highs, ankle socks, fishnet tights, garter stockings, leg warmers | 连裤袜 / 过膝袜 / 中筒袜 / 短袜 / 网袜 / 吊带袜 / 袜套 |
| length | ankle, calf, below-knee, over-knee, mid-thigh, full-leg | 脚踝 / 小腿 / 膝下 / 过膝 / 大腿中部 / 全腿 |
| denier / opacity | 5D ultra-sheer, 15D sheer, 30D semi-sheer, 60D semi-opaque, 110D+ opaque | 极透 / 透肤 / 半透 / 半哑光 / 不透 |
| material / finish | matte nylon, glossy/oil-shine, velvet, cotton, lace, mesh, ribbed knit, satin | 哑光 / 油亮 / 天鹅绒 / 棉 / 蕾丝 / 网眼 / 罗纹针织 / 缎面 |
| colour | base colour + undertone (warm/cool), gradient, two-tone | 主色+冷暖、渐变、双色 |
| pattern | solid, vertical stripe, polka dot, floral lace, diamond fishnet (small/medium/large), argyle, plaid, checkered, tattoo-print, lettering | 纯色 / 竖条 / 波点 / 花卉蕾丝 / 菱形网 / 菱格 / 格纹 / 棋盘格 / 印花 / 字母 |
| trim / top band | plain band, lace top, scalloped edge, ribbon bow, frill, silicone stay-up band | 平口 / 蕾丝边 / 花边 / 蝴蝶结 / 荷叶边 / 硅胶防滑带 |
| seam | none, back seam, side seam | 无缝 / 后竖线 / 侧线 |
| toe / heel | sheer toe, reinforced toe, Cuban heel, contrast heel | 透趾 / 加固趾 / 古巴跟 / 撞色跟 |
| fastening | stay-up, garter belt, garter straps, none | 自立防滑 / 吊带腰封 / 吊带夹 / 无 |
| fit notes | slight squeeze at top band, wrinkles at ankle/knee, smooth | 袜口微勒、脚踝/膝弯褶皱、平整 |

## Preset schema (JSON)

```json
{
  "id": "black-sheer-lace-thighhigh",
  "name_en": "Black sheer lace-top thigh-highs",
  "name_zh": "黑色透肤蕾丝边过膝袜",
  "author": "github-username",
  "spec": {
    "type": "thigh-highs", "length": "mid-thigh", "denier": 15,
    "material": "matte nylon", "colour": "black, cool undertone",
    "pattern": "solid", "trim": "floral lace top band",
    "seam": "none", "toe_heel": "sheer toe", "fastening": "stay-up silicone band"
  },
  "tested": [
    {"track": "anime", "model": "Illustrious", "seed": 0, "image": "examples/..."},
    {"track": "photo", "model": "Flux", "seed": 0, "image": "examples/..."}
  ]
}
```

A newly contributed preset is only merged when it has at least one tested
rendering with model + seed recorded. Untested prompt ideas go in
Discussions, not the library — this is the quality bar that makes the
library worth citing.

**Seed-spec exception (v0.1):** the 30 presets shipped with v0.1 are seed
specs authored by the maintainer before the library opened; their `tested`
arrays are empty and they are explicitly marked untested in
`docs/preset-catalog.md`. This exception applies only to those 30 seed
specs, not to new contributions. Filling in a seed spec's first tested
rendering (model + seed + image) is a welcome contribution.

## Denier visual guide / 丹尼尔数视觉对照表

What each denier tier actually looks like when rendered. Denier is a yarn
weight, so the same number reads slightly differently in anime shading
vs photoreal fabric; use this table to pick the tier that matches the
intended look, then state the number in the spec.

丹尼尔数是纱线粗细，同一数值在动漫上色与写真面料中的观感略有不同。
先用此表选定想要的效果档位，再把数值写进规格。

| Denier | Tier / 档位 | Anime rendering / 动漫渲染 | Photoreal rendering / 写真渲染 |
|---|---|---|---|
| 5D | ultra-sheer / 极透 | Almost bare skin with a faint colour wash; only the top band and toe read as garment. Skin shading shows through nearly unchanged. / 几乎是裸肤加一层淡淡色罩，只有袜口和袜头能看出是袜子，皮肤阴影基本原样透出。 | Barely-there film; skin tone, pores and leg contour fully visible, colour appears only as a slight tint and a soft sheen at grazing angles. Easy to lose entirely (bare-leg look). / 近乎无形的薄膜，肤色与腿部轮廓完全可见，颜色只剩淡淡色调与侧光微光泽；最容易「消失」成裸腿感。 |
| 15D | sheer / 透肤 | Clear colour layer over skin; leg shading still visible through the fabric, highlights sit on the fabric surface. The classic sheer-stocking look. / 皮肤上有一层明确的颜色，腿部阴影仍透得出来，高光落在面料表面，是经典透肤袜观感。 | Skin tone softly visible through the nylon; colour reads true but muted by skin underneath; fine knit texture visible in close-ups. / 肤色柔和地透过尼龙，颜色真实但被底下肤色调淡，近景可见细腻针织纹理。 |
| 30D | semi-sheer / 半透 | Colour dominates, skin only hints through at curves and stretched areas (knee, calf). Pattern prints read clearly. / 颜色占主导，只有膝盖、小腿等拉伸处隐约透肤；印花图案清晰可读。 | Mostly covered look with a hint of skin at curves; colour depth close to the garment colour; pattern scale stays readable. / 大体遮盖，仅曲线处透一点肤色；颜色深度接近袜子本色，图案比例清晰。 |
| 60D | semi-opaque / 半哑光 | Near-solid colour block; skin no longer shows, but fabric still shades like a thin layer (soft gradients, slight sheen if glossy finish). / 接近纯色色块，不再透肤，但仍像薄层一样有柔和渐变阴影（油亮面料带微光泽）。 | Solid coverage with fabric texture; no skin visible except under strong backlight; matte finishes read flat and even. / 完全遮盖并带面料纹理，除强逆光外不见肤色；哑光面料平整均匀。 |
| 110D+ | opaque / 不透 | Flat solid colour, reads like knitwear or leggings; ribbing/knit texture carries the detail instead of transparency. / 平整纯色，观感像针织衣物或打底裤，细节靠罗纹/针织纹理而非透明度。 | Fully opaque, often cotton/ribbed knit; even colour, visible knit structure, no sheen unless the finish says so. / 完全不透，多为棉质/罗纹针织，颜色均匀、针织结构可见，除非规格注明否则无光泽。 |

Notes / 说明:

- Anime: opacity is carried by tags (`sheer_legwear` /
  `semi-sheer_legwear` / `semi-opaque_legwear` / `opaque_legwear`; the
  semi tiers are descriptive tags, see `anime.md`) plus shading — there
  is no numeric denier input on tag models, so pick the nearest tier.
  动漫轨靠标签加阴影表达透明度（semi 两档为描述性标签，见
  `anime.md`），标签模型没有数值输入，选最接近的档位即可。
- Photoreal: state the number and the skin interaction together
  ("15-denier sheer nylon, skin tone softly visible through the
  fabric"); the number alone or "transparent" alone drifts (see
  `photoreal.md`). 写真轨要把数值与透肤关系一起写，只写数值或只写
  「透明」都会跑偏（见 `photoreal.md`）。
- Knit leg warmers and heavy cotton socks are not denier-rated; describe
  knit weight instead. 针织袜套与厚棉袜不用丹尼尔数，改述针织厚薄。

## Colour-name glossary / 常用色名中英对照

Legwear colour names as used in preset specs. Always pair the colour
with an undertone (warm/cool) in the spec — the same name renders
differently across models without it.

预设规格中使用的丝袜色名。规格里务必给颜色标注冷暖（warm/cool），
否则同一色名在不同模型上观感差异很大。

| English | 中文 | Notes / 说明 |
|---|---|---|
| nude (light / medium / deep) | 肤色（浅 / 中 / 深） | Match to the model's skin tone; state the shade tier, never just "nude". / 须与模特肤色匹配并注明深浅档位，不要只写「肤色」。 |
| beige | 米色 | Warmer and more yellow than nude. / 比肤色更暖、更偏黄。 |
| ivory | 象牙白 | Warm off-white; not pure white. / 暖调米白，不是纯白。 |
| white | 白色 | Pure/cool white; opaque tiers read bright, sheer tiers grey out. / 纯白偏冷；不透档很亮，透肤档会发灰。 |
| black (cool / warm undertone) | 黑色（冷调 / 暖调） | Cool black reads blue-black; warm black reads brown-black. / 冷调偏蓝黑，暖调偏棕黑。 |
| charcoal grey | 炭灰 | Dark neutral grey, softer than black. / 深中性灰，比黑色柔和。 |
| coffee | 咖啡色 | Warm mid-brown, common sheer-pantyhose shade. / 暖调中棕，透肤连裤袜常见色。 |
| burgundy | 酒红色 | Deep red with purple undertone. / 深红带紫调。 |
| wine red | 葡萄酒红 | Close to burgundy, slightly brighter/redder. / 与酒红接近，略亮、略偏红。 |
| navy | 藏青色 | Deep blue, near-black in low light. / 深蓝，弱光下接近黑色。 |
| emerald | 翡翠绿 | Saturated jewel green, cool undertone. / 饱和宝石绿，冷调。 |
| mustard | 芥末黄 | Muted warm yellow, retro knit staple. / 低饱和暖黄，复古针织常用。 |
| blush pink | 腮红粉 | Pale warm pink. / 浅暖粉。 |
| pastel pink | 粉彩粉 | Pale cool pink. / 浅冷粉。 |
| cream | 奶油色 | Warm pale yellow-white, knitwear staple. / 暖调浅黄白，针织常用。 |
| gradient (colour A to colour B) | 渐变（A 色到 B 色） | State both endpoints and direction (top to ankle). / 注明两端颜色与方向（袜口到脚踝）。 |
