---
name: stocking-forge
description: Design and generate legwear (stockings, thigh-highs, pantyhose, fishnets, socks) in anime illustration or photorealistic fashion style. Use when the user asks to create, design, describe or generate stockings/hosiery, convert a legwear design between anime and photo style, or build prompts for legwear for Illustrious/NoobAI/NovelAI/Flux/SDXL/GPT Image.
license: MIT
metadata:
  version: "0.1.0"
---

# Stocking Forge

Turn a legwear idea into (1) a structured design spec and (2) model-ready
prompts. Always work through the spec first — never jump straight to a
free-form prompt, because the spec is what makes the design reusable across
models and styles.

## Workflow

1. **Parse the request into the taxonomy** (`references/taxonomy.md`):
   type, length, denier/opacity, material/finish, colour, pattern, trim,
   seam, toe/heel, fastening (garter, silicone band, none).
   Fill sensible defaults for anything unspecified and state them.
2. **Check the library first.** If `assets/presets.json` has a close preset,
   start from it and say what you changed.
3. **Pick the rendering track:**
   - Anime -> follow `references/anime.md` (tag order, shading, lineart).
   - Photoreal -> follow `references/photoreal.md` (fabric physics, light,
     skin showing through sheer fabric).
   - Midjourney -> follow `references/midjourney.md` (natural-language
     scene prompt plus `--` parameters, denier as appearance words).
   - If the user wants both, produce both from the *same* spec so the design
     is recognisably identical.
4. **Output, in this order:**
   - Design spec (compact table or JSON)
   - Positive prompt (model-appropriate syntax)
   - Negative prompt / avoid list
   - Suggested settings (aspect ratio, sampler family, seed note)
   - Known failure modes for this design and how the prompt counters them
5. **If an image tool is available**, generate from the prompt. Keep the
   character an original adult (18+), fashion/costume-design framing.

## Hard rules

- Original adult characters only. No minors, no minor-looking characters,
  no school-uniform framing, no real-person likeness without consent,
  no named copyrighted characters.
- Pattern continuity matters: state how a pattern wraps the leg and where
  it breaks (seam line, top band). Models fail here first.
- Sheer fabric must specify denier and skin-tone interaction; "transparent"
  alone produces plastic or bare skin.
- Left/right symmetry: state matching trim height unless asymmetry is the
  design.

## Example

User: "Design black sheer thigh-highs with a lace top, both anime and photo
versions."

Agent reply (condensed):

- **Spec:** thigh-highs, mid-thigh, 15D sheer, matte nylon, black (cool
  undertone), solid, floral lace top band, no seam, sheer toe, stay-up
  silicone band. (Matches library preset `black-sheer-lace-thighhigh`;
  defaults stated: matte finish, no seam.)
- **Anime prompt:** `masterpiece, best_quality, anime_illustration,
  original_character, adult_woman, thighhighs, black_legwear,
  sheer_legwear, lace-trimmed_legwear, lace_top, stay-up_legwear,
  skindentation, matching_trim_height, symmetrical, full_body,
  simple_background`
  Negative: `extra_legs, fused_legs, asymmetric_trim,
  pattern_melting_into_skin, glossy, latex_shine, plastic_shine,
  opaque_legwear`
- **Photo prompt:** "Fashion photograph of an adult model wearing black
  thigh-highs (mid-thigh length); 15-denier sheer fabric, skin tone softly
  visible through the nylon; matte finish, no plastic shine; floral lace
  top band with a slight indentation where the band meets the leg; sheer
  toe; soft window light; 85mm lens; full-length framing."
  Avoid: warped pattern, extra toes, latex/plastic shine, bare-leg look.
- **Settings:** portrait aspect (e.g. 3:4 or taller), full-body framing so
  trim symmetry can be checked; record model + seed with any rendering you
  keep.
- **Failure modes to watch:** lace band melting into skin (repeat the lace
  tags / describe the band edge), sheer fabric disappearing into a bare-leg
  look (state denier + skin-tone interaction), asymmetric trim heights
  (state matching height explicitly).

## License note

Dual license: this skill text (and the references) is MIT; the bundled
preset data (`assets/presets.json`) is CC BY 4.0 — attribute the preset
author and the Stocking Forge project when reusing preset data. See
`LICENSE-DATA.md` in the repository root.
