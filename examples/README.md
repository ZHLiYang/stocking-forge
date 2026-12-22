# Gallery / 示例画廊

## One design, two renderings / 一个设计，两种渲染

Preset: `black-sheer-lace-thighhigh` — Black sheer lace-top thigh-highs / 黑色透肤蕾丝边过膝袜
Spec: thigh-highs, mid-thigh, 15D sheer, matte nylon, black (cool undertone),
solid, floral lace top band, no seam, sheer toe, stay-up silicone band.

| Anime / 动漫版 | Photoreal / 写真版 |
|---|---|
| ![Anime rendering of black sheer lace-top thigh-highs](black-sheer-lace-thighhigh-anime.webp) | ![Photoreal rendering of black sheer lace-top thigh-highs](black-sheer-lace-thighhigh-photo.webp) |

Provenance: generated 2026-12-22 with the Muse image-generation tool. The
generation prompt combined the adapter output below with styling description
added by hand (dark knee-length dress, black high heels, standing full-body
pose, light studio background; the anime version also got the annotation
layout visible in the image, e.g. "15 DENIER / Floral Lace Band"). So the
images are not the output of the adapter prompts alone. The tool did not
expose a specific model name or a seed, and we do not invent either — that
is why this pair is documented here rather than in the preset's `tested`
field, since `tested` entries require model + seed for reproducibility.
Original adult character/model, no real-person likeness.

来源：2026-12-22 由 Muse 图像生成工具生成。生成提示词是下方 adapter
输出加上手工造型描述（深色及膝连衣裙、黑色高跟鞋、站立全身、浅色影棚
背景；动漫版另有图中可见的标注排版）。因此图片并非仅由 adapter 提示词
生成。工具未提供具体模型名与种子，我们不编造——这也是本组图只记录在此、
不写入预设 `tested` 字段的原因（`tested` 要求模型+种子以保证可复现）。
原创成年角色/模特，无真人肖像。

### Anime prompt (adapter output)

```
POSITIVE: masterpiece, best_quality, anime_illustration, original_character, adult_woman, thighhighs, black_legwear, sheer_legwear, lace-trimmed_legwear, lace_top, stay-up_legwear, skindentation, matching_trim_height, symmetrical, full_body, simple_background
NEGATIVE: extra_legs, fused_legs, asymmetric_trim, pattern_melting_into_skin, lowres, bad_anatomy, glossy, latex_shine, plastic_shine, opaque_legwear
```

### Photo prompt (adapter output)

```
POSITIVE: Fashion photograph of an adult model wearing black, cool undertone thigh-highs (mid-thigh length); 15-denier sheer (透肤) fabric, skin tone softly visible through the nylon; matte finish, no plastic shine, colour stays deep and even; solid even colour with no mottling or patchiness; floral lace top band with a clean edge and a slight indentation where the band meets the leg; held by stay-up silicone band; sheer toe; fine, even knit texture; soft window light; 85mm lens; full-length framing; plain studio background.
NEGATIVE: warped pattern, extra toes, distorted feet, uneven colour, torn fabric, latex, vinyl, plastic shine, opaque fabric, bare-leg look
```

Reproduce the prompts yourself:

```bash
# run from the repository root
python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style anime
python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style photo
```

More pairs wanted: see the monthly challenge in [docs/community.md](../docs/community.md).
Gallery images are CC BY 4.0 (see [LICENSE-DATA.md](../LICENSE-DATA.md)).

## More pairs / 更多对照组

Five additional preset pairs, generated 2026-12-22 the same way as above
(adapter output + hand-written styling description, Muse image-generation
tool, no model name or seed exposed — documented here, not in `tested`).
Original adult characters/models, no real-person likeness.

另外五组预设对照，2026-12-22 以相同方式生成（adapter 输出+手工造型
描述，Muse 图像工具，未提供模型名与种子——记录在此，不写入 `tested`）。
原创成年角色/模特，无真人肖像。

| Preset / 预设 | Anime / 动漫版 | Photoreal / 写真版 |
|---|---|---|
| `white-opaque-ribbed-overknee`<br>White opaque ribbed over-knee / 白色不透罗纹过膝袜 | ![Anime: white opaque ribbed over-knee socks](white-opaque-ribbed-overknee-anime.webp) | ![Photoreal: white opaque ribbed over-knee socks](white-opaque-ribbed-overknee-photo.webp) |
| `diamond-fishnet-tights`<br>Medium diamond fishnet tights / 中号菱形网袜 | ![Anime: medium diamond fishnet tights](diamond-fishnet-tights-anime.webp) | ![Photoreal: medium diamond fishnet tights](diamond-fishnet-tights-photo.webp) |
| `gradient-sunset-thighhigh`<br>Sunset gradient thigh-highs / 落日渐变过膝袜 | ![Anime: sunset gradient thigh-highs](gradient-sunset-thighhigh-anime.webp) | ![Photoreal: sunset gradient thigh-highs](gradient-sunset-thighhigh-photo.webp) |
| `back-seam-cuban-heel`<br>Back-seam Cuban heel stockings / 后竖线古巴跟复古袜 | ![Anime: back-seam Cuban heel stockings](back-seam-cuban-heel-anime.webp) | ![Photoreal: back-seam Cuban heel stockings](back-seam-cuban-heel-photo.webp) |
| `argyle-knee-socks`<br>Argyle knee socks / 菱格纹中筒袜 | ![Anime: argyle knee socks](argyle-knee-socks-anime.webp) | ![Photoreal: argyle knee socks](argyle-knee-socks-photo.webp) |
