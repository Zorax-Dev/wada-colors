#!/usr/bin/env python3
"""Pick palettes by feel, temperature, brightness, and hue; print CSS tokens or swatches. Stdlib only."""
import argparse
import csv
import itertools
import re
import sys
from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path

def _find_csv():
    here = Path(__file__).resolve().parent
    for cand in (
        here.parent / "assets" / "palettes.csv",
        here / "palettes.csv",
        here / "assets" / "palettes.csv",
        Path.cwd() / "palettes.csv",
        Path.cwd() / "assets" / "palettes.csv",
        Path("/mnt/data/palettes.csv"),
    ):
        if cand.is_file():
            return cand
    return here.parent / "assets" / "palettes.csv"


CSV = _find_csv()
HEX = re.compile(r"#[0-9a-fA-F]{6}")

HUES = {
    "pink": (342, 16),
    "red": (16, 40),
    "orange": (40, 80),
    "yellow": (80, 115),
    "green": (115, 172),
    "teal": (172, 222),
    "blue": (222, 283),
    "purple": (283, 342),
}
HUE_CHOICES = ("red", "orange", "brown", "yellow", "green", "teal", "blue", "purple", "pink")

LOOKS = (
    "calm", "soft", "minimal", "luxury", "trustworthy", "tech",
    "earthy", "fresh", "playful", "energetic", "bold",
    "warm", "cool", "romantic", "moody", "vintage",
)

LOOK_ALIASES = {
    "cozy": ("warm", "earthy"),
    "inviting": ("warm",),
    "comforting": ("warm", "soft"),
    "autumn": ("warm", "earthy"),
    "fall": ("warm", "earthy"),
    "serene": ("calm",),
    "peaceful": ("calm", "soft"),
    "zen": ("calm", "minimal"),
    "meditative": ("calm",),
    "relaxing": ("calm", "soft"),
    "gentle": ("soft",),
    "pastel": ("soft",),
    "delicate": ("soft", "romantic"),
    "airy": ("soft", "fresh"),
    "dreamy": ("soft", "romantic"),
    "clean": ("minimal", "fresh"),
    "simple": ("minimal",),
    "modern": ("tech", "minimal"),
    "sleek": ("minimal", "tech"),
    "nordic": ("minimal", "calm"),
    "scandinavian": ("minimal", "calm"),
    "elegant": ("luxury",),
    "refined": ("luxury",),
    "upscale": ("luxury",),
    "premium": ("luxury", "minimal"),
    "editorial": ("luxury", "minimal"),
    "sophisticated": ("luxury",),
    "chic": ("luxury", "minimal"),
    "professional": ("trustworthy", "minimal"),
    "corporate": ("trustworthy", "minimal"),
    "reliable": ("trustworthy",),
    "serious": ("trustworthy",),
    "credible": ("trustworthy",),
    "formal": ("trustworthy", "luxury"),
    "classic": ("trustworthy", "vintage"),
    "futuristic": ("tech", "bold"),
    "digital": ("tech",),
    "cyber": ("tech", "moody"),
    "innovative": ("tech",),
    "ai": ("tech", "minimal"),
    "saas": ("trustworthy", "tech"),
    "natural": ("earthy", "fresh"),
    "organic": ("earthy", "fresh"),
    "botanical": ("fresh", "earthy"),
    "rustic": ("earthy", "warm"),
    "grounded": ("earthy", "calm"),
    "craft": ("earthy", "vintage"),
    "spring": ("fresh", "soft"),
    "summer": ("playful", "fresh"),
    "winter": ("cool", "luxury"),
    "cheerful": ("playful", "energetic"),
    "fun": ("playful",),
    "friendly": ("playful", "warm"),
    "whimsical": ("playful", "romantic"),
    "youthful": ("playful", "fresh"),
    "creative": ("playful", "bold"),
    "quirky": ("playful",),
    "dynamic": ("energetic",),
    "active": ("energetic",),
    "punchy": ("energetic", "bold"),
    "exciting": ("energetic",),
    "lively": ("energetic", "playful"),
    "vibrant": ("energetic",),
    "dramatic": ("bold", "moody"),
    "striking": ("bold",),
    "confident": ("bold",),
    "loud": ("bold", "energetic"),
    "statement": ("bold",),
    "edgy": ("bold", "moody"),
    "dark": ("moody",),
    "mysterious": ("moody",),
    "cinematic": ("moody",),
    "atmospheric": ("moody", "calm"),
    "gothic": ("moody",),
    "nocturnal": ("moody", "cool"),
    "retro": ("vintage",),
    "nostalgic": ("vintage", "warm"),
    "heritage": ("vintage",),
    "antique": ("vintage",),
    "analog": ("vintage",),
    "wabi-sabi": ("vintage", "earthy"),
    "floral": ("romantic", "fresh"),
    "tender": ("romantic", "soft"),
    "poetic": ("romantic", "vintage"),
    "feminine": ("romantic", "soft"),
    "bridal": ("romantic", "soft"),
    "wedding": ("romantic", "soft"),
    "icy": ("cool", "minimal"),
    "oceanic": ("cool", "calm"),
    "composed": ("cool", "trustworthy"),
}


