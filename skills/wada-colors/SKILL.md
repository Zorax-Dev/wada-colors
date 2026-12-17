---
name: wada-colors
description: >-
  Chooses tailored color palettes and explains how to apply them for websites, apps,
  brands, packaging, interiors, outfits, ad campaigns, video, and photography using 378
  bundled palettes (mostly Sanzo Wada). Use whenever someone asks what colors to use or
  wear, what goes with a color, wants brand/UI/room/outfit colors, or describes how
  something should "feel" (calm, cozy, dark & moody, luxury, vintage, energetic,
  minimal, romantic...), even if they never say "palette".
---

# Wada Colors

Match palettes to **what the user is making, who it is for, and how they want it to feel**. All palettes are bundled in `assets/palettes.csv` (left strictly untouched); take hex values only from [palette.py](scripts/palette.py) or [catalog.md](references/catalog.md), never from memory.

**Preserve original palettes:** never alter, blend, recolor, or drop Sanzo Wada's original palette hexes when presenting a palette. Present every original color verbatim (CSS mode also outputs `--swatch-1..N` with exact original hexes alongside UI tokens).

## 1. Understand need & feel (one short message if missing)

Be adaptive, not robotic:
- **If the user already gave their medium/subject AND desired feel** (or an existing color to build around), **skip asking** and move straight to Step 2. State any minor assumption (e.g. emitting both light and dark CSS modes).
- **If key details are missing**, ask **only what is missing** in one concise, plain-worded message, then wait:
  1. **What & for whom:** website/app, brand/packaging/print, room/interior, outfit, ad campaign, photo/video? Who is the audience or occasion?
  2. **How it should feel:** ask in their own words (not a rigid quiz) — mood/emotion (calm, cozy, luxury, dark & moody, minimal, playful, vintage, romantic, trustworthy, bold...), plus **warm vs cool**, **light/airy vs dark/moody**, and **soft/muted vs vivid**. Any brand or visual reference helps.
  3. **Keep, avoid & context:** any color they must keep (brand hex, owned garment/wall), colors or cultural meanings to avoid, and where it will be seen (screen light/dark/both, print, daylight, evening).

If the user says "you decide", choose from Step 2 and state your assumptions.

## 2. Translate user intent into flags

The user's stated feel **always beats** generic niche defaults. Combine `--look` with orthogonal feel flags (`--temp`, `--tone`, `--vividness`, `--colors`) when the user specifies warmth, brightness, saturation, or simplicity.

### A. Feel, mood & atmosphere

`--look` accepts 16 core looks (`calm`, `soft`, `minimal`, `luxury`, `trustworthy`, `tech`, `earthy`, `fresh`, `playful`, `energetic`, `bold`, `warm`, `cool`, `romantic`, `moody`, `vintage`) **plus** common natural words (`cozy`, `serene`, `zen`, `clean`, `modern`, `nordic`, `editorial`, `corporate`, `natural`, `organic`, `cheerful`, `dramatic`, `dark`, `retro`, `nostalgic`, `pastel`, `floral`, `autumn`, `spring`, `summer`, `winter`, etc.):

| User wants it to feel... | `--look` | Optional orthogonal flags |
|---|---|---|
| Calm, peaceful, meditative, unhurried | `calm` | `--vividness muted` |
| Soft, gentle, pastel, delicate, airy | `soft` | `--tone light --vividness muted` |
| Minimal, clean, Scandinavian, uncluttered | `minimal` | `--colors 2` or `3` |
| Warm, cozy, inviting, sunlit, autumn | `warm` or `warm,earthy` | `--temp warm` |
| Cool, crisp, composed, oceanic, winter | `cool` | `--temp cool` |
| Dark, moody, cinematic, mysterious, nocturnal | `moody` | `--tone dark` |
| Luxury, editorial, refined, high-end | `luxury` or `luxury,minimal` | `--vividness balanced` |
| Trustworthy, credible, formal, professional | `trustworthy` | `--temp cool` or `--tone balanced` |
| Tech, modern, sleek, futuristic, digital | `tech` | `--theme dark` or `both` |
| Earthy, natural, organic, craft, grounded | `earthy` | `--temp warm --vividness muted` |
| Fresh, botanical, springlike, clean-living | `fresh` | `--tone light` |
| Romantic, floral, tender, poetic, dreamy | `romantic` | `--tone light --vividness muted` |
| Vintage, retro, nostalgic, heritage, wabi-sabi | `vintage` | `--vividness muted` or `balanced` |
| Playful, cheerful, friendly, imaginative | `playful` | `--tone light` or `--vividness vivid` |
| Energetic, dynamic, punchy, vibrant, active | `energetic` | `--vividness vivid` |
| Bold, dramatic, high-contrast, statement | `bold` | `--tone balanced` or `--vividness vivid` |

### B. Subject / occasion starting points

