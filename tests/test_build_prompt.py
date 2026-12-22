#!/usr/bin/env python3
"""Tests for scripts/build_prompt.py and scripts/validate_presets.py.

Standard library only. The preset library is read dynamically -- these tests
must keep passing as the library grows, so nothing here hard-codes a preset
count or any id beyond one long-standing example.

Run:  python3 -m unittest discover -s tests -v
"""
import copy
import re
import json
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_prompt  # noqa: E402
import validate_presets  # noqa: E402

KNOWN_ID = "black-sheer-lace-thighhigh"
BUILD = ROOT / "scripts" / "build_prompt.py"


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(BUILD), *args],
        capture_output=True, text=True, cwd=ROOT)


class TestList(unittest.TestCase):
    def test_list_shows_every_preset_id_and_names(self):
        result = run_cli("--list")
        self.assertEqual(result.returncode, 0, result.stderr)
        presets = build_prompt.load_presets()
        self.assertTrue(presets)
        for preset in presets:
            self.assertIn(preset["id"], result.stdout)
            self.assertIn(preset["name_en"], result.stdout)
            self.assertIn(preset["name_zh"], result.stdout)

    def test_list_json_is_parseable(self):
        result = run_cli("--list", "--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        listed = json.loads(result.stdout)
        self.assertEqual({p["id"] for p in listed},
                         {p["id"] for p in build_prompt.load_presets()})


class TestAnimeTrack(unittest.TestCase):
    def test_known_preset_tags(self):
        result = run_cli("--preset", KNOWN_ID, "--style", "anime")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("thighhighs", result.stdout)
        self.assertIn("black_legwear", result.stdout)
        self.assertIn("lace-trimmed_legwear", result.stdout)
        self.assertIn("sheer_legwear", result.stdout)      # 15D = sheer
        self.assertIn("skindentation", result.stdout)
        self.assertIn("NEGATIVE:", result.stdout)

    def test_no_raw_english_phrases_in_tags(self):
        for preset in build_prompt.load_presets():
            positive, negative = build_prompt.build(preset, "anime")
            for tag in (positive + ", " + negative).split(", "):
                self.assertNotIn(
                    " ", tag,
                    f"{preset['id']}: tag {tag!r} is a raw phrase, not a tag")

    def test_seam_and_garter_mapping(self):
        spec = {
            "type": "garter stockings", "length": "mid-thigh", "denier": 15,
            "material": "matte nylon", "colour": "black", "pattern": "solid",
            "trim": "plain band", "seam": "back seam",
            "toe_heel": "Cuban heel", "fastening": "garter straps",
        }
        positive, _ = build_prompt.anime_prompt(spec)
        for tag in ("thighhighs", "garter_straps", "seamed_legwear",
                    "back_seam", "cuban_heel"):
            self.assertIn(tag, positive)

    def test_fishnet_mapping(self):
        spec = {
            "type": "fishnet tights", "length": "full-leg", "denier": 30,
            "material": "mesh", "colour": "black",
            "pattern": "medium diamond fishnet", "trim": "plain waistband",
            "seam": "none", "toe_heel": "reinforced toe",
            "fastening": "none",
        }
        positive, _ = build_prompt.anime_prompt(spec)
        self.assertIn("fishnet_legwear", positive)
        self.assertNotIn("skindentation", positive)  # no top band on tights

    def test_glossy_material_not_negated(self):
        spec = {
            "type": "pantyhose", "length": "full-leg", "denier": 15,
            "material": "glossy oil-shine nylon", "colour": "nude",
            "pattern": "solid", "trim": "none", "seam": "none",
            "toe_heel": "sheer toe", "fastening": "none",
        }
        positive, negative = build_prompt.anime_prompt(spec)
        self.assertIn("shiny_legwear", positive)
        self.assertNotIn("plastic_shine", negative)


class TestPhotoTrack(unittest.TestCase):
    def test_known_preset_photographic_wording(self):
        result = run_cli("--preset", KNOWN_ID, "--style", "photo")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("15-denier sheer", result.stdout)
        positive = result.stdout.split("POSITIVE:")[1]
        self.assertNotIn("透肤", positive)  # no Chinese noise in prompt
        self.assertIn("matte finish", result.stdout)
        self.assertIn("85mm", result.stdout)
        self.assertIn("plastic shine", result.stdout)  # in the negative

    def test_denier_tiers(self):
        base = {
            "type": "pantyhose", "length": "full-leg",
            "material": "matte nylon", "colour": "black", "pattern": "solid",
            "trim": "none", "seam": "none", "toe_heel": "sheer toe",
            "fastening": "none",
        }
        tiers = [(5, "ultra-sheer"), (15, "sheer"), (30, "semi-sheer"),
                 (60, "semi-opaque"), (110, "opaque")]
        for denier, word in tiers:
            positive, _ = build_prompt.photo_prompt({**base, "denier": denier})
            self.assertIn(word, positive, f"{denier}D should read {word!r}")

    def test_glossy_vs_matte_wording(self):
        base = {
            "type": "thigh-highs", "length": "mid-thigh", "denier": 15,
            "colour": "black", "pattern": "solid", "trim": "plain band",
            "seam": "none", "toe_heel": "sheer toe", "fastening": "none",
        }
        glossy, _ = build_prompt.photo_prompt(
            {**base, "material": "glossy oil-shine nylon"})
        matte, _ = build_prompt.photo_prompt(
            {**base, "material": "matte nylon"})
        self.assertIn("oil-shine", glossy)
        self.assertIn("matte finish", matte)

    def test_pattern_scale_hint_for_fishnet(self):
        spec = {
            "type": "fishnet tights", "length": "full-leg", "denier": 30,
            "material": "mesh", "colour": "black",
            "pattern": "medium diamond fishnet", "trim": "plain waistband",
            "seam": "none", "toe_heel": "reinforced toe",
            "fastening": "none",
        }
        positive, _ = build_prompt.photo_prompt(spec)
        self.assertIn("mm diamonds", positive)


class TestJsonFormatAndErrors(unittest.TestCase):
    def test_json_output_shape(self):
        for style in ("anime", "photo"):
            result = run_cli("--preset", KNOWN_ID, "--style", style,
                             "--format", "json")
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["preset"], KNOWN_ID)
            self.assertEqual(payload["style"], style)
            self.assertTrue(payload["positive"].strip())
            self.assertTrue(payload["negative"].strip())
            self.assertEqual(set(payload["spec"]),
                             set(validate_presets.SPEC_AXES))

    def test_unknown_preset_errors_and_lists_available(self):
        result = run_cli("--preset", "no-such-preset", "--style", "anime")
        self.assertNotEqual(result.returncode, 0)
        combined = result.stdout + result.stderr
        self.assertIn("no-such-preset", combined)
        self.assertIn(KNOWN_ID, combined)  # available ids are listed