def linear(h):
    return [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
            for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))]


def contrast(a, b):
    y = [sum(w * c for w, c in zip((.2126, .7152, .0722), linear(h))) for h in (a, b)]
    return (max(y) + .05) / (min(y) + .05)


def oklch(h):
    r, g, b = linear(h)
    l = (.4122214708 * r + .5363325363 * g + .0514459929 * b) ** (1 / 3)
    m = (.2119034982 * r + .6806995451 * g + .1073969566 * b) ** (1 / 3)
    s = (.0883024619 * r + .2817188376 * g + .6299787005 * b) ** (1 / 3)
    L = .2104542553 * l + .7936177850 * m - .0040720468 * s
    A = 1.9779984951 * l - 2.4285922050 * m + .4505937099 * s
    B = .0259040371 * l + .7827717662 * m - .8086757660 * s
    return L, hypot(A, B), degrees(atan2(B, A)) % 360


def to_hex(L, C, H):
    A, B = C * cos(radians(H)), C * sin(radians(H))
    l = (L + .3963377774 * A + .2158037573 * B) ** 3
    m = (L - .1055613458 * A - .0638541728 * B) ** 3
    s = (L - .0894841775 * A - 1.2914855480 * B) ** 3
    rgb = (4.0767416621 * l - 3.3077115913 * m + .2309699292 * s,
           -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s,
           -.0041960863 * l - .7034186147 * m + 1.7076147010 * s)
    out = "#"
    for c in rgb:
        c = min(max(c, 0), 1)  # out-of-gamut colors are clipped
        c = 12.92 * c if c <= .0031308 else 1.055 * c ** (1 / 2.4) - .055
        out += f"{round(c * 255):02x}"
    return out


def family(h, floor=.04):
    L, C, H = oklch(h)
    # Warm off-whites / creams behave as paper neutrals in filtering, not yellow/orange
    if L > .90 and C < .06 and 40 <= H < 105:
        return "neutral"
    if 20 <= H < 82 and L < .58 and .035 <= C < .132:
        return "brown"
    if C < floor:
        return "neutral"
    return next(n for n, (a, b) in HUES.items() if (a <= H < b if a < b else H >= a or H < b))


def plain(h):
    """Everyday color name, for shop searches and image prompts."""
    L, C, H = oklch(h)
    if L > .90:
        if C < .015:
            return "white"
        if 40 <= H < 105 and C < .06:
            return "cream"
    f = family(h, .025)  # names need a finer grey cutoff than filtering
    if f == "neutral":
        return "black" if L < .30 else "grey"
    if f == "brown":
        tone = "dark " if L < .45 else ""
        chroma = "muted " if C < .08 else ""
        return tone + chroma + "brown"
    if f in ("red", "orange", "yellow") and C < .13:
        if L < .55 and H >= 82:
            f = "olive"
        elif L < .55:
            f = "brown"
        elif C < .09 and f != "red" and not (L >= .91 and H >= 92):
            f = "olive" if (H >= 100 and L < .72 and C < .065) else "tan"
    if f == "yellow" and H >= 105 and L < .72 and C < .075:
        f = "olive"
    tone = "dark " if L < .45 else "" if C > .12 else "pale " if L > .85 else "light " if L > .72 else ""
    chroma = "muted " if C < .08 else "vivid " if C > .17 else ""
    return tone + chroma + f


def distance(a, b):
    """How different two colors look (OKLab)."""
    (L1, C1, H1), (L2, C2, H2) = oklch(a), oklch(b)
    return hypot(L1 - L2, C1 * cos(radians(H1)) - C2 * cos(radians(H2)),
                 C1 * sin(radians(H1)) - C2 * sin(radians(H2)))


def strength(h):
    """Visual salience for ordering swatches (calmest first -> strongest accent last)."""
    L, C, _ = oklch(h)
    return C - .2 * abs(L - .55)


