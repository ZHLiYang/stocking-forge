#!/usr/bin/env python3
"""Deterministic preset -> prompt translator (the cross-model adapter).

Same structured spec in, model-appropriate prompt out:
  * anime track  -> Danbooru-style tags (Illustrious / NoobAI / NovelAI)
  * photo track  -> natural-language photographic description
                    (Flux / SDXL photoreal / GPT Image style)

This is the piece a copied prompt list cannot replicate: fix a mapping rule
once, every preset in the library benefits. Unknown spec values never leak
into a prompt as raw English phrases -- they are slugified into tag form on
the anime track and phrased generically on the photo track, so new presets
degrade gracefully instead of breaking the adapter.

Usage:
    python3 scripts/build_prompt.py --list
    python3 scripts/build_prompt.py --list --type pantyhose
    python3 scripts/build_prompt.py --search lace
    python3 scripts/build_prompt.py --search 蕾丝
    python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style anime
    python3 scripts/build_prompt.py --preset black-sheer-lace-thighhigh --style photo --format json
    python3 scripts/build_prompt.py --random --style anime
    python3 scripts/build_prompt.py --random --seed 42 --format json
"""
import argparse
import json
import pathlib
import random
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRESETS = ROOT / "skills/stocking-forge/assets/presets.json"

# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------

def load_presets(path=PRESETS):
    """Return the preset library as a list of dicts (file order preserved)."""
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))


def _slug(text):
    """'floral lace top band' -> 'floral_lace_top_band' (tag-safe fallback)."""
    return re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_")


def _has(spec_value, *keywords):
    value = str(spec_value).lower()
    return any(k in value for k in keywords)


def _is_glossy(spec):
    material = str(spec.get("material", "")).lower()
    if _has(material, "glossy", "oil-shine", "oil shine", "shiny", "sheen"):
        return True
    # "satin trim" on a cotton sock is a trim detail, not a glossy garment;
    # only a satin garment body (satin-finish nylon, satin legwear) counts.
    return "satin" in material and "trim" not in material


def _is_matte(spec):
    return _has(spec.get("material", ""), "matte")


# ---------------------------------------------------------------------------
# Anime track: spec -> Danbooru-style tags
# ---------------------------------------------------------------------------

TYPE_TAGS = {
    "thigh-highs": ["thighhighs"],
    "pantyhose": ["pantyhose"],
    "knee-highs": ["kneehighs"],
    "ankle socks": ["socks", "ankle_socks"],
    "fishnet tights": ["fishnet_legwear", "pantyhose"],
    "fishnet stockings": ["fishnet_legwear", "thighhighs"],
    "garter stockings": ["thighhighs", "garter_straps"],
    "leg warmers": ["leg_warmers"],
    "stockings": ["thighhighs"],
    "tights": ["pantyhose"],
    "socks": ["socks"],
}

LENGTH_TAGS = {
    "ankle": ["ankle_socks"],
    "calf": ["calf_socks"],
    "below-knee": ["kneehighs"],
    "over-knee": ["over-knee_legwear"],
    "mid-thigh": ["thighhighs"],
    "full-leg": ["pantyhose"],
}