class TestWholeLibrary(unittest.TestCase):
    def test_every_preset_generates_both_styles(self):
        presets = build_prompt.load_presets()
        self.assertTrue(presets)
        for preset in presets:
            for style in ("anime", "photo"):
                positive, negative = build_prompt.build(preset, style)
                self.assertTrue(positive.strip(),
                                f"{preset['id']}/{style}: empty positive")
                self.assertTrue(negative.strip(),
                                f"{preset['id']}/{style}: empty negative")


class TestValidatePresets(unittest.TestCase):
    def test_current_library_is_valid(self):
        self.assertEqual(
            validate_presets.validate(build_prompt.load_presets()), [])

    def test_catches_duplicate_id_bad_denier_and_missing_axis(self):
        presets = copy.deepcopy(build_prompt.load_presets())
        broken = copy.deepcopy(presets[0])          # duplicate id
        broken["spec"]["denier"] = -5               # bad denier
        del broken["spec"]["trim"]                  # missing axis
        errors = validate_presets.validate(presets + [broken])
        joined = "\n".join(errors)
        self.assertIn("duplicate id", joined)
        self.assertIn("denier", joined)
        self.assertIn("trim", joined)

    def test_catches_non_kebab_id(self):
        presets = copy.deepcopy(build_prompt.load_presets())
        presets[0]["id"] = "Not_Kebab Case"
        errors = validate_presets.validate(presets)
        self.assertTrue(any("kebab" in e for e in errors), errors)


