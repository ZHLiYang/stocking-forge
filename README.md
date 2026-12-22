English | [简体中文](README.zh-CN.md)

# Stocking Forge

[![CI](https://github.com/ZHLiYang/stocking-forge/actions/workflows/ci.yml/badge.svg)](https://github.com/ZHLiYang/stocking-forge/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA.md)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-purple.svg)](skills/stocking-forge/SKILL.md)

**▶ Live preview / 在线预览: https://zhliyang.github.io/stocking-forge/** — browse all presets, preview length/colour/denier/pattern, copy anime + photoreal prompts.

> A structured Agent Skill for designing and generating legwear — anime illustration and photorealistic fashion photography — from one shared parameter system.

**One design, two renderings.** Describe a stocking once (type, length, denier, material, pattern, trim, colour), and Stocking Forge translates it into model-ready prompts for anime models (Illustrious / NoobAI / NovelAI-style tags) and photoreal models (Flux / SDXL / GPT Image-style natural language).

This is a fashion / costume-design tool for illustrators, character designers, cosplayers, VTuber artists and legwear e-commerce. All example characters are original adults (18+).


| Preset | Anime | Photoreal |
|---|---|---|
| `black-sheer-lace-thighhigh`<br>Black sheer lace-top thigh-highs | ![Anime: Black sheer lace-top thigh-highs](examples/black-sheer-lace-thighhigh-anime.webp) | ![Photoreal: Black sheer lace-top thigh-highs](examples/black-sheer-lace-thighhigh-photo.webp) |
| `white-opaque-ribbed-overknee`<br>White opaque ribbed over-knee | ![Anime: White opaque ribbed over-knee](examples/white-opaque-ribbed-overknee-anime.webp) | ![Photoreal: White opaque ribbed over-knee](examples/white-opaque-ribbed-overknee-photo.webp) |
| `diamond-fishnet-tights`<br>Medium diamond fishnet tights | ![Anime: Medium diamond fishnet tights](examples/diamond-fishnet-tights-anime.webp) | ![Photoreal: Medium diamond fishnet tights](examples/diamond-fishnet-tights-photo.webp) |
| `gradient-sunset-thighhigh`<br>Sunset gradient thigh-highs | ![Anime: Sunset gradient thigh-highs](examples/gradient-sunset-thighhigh-anime.webp) | ![Photoreal: Sunset gradient thigh-highs](examples/gradient-sunset-thighhigh-photo.webp) |
| `back-seam-cuban-heel`<br>Back-seam Cuban heel stockings | ![Anime: Back-seam Cuban heel stockings](examples/back-seam-cuban-heel-anime.webp) | ![Photoreal: Back-seam Cuban heel stockings](examples/back-seam-cuban-heel-photo.webp) |
| `argyle-knee-socks`<br>Argyle knee socks | ![Anime: Argyle knee socks](examples/argyle-knee-socks-anime.webp) | ![Photoreal: Argyle knee socks](examples/argyle-knee-socks-photo.webp) |

*Same preset (`black-sheer-lace-thighhigh`), two tracks. Spec, prompts and provenance: [examples/](examples/README.md).*

## Why not just a prompt list?

Prompt lists are copied in a day. This project is built on four assets that compound:

1. **A taxonomy** — a bilingual (EN/中文) parameter system for legwear, with a few anime-community terms noted where relevant. See `skills/stocking-forge/references/taxonomy.md`.
2. **Cross-model adapters** — the same preset translated per model family (tag style for anime, natural language for photoreal), including negative prompts and known failure modes. Adapter rules are still being validated against real models; see Status below.
3. **A preset seed library** — 80 structured preset specs (catalog: [docs/preset-catalog.md](docs/preset-catalog.md)); a preset only earns a `tested` entry with model, seed and test image recorded, reviewed against a quality rubric.
4. **A contributor flywheel (roadmap)** — presets can already be submitted through a web form (no Git needed) with permanent author credit; monthly theme challenges are planned, see [docs/community.md](docs/community.md).

## Quick start

One command (skills CLI, works with Claude Code / Cursor / Codex / Copilot and 70+ agents):

```bash
npx skills add ZHLiYang/stocking-forge
```

Or manually: clone this repository, then copy the skill into your agent's
skills directory (adjust the destination to your agent, e.g. `~/.agents/skills/`):

```bash
git clone https://github.com/ZHLiYang/stocking-forge.git
cp -r stocking-forge/skills/stocking-forge ~/.agents/skills/
```

Then ask your agent: *"Use stocking-forge to design black sheer thigh-highs with a lace top, anime style"* — or run the prompt builder directly from the
repository root (the script lives in the repo, not inside the copied skill
folder):

```bash
cd stocking-forge
python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style anime
python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style photo
```

## Repository layout

```
skills/stocking-forge/
  SKILL.md                  # agent instructions (Agent Skills open standard)
  references/taxonomy.md    # the parameter system — the core asset
  references/anime.md       # anime rendering rules + failure modes
  references/photoreal.md   # photoreal rendering rules + failure modes
  assets/presets.json       # preset seed library (structured data)
  assets/presets.schema.json # JSON Schema for presets.json (10-axis contract)
scripts/build_prompt.py     # deterministic preset -> prompt translator
examples/                   # example renderings with spec, prompts, provenance
docs/preset-catalog.md      # catalog of the 80 seed preset specs
docs/community.md           # monthly challenge + how to take part
tests/                      # adapter tests (python3 -m unittest discover -s tests)
```

## Status (v0.1)

Honest state of the project:

- **Have:** the parameter taxonomy, cross-model adapters (anime + photoreal),
  80 structured preset specs, and six example pairs (anime + photoreal,
  generated without an available seed — provenance in
  [examples/](examples/README.md)).
- **Not yet:** the 80 seed specs are **untested** (`tested` is empty until a
  rendering with model + seed is recorded); adapter output has not yet been
  validated end-to-end on Illustrious/NoobAI/NovelAI/Flux/SDXL.
- **Roadmap:** fill in tested entries preset by preset, grow the gallery,
  start the monthly challenge ([docs/community.md](docs/community.md)).

## Contributing

You do not need to code. Submit a preset through the **Preset submission** issue form, join a monthly theme challenge, or improve a translation. See `CONTRIBUTING.md`. Every merged preset keeps its author's name in the library and the gallery.

## Content policy

Original adult characters only (18+). No minors or minor-looking characters, no school-uniform framing, no real-person likeness without consent, no copyrighted characters in the official library. Fashion and costume design framing; no explicit content. See `CONTRIBUTING.md`.

## License

Code and skill text: [MIT](LICENSE). Preset data and gallery images: [CC BY 4.0](LICENSE-DATA.md) — attribution keeps contributors credited wherever presets travel.
