# Photoreal track

Target families: Flux, SDXL photoreal checkpoints, GPT Image-style
natural-language models. Adult fashion photography / e-commerce product
photography framing. Prompts are English only — no Chinese annotations
(they are noise for English natural-language models).

## Prompt construction

Write a photographic sentence, not tags: subject (adult model, original,
no likeness) -> garment spec in plain words with denier and finish ->
fabric behaviour (how light passes through sheer nylon, skin tone visible
underneath, soft shadow at the top band, fine knit texture) -> lighting
(soft window light / studio softbox) -> lens/framing (85mm, full length).

Key phrases that carry the physics:
- "15-denier sheer nylon, skin tone softly visible through the fabric"
- "matte finish, no plastic shine" (or "subtle oil-sheen highlight along
  the shin" for glossy leg-length styles)
- "lace top band with scalloped edge, slight indentation where the band
  meets the leg" — banded thigh/over-knee styles only
- "fine, even knit texture; pattern follows the curve of the leg without
  distortion" — knit/nylon only, never for open mesh

## Semantic rules the adapter enforces

- **Pattern direction preserved**: horizontal stripes encircle the leg and
  stay level; vertical stripes run top band to toe. Never rewritten.
- **Seam position preserved**: back seam runs down the back, centred;
  side seam runs along the outer side of the leg.
- **Print is not lace**: floral print is a flat printed motif; only actual
  lace gets lace wording.
- **Texture consistency**: fishnet/mesh closes with "crisp, even netting",
  never "fine knit texture" in the same prompt.
- **Band indentation is banded-only**: pantyhose waistbands "sit flat at
  the waist"; ankle cuffs/bows "sit neatly at the ankle"; leg-warmer cuffs
  "hold gently around the calf". None of these get top-band indentation.
- **Shin highlight is leg-length-only**: a satin bow on an ankle sock gets
  "subtle satin sheen on the trim only", not a shin highlight.
- **Leg warmers are not denier-rated**: no denier phrase, and the open
  foot is phrased as "open-foot design with no toe or heel section" —
  raw spec values (e.g. `none (open foot)`) never leak into a prompt.

## Failure modes to counter

- Bare-leg look (fabric disappears): raise denier wording, add colour
  depth ("deep black, not grey"), mention texture.
- Plastic / latex look: negative `latex, vinyl, plastic shine` for matte.
- Pattern warping at knee/ankle: state pattern scale relative to leg
  ("small diamond mesh, ~8mm diamonds") and keep pose simple.
- Extra toes / shoe fusion: specify footwear or bare feet explicitly;
  reinforced-toe designs need the toe seam described.