def preset_by_id(preset_id):
    for preset in build_prompt.load_presets():
        if preset["id"] == preset_id:
            return preset
    raise AssertionError(f"preset {preset_id} missing from library")


class TestWave3Regressions(unittest.TestCase):
    """One assertion set per Wave 3 review blocker (docs/review-v0.1.md)."""

    def test_horizontal_stripes_stay_horizontal_both_tracks(self):
        for preset_id in ("navy-striped-thighhigh",
                          "pastel-striped-ankle-socks"):
            preset = preset_by_id(preset_id)
            anime, _ = build_prompt.build(preset, "anime")
            photo, _ = build_prompt.build(preset, "photo")
            self.assertIn("horizontal_stripes", anime, preset_id)
            self.assertNotIn("vertical_stripes", anime, preset_id)
            self.assertIn("horizontal stripes", photo, preset_id)
            self.assertNotIn("vertical stripes", photo, preset_id)

    def test_primary_colour_not_lost_or_reversed(self):
        navy, _ = build_prompt.build(
            preset_by_id("navy-striped-thighhigh"), "anime")
        self.assertIn("navy_legwear", navy)
        self.assertNotIn("white_legwear", navy)  # white is only the stripes
        self.assertIn("white_stripes", navy)
        self.assertLess(navy.index("navy_legwear"),
                        navy.index("white_stripes"))
        lettering, _ = build_prompt.build(
            preset_by_id("lettering-side-thighhigh"), "anime")
        self.assertIn("white_legwear", lettering)   # white base
        self.assertIn("black_lettering", lettering)  # black letters
        self.assertNotIn("black_legwear", lettering)

    def test_side_seam_not_written_as_back_seam(self):
        photo, _ = build_prompt.build(
            preset_by_id("lettering-side-thighhigh"), "photo")
        self.assertIn("side seam running along the outer side", photo)
        self.assertNotIn("down the back", photo)
        back, _ = build_prompt.build(
            preset_by_id("back-seam-cuban-heel"), "photo")
        self.assertIn("back seam running down the back", back)

    def test_small_mesh_fishnet_thighhigh_is_not_pantyhose(self):
        preset = preset_by_id("small-mesh-fishnet-thighhigh")
        self.assertEqual(preset["spec"]["type"], "thigh-highs")
        anime, _ = build_prompt.build(preset, "anime")
        photo, _ = build_prompt.build(preset, "photo")
        self.assertIn("thighhighs", anime)
        self.assertIn("fishnet_legwear", anime)
        self.assertNotIn("pantyhose", anime)
        self.assertNotIn("pantyhose", photo)
        self.assertNotIn("tights", photo)

    def test_overknee_not_kneehighs_contradiction(self):
        preset = preset_by_id("white-opaque-ribbed-overknee")
        self.assertEqual(preset["spec"]["length"], "over-knee")
        self.assertNotEqual(preset["spec"]["type"], "knee-highs")
        anime, _ = build_prompt.build(preset, "anime")
        self.assertNotIn("kneehighs", anime)
        self.assertIn("thighhighs", anime)
        self.assertIn("over-knee_legwear", anime)

    def test_leg_warmers_no_raw_field_no_denier(self):
        warmers = [p for p in build_prompt.load_presets()
                   if p["spec"]["type"] == "leg warmers"]
        self.assertTrue(warmers)
        for preset in warmers:
            anime, _ = build_prompt.build(preset, "anime")
            photo, _ = build_prompt.build(preset, "photo")
            for prompt in (anime, photo):
                self.assertNotIn("none (open foot)", prompt, preset["id"])
                self.assertNotIn("denier", prompt, preset["id"])
            self.assertIn("open-foot design", photo, preset["id"])
            self.assertNotIn("opaque_legwear", anime, preset["id"])

    def test_floral_print_is_not_lace(self):
        preset = preset_by_id("floral-print-sheer-pantyhose")
        anime, _ = build_prompt.build(preset, "anime")
        photo, _ = build_prompt.build(preset, "photo")
        self.assertIn("floral_print_legwear", anime)
        self.assertNotIn("floral_lace_legwear", anime)
        self.assertIn("printed floral motif", photo)
        self.assertNotIn("floral lace motif", photo)

    def test_mesh_not_also_fine_knit(self):
        for preset in build_prompt.load_presets():
            if "mesh" in preset["spec"]["material"]:
                photo, _ = build_prompt.build(preset, "photo")
                self.assertIn("netting", photo, preset["id"])
                self.assertNotIn("fine, even knit texture", photo,
                                 preset["id"])

    def test_ankle_socks_no_shin_highlight_no_skindentation(self):
        photo, _ = build_prompt.build(
            preset_by_id("blush-satin-bow-ankle-socks"), "photo")
        self.assertNotIn("shin", photo)
        for preset in build_prompt.load_presets():
            if preset["spec"]["length"] == "ankle":
                anime, _ = build_prompt.build(preset, "anime")
                self.assertNotIn("skindentation", anime, preset["id"])

    def test_pantyhose_waistband_no_band_indentation(self):
        for preset in build_prompt.load_presets():
            if "waistband" in preset["spec"]["trim"]:
                photo, _ = build_prompt.build(preset, "photo")
                self.assertNotIn("indentation where the band meets",
                                 photo, preset["id"])
                self.assertIn("sitting flat", photo, preset["id"])

    def test_photo_prompts_have_no_chinese_annotations(self):
        cjk = re.compile(r"[\u4e00-\u9fff]")
        for preset in build_prompt.load_presets():
            photo, negative = build_prompt.build(preset, "photo")
            self.assertIsNone(cjk.search(photo),
                              f"{preset['id']}: Chinese in photo prompt")
            self.assertIsNone(cjk.search(negative), preset["id"])

    def test_anime_doc_labels_descriptive_tags(self):
        doc = (ROOT / "skills/stocking-forge/references/anime.md"
               ).read_text(encoding="utf-8")
        self.assertIn("descriptive tags", doc.lower())
        self.assertIn("not", doc.lower())
        for tag in ("matching_trim_height", "stay-up_legwear",
                    "semi-sheer_legwear", "reinforced_toe", "cuban_heel",
                    "text_print_legwear", "adult_woman",
                    "original_character"):
            self.assertIn(tag, doc, f"{tag} not documented in anime.md")

    def test_validate_catches_type_length_contradictions(self):
        presets = copy.deepcopy(build_prompt.load_presets())
        fishnet = copy.deepcopy(presets[0])
        fishnet["id"] = "bad-fishnet"
        fishnet["spec"].update(type="fishnet tights", length="mid-thigh")
        knee = copy.deepcopy(presets[0])
        knee["id"] = "bad-knee"
        knee["spec"].update(type="knee-highs", length="over-knee")
        errors = validate_presets.validate(presets + [fishnet, knee])
        joined = "\n".join(errors)
        self.assertIn("bad-fishnet", joined)
        self.assertIn("fishnet tights", joined)
        self.assertIn("bad-knee", joined)
        self.assertIn("knee-highs", joined)

    def test_validate_catches_missing_tested_image(self):
        presets = copy.deepcopy(build_prompt.load_presets())
        presets[0]["tested"] = [{
            "track": "anime", "model": "test-model", "seed": 1,
            "image": "examples/does-not-exist-xyz.webp"}]
        errors = validate_presets.validate(presets)
        self.assertTrue(any("does not exist" in e for e in errors), errors)
        # An existing repo-relative image passes.
        existing = next((ROOT / "examples").glob("*.webp"), None)
        if existing is not None:
            presets[0]["tested"][0]["image"] = (
                "examples/" + existing.name)
            self.assertEqual(validate_presets.validate(presets), [])


