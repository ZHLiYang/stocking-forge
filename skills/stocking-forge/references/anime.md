# Anime track

Target families: Illustrious / NoobAI (Danbooru-tag style), NovelAI,
general anime checkpoints. Original adult character, fashion illustration.

## Prompt construction

Order: quality/style tags -> character (adult, original) -> legwear tags
from spec (type, colour, opacity, pattern, trim, material, seam, fastening,
toe/heel) -> framing (`symmetrical, full_body, simple_background`).

Rules the adapter (`scripts/build_prompt.py`) enforces:

- **Primary vs accent colour.** "navy with white top stripes" tags
  `navy_legwear, white_stripes` — the garment colour is primary, the accent
  tags only the accent. "white with black lettering" tags
  `white_legwear, black_lettering`, never `black_legwear`.
- **Stripe direction is preserved**: `horizontal_stripes` vs
  `vertical_stripes`; never rewritten.
- **Print is not lace**: `floral_print_legwear` for printed motifs,
  `floral_lace_legwear` only for actual lace.
- **Top-band squeeze is banded-only**: `skindentation,
  matching_trim_height` only for over-knee / mid-thigh lengths — never on
  ankle socks, pantyhose waistbands or leg warmers.
- **Leg warmers carry no denier/opacity tag** (knit, not denier-rated).
- Type/length consistency (no `kneehighs` + over-knee, no fishnet
  `pantyhose` at mid-thigh) is enforced by `scripts/validate_presets.py`
  before a preset can enter the library.

## Tag vocabulary: standard-style vs descriptive tags

Honesty note: this project has **not** verified every emitted tag against
the Danbooru tag vocabulary, and has not yet run the full library on
Illustrious/NoobAI/NovelAI. Tags fall into two groups:

### Widely used tag-style terms

Common in Danbooru-style training data; expected to carry weight on
tag-based models:

`masterpiece`, `best_quality`, `thighhighs`, `pantyhose`, `kneehighs`,
`socks`, `leg_warmers`, `garter_straps`, `bow`, `ribbon`, `frills`,
`lace_top`, `skindentation`, `full_body`, `simple_background`,
`striped_legwear`, `fishnet_legwear`, `black_legwear`, `white_legwear`
(and other `<colour>_legwear`), `sheer_legwear`, `opaque_legwear`,
`shiny_legwear`, `lace_legwear`, `seamed_legwear`, `bad_anatomy`, `lowres`.

### Descriptive tags (NOT verified standard Danbooru words)

These are **descriptive tags** coined by this adapter to preserve design
intent in a tag-shaped form. They are *not* claimed to be standard
Danbooru vocabulary and may be weak or inert on purely tag-trained
models. Their purpose: (1) keep the spec readable and lossless for
agents and natural-language-capable models, (2) give contributors an
exact, greppable record of what the design means, (3) be replaced by
verified standard tags as model testing lands. Do not cite them as
standard terms.

- Character/style: `anime_illustration`, `original_character`,
  `adult_woman`, `symmetrical`
- Colour/pattern accents: `white_stripes`, `black_lettering`,
  `white_polka_dots`, `red_seam`, `rose_floral_print`,
  `horizontal_stripes`, `vertical_stripes`, `gradient_legwear`,
  `multicolored_legwear`, `two-tone_legwear`, `argyle_legwear`,
  `polka_dot_legwear`, `floral_print_legwear`, `floral_lace_legwear`,
  `ribbed_legwear`, `cable_knit_legwear`, `knit_legwear`,
  `velvet_legwear`, `text_print_legwear`, `tattoo_print_legwear`,
  `heart_print_legwear`, `star_print_legwear`, `bow_print_legwear`,
  `plaid_legwear`, `checkered_legwear`
- Opacity tiers: `semi-sheer_legwear`, `semi-opaque_legwear`,
  `see-through_legwear`
- Trim/fastening/toe-heel: `lace-trimmed_legwear`, `scalloped_edge`,
  `frilled_legwear`, `stay-up_legwear`, `garter_belt`, `satin_bow`,
  `ribbed_cuff_legwear`, `back_seam`, `side_seam`, `reinforced_toe`,
  `cuban_heel`, `contrast_heel`, `ankle_socks`, `calf_socks`,
  `over-knee_legwear`, `matching_trim_height`
- Negative-side coinages: `asymmetric_trim`,
  `pattern_melting_into_skin`, `latex_shine`, `plastic_shine`,
  `extra_legs`, `fused_legs`
- Any slugified fallback tag (`<unknown_value>_legwear`) for spec values
  the mapping tables do not know yet.

`skindentation` note: used here only for adult-character fashion
illustration with a banded top edge.

## Failure modes to counter in the negative prompt

- Pattern melting into skin / pattern not wrapping: repeat pattern tag;
  avoid busy backgrounds.
- Asymmetric trim heights (banded styles): `matching_trim_height` +
  negative `asymmetric_trim`.
- Extra limbs / fused legs in leg-focused crops: keep full-body framing
  unless the user asks for a crop; negative `extra_legs, fused_legs`.
- Plastic shine on matte fabric: negative `glossy, latex_shine,
  plastic_shine` unless the spec says oil-shine finish — and glossy
  designs are never negated for their own shine.
- Opacity drift: sheer designs negate `opaque_legwear`; opaque designs
  negate `see-through_legwear`.