# Ordered: first match wins, so put specific patterns before generic ones.
PATTERN_TAGS = [
    (("fishnet", "diamond mesh", "net"), ["fishnet_legwear"]),
    (("polka dot", "polka-dot", "dots"), ["polka_dot_legwear"]),
    (("argyle",), ["argyle_legwear"]),
    (("horizontal stripe",), ["striped_legwear", "horizontal_stripes"]),
    (("vertical stripe",), ["striped_legwear", "vertical_stripes"]),
    (("striped", "stripe"), ["striped_legwear"]),
    (("checkerboard", "checkered", "checked"),
     ["checkered_legwear", "two-tone_legwear"]),
    (("plaid",), ["plaid_legwear"]),
    (("floral print",), ["floral_print_legwear"]),
    (("floral lace",), ["floral_lace_legwear"]),
    (("floral",), ["floral_print_legwear"]),
    (("lace",), ["lace_legwear"]),
    (("gradient", "ombre", "ombré"), ["gradient_legwear", "multicolored_legwear"]),
    (("two-tone", "two tone", "bicolor", "colour-block", "color-block"),
     ["two-tone_legwear"]),
    (("rib",), ["ribbed_legwear"]),
    (("tattoo",), ["tattoo_print_legwear"]),
    (("lettering", "text", "logo", "word"), ["text_print_legwear"]),
    (("heart",), ["heart_print_legwear"]),
    (("star",), ["star_print_legwear"]),
    (("bow",), ["bow_print_legwear"]),
    (("sheer", "transparent"), ["sheer_legwear"]),
    (("solid", "plain", "none"), []),  # solid colour needs no pattern tag
]

TRIM_TAGS = [
    (("floral lace", "lace"), ["lace-trimmed_legwear", "lace_top"]),
    (("scalloped lace",), ["scalloped_edge", "lace-trimmed_legwear"]),
    (("scalloped",), ["scalloped_edge"]),
    (("ribbon bow", "bow"), ["bow", "ribbon"]),
    (("frill", "ruffle"), ["frilled_legwear", "frills"]),
    (("silicone", "stay-up", "stay up"), ["stay-up_legwear"]),
    (("garter",), ["garter_straps"]),
    (("elastic band", "plain band", "plain waistband", "waistband", "band"),
     []),  # a plain band is the default; no tag needed
    (("none",), []),
]

MATERIAL_TAGS = [
    (("oil-shine", "oil shine", "glossy", "shiny"), ["shiny_legwear"]),
    (("satin trim",), ["satin_bow"]),  # trim detail only, garment stays cotton
    (("satin",), ["shiny_legwear", "satin"]),
    (("velvet",), ["velvet_legwear"]),
    (("ribbed", "rib knit"), ["ribbed_legwear"]),
    (("cotton", "knit", "wool"), ["knit_legwear"]),
    (("lace",), ["lace_legwear"]),
    (("mesh", "net"), ["fishnet_legwear"]),
    (("matte",), []),  # matte is expressed via the negative prompt
    (("nylon",), []),
]

SEAM_TAGS = [
    (("back seam",), ["seamed_legwear", "back_seam"]),
    (("side seam",), ["seamed_legwear", "side_seam"]),
    (("seam",), ["seamed_legwear"]),
    (("none", "seamless"), []),
]

FASTENING_TAGS = [
    (("garter belt",), ["garter_belt", "garter_straps"]),
    (("garter",), ["garter_straps"]),
    (("silicone", "stay-up", "stay up"), ["stay-up_legwear"]),
    (("none",), []),
]

TOE_HEEL_TAGS = [
    (("cuban heel",), ["cuban_heel"]),
    (("contrast heel", "contrast toe"), ["contrast_heel"]),
    (("reinforced toe",), ["reinforced_toe"]),
    (("sheer toe",), []),
    (("none",), []),
]

# Colour words recognised inside free-text colour descriptions, longest first
# so e.g. "warm white" yields white and "deep violet" yields violet.
# Multi-word colour phrases whose anime tag differs from the base colour
# word (icy/pale/baby blue is light_blue_legwear, not plain blue_legwear;
# seafoam/mint green is light_green_legwear, not plain green_legwear).
COLOUR_PHRASES = {
    "icy blue": "light_blue",
    "pale blue": "light_blue",
    "baby blue": "light_blue",
    "light blue": "light_blue",
    "seafoam green": "light_green",
    "mint green": "light_green",
    "pale green": "light_green",
}