class TestRandomSearchAndTypeFilter(unittest.TestCase):
    def test_random_seed_is_reproducible(self):
        first = run_cli("--random", "--seed", "42", "--style", "anime")
        second = run_cli("--random", "--seed", "42", "--style", "anime")
        self.assertEqual(first.returncode, 0, first.stderr)
        self.assertEqual(first.stdout, second.stdout)
        self.assertIn("POSITIVE:", first.stdout)
        # Same seed via JSON picks the same, real preset.
        payload = json.loads(run_cli(
            "--random", "--seed", "42", "--style", "photo",
            "--format", "json").stdout)
        self.assertIn(payload["preset"],
                      {p["id"] for p in build_prompt.load_presets()})
        self.assertEqual(payload["style"], "photo")
        # The pick helper itself is seed-stable.
        presets = build_prompt.load_presets()
        self.assertEqual(build_prompt.pick_random(presets, 7)["id"],
                         build_prompt.pick_random(presets, 7)["id"])

    def test_random_without_style_prints_both_tracks(self):
        result = run_cli("--random", "--seed", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("[anime]", result.stdout)
        self.assertIn("[photo]", result.stdout)
        payload = json.loads(run_cli(
            "--random", "--seed", "1", "--format", "json").stdout)
        self.assertTrue(payload["anime"]["positive"].strip())
        self.assertTrue(payload["photo"]["positive"].strip())

    def test_seed_without_random_is_an_error(self):
        result = run_cli("--seed", "42", "--preset", KNOWN_ID,
                         "--style", "anime")
        self.assertNotEqual(result.returncode, 0)

    def test_search_matches_id_english_and_chinese(self):
        by_id_fragment = run_cli("--search", "argyle")
        self.assertEqual(by_id_fragment.returncode, 0, by_id_fragment.stderr)
        self.assertIn("argyle-knee-socks", by_id_fragment.stdout)
        by_english = run_cli("--search", "LACE")  # case-insensitive
        self.assertEqual(by_english.returncode, 0, by_english.stderr)
        self.assertIn(KNOWN_ID, by_english.stdout)
        by_chinese = run_cli("--search", "蕾丝")
        self.assertEqual(by_chinese.returncode, 0, by_chinese.stderr)
        self.assertIn(KNOWN_ID, by_chinese.stdout)
        # Search output lines keep the --list shape: id, name_en, name_zh.
        for line in by_chinese.stdout.strip().splitlines():
            self.assertEqual(len(line.split("\t")), 3, line)

    def test_search_no_match_exits_nonzero_with_hint(self):
        result = run_cli("--search", "no-such-keyword-xyz")
        self.assertEqual(result.returncode, 1)
        self.assertIn("no presets match", result.stderr)
        self.assertIn("没有匹配", result.stderr)

    def test_list_type_filter(self):
        result = run_cli("--list", "--type", "pantyhose")
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = {p["id"] for p in build_prompt.load_presets()
                    if p["spec"]["type"] == "pantyhose"}
        listed = {line.split("\t")[0]
                  for line in result.stdout.strip().splitlines()}
        self.assertEqual(listed, expected)
        # Hyphenated spelling of a spaced type works too.
        fishnet = run_cli("--list", "--type", "fishnet-tights")
        self.assertEqual(fishnet.returncode, 0, fishnet.stderr)
        self.assertIn("diamond-fishnet-tights", fishnet.stdout)
        # JSON listing respects the filter as well.
        payload = json.loads(run_cli(
            "--list", "--type", "thigh-highs", "--format", "json").stdout)
        self.assertEqual(
            {p["id"] for p in payload},
            {p["id"] for p in build_prompt.load_presets()
             if p["spec"]["type"] == "thigh-highs"})

    def test_list_unknown_type_lists_available_types(self):
        result = run_cli("--list", "--type", "hats")
        self.assertEqual(result.returncode, 1)
        self.assertIn("unknown type: hats", result.stderr)
        for type_name in build_prompt.available_types(
                build_prompt.load_presets()):
            self.assertIn(type_name, result.stderr)


class TestCheckeredPattern(unittest.TestCase):
    SPEC = {
        "type": "thigh-highs", "length": "mid-thigh", "denier": 80,
        "material": "matte nylon", "colour": "black and white",
        "pattern": "checkered", "trim": "plain band", "seam": "none",
        "toe_heel": "reinforced toe", "fastening": "stay-up silicone band",
    }

    def test_checkered_is_not_plaid_and_keeps_both_colours(self):
        positive, _ = build_prompt.anime_prompt(self.SPEC)
        for tag in ("checkered_legwear", "two-tone_legwear",
                    "black_legwear", "white_legwear", "opaque_legwear"):
            self.assertIn(tag, positive)
        self.assertNotIn("plaid_legwear", positive)

    def test_checkered_photo_phrase(self):
        positive, _ = build_prompt.photo_prompt(self.SPEC)
        self.assertIn("checkerboard squares", positive)
        self.assertIn("black and white", positive)


class TestIcyBlueColour(unittest.TestCase):
    SPEC = {
        "type": "pantyhose", "length": "full-leg", "denier": 80,
        "material": "matte nylon", "colour": "icy blue, cool undertone",
        "pattern": "solid", "trim": "plain waistband", "seam": "none",
        "toe_heel": "reinforced toe", "fastening": "none",
    }

    def test_icy_blue_is_light_blue_not_plain_blue(self):
        positive, _ = build_prompt.anime_prompt(self.SPEC)
        self.assertIn("light_blue_legwear", positive)
        self.assertNotIn("blue_legwear,", positive.replace(
            "light_blue_legwear", ""))
        self.assertIn("opaque_legwear", positive)

    def test_icy_blue_photo_phrase(self):
        positive, _ = build_prompt.photo_prompt(self.SPEC)
        self.assertIn("icy blue", positive)
        self.assertIn("80-denier opaque", positive)


class TestSeafoamGreenColour(unittest.TestCase):
    SPEC = {
        "type": "pantyhose", "length": "full-leg", "denier": 80,
        "material": "matte nylon", "colour": "seafoam green, cool undertone",
        "pattern": "solid", "trim": "plain waistband", "seam": "none",
        "toe_heel": "reinforced toe", "fastening": "none",
    }

    def test_seafoam_is_light_green_not_plain_green(self):
        positive, _ = build_prompt.anime_prompt(self.SPEC)
        self.assertIn("light_green_legwear", positive)
        self.assertNotIn("green_legwear,", positive.replace(
            "light_green_legwear", ""))
        self.assertIn("opaque_legwear", positive)

    def test_seafoam_photo_phrase(self):
        positive, _ = build_prompt.photo_prompt(self.SPEC)
        self.assertIn("seafoam green", positive)
        self.assertIn("80-denier opaque", positive)


class TestMicroPolkaDot(unittest.TestCase):
    SPEC = {
        "type": "pantyhose", "length": "full-leg", "denier": 80,
        "material": "matte nylon", "colour": "white with black micro dots",
        "pattern": "micro polka dot", "trim": "plain waistband",
        "seam": "none", "toe_heel": "reinforced toe", "fastening": "none",
    }

    def test_micro_polka_dot_anime_tags(self):
        positive, negative = build_prompt.anime_prompt(self.SPEC)
        self.assertIn("white_legwear", positive)
        self.assertIn("black_polka_dots", positive)
        self.assertIn("polka_dot_legwear", positive)
        self.assertIn("opaque_legwear", positive)
        self.assertIn("see-through_legwear", negative)

    def test_micro_polka_dot_photo_phrase_keeps_scale(self):
        positive, _ = build_prompt.photo_prompt(self.SPEC)
        self.assertIn("white with black micro dots", positive)
        self.assertIn("tiny micro polka dots", positive)
        self.assertIn("80-denier opaque", positive)


class TestPresetJsonSchema(unittest.TestCase):
    """presets.schema.json must stay in sync with the validator rules."""

    def test_schema_in_sync_with_validator(self):
        self.assertEqual(validate_presets.check_schema(), [])

    def test_schema_describes_ten_axes_and_pairings(self):
        schema = json.loads(
            validate_presets.SCHEMA_PATH.read_text(encoding="utf-8"))
        spec = schema["$defs"]["spec"]
        self.assertEqual(tuple(spec["required"]),
                         validate_presets.SPEC_AXES)
        pairings = {
            rule["if"]["properties"]["type"]["const"]:
                set(rule["then"]["properties"]["length"]["enum"])
            for rule in spec["allOf"]}
        self.assertEqual(pairings, validate_presets.TYPE_LENGTHS)
        # Every current preset value fits the schema's type/length enums.
        type_enum = set(spec["properties"]["type"]["enum"])
        length_enum = set(spec["properties"]["length"]["enum"])
        for preset in build_prompt.load_presets():
            self.assertIn(preset["spec"]["type"], type_enum)
            self.assertIn(preset["spec"]["length"], length_enum)


if __name__ == "__main__":
    unittest.main()
