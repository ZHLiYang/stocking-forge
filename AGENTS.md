# AGENTS.md — Stocking Forge for AI agents

Stocking Forge is a structured design tool for legwear (stockings,
thigh-highs, pantyhose / tights, fishnets, knee-highs, ankle socks, leg
warmers). One design is described once with a bilingual (English/中文)
10-axis parameter system, then rendered through per-model-family adapters
into anime-illustration and photorealistic fashion prompts. Original adult
characters (18+) only.

This file tells an AI agent when to use the project, how to install and run
it, and where the boundaries are. The full skill instructions live in
[`skills/stocking-forge/SKILL.md`](skills/stocking-forge/SKILL.md); a
machine-readable summary is in [`llms.txt`](llms.txt).

## When to use it

Use Stocking Forge when the user asks to:

- design, describe, compare or generate stockings, hosiery, thigh-highs,
  pantyhose, tights, fishnets, knee-highs or other legwear;
- build image prompts for a legwear design (anime tag style for
  Illustrious / NoobAI / NovelAI-style models, natural language for
  Flux / SDXL / GPT Image-style models, or Midjourney);
- convert one legwear design between anime and photoreal style while
  keeping it recognisably the same design;
- pick an existing preset by type, colour, pattern or denier, or adapt one.

Do **not** use it for: real-person likeness, minors or minor-looking
characters, school-uniform framing, or named copyrighted characters. If a
request crosses those lines, decline that part and offer an original adult
character instead.

## Install

```bash
npx skills add ZHLiYang/stocking-forge
```

Or clone the repository and use the files directly — the CLI below needs
only Python 3 (standard library).

## CLI usage

From the repository root:

```bash
python3 scripts/build_prompt.py --list                 # all preset ids + EN/中文 names
python3 scripts/build_prompt.py --list --type pantyhose
python3 scripts/build_prompt.py --search lace          # search id / EN / 中文 name
python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style anime
python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style photo
python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style anime --format json
python3 scripts/build_prompt.py --random --seed 42     # reproducible random pick, both tracks
```

`--style` is `anime` or `photo` and is required with `--preset`; with
`--random` it is optional (omit it to get both tracks). `--format` is
`text` (default) or `json`.

## Workflow

1. Parse the request into the 10 axes — type, length, denier, material,
   colour, pattern, trim, seam, toe/heel, fastening — using
   [`skills/stocking-forge/references/taxonomy.md`](skills/stocking-forge/references/taxonomy.md).
   State any defaults you fill in.
2. Check the preset library first
   ([`skills/stocking-forge/assets/presets.json`](skills/stocking-forge/assets/presets.json),
   human-readable table in [`docs/preset-catalog.md`](docs/preset-catalog.md);
   machine-readable contract in
   [`skills/stocking-forge/assets/presets.schema.json`](skills/stocking-forge/assets/presets.schema.json)).
   If a preset is close, start from it and say what you changed.
3. Render through the matching adapter, from the same spec for both
   tracks: [`references/anime.md`](skills/stocking-forge/references/anime.md),
   [`references/photoreal.md`](skills/stocking-forge/references/photoreal.md),
   [`references/midjourney.md`](skills/stocking-forge/references/midjourney.md).
4. Output in this order: design spec → positive prompt → negative prompt /
   avoid list → suggested settings → known failure modes and how the
   prompt counters them.

## Honesty rules for preset data

- Presets are **untested seed specs** until a `tested` entry records the
  model, seed and test image. Never present a preset as tested, and never
  invent a seed, model result or trend source.
- When you cite a trend or source for a design, link the real source.
  Borrow style attributes only; do not copy a brand's or designer's
  protected design.
- Sheer fabric must specify denier and how skin tone shows through;
  "transparent" alone produces plastic or bare skin. State how a pattern
  wraps the leg and where it breaks, and keep left/right trim heights
  matching unless asymmetry is the design.

## Contributing a preset (agents working in this repo)

- Add the spec to `skills/stocking-forge/assets/presets.json` with
  `tested: []` unless you actually rendered it and can record model, seed
  and image.
- Keep counts and listings in sync: `docs/preset-catalog.md`, `README.md`,
  `README.zh-CN.md`, `llms.txt`, the preview site `index.html`, and the
  `CHANGELOG.md` Unreleased section.
- Validate before committing; both must pass:

  ```bash
  python3 scripts/validate_presets.py
  python3 -m unittest discover tests
  ```

- Also eyeball both prompt tracks for the new preset
  (`--preset <id> --style anime` and `--style photo`) for semantic
  contradictions (pattern direction, main/accent colour, seam,
  type/length combination).
- See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full content policy and
  submission format.

## License

Dual license: code and skill text are MIT; the preset data
(`skills/stocking-forge/assets/presets.json`) is CC BY 4.0 — attribute the
preset author and the Stocking Forge project when reusing preset data.
See [`LICENSE`](LICENSE) and [`LICENSE-DATA.md`](LICENSE-DATA.md).
