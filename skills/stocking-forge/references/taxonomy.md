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
| pattern | solid, vertical stripe, polka dot, floral lace, diamond fishnet (small/medium/large), argyle, tattoo-print, lettering | 纯色 / 竖条 / 波点 / 花卉蕾丝 / 菱形网 / 菱格 / 印花 / 字母 |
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
