#!/usr/bin/env python3
"""Validate the preset library schema.

Checks (all problems are collected and printed, exit code 1 if any):
  * file exists, parses as JSON, top level is a non-empty list
  * every preset has id / name_en / name_zh / author / spec / tested
  * id is unique kebab-case
  * spec carries all ten taxonomy axes
  * denier is a positive integer; other axes are non-empty strings
  * type/length combination is physically consistent (e.g. fishnet tights
    cannot be mid-thigh, knee-highs cannot be over-knee)
  * tested is a list; entries (when present) record track/model/seed/image
    and the image path must exist on disk (resolved against the repo root)
    -- an empty tested list is expected for untested presets, never an error
  * assets/presets.schema.json (the published JSON Schema for AI tools and
    editors) stays in sync with the rules above: required fields, the ten
    axes, type/length enums and pairings, and tested-entry fields

Usage:
    python3 scripts/validate_presets.py [path/to/presets.json]
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_PATH = ROOT / "skills/stocking-forge/assets/presets.json"
SCHEMA_PATH = ROOT / "skills/stocking-forge/assets/presets.schema.json"

REQUIRED_FIELDS = ("id", "name_en", "name_zh", "author", "spec", "tested")
SPEC_AXES = ("type", "length", "denier", "material", "colour",
             "pattern", "trim", "seam", "toe_heel", "fastening")
KEBAB_CASE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TESTED_FIELDS = ("track", "model", "seed", "image")

# Physically consistent type -> allowed lengths. A preset outside this map
# describes a garment that cannot exist as named (Wave 3 review blockers:
# "fishnet tights" at mid-thigh, "knee-highs" over the knee).
TYPE_LENGTHS = {
    "pantyhose": {"full-leg"},
    "fishnet tights": {"full-leg"},
    "tights": {"full-leg"},
    "thigh-highs": {"over-knee", "mid-thigh"},
    "garter stockings": {"over-knee", "mid-thigh"},
    "fishnet stockings": {"over-knee", "mid-thigh"},
    "stockings": {"over-knee", "mid-thigh"},
    "knee-highs": {"below-knee", "calf"},
    "ankle socks": {"ankle"},
    "socks": {"ankle", "calf", "below-knee"},
    "leg warmers": {"calf", "below-knee"},
}


def _image_exists(image, root):
    path = pathlib.Path(image)
    if path.is_absolute():
        return path.exists()
    # Tested images are recorded repo-relative (e.g. examples/foo.webp);
    # also accept paths relative to the preset library location.
    return ((root / path).exists()
            or (root / "skills/stocking-forge/assets" / path).exists())


def validate(data, root=ROOT):
    """Return a list of human-readable problems; empty means valid."""
    errors = []
    if not isinstance(data, list):
        return ["top level must be a JSON list of presets"]
    if not data:
        return ["preset list is empty"]

    seen_ids = {}
    for index, preset in enumerate(data):
        where = f"preset[{index}]"
        if not isinstance(preset, dict):
            errors.append(f"{where}: must be an object")
            continue
        if isinstance(preset.get("id"), str):
            where = f"preset '{preset['id']}'"

        for field in REQUIRED_FIELDS:
            if field not in preset:
                errors.append(f"{where}: missing required field '{field}'")

        preset_id = preset.get("id")
        if not isinstance(preset_id, str) or not preset_id:
            errors.append(f"{where}: 'id' must be a non-empty string")
        else:
            if not KEBAB_CASE.match(preset_id):
                errors.append(f"{where}: id '{preset_id}' is not kebab-case")
            if preset_id in seen_ids:
                errors.append(
                    f"{where}: duplicate id '{preset_id}' "
                    f"(first seen at preset[{seen_ids[preset_id]}])")
            else:
                seen_ids[preset_id] = index

        for field in ("name_en", "name_zh", "author"):
            value = preset.get(field)
            if field in preset and (not isinstance(value, str)
                                    or not value.strip()):
                errors.append(f"{where}: '{field}' must be a non-empty string")

        spec = preset.get("spec")
        if "spec" in preset:
            if not isinstance(spec, dict):
                errors.append(f"{where}: 'spec' must be an object")
            else:
                for axis in SPEC_AXES:
                    if axis not in spec:
                        errors.append(
                            f"{where}: spec missing axis '{axis}' "
                            f"(ten axes required: {', '.join(SPEC_AXES)})")
                denier = spec.get("denier")
                if "denier" in spec and (isinstance(denier, bool)
                                         or not isinstance(denier, int)
                                         or denier <= 0):
                    errors.append(
                        f"{where}: spec.denier must be a positive integer, "
                        f"got {denier!r}")
                for axis in SPEC_AXES:
                    if axis == "denier" or axis not in spec:
                        continue
                    value = spec[axis]
                    if not isinstance(value, str) or not value.strip():
                        errors.append(
                            f"{where}: spec.{axis} must be a non-empty "
                            f"string, got {value!r}")

        if isinstance(spec, dict):
            ptype = spec.get("type")
            length = spec.get("length")
            if isinstance(ptype, str) and isinstance(length, str):
                allowed = TYPE_LENGTHS.get(ptype.strip().lower())
                if allowed is None:
                    errors.append(
                        f"{where}: spec.type {ptype!r} is not a known "
                        f"legwear type (known: {', '.join(sorted(TYPE_LENGTHS))})")
                elif length.strip().lower() not in allowed:
                    errors.append(
                        f"{where}: spec.type {ptype!r} cannot have "
                        f"length {length!r} (allowed: "
                        f"{', '.join(sorted(allowed))})")

        tested = preset.get("tested")
        if "tested" in preset:
            if not isinstance(tested, list):
                errors.append(f"{where}: 'tested' must be a list")
            else:
                for entry_index, entry in enumerate(tested):
                    entry_where = f"{where}: tested[{entry_index}]"
                    if not isinstance(entry, dict):
                        errors.append(f"{entry_where} must be an object")
                        continue
                    for field in TESTED_FIELDS:
                        if field not in entry:
                            errors.append(
                                f"{entry_where} missing '{field}' "
                                "(recorded test renderings need "
                                "track/model/seed/image)")
                    if entry.get("track") not in (None, "anime", "photo"):
                        errors.append(
                            f"{entry_where}.track must be 'anime' or "
                            f"'photo', got {entry.get('track')!r}")
                    for field in ("model", "image"):
                        value = entry.get(field)
                        if field in entry and (not isinstance(value, str)
                                               or not value.strip()):
                            errors.append(
                                f"{entry_where}.{field} must be a "
                                f"non-empty string, got {value!r}")
                    image = entry.get("image")
                    if isinstance(image, str) and image.strip() \
                            and not _image_exists(image.strip(), root):
                        errors.append(
                            f"{entry_where}.image {image!r} does not "
                            "exist on disk (paths are repo-relative)")
                    seed = entry.get("seed")
                    if "seed" in entry and (isinstance(seed, bool)
                                            or not isinstance(seed, int)):
                        errors.append(
                            f"{entry_where}.seed must be an integer, "
                            f"got {seed!r}")
    return errors



def check_schema(schema_path=SCHEMA_PATH):
    """Return problems if presets.schema.json drifts from these rules.

    The schema is the machine-readable contract other tools validate
    against; this keeps it from silently diverging from the validator.
    Standard library only -- structural comparison, not a JSON Schema
    engine. Id uniqueness and tested-image existence cannot be expressed
    in JSON Schema and stay validator-only.
    """
    if not schema_path.exists():
        return [f"schema file not found: {schema_path}"]
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{schema_path} is not valid JSON: {exc}"]
    errors = []
    defs = schema.get("$defs", {}) if isinstance(schema, dict) else {}
    preset = defs.get("preset", {})
    spec = defs.get("spec", {})
    tested = defs.get("testedEntry", {})
    if tuple(preset.get("required", ())) != REQUIRED_FIELDS:
        errors.append("schema preset.required != validator REQUIRED_FIELDS")
    if set(preset.get("properties", {})) != set(REQUIRED_FIELDS):
        errors.append("schema preset.properties != validator REQUIRED_FIELDS")
    if tuple(spec.get("required", ())) != SPEC_AXES:
        errors.append("schema spec.required != the ten taxonomy axes")
    if set(spec.get("properties", {})) != set(SPEC_AXES):
        errors.append("schema spec.properties != the ten taxonomy axes")
    props = spec.get("properties", {})
    if set(props.get("type", {}).get("enum", ())) != set(TYPE_LENGTHS):
        errors.append("schema spec.type enum != validator known types")
    lengths = {length for allowed in TYPE_LENGTHS.values()
               for length in allowed}
    if set(props.get("length", {}).get("enum", ())) != lengths:
        errors.append("schema spec.length enum != validator lengths")
    pairings = {}
    for rule in spec.get("allOf", []):
        try:
            pairings[rule["if"]["properties"]["type"]["const"]] = set(
                rule["then"]["properties"]["length"]["enum"])
        except (KeyError, TypeError):
            errors.append("schema spec.allOf has a malformed pairing rule")
    if pairings != TYPE_LENGTHS:
        errors.append("schema type/length pairings != validator TYPE_LENGTHS")
    if tuple(tested.get("required", ())) != TESTED_FIELDS:
        errors.append("schema testedEntry.required != validator TESTED_FIELDS")
    track_enum = (tested.get("properties", {}).get("track", {})
                  .get("enum", ()))
    if set(track_enum) != {"anime", "photo"}:
        errors.append("schema testedEntry.track enum != anime/photo")
    return errors


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    path = pathlib.Path(argv[0]) if argv else DEFAULT_PATH
    if not path.exists():
        print(f"ERROR: presets file not found: {path}", file=sys.stderr)
        return 1
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: {path} is not valid JSON: {exc}", file=sys.stderr)
        return 1

    errors = validate(data) + check_schema()
    if errors:
        print(f"INVALID: {path} has {len(errors)} problem(s):",
              file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print(f"OK: {len(data)} preset(s) valid in {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