COLOUR_WORDS = [
    "burgundy", "lavender", "charcoal", "chocolate", "crimson", "scarlet",
    "violet", "purple", "orange", "yellow", "silver", "golden", "cream",
    "beige", "brown", "green", "black", "white", "pink", "blue", "navy",
    "teal", "mint", "grey", "gray", "nude", "wine", "gold", "red", "rose",
]


def _mapped_tags(value, table):
    """First matching keyword group wins; unknown values slugify, never raw."""
    text = str(value).lower().strip()
    if not text:
        return []
    for keywords, tags in table:
        if any(k in text for k in keywords):
            return list(tags)
    return [_slug(text) + "_legwear"] if _slug(text) else []


def _colours_in(text):
    """Colour words in order of appearance (not vocabulary order)."""
    hits = []
    masked = text
    for phrase, tag_colour in COLOUR_PHRASES.items():
        for match in re.finditer(rf"\b{phrase}\b", text):
            hits.append((match.start(), tag_colour))
            masked = masked[:match.start()] + " " * len(phrase) + masked[match.end():]
    for colour in COLOUR_WORDS:
        for match in re.finditer(rf"\b{colour}\b", masked):
            hits.append((match.start(), colour))
    ordered = []
    for _, colour in sorted(hits):
        if colour not in ordered:
            ordered.append(colour)
    return ordered


def _accent_noun(accent_text, pattern):
    blob = f"{accent_text} {pattern}".lower()
    if "lettering" in blob or "text" in blob:
        return "lettering"
    if "stripe" in blob:
        return "stripes"
    if "dot" in blob:
        return "polka_dots"
    if "seam" in blob:
        return "seam"
    if "floral" in blob:
        return "floral_print"
    return "accent"


def _colour_tags(colour, pattern=""):
    """Primary colour first; accent colours tag the accent, not the garment.

    "navy with white top stripes" -> navy_legwear, white_stripes (navy is
    the garment, white is only the stripes). "white with black lettering"
    -> white_legwear, black_lettering. Multi-colour designs (gradient,
    argyle, listed stripe colours) keep each listed colour.
    """
    text = str(colour).lower()
    tags = []
    is_gradient = any(k in text for k in ("gradient", "ombre", "ombré"))
    if is_gradient:
        tags += ["gradient_legwear", "multicolored_legwear"]
    if "two-tone" in text or "two tone" in text:
        tags.append("two-tone_legwear")

    primary_text, sep, accent_text = text.partition(" with ")
    if sep:
        primary = _colours_in(primary_text)
        if primary:
            tags.append(f"{primary[0]}_legwear")
        noun = _accent_noun(accent_text, pattern)
        for accent in _colours_in(accent_text):
            if not primary or accent != primary[0]:
                tags.append(f"{accent}_{noun}")
        return tags

    found = _colours_in(text)
    multi = (is_gradient or "argyle" in str(pattern).lower()
             or "checkered" in str(pattern).lower()
             or "plaid" in str(pattern).lower()
             or "stripe" in text or text.count(",") >= 1 and len(found) > 2)
    limit = 3 if multi else 1
    tags += [f"{c}_legwear" for c in found[:limit]]
    if not tags and _slug(text):
        tags.append(_slug(text.split(",")[0]) + "_legwear")
    return tags


def _denier_tags(denier):
    """Opacity tier as tags: 极透 / 透肤 / 半透 / 半哑光 / 不透."""
    if denier <= 8:
        return ["sheer_legwear", "see-through_legwear"]
    if denier <= 20:
        return ["sheer_legwear"]
    if denier <= 40:
        return ["semi-sheer_legwear"]
    if denier <= 79:
        return ["semi-opaque_legwear"]
    return ["opaque_legwear"]