def roles(colors, hues=None, brand=None, with_hues=None):
    """Pick primary (UI action/lead) and accent; avoid selecting pale paper over ink/color."""
    def role_score(h, allow_silver=False):
        L, C, _ = oklch(h)
        s = strength(h)
        if L >= .88 and C <= .065:
            s -= .10
        elif C < .025 and L > (.86 if allow_silver else .75):
            s -= .12
        return s

    pool = [c for c in colors if family(c) in hues] if hues else colors
    if not pool:
        pool = colors
    primary = brand or max(pool, key=role_score)
    rest = [c for c in colors if c.lower() != primary.lower()]
    if not rest:
        return primary, primary

    def acc_score(h):
        s = role_score(h, allow_silver=True)
        if with_hues and family(h) in with_hues:
            s += .08
        if brand:
            d = distance(h, primary)
            if d < .07:
                s -= .18
            elif d < .14 or family(h) == family(primary):
                s -= .08
        return s

    return primary, max(rest, key=acc_score)


def _is_warm_hue(H):
    return H < 108 or H >= 335


def _is_cool_hue(H):
    return 165 <= H < 315


def _clamp(x):
    return max(0.0, min(1.0, x))


def _palette_stats(colors):
    lch = [oklch(c) for c in colors]
    Ls = [x[0] for x in lch]
    Cs = [x[1] for x in lch]
    fams = [family(c) for c in colors]
    chrom = [(L, C, H, f) for (L, C, H), f in zip(lch, fams) if f != "neutral" and C >= .035]
    temp_chrom = [(L, C, H, f) for (L, C, H), f in zip(lch, fams)
                  if C >= .03 and not (L > .90 and C < .06 and 40 <= H < 105)]
    chrom_Cs = [x[1] for x in chrom] or [0.0]
    warm_chrom = [x for x in temp_chrom if _is_warm_hue(x[2])]
    cool_chrom = [x for x in temp_chrom if _is_cool_hue(x[2])]
    return {
        "lch": lch,
        "Ls": Ls,
        "Cs": Cs,
        "fams": fams,
        "mean_L": sum(Ls) / len(Ls),
        "min_L": min(Ls),
        "max_L": max(Ls),
        "spread": max(Ls) - min(Ls),
        "max_C": max(Cs),
        "chrom": chrom,
        "temp_chrom": temp_chrom,
        "mean_chrom_C": sum(chrom_Cs) / len(chrom_Cs),
        "chrom_fams": {x[3] for x in chrom},
        "has_paper": any(L >= .88 and C <= .06 for L, C, _ in lch),
        "has_black": any(L <= .24 and C <= .025 for L, C, _ in lch),
        "warm_frac": len(warm_chrom) / max(len(temp_chrom), 1),
        "cool_frac": len(cool_chrom) / max(len(temp_chrom), 1),
    }


