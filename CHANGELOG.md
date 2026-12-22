# Changelog

## Unreleased

- Preview site share cards: shareable URLs (`?preset=<id>` for presets,
  `?custom=type=…;length=…;…` with all 10 axes for custom specs, restored
  on open), copy-share-link button, canvas PNG share-card export
  (1200×630 and 1080×1080, schematic preview labelled as such), and
  Open Graph / Twitter card meta.
- Live preview site (GitHub Pages): root `index.html` single-file static
  page at https://zhliyang.github.io/stocking-forge/ — preset browser
  (search + type/colour/pattern filters), SVG schematic preview by spec
  (length/colour/denier opacity/pattern/trim/seam; labelled schematic,
  not an AI render), 10-axis customization with live anime + photoreal
  prompt copy (JS adapter verified identical to `scripts/build_prompt.py`
  on all embedded presets), gallery of the six example pairs, zh/en UI.
- AI discoverability: root `llms.txt` (one-line summary, install command,
  CLI examples, key-file links, use / do-not-use boundaries) so AI
  assistants and search engines can find and correctly use the project.
- Gallery expanded to six anime+photoreal example pairs; README badges and
  one-command install (`npx skills add ZHLiYang/stocking-forge`).
- Preset library grown 30 → 71 specs (latest:
  `white-satin-bow-thighhighs`, from December 2026 e-commerce best-seller
  coverage of white satin-bow opaque thigh-highs; previous:
  `lavender-sheer-matte-pantyhose`, `black-white-checkered-thighhighs`,
  `chocolate-sheer-matte-pantyhose`,
  `cream-ribbed-knee-socks`,
  `blue-white-striped-thighhighs`, `grey-sheer-matte-pantyhose`, `black-white-striped-thighhighs`, `black-opaque-matte-thighhighs`, `burgundy-opaque-matte-pantyhose`,
  `black-sheer-matte-pantyhose`,
  `black-opaque-matte-pantyhose`, `mustard-sheer-matte-pantyhose`,
  `white-opaque-matte-thighhighs`,
  `cream-opaque-matte-pantyhose`, `chocolate-mini-bow-sheer-pantyhose`,
  `pink-white-striped-thighhighs`,
  `black-tonal-star-sheer-pantyhose`,
  `navy-plaid-matte-thighhighs`,
  `black-mini-heart-sheer-pantyhose`,
  `forest-green-opaque-matte-pantyhose`,
  `violet-opaque-matte-thighhighs`,
  `charcoal-argyle-pantyhose`,
  `burgundy-floral-lace-pantyhose`,
  `charcoal-cable-knit-pantyhose`,
  `black-small-mesh-fishnet-knee-highs`,
  `cobalt-opaque-matte-pantyhose`,
  `olive-sheer-matte-pantyhose`, `lavender-opaque-matte-thighhighs`,
  `chocolate-brown-opaque-matte-pantyhose`,
  `plum-sheer-matte-pantyhose`; untested, `tested: []`).
- CLI: `--random` (seedable), `--search`, `--list --type`.
- Docs: denier visual guide, colour glossary, Midjourney adapter notes,
  beginner FAQ.

## v0.1.0 — 2026-12-22

First public release.

- Agent Skill (`skills/stocking-forge/SKILL.md`) for legwear design:
  one structured spec, anime and photoreal prompt tracks.
- Taxonomy: 10-axis legwear parameter system (EN/中文).
- 30 structured preset specs (seed library; `tested` entries pending
  community testing with model + seed + image).
- Cross-model prompt adapter CLI with validation and tests.
- One example pair (anime + photoreal) for
  `black-sheer-lace-thighhigh`, with prompts and provenance.
- Community: preset submission form, monthly challenge, contribution
  and content policy (original adult characters only).
- Dual license: MIT for code/skill text, CC BY 4.0 for preset data
  and gallery images.