def anime_prompt(spec):
    tags = ["masterpiece", "best_quality", "anime_illustration",
            "original_character", "adult_woman"]
    tags += TYPE_TAGS.get(str(spec["type"]).lower().strip(),
                          [_slug(spec["type"])])
    tags += _colour_tags(spec["colour"], spec["pattern"])
    # Knit leg warmers are not rated in denier; do not tag opacity for them.
    if str(spec["type"]).lower() != "leg warmers":
        tags += _denier_tags(int(spec["denier"]))
    tags += _mapped_tags(spec["pattern"], PATTERN_TAGS)
    tags += _mapped_tags(spec["trim"], TRIM_TAGS)
    tags += _mapped_tags(spec["material"], MATERIAL_TAGS)
    tags += _mapped_tags(spec["seam"], SEAM_TAGS)
    tags += _mapped_tags(spec["fastening"], FASTENING_TAGS)
    tags += _mapped_tags(spec["toe_heel"], TOE_HEEL_TAGS)
    # Length only adds information when it is not already implied by type.
    # (Type/length consistency itself is enforced by validate_presets.py,
    # so e.g. kneehighs + over-knee can no longer reach this adapter.)
    if str(spec["length"]).lower() == "over-knee":
        tags += LENGTH_TAGS["over-knee"]
    # Top-band squeeze only makes sense for banded thigh/over-knee legwear:
    # not pantyhose waistbands, not ankle socks, not loose leg warmers.
    if str(spec["length"]).lower() in ("over-knee", "mid-thigh"):
        tags += ["skindentation", "matching_trim_height"]
    tags += ["symmetrical", "full_body", "simple_background"]

    # De-duplicate, keep order.
    seen, unique = set(), []
    for tag in tags:
        if tag and tag not in seen:
            seen.add(tag)
            unique.append(tag)

    negative = ["extra_legs", "fused_legs", "asymmetric_trim",
                "pattern_melting_into_skin", "lowres", "bad_anatomy"]
    if _is_matte(spec) or not _is_glossy(spec):
        negative += ["glossy", "latex_shine", "plastic_shine"]
    else:
        negative += ["latex", "vinyl"]
    if str(spec["type"]).lower() != "leg warmers":
        if int(spec["denier"]) <= 20:
            negative.append("opaque_legwear")       # sheer must stay sheer
        if int(spec["denier"]) >= 80:
            negative.append("see-through_legwear")  # opaque must stay opaque
    return ", ".join(unique), ", ".join(negative)


# ---------------------------------------------------------------------------
# Photo track: spec -> photographic natural language
# ---------------------------------------------------------------------------

def _denier_phrase(denier):
    """Denier tier wording (English only: Chinese annotations are noise
    for English natural-language image models)."""
    if denier <= 8:
        return (f"{denier}-denier ultra-sheer fabric, barely there, "
                "skin clearly visible through it with only a whisper of tint")
    if denier <= 20:
        return (f"{denier}-denier sheer fabric, skin tone softly "
                "visible through the nylon")
    if denier <= 40:
        return (f"{denier}-denier semi-sheer fabric, skin tone "
                "muted but still visible underneath")
    if denier <= 79:
        return (f"{denier}-denier semi-opaque fabric, mostly "
                "covering with a hint of skin showing at curves")
    return (f"{denier}-denier opaque fabric, full even coverage, "
            "no skin showing through")


def _finish_phrase(spec):
    material = str(spec["material"]).lower()
    length = str(spec["length"]).lower()
    if _is_glossy(spec):
        # A shin highlight only exists on leg-length garments.
        where = ("along the shin" if length in
                 ("mid-thigh", "over-knee", "full-leg", "below-knee")
                 else "across the fabric")
        return (f"glossy oil-shine finish with a smooth sheen highlight "
                f"running {where}, like polished silk, not latex")
    if "velvet" in material:
        return "soft velvet finish that absorbs light, deep even colour"
    if "cable" in material:
        return "chunky cable-knit texture with raised braided cables"
    if "fluffy" in material:
        return "soft fluffy knit texture with a gentle halo of fibres"
    if "ribbed" in material:
        return "soft knit texture with fine vertical ribs catching the light"
    if "cotton" in material or "knit" in material or "wool" in material:
        phrase = "soft cotton-knit texture"
        if "satin trim" in material:
            phrase += " with a subtle satin sheen on the trim only"
        if "lace" in material:
            phrase += " with a delicate lace cuff"
        return phrase
    if "lace" in material:
        return "intricate lace texture with clean, crisp motif edges"
    if "mesh" in material or "net" in material:
        return "open mesh texture with crisp, even netting"
    return "matte finish, no plastic shine, colour stays deep and even"