def look_scores(colors, primary):
    """Graded 0..1 fit score for each look across whole-palette harmony."""
    st = _palette_stats(colors)
    fams = st["fams"]
    lch = st["lch"]
    mean_L, min_L, spread, max_C = st["mean_L"], st["min_L"], st["spread"], st["max_C"]
    mean_chrom_C = st["mean_chrom_C"]
    n_hues = len(st["chrom_fams"])
    has_paper, has_black = st["has_paper"], st["has_black"]
    warm_frac, cool_frac = st["warm_frac"], st["cool_frac"]
    pf = family(primary)

    s = {}
    s["calm"] = (
        0.0 if max_C > .125 or mean_chrom_C > .105 else
        _clamp((.125 - max_C) / .07) * .55 +
        _clamp((.105 - mean_chrom_C) / .06) * .25 +
        (.10 if not has_black else 0.0) +
        (.10 if n_hues <= 2 else 0.0)
    )
    s["soft"] = (
        0.0 if max_C > .135 or mean_L < .66 or min_L < .30 else
        _clamp((mean_L - .66) / .22) * .35 +
        _clamp((.135 - max_C) / .08) * .40 +
        _clamp((min_L - .30) / .30) * .25
    )
    s["minimal"] = (
        0.0 if n_hues > 2 or spread < .28 or (n_hues >= 1 and max_C > .165 and has_black and len(colors) == 2) else
        _clamp((2.5 - n_hues) / 2.0) * .35 +
        _clamp((spread - .28) / .45) * .30 +
        _clamp((.15 - mean_chrom_C) / .11) * .25 +
        (.10 if len(colors) <= 3 else 0.0)
    )
    has_lush_dark = min_L <= .45
    rich_chroma = 1.0 - abs(mean_chrom_C - .085) / .085
    has_jewel_or_paper = any(f in ("blue", "purple", "red", "brown", "yellow") for f in st["chrom_fams"]) or has_paper
    s["luxury"] = (
        0.0 if (not has_lush_dark or max_C > .165 or mean_chrom_C > .145
                or (n_hues >= 3 and max_C > .14) or n_hues == 0) else
        _clamp((.45 - min_L) / .14) * .28 +
        _clamp(rich_chroma) * .32 +
        _clamp((spread - .25) / .45) * .22 +
        (.18 if has_jewel_or_paper and not any(f == "yellow" and C > .16 for f, (_, C, _) in zip(fams, lch)) else 0.0)
    )
    has_trust = any(f in ("blue", "teal") and L < .68 for (L, _, _), f in zip(lch, fams))
    s["trustworthy"] = (
        0.0 if (not has_trust or max_C > .15 or n_hues > 3
                or any(f == "yellow" and C > .145 for f, (_, C, _) in zip(fams, lch))) else
        .40 +
        _clamp((.14 - max_C) / .09) * .30 +
        _clamp((spread - .25) / .45) * .20 +
        (.10 if has_paper or "neutral" in fams else 0.0)
    )
    has_tech = any(f in ("blue", "teal", "purple") and C >= .06 for (_, C, _), f in zip(lch, fams))
    s["tech"] = (
        0.0 if (not has_tech or pf in ("brown", "orange") or warm_frac > .45
                or (any(f == "yellow" and C > .16 for f, (_, C, _) in zip(fams, lch)) and n_hues >= 3)) else
        .35 +
        (.25 if pf in ("blue", "teal", "purple") else .05) +
        (.20 if min_L <= .46 else .05) +
        _clamp(cool_frac) * .20
    )
    earth_fams = {"brown", "orange", "yellow", "green", "red", "neutral"}
    s["earthy"] = (
        0.0 if (max_C > .155 or mean_chrom_C > .13 or (has_black and max_C > .14)
                or not any(f in ("brown", "green", "orange") for f in fams)
                or sum(f in earth_fams for f in fams) < len(fams) - 1) else
        .30 +
        (.20 if any(f == "brown" for f in fams) else 0.0) +
        (.15 if any(f in ("green", "orange") for f in fams) else 0.0) +
        _clamp((.14 - mean_chrom_C) / .09) * .20 +
        (.15 if sum(f in earth_fams for f in fams) == len(fams) else 0.0)
    )
    has_fresh = any(f in ("green", "teal", "blue") and L >= .55 for (L, _, _), f in zip(lch, fams))
    s["fresh"] = (
        0.0 if not has_fresh or mean_L < .58 or any(f == "brown" and L < .45 for (L, _, _), f in zip(lch, fams)) else
        .35 +
        (.25 if pf in ("green", "teal") else .10) +
        _clamp((mean_L - .58) / .25) * .25 +
        (.15 if max_C <= .15 else 0.0)
    )
    s["playful"] = (
        0.0 if (n_hues < 2 or mean_chrom_C < .105 or mean_L < .61
                or (has_black and n_hues < 3) or (any(f == "brown" for f in fams) and n_hues < 3)) else
        .30 +
        _clamp((n_hues - 1) / 2.5) * .30 +
        _clamp((mean_chrom_C - .10) / .08) * .25 +
        _clamp((mean_L - .61) / .22) * .15
    )
    warm_punch = any(f in ("red", "orange", "yellow", "pink") and C >= .145 for (_, C, _), f in zip(lch, fams))
    s["energetic"] = (
        0.0 if not warm_punch or max_C < .15 or spread < .28 or mean_L < .50 else
        .35 +
        _clamp((max_C - .145) / .08) * .35 +
        _clamp((mean_L - .50) / .30) * .20 +
        _clamp((spread - .28) / .45) * .10
    )
    s["bold"] = (
        0.0 if max_C < .135 or spread < .42 or min_L > .38 else
        .30 +
        _clamp((max_C - .13) / .09) * .25 +
        _clamp((spread - .42) / .42) * .25 +
        _clamp((.38 - min_L) / .20) * .20
    )
    has_real_warm = any(_is_warm_hue(H) and C >= .055 and L < .89 for L, C, H, _ in st["temp_chrom"])
    s["warm"] = (
        0.0 if warm_frac < .65 or not has_real_warm or (max_C > .175 and has_black) else
        .35 +
        _clamp((warm_frac - .60) / .40) * .35 +
        (.15 if has_paper or any(f in ("brown", "orange") for f in fams) else 0.0) +
        _clamp((.16 - mean_chrom_C) / .11) * .15
    )
    has_real_cool = any(_is_cool_hue(H) and C >= .05 for _, C, H, _ in st["temp_chrom"])
    s["cool"] = (
        0.0 if cool_frac < .65 or not has_real_cool else
        .40 +
        _clamp((cool_frac - .60) / .40) * .40 +
        (.20 if max_C <= .14 else 0.0)
    )
    has_rom = any(f in ("pink", "purple") for f in fams)
    s["romantic"] = (
        0.0 if not has_rom or max_C > .155 or has_black or mean_L < .52 else
        .35 +
        _clamp((.15 - max_C) / .09) * .35 +
        _clamp((mean_L - .52) / .30) * .30
    )
    s["moody"] = (
        0.0 if min_L > .36 or mean_L > .58 or max_C > .175 else
        .35 +
        _clamp((.58 - mean_L) / .26) * .40 +
        _clamp((.36 - min_L) / .20) * .25
    )
    s["vintage"] = (
        0.0 if (max_C > .155 or mean_chrom_C < .055 or mean_chrom_C > .12 or n_hues < 2
                or has_black or not (has_paper or any(f in ("brown", "yellow", "teal") for f in fams))) else
        .35 +
        _clamp(1.0 - abs(mean_chrom_C - .085) / .04) * .35 +
        (.15 if has_paper else 0.0) +
        (.15 if warm_frac > 0 and cool_frac > 0 else 0.0)
    )
    return s