| Subject / occasion | Starting `--look` | `--hue` / `--temp` to try |
|---|---|---|
| Finance, B2B SaaS, legal | `trustworthy,minimal` | `--hue blue` or `teal` |
| AI, developer tools, cybersecurity | `tech,minimal` or `tech,moody` | `--hue blue`, `purple`, or `teal` |
| Health, wellness, therapy, spa | `calm,soft` | `--hue teal` or `green` |
| Skincare, beauty, bridal, florals | `soft,romantic` or `soft,luxury` | `--hue pink` or `purple` |
| Cafe, bakery, restaurant, hospitality | `warm,earthy` or `energetic,earthy` | `--temp warm`, `--hue orange` or `red` |
| Eco, farming, ceramics, outdoor | `earthy,fresh` | `--hue green` or `brown` |
| Kids, games, creator products | `playful,bold` | none (multi-hue) |
| Luxury fashion, architecture, gallery | `luxury,minimal` or `luxury,moody` | `--colors 2` or `3` |
| Fitness, events, launches, nightlife | `energetic,bold` or `bold,moody` | `--hue red` or `orange` |
| Editorial print, indie brand, bookstore | `vintage,warm` or `vintage` | `--vividness balanced` |
| Home interior / living space | `calm,warm` or `earthy,calm` | `--tone light` or `balanced` |
| Job interview, office wear | `trustworthy,minimal` | `--hue blue` |
| Casual, weekend, autumn/travel outfit | `warm,earthy` or `earthy,calm` | `--hue brown` or `green` |
| Party, evening event | `bold,luxury` or `luxury,moody` | none |
| Wedding guest, spring festive | `romantic,soft` or `soft,playful` | `--tone light` |

- **Higher-budget / premium positioning:** prefer fewer hues and restrained chroma (`--vividness muted` or `balanced`, add `luxury` or `minimal`).
- **Dashboards / data-heavy UI:** add `minimal`; keep color for primary actions and semantic status rather than decoration.
- **Cultural meaning:** verify color symbolism in the user's region (e.g., white, black, red, and yellow carry distinct wedding, mourning, luck, and authority meanings across cultures).

## 3. Pick

Run [palette.py](scripts/palette.py) to search across all 378 palettes:

```bash
python3 scripts/palette.py --look calm,soft --hue teal --avoid red          # website: light + dark CSS tokens
python3 scripts/palette.py --look tech,moody --theme dark                   # dark-only website tokens
python3 scripts/palette.py --look luxury --brand "#0f4c81" --with yellow    # keep brand color, pair with gold/yellow
python3 scripts/palette.py --look warm,cozy --tone light --swatches         # café, interior, print, outfit
python3 scripts/palette.py --near "#4C5D3F" --look earthy --swatches        # build around owned color/garment
```

Key flags:
- `--swatches` for anything other than a website or app (prints plain color names, hexes, Wada pigment names, area hints, and readable text pairs).
- `--theme {both,light,dark}` controls CSS output (`both` by default).
- `--hue` and `--avoid` and `--with` accept: `red orange brown yellow green teal blue purple pink` (`--hue` also accepts comma lists like `blue,teal`; `--with` enforces a second hue).
- `--temp {warm,cool,neutral}`, `--tone {light,dark,balanced}`, `--vividness {muted,balanced,vivid}`, `--colors {2,3,4}` refine feel independently.
- `--brand` keeps their hex as `--primary`; `--near` finds palettes containing a close match (prefer `--near` for garments, products, and rooms).
- `--slug NAME` reprints one specific palette; `-n 6` widens candidates if you want more variety to judge against the user's brief.
- **No match:** drop `--hue`/`--with` or `--temp`/`--tone`/`--vividness` first, then drop one `--look`. **Never drop `--avoid`, `--brand`, or `--near` without asking.**
- **Web sandboxes (ChatGPT / Claude code execution):** if files sit flat in `/mnt/data/`, run `python3 /mnt/data/palette.py ...` (`palette.py` automatically finds `/mnt/data/palettes.csv`).
- **Cannot run Python (e.g. Gemini Gems or chat-only):** pick from [catalog.md](references/catalog.md) or search `assets/palettes.csv` directly. Do not load the entire CSV into context unnecessarily, and ignore its `moods` and `dominant_hue` columns (use the rules in Step 2 and the reference guides instead).

## 4. Present

Offer **2–3 genuinely distinct options** (varied directions, not near-duplicates). For each option give:
1. **Name & feel profile** (plus the Sanzo Wada / Japanese origin when helpful).
2. **Why it fits *their* need & desired feel** in 1–2 sentences (connecting warmth, brightness, contrast, and saturation to their audience).
3. **Every color:** plain everyday name, exact hex, original pigment name, and **where it goes** (aiming for ~60% ground/background, ~30% supporting surface/text, ~10% focal accent).

**Recommend one** clearly and name its trade-off (e.g., quieter authority vs higher punch, or pale cards needing crisp borders). Let the user choose, and offer a quick adjustment path (*"too bright? want it warmer, moodier, or simpler?"*).

## 5. Apply & refine

- **Website or app:** read [applying-color.md](references/applying-color.md) before writing CSS or tokens. Paste the generated tokens unchanged; if you ever edit a value, recheck WCAG 2.2 AA contrast.
- **Brand/packaging/print, interiors, outfits, ads, photo, video, or AI prompts:** read the matching section of [other-media.md](references/other-media.md).
- **Iterating on feedback:** translate feedback directly into a fresh `palette.py` run (`--vividness muted`/`vivid`, `--temp warm`/`cool`, `--tone dark`/`light`, `--colors 2`/`3`, `--avoid ...`) rather than inventing arbitrary hex edits.

## Data and attribution

`assets/palettes.csv` comes from `colorcombinations.org` (CC BY 4.0). The 348 `wada-` palettes are Sanzo Wada plates; the other 30 are `colorcombinations.org` originals inspired by his method (do not credit those 30 to him). Sanzo Wada plate digitisation: `mattdesl/dictionary-of-colour-combinations` (MIT). Credit both and Sanzo Wada if palettes are redistributed as a collection.