def _pattern_phrase(spec):
    pattern = str(spec["pattern"]).lower()
    if "fishnet" in pattern or "diamond" in pattern:
        size = ("small ~4mm diamonds" if "small" in pattern else
                "large ~15mm diamonds" if "large" in pattern else
                "medium ~8mm diamonds")
        return (f"even diamond fishnet mesh, {size}, pattern following the "
                "curve of the leg without distortion")
    if "polka" in pattern:
        scale = "tiny micro " if ("micro" in pattern or "tiny" in pattern) else ""
        return (f"evenly spaced {scale}polka dots, consistent dot size "
                "from thigh to ankle")
    if "horizontal stripe" in pattern:
        return ("horizontal stripes encircling the leg, evenly spaced, "
                "stripes staying level around the leg")
    if "vertical stripe" in pattern:
        return "straight vertical stripes running unbroken from top band to toe"
    if "stripe" in pattern:
        return "even stripes following the shape of the leg"
    if "checkered" in pattern or "checkerboard" in pattern:
        return ("crisp black-and-white checkerboard squares, even grid "
                "following the leg's curve, pattern scale consistent "
                "down the leg")
    if "argyle" in pattern:
        return "crisp argyle diamonds, pattern scale consistent down the leg"
    if "gradient" in pattern or "gradient" in str(spec["colour"]).lower():
        return "smooth colour gradient with no banding or hard edge"
    if "cable" in pattern:
        return "raised cable-knit braids running down the leg"
    if "rib" in pattern:
        return "fine vertical ribbing running the full length of the leg"
    if "floral print" in pattern:
        return ("printed floral motif repeating evenly, flat print on the "
                "fabric surface, not lace")
    if "floral lace" in pattern or "lace" in pattern:
        return "floral lace motif repeating evenly, edges sharp against the skin"
    if "floral" in pattern:
        return "printed floral motif repeating evenly, flat print on the fabric"
    if "lettering" in pattern or "text" in pattern:
        return "crisp printed lettering, letters undistorted and legible"
    if pattern in ("solid", "plain", "none"):
        return "solid even colour with no mottling or patchiness"
    return f"{spec['pattern']} pattern, evenly scaled and following the leg's curve"


def _trim_phrase(spec):
    """Band wording by garment: only banded thigh/over-knee styles indent."""
    trim = str(spec["trim"]).strip()
    low = trim.lower()
    length = str(spec["length"]).lower()
    if low in ("", "none"):
        return None
    if "waistband" in low:
        return f"{trim} sitting flat and smooth at the waist"
    if length in ("mid-thigh", "over-knee"):
        return (f"{trim} with a clean edge and a slight indentation "
                "where the band meets the leg")
    if length == "ankle":
        return f"{trim} sitting neatly at the ankle"
    if str(spec["type"]).lower() == "leg warmers":
        return f"{trim} holding gently around the calf"
    return f"{trim} with a clean, even edge"


def _seam_phrase(spec):
    seam = str(spec["seam"]).strip()
    low = seam.lower()
    if low in ("", "none", "seamless"):
        return None
    if "side seam" in low:
        return ("a straight side seam running along the outer side of "
                "the leg")
    if "back seam" in low:
        return ("a straight back seam running down the back of the leg, "
                "perfectly centred")
    return f"a straight {seam} following the line of the leg"