def looks(colors, primary, threshold=.55):
    return {k for k, v in look_scores(colors, primary).items() if v >= threshold}


def feel_profile(colors):
    """Short human-readable temperature · brightness · saturation tag."""
    st = _palette_stats(colors)
    temp = "warm" if st["warm_frac"] >= .65 else "cool" if st["cool_frac"] >= .65 else "balanced"
    tone = "light" if st["mean_L"] >= .68 else "dark" if st["mean_L"] <= .50 else "dark-anchored" if st["min_L"] <= .38 else "mid"
    vivid = "muted" if st["max_C"] <= .11 else "vivid" if st["max_C"] >= .15 else "rich"
    return f"{temp}, {tone}, {vivid}"


def matches_filters(colors, temp=None, tone=None, vividness=None, count=None):
    if count and len(colors) != count:
        return False
    st = _palette_stats(colors)
    if temp == "warm" and (st["warm_frac"] < .60 or not st["temp_chrom"]):
        return False
    if temp == "cool" and (st["cool_frac"] < .60 or not st["temp_chrom"]):
        return False
    if temp == "neutral" and (st["warm_frac"] >= .70 or st["cool_frac"] >= .70) and st["mean_chrom_C"] > .065:
        return False
    if tone == "light" and (st["mean_L"] < .65 or st["min_L"] < .28):
        return False
    if tone == "dark" and (st["min_L"] > .36 or st["mean_L"] > .58):
        return False
    if tone == "balanced" and (st["spread"] < .38 or st["min_L"] > .44 or st["max_L"] < .72):
        return False
    if vividness == "muted" and (st["max_C"] > .12 or st["mean_chrom_C"] > .095):
        return False
    if vividness == "balanced" and (st["max_C"] > .165 or st["mean_chrom_C"] < .055):
        return False
    if vividness == "vivid" and st["max_C"] < .145:
        return False
    return True


def tokens(primary, accent, colors, dark):
    _, C, H = oklch(primary)
    tint = min(C, .012)
    bg = to_hex(.17 if dark else .98, tint, H)
    surf_L = .22 if dark else .95
    surf_tint, surf_H = tint, H
    # Keep the palette's own paper color as light bg, and match surface/text/border temperature to it
    if not dark:
        papers = [c for c in colors if oklch(c)[0] >= .94 and oklch(c)[1] <= .04]
        if papers:
            bg = max(papers, key=lambda c: oklch(c)[0])
            bg_L, bg_C, bg_H = oklch(bg)
            surf_tint = min(bg_C, .012)
            surf_H = bg_H
            surf_L = min(.95, bg_L - .03)
    surface = to_hex(surf_L, surf_tint, surf_H)
    border_L = .32 if dark else min(.88, oklch(bg)[0] - .09)

    def readable(L, c_val, h_val, ratio=4.5):
        step = .01 if dark else -.01
        while 0 < L < 1 and min(contrast(to_hex(L, c_val, h_val), x) for x in (bg, surface)) < ratio:
            L += step
        return to_hex(min(max(L, 0), 1), c_val, h_val)

    on = lambda fill: max(("#ffffff", "#000000"), key=lambda t: contrast(t, fill))
    if dark:  # deep brand colors vanish on dark pages, so lift fills to 3:1
        primary, accent = (c if min(contrast(c, x) for x in (bg, surface)) >= 3
                           else readable(*oklch(c), ratio=3) for c in (primary, accent))
    return {
        "bg": bg,
        "surface": surface,
        "text": readable(.95 if dark else .22, surf_tint * 2, surf_H),
        "text-muted": readable(.72 if dark else .48, surf_tint * 2, surf_H),
        "border": to_hex(border_L, surf_tint, surf_H),
        "primary": primary,
        "on-primary": on(primary),
        "link": readable(*oklch(primary)),
        "accent": accent,
        "on-accent": on(accent),
        "error": readable(.55, .19, 27),
        "success": readable(.55, .13, 150),
        "warning": readable(.55, .12, 70),
    }


