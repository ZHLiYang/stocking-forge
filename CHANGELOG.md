# Changelog

## Unreleased

- Preview site Trend Timeline / 趋势时间线: a bilingual `#timeline`
  section on the preview page showing how the preset library
  accumulated — every preset's entry date and the external trend
  sources recorded when it was integrated, newest first, grouped by
  date, with angle-category filters (fashion media / e-commerce /
  AI-art community / cosplay-VTuber / seasonal / launch seed) and
  per-entry `?preset=<id>` links. Data is parsed from the project
  trend log at build time (dates, angle categories and source URLs
  only); launch-day seed presets have no separately recorded source
  link and are labelled as such, never given an invented source.
- AI discoverability: `skills/stocking-forge/assets/presets.schema.json`,
  a JSON Schema (draft 2020-12) for `presets.json` — required fields, the
  10 taxonomy axes with descriptions, type/length enums and physically
  consistent pairings, and the `tested` entry shape (empty = untested).
  `scripts/validate_presets.py` now verifies the schema stays in sync
  with its own rules; linked from `llms.txt`, `AGENTS.md` and both READMEs.

- Preview site Taxonomy Standard / 参数标准页: a bilingual
  `#taxonomy` section on the preview page visualising the 10-axis
  parameter system from `skills/stocking-forge/references/taxonomy.md` —
  per-axis cards (EN/中文 meaning, example values) with the current
  library's real value distribution counted from `presets.json` at build
  time (clicking a value filters the preset list by that axis), a denier
  visual guide (5D/15D/30D/60D/110D+ opacity tiers, schematic), the
  16-colour EN/中文 glossary with schematic swatches (click to filter by
  colour keyword), pattern swatches, and a copyable CC BY 4.0 citation
  with links to `taxonomy.md` / `SKILL.md`.
- Preview site Tested Wall / 实测墙: data-driven wall section on the
  preview page, sourced from the new `docs/tested-wall.json` (schema and
  maintenance flow documented in its `_about` field and
  `docs/community.md`). Initial entries are the six official example
  pairs (12 images), badged as official examples with model/seed honestly
  marked unknown (not exposed by the generation tool, not copied into
  presets' `tested` fields); community submissions are shown as being
  collected (none yet, none fabricated), with anime/photoreal filtering,
  per-entry preset links (`?preset=<id>`), and submission links to
  Discussion #1 and good-first-issues #2-#4 (real model + seed required,
  CC BY 4.0, permanent credit).
- Preview site challenge entry point / 挑战投稿入口: a bilingual
  Challenge #1 section ("One design, two renderings") on the preview page —
  three-step how-to, rules from `docs/community.md` (original adult
  characters 18+, no copyrighted characters or real-person likeness,
  CC BY 4.0, winning presets merged with permanent credit), direct link
  to Discussion #1, plus good-first-issues and CONTRIBUTING links. An
  entry-template helper follows the selected preset (or custom spec) and
  generates paste-ready entry text with the preset id / spec JSON, both
  anime and photoreal prompts, and honest model/seed/credit placeholders
  to fill with real values.
- Preview site "Preset of the Day / 每日一款": a daily rotating pick at
  the top of the preview page, chosen deterministically from the visitor's
  local date (FNV-1a hash of the date modulo the preset count — same preset
  for everyone that day, changes automatically at midnight, no daily
  redeploy). Shows the SVG schematic preview, key spec parameters, the
  recorded trend-source links and date for that preset where available
  (honest fallback text where none was recorded), an "open this preset"
  button (`?preset=<id>`), and one-click anime/photoreal prompt copy.
  Labelled as a rotating recommendation, not a sales ranking.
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
- AI discoverability: root `AGENTS.md` (when to use the project, install,
  verified CLI usage, workflow, honesty rules for untested preset data,
  contributing checklist and content boundaries) for AI agents working
  with or in the repository; linked from `llms.txt`.
- AI discoverability: root `llms.txt` (one-line summary, install command,
  CLI examples, key-file links, use / do-not-use boundaries) so AI
  assistants and search engines can find and correctly use the project.
- Gallery expanded to six anime+photoreal example pairs; README badges and
  one-command install (`npx skills add ZHLiYang/stocking-forge`).
- Preset library grown 30 → 83 specs (latest:
  `baby-blue-opaque-matte-thighhighs`, from 2026 anime/cosplay legwear
  guides naming solid pastel baby blue among the versatile kawaii
  thigh-high colours, with 80D+ opaque as the durable cosplay choice;
  previous: `mustard-opaque-matte-pantyhose`, `white-floral-lace-pantyhose`, `dark-teal-opaque-matte-pantyhose`, `cobalt-blue-floral-lace-pantyhose`, `white-micro-polka-dot-opaque-pantyhose`, `tomato-red-sheer-matte-pantyhose`, `seafoam-green-opaque-matte-pantyhose`, `nude-sheer-matte-knee-highs`, `icy-blue-opaque-matte-pantyhose`, `plum-opaque-matte-pantyhose`, `black-sheer-matte-knee-highs`, `white-satin-bow-thighhighs`,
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