def _toe_heel_phrase(spec):
    value = str(spec["toe_heel"]).strip()
    low = value.lower()
    if low.startswith("none"):
        # e.g. leg warmers "none (open foot)": phrase it, never leak raw.
        if "open foot" in low:
            return "open-foot design with no toe or heel section"
        return None
    return value


def photo_prompt(spec):
    colour = str(spec["colour"]).strip()
    is_leg_warmers = str(spec["type"]).lower() == "leg warmers"
    parts = [
        f"Fashion photograph of an adult model wearing {colour} "
        f"{spec['type']} ({spec['length']} length)",
    ]
    # Knit leg warmers are not rated in denier.
    if not is_leg_warmers:
        parts.append(_denier_phrase(int(spec["denier"])))
    parts.append(_finish_phrase(spec))
    parts.append(_pattern_phrase(spec))
    trim = _trim_phrase(spec)
    if trim:
        parts.append(trim)
    seam = _seam_phrase(spec)
    if seam:
        parts.append(seam)
    if str(spec["fastening"]).lower() not in ("none",):
        parts.append(f"held by {spec['fastening']}")
    toe_heel = _toe_heel_phrase(spec)
    if toe_heel:
        parts.append(toe_heel)
    # Closing texture must not contradict the fabric: mesh is not knit.
    material = str(spec["material"]).lower()
    if "mesh" in material or "net" in material:
        texture = "crisp, even netting under gentle tension"
    elif any(k in material for k in ("knit", "cotton", "wool", "fluffy")):
        texture = "soft, even knit texture"
    elif "lace" in material:
        texture = "delicate lace texture with clean edges"
    else:
        texture = "fine, even knit texture"
    parts.append(f"{texture}; soft window light; 85mm lens; "
                 "full-length framing; plain studio background")
    positive = "; ".join(parts) + "."

    negative = ["warped pattern", "extra toes", "distorted feet",
                "uneven colour", "torn fabric"]
    if _is_glossy(spec):
        negative += ["latex", "vinyl", "dull matte fabric"]
    else:
        negative += ["latex", "vinyl", "plastic shine"]
    if not is_leg_warmers:
        if int(spec["denier"]) <= 20:
            negative.append("opaque fabric, bare-leg look")
        if int(spec["denier"]) >= 80:
            negative.append("see-through fabric")
    return positive, ", ".join(negative)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build(preset, style):
    """Return (positive, negative) for a preset dict and style."""
    spec = preset["spec"]
    return anime_prompt(spec) if style == "anime" else photo_prompt(spec)


def available_types(presets):
    """Sorted distinct spec types present in the library."""
    return sorted({str(p["spec"]["type"]) for p in presets})


def _normalise_type(value):
    """'fishnet-tights' / 'fishnet_tights' / 'Fishnet Tights' -> one form."""
    return re.sub(r"[\s\-_]+", " ", str(value).lower()).strip()


def filter_by_type(presets, type_name):
    """Presets whose spec type matches (hyphen/space/case-insensitive)."""
    wanted = _normalise_type(type_name)
    return [p for p in presets
            if _normalise_type(p["spec"]["type"]) == wanted]


def search_presets(presets, keyword):
    """Substring match (case-insensitive) on id / English / Chinese name."""
    needle = str(keyword).lower()
    return [p for p in presets
            if needle in p["id"].lower()
            or needle in p["name_en"].lower()
            or needle in p["name_zh"].lower()]


def pick_random(presets, seed=None):
    """One preset at random; a given seed always picks the same preset."""
    return random.Random(seed).choice(presets)


def print_listing(presets, fmt):
    if fmt == "json":
        print(json.dumps(
            [{"id": p["id"], "name_en": p["name_en"],
              "name_zh": p["name_zh"]} for p in presets],
            ensure_ascii=False, indent=2))
    else:
        for p in presets:
            print(f"{p['id']}\t{p['name_en']}\t{p['name_zh']}")