def load():
    with open(CSV, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            colors = [row[f"hex_{i}"] for i in range(1, 5) if row.get(f"hex_{i}")]
            names = {row[f"hex_{i}"].lower(): row.get(f"color_{i}", "")
                     for i in range(1, 5) if row.get(f"hex_{i}")}
            if len(colors) >= 2 and all(HEX.fullmatch(c) for c in colors):
                yield row["slug"], row["title"], colors, names, row.get("summary", "")
            else:
                print(f"skipped bad row: {row.get('slug')}", file=sys.stderr)


def _palette_similarity(a_colors, b_colors):
    """Mean nearest-color OKLab distance between two palettes."""
    return sum(min(distance(c, d) for d in b_colors) for c in a_colors) / len(a_colors)


def search(want, hues=(), avoid=(), brand=None, n=3, near=None,
           with_hues=(), temp=None, tone=None, vividness=None, count=None, diag=None):
    all_rows = list(load())
    after_avoid = after_hue = after_near = after_feel = 0
    scored = []
    for slug, title, colors, names, summary in all_rows:
        fams = [family(c) for c in colors]
        if any(f in avoid for f in fams):
            continue
        after_avoid += 1
        if hues and not any(f in hues for f in fams):
            continue
        if with_hues and not all(h in fams for h in with_hues):
            continue
        after_hue += 1
        gap = min(distance(c, near) for c in colors) if near else 0
        if gap > .08:
            continue
        after_near += 1
        if not matches_filters(colors, temp, tone, vividness, count):
            continue
        after_feel += 1

        primary, accent = roles(colors, hues or None, brand, with_hues or None)
        shown = colors + [brand] if brand and not any(c.lower() == brand.lower() for c in colors) else colors
        # Avoid pairing --brand with palettes whose only colors clash or duplicate it
        brand_bonus = 0.0
        if brand:
            other = [c for c in colors if distance(c, brand) >= .06]
            if not other:
                continue
            max_c = max(contrast(brand, c) for c in other)
            brand_bonus = .15 if max_c >= 4.0 else .05 if max_c >= 2.2 else -.15

        scores = look_scores(shown, primary)
        if want:
            vals = [scores[w] for w in want]
            hit = sorted(w for w, v in zip(want, vals) if v >= .55)
            if not hit:
                continue
            mean_val = sum(vals) / len(vals)
            min_val = min(vals)
            key_score = (len(hit), round(mean_val + brand_bonus, 4), round(min_val, 4), -gap)
        else:
            hit = []
            spread = max(oklch(c)[0] for c in colors) - min(oklch(c)[0] for c in colors)
            key_score = (0, round(spread + brand_bonus, 4), 0.0, -gap)

        scored.append((key_score, slug, title, colors, primary, accent, hit, names, summary))

    if diag is not None:
        diag.update(total=len(all_rows), avoid=after_avoid, hue=after_hue, near=after_near, feel=after_feel, matched=len(scored))

    ranked = sorted(scored, key=lambda r: r[0], reverse=True)
    picked = []
    # Pass 1: pick distinct palettes across primary, accent, and overall palette colors
    for r in ranked:
        _, _, _, colors, prim, acc, *_ = r
        key = max(colors, key=lambda c: distance(c, near)) if near else acc if brand else prim
        L, _, H = oklch(key)
        aL, _, aH = oklch(acc)
        distinct_key = all(
            (abs(L - pl) > .09 or min(abs(H - ph), 360 - abs(H - ph)) > 22)
            or (abs(aL - al) > .12 or min(abs(aH - ah), 360 - abs(aH - ah)) > 28)
            for pl, ph, al, ah, _ in picked
        )
        distinct_set = all(_palette_similarity(colors, prev[4][3]) > .06 for prev in picked)
        if distinct_key and distinct_set:
            picked.append((L, H, aL, aH, r))
        if len(picked) == n:
            break
    # Pass 2: if strict diversity left fewer than n, top up with remaining distinct slugs
    if len(picked) < n:
        used = {p[4][1] for p in picked}
        for r in ranked:
            if r[1] not in used:
                picked.append((0, 0, 0, 0, r))
                used.add(r[1])
            if len(picked) == n:
                break
    return [p[4][1:] for p in picked]


def show(slug, title, colors, primary, accent, hit=(), names=None, summary="", theme="both", brand=None):
    names = {k.lower(): v for k, v in (names or {}).items()}
    prof = feel_profile(colors)
    brand_note = f" | brand: {brand}" if brand else ""
    print(f"\n/* {title} ({slug}) | {prof} | source: {' '.join(colors)}{brand_note} | matched: {', '.join(hit) or '-'} */")
    if summary and not slug.startswith("wada-"):
        print(f"/* {summary} */")
    modes = (False,) if theme == "light" else (True,) if theme == "dark" else (False, True)
    swatch_lines = "".join(
        f"  --swatch-{i}: {c}; /* {plain(c)}" + (f" ({names[c.lower()]})" if names.get(c.lower()) else "") + " */\n"
        for i, c in enumerate(colors, 1)
    )
    for idx, dark in enumerate(modes):
        toks = tokens(primary, accent, colors, dark)
        lines = []
        if idx == 0:
            lines.append(swatch_lines)
        for k, v in toks.items():
            note = ""
            if dark and k == "primary" and v.lower() != primary.lower():
                note = f" /* lifted from {primary} for 3:1 dark contrast */"
            elif dark and k == "accent" and v.lower() != accent.lower():
                note = f" /* lifted from {accent} for 3:1 dark contrast */"
            lines.append(f"  --{k}: {v};{note}\n")
        body = "".join(lines)
        if theme == "dark" or not dark:
            print(f":root {{\n{body}}}")
        else:
            print(f"@media (prefers-color-scheme: dark) {{ :root {{\n{body}}} }}")


def swatches(slug, title, colors, primary, accent, hit=(), names=None, summary="", **_):
    """For outfits, branding, interiors, ads, photo and video: calmest color first (largest area)."""
    names = {k.lower(): v for k, v in (names or {}).items()}
    shown = list(colors) if any(c.lower() == primary.lower() for c in colors) else list(colors) + [primary]
    ordered = sorted(shown, key=strength)
    prof = feel_profile(ordered)
    print(f"\n## {title} ({slug}) | {prof} | matched: {', '.join(hit) or '-'}")
    if summary and not slug.startswith("wada-"):
        print(summary)
    for idx, c in enumerate(ordered):
        area = ("largest area (base / ground)" if idx == 0
                else "smallest area (focal accent)" if idx == len(ordered) - 1
                else "supporting / secondary")
        orig = names.get(c.lower()) or "your color"
        print(f"- {plain(c)} {c} ({orig}) — {area}")
    pairs = [f"{plain(a)} {a} + {plain(b)} {b}" for a, b in itertools.combinations(ordered, 2)
             if contrast(a, b) >= 4.5]
    print("Readable text pairs:", "; ".join(pairs) or "none, use black or white text on a solid panel")


def catalog():
    print("# Palette catalog (for AIs that cannot run code)\n\n"
          "Generated by `palette.py --catalog`. In each line the calmest color comes first: "
          "give it the largest area. Palettes: colorcombinations.org (CC BY 4.0), after Sanzo Wada.")
    for look in LOOKS:
        print(f"\n## {look}\n")
        for _, title, colors, *_ in search([look], n=8):
            print(f"- {title}: " + ", ".join(f"{plain(c)} {c}" for c in sorted(colors, key=strength)))


def resolve_looks(raw):
    want = []
    unknown = []
    for item in (x.strip().lower() for x in raw.split(",") if x.strip()):
        if item in LOOKS:
            mapped = (item,)
        elif item in LOOK_ALIASES:
            mapped = LOOK_ALIASES[item]
        else:
            unknown.append(item)
            continue
        for m in mapped:
            if m not in want:
                want.append(m)
    return want, unknown


def parse_hues(raw):
    if not raw:
        return ()
    items = [x.strip().lower() for x in re.split(r"[,\s]+", raw) if x.strip()]
    bad = [x for x in items if x not in HUE_CHOICES]
    if bad:
        raise ValueError(f"unknown hue: {', '.join(bad)} (choose from {', '.join(HUE_CHOICES)})")
    return tuple(dict.fromkeys(items))


def selftest():
    rows = list(load())
    count = 0
    for _, _, colors, _, _ in rows:
        primary, accent = roles(colors)
        for dark in (False, True):
            t = tokens(primary, accent, colors, dark)
            for fg in ("text", "text-muted", "link", "error", "success", "warning"):
                for back in ("bg", "surface"):
                    assert contrast(t[fg], t[back]) >= 4.5, (colors, dark, fg, back)
            for k in ("primary", "accent"):
                assert contrast(t["on-" + k], t[k]) >= 4.5, (colors, dark, k)
                assert not dark or min(contrast(t[k], t["bg"]), contrast(t[k], t["surface"])) >= 3, (colors, k)
        count += 1
    assert count == 378
    assert family("#0000ff") == "blue" and family("#ff0000") == "red"
    assert family("#4B2E20") == "brown" and family("#f5ecc2") == "neutral"
    assert [plain(c) for c in ("#FFFFFF", "#111314", "#F4EEE0", "#4B2E20")] == ["white", "black", "cream", "dark muted brown"]
    assert plain("#a5c8d1") == "light muted teal" and plain("#fff200") == "vivid yellow"
    assert plain("#F9D5E0") == "pale muted pink" and plain("#ffefae") == "pale yellow"
    # Ensure neon yellow+black is excluded from earthy, soft, trustworthy, calm
    for bad_look in ("earthy", "soft", "trustworthy", "calm"):
        assert bad_look not in looks(["#fff200", "#111314"], "#fff200"), bad_look
    # Ensure every look produces at least 8 matches
    for lk in LOOKS:
        assert len(search([lk], n=8)) >= 8, lk
    assert resolve_looks("cozy,serene")[0] == ["warm", "earthy", "calm"]
    assert all(any(distance(c, "#1b2a4e") <= .08 for c in r[2]) for r in search([], near="#1b2a4e"))
    print(f"ok: {count} palettes, {len(LOOKS)} looks, light and dark")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--look", default="", help="comma list of feels or synonyms, e.g. calm,warm,cozy")
    ap.add_argument("--hue", help="hue or comma list: " + ",".join(HUE_CHOICES))
    ap.add_argument("--with", dest="with_hue", help="must also contain hue(s): " + ",".join(HUE_CHOICES))
    ap.add_argument("--avoid", nargs="+", default=[], choices=HUE_CHOICES)
    ap.add_argument("--temp", choices=("warm", "cool", "neutral"), help="color temperature")
    ap.add_argument("--tone", choices=("light", "dark", "balanced"), help="overall brightness / mood depth")
    ap.add_argument("--vividness", choices=("muted", "balanced", "vivid"), help="saturation intensity")
    ap.add_argument("--colors", type=int, choices=(2, 3, 4), help="number of colors in source palette")
    ap.add_argument("--theme", choices=("both", "light", "dark"), default="both", help="CSS theme output")
    ap.add_argument("--brand", help="existing brand color, #rrggbb, used as primary")
    ap.add_argument("--near", help="find palettes containing a color close to #rrggbb")
    ap.add_argument("--swatches", action="store_true", help="plain color list instead of CSS")
    ap.add_argument("--catalog", action="store_true")
    ap.add_argument("--slug")
    ap.add_argument("-n", type=int, default=3)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()

    want, unknown = resolve_looks(a.look)
    if unknown:
        ap.error(f"unknown look: {', '.join(unknown)}. Valid: {', '.join(LOOKS)}")
    try:
        hues = parse_hues(a.hue)
        with_hues = parse_hues(a.with_hue)
    except ValueError as e:
        ap.error(str(e))
    for flag in ("brand", "near"):
        if getattr(a, flag) and not HEX.fullmatch(getattr(a, flag)):
            ap.error(f"--{flag} must look like #1a2b3c")
    if a.brand and hues:
        ap.error("use --brand or --hue, not both")
    if a.selftest:
        return selftest()
    if a.catalog:
        return catalog()

    out = swatches if a.swatches else show
    if a.slug:
        for slug, title, colors, names, summary in load():
            if slug == a.slug:
                prim, acc = roles(colors, brand=a.brand)
                return out(slug, title, colors, prim, acc, names=names, summary=summary,
                           **({} if a.swatches else {"theme": a.theme, "brand": a.brand}))
        sys.exit(f"no palette with slug {a.slug}")

    if not (want or hues or with_hues or a.brand or a.near or a.temp or a.tone or a.vividness or a.colors):
        ap.error("give --look, --hue, --temp, --tone, --vividness, --brand, --near or --slug")

    diag = {}
    found = search(
        want, hues, set(a.avoid), a.brand, max(a.n, 1), a.near,
        with_hues=with_hues, temp=a.temp, tone=a.tone, vividness=a.vividness, count=a.colors, diag=diag,
    )
    if not found:
        sys.exit(
            f"no match ({diag.get('total', 0)} total -> {diag.get('avoid', 0)} after --avoid -> "
            f"{diag.get('hue', 0)} after --hue/--with -> {diag.get('near', 0)} after --near -> "
            f"{diag.get('feel', 0)} after --temp/--tone/--vividness/--colors -> 0 matching --look): "
            "drop --hue/--with or --temp/--tone/--vividness first, then one look"
        )
    for r in found:
        if a.swatches:
            out(*r)
        else:
            out(*r, theme=a.theme, brand=a.brand)


if __name__ == "__main__":
    main()