def print_preset(preset, style, fmt):
    """Print one preset in one track, or both tracks when style is None."""
    if style is None:
        tracks = {s: build(preset, s) for s in ("anime", "photo")}
        if fmt == "json":
            print(json.dumps({
                "preset": preset["id"],
                "name_en": preset["name_en"],
                "name_zh": preset["name_zh"],
                "anime": {"positive": tracks["anime"][0],
                          "negative": tracks["anime"][1]},
                "photo": {"positive": tracks["photo"][0],
                          "negative": tracks["photo"][1]},
                "spec": preset["spec"],
            }, ensure_ascii=False, indent=2))
        else:
            for s in ("anime", "photo"):
                positive, negative = tracks[s]
                print(f"[{s}] {preset['name_en']} / {preset['name_zh']}")
                print("POSITIVE:", positive)
                print("NEGATIVE:", negative)
        return
    positive, negative = build(preset, style)
    if fmt == "json":
        print(json.dumps({
            "preset": preset["id"],
            "name_en": preset["name_en"],
            "name_zh": preset["name_zh"],
            "style": style,
            "positive": positive,
            "negative": negative,
            "spec": preset["spec"],
        }, ensure_ascii=False, indent=2))
    else:
        print(f"[{style}] {preset['name_en']} / {preset['name_zh']}")
        print("POSITIVE:", positive)
        print("NEGATIVE:", negative)


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Translate a Stocking Forge preset into a model-ready prompt.")
    ap.add_argument("--list", action="store_true",
                    help="list all preset ids with English/Chinese names")
    ap.add_argument("--type", dest="type_name", metavar="TYPE",
                    help="with --list/--search, only show this legwear type "
                         "(e.g. pantyhose, thigh-highs, fishnet-tights)")
    ap.add_argument("--search", metavar="KEYWORD",
                    help="list presets whose id or English/Chinese name "
                         "contains KEYWORD")
    ap.add_argument("--preset", help="preset id (see --list)")
    ap.add_argument("--random", action="store_true",
                    help="pick a random preset (both tracks unless "
                         "--style is given)")
    ap.add_argument("--seed", type=int, metavar="N",
                    help="with --random, make the pick reproducible")
    ap.add_argument("--style", choices=["anime", "photo"],
                    help="rendering track")
    ap.add_argument("--format", choices=["text", "json"], default="text",
                    help="output format (default: text)")
    args = ap.parse_args(argv)

    if args.seed is not None and not args.random:
        ap.error("--seed only makes sense together with --random")
    if args.random and args.preset:
        ap.error("--random and --preset cannot be combined")

    presets = load_presets()

    if args.list or args.search is not None or args.type_name:
        selected = presets
        if args.type_name:
            selected = filter_by_type(selected, args.type_name)
            if not selected:
                print(f"unknown type: {args.type_name}", file=sys.stderr)
                print("available types:", file=sys.stderr)
                for type_name in available_types(presets):
                    print(f"  {type_name}", file=sys.stderr)
                return 1
        if args.search is not None:
            selected = search_presets(selected, args.search)
            if not selected:
                print(f"no presets match {args.search!r} / "
                      f"没有匹配「{args.search}」的预设，"
                      "试试 --list 查看全部", file=sys.stderr)
                return 1
        print_listing(selected, args.format)
        return 0

    if args.random:
        print_preset(pick_random(presets, args.seed),
                     args.style, args.format)
        return 0

    if not args.preset or not args.style:
        ap.error("--preset and --style are required unless --list, "
                 "--search or --random is given")

    by_id = {p["id"]: p for p in presets}
    if args.preset not in by_id:
        print(f"unknown preset: {args.preset}", file=sys.stderr)
        print("available presets:", file=sys.stderr)
        for preset_id in by_id:
            print(f"  {preset_id}", file=sys.stderr)
        return 1

    print_preset(by_id[args.preset], args.style, args.format)
    return 0


if __name__ == "__main__":
    sys.exit(main())
