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

Match palettes to **what the user is making, who it is for, and how they want it to feel**. This edition is document-only (no scripts) for browser environments like Gemini web. Take hex values only from [catalog.md](references/catalog.md) or [palettes.csv](assets/palettes.csv), never from memory.

**Preserve original palettes:** never alter, blend, recolor, or drop Sanzo Wada's original palette hexes when presenting a palette. Present every original color verbatim (for CSS, include `--swatch-1..N` with exact original hexes alongside UI tokens).

## 1. Understand need & feel (one short message if missing)

Be adaptive, not robotic:
- **If the user already gave their medium/subject AND desired feel** (or an existing color to build around), **skip asking** and move straight to Step 2. State any minor assumption (e.g. emitting both light and dark CSS modes).
- **If key details are missing**, ask **only what is missing** in one concise, plain-worded message, then wait:
  1. **What & for whom:** website/app, brand/packaging/print, room/interior, outfit, ad campaign, photo/video? Who is the audience or occasion?
  2. **How it should feel:** ask in their own words — mood/emotion (calm, cozy, luxury, dark & moody, minimal, playful, vintage, romantic, trustworthy, bold...), plus **warm vs cool**, **light/airy vs dark/moody**, and **soft/muted vs vivid**. Any brand or visual reference helps.
  3. **Keep, avoid & context:** any color they must keep (brand hex, owned garment/wall), colors or cultural meanings to avoid, and where it will be seen (screen light/dark/both, print, daylight, evening).

If the user says "you decide", choose from Step 2 and state your assumptions.

## 2. Map user intent to mood sections

The user's stated feel **always beats** generic niche defaults. Map their description to 1 or 2 of the 16 curated sections in [catalog.md](references/catalog.md):

### A. Feel, mood & atmosphere

| User wants it to feel... | Catalog section(s) to check | Filter mentally by |
|---|---|---|
| Calm, peaceful, meditative, serene, zen, unhurried | `calm` | low saturation, gentle contrast |
| Soft, gentle, pastel, delicate, airy, dreamy | `soft` | high lightness, muted tones, no stark black |
| Minimal, clean, Nordic, Scandinavian, uncluttered | `minimal` | 2 to 3 colors, 1 to 2 hues + neutral |
| Warm, cozy, inviting, sunlit, autumn | `warm`, `earthy` | reds, oranges, browns, ochres, warm cream |
| Cool, crisp, composed, oceanic, winter | `cool` | blues, teals, slate, silver, violet |
| Dark, moody, cinematic, mysterious, nocturnal | `moody` | deep dark anchors, low overall lightness |
| Luxury, editorial, refined, high-end, chic | `luxury`, `minimal` | deep anchor + restrained or jewel accents |
| Trustworthy, credible, formal, corporate, professional | `trustworthy` | navy, blue, or teal + restrained neutrals, no neon |
| Tech, modern, sleek, futuristic, digital, AI | `tech` | crisp cool blues, purples, or teals + dark/silver |
| Earthy, natural, organic, craft, wabi-sabi, grounded | `earthy` | browns, olives, moss, terracotta, warm cream |
| Fresh, botanical, spring, clean-living | `fresh` | clear greens, teals, sky blues + light ground |
| Romantic, floral, tender, poetic, bridal | `romantic` | blush, dusty pink, lavender, wisteria, cream |
| Vintage, retro, nostalgic, heritage, analog | `vintage` | dusty muted pigments mixing warm and cool |
| Playful, cheerful, friendly, whimsical, summer | `playful` | 2 to 4 cheerful hues, bright lightness |
| Energetic, dynamic, punchy, vibrant, active | `energetic` | vivid warm reds, oranges, yellows, high energy |
| Bold, dramatic, high-contrast, statement, edgy | `bold` | wide light-to-dark range + commanding accent |

### B. Subject / occasion starting points

| Subject / occasion | Starting section(s) | Hue / tone to favor |
|---|---|---|
| Finance, B2B SaaS, legal | `trustworthy`, `minimal` | blue or teal |
| AI, developer tools, cybersecurity | `tech`, `minimal` or `moody` | blue, purple, or teal |
| Health, wellness, therapy, spa | `calm`, `soft` | teal or green |
| Skincare, beauty, bridal, florals | `soft`, `romantic` or `luxury` | pink or purple |
| Cafe, bakery, restaurant, hospitality | `warm`, `earthy` or `energetic` | warm browns, orange, red |
| Eco, farming, ceramics, outdoor | `earthy`, `fresh` | green or brown |
| Kids, games, creator products | `playful`, `bold` | multi-hue |
| Luxury fashion, architecture, gallery | `luxury`, `minimal` or `moody` | 2 to 3 colors |
| Fitness, events, launches, nightlife | `energetic`, `bold` or `moody` | red or orange |
| Editorial print, indie brand, bookstore | `vintage`, `warm` | muted or balanced |
| Home interior / living space | `calm`, `warm` or `earthy` | light or balanced |
| Job interview, office wear | `trustworthy`, `minimal` | blue |
| Casual, weekend, autumn/travel outfit | `warm`, `earthy` or `calm` | brown or green |
| Party, evening event | `bold`, `luxury` or `moody` | deep anchors |
| Wedding guest, spring festive | `romantic`, `soft` or `playful` | light tones |

- **Higher-budget / premium positioning:** prefer fewer hues and restrained saturation (`luxury` or `minimal`).
- **Dashboards / data-heavy UI:** add `minimal`; keep color for primary actions and semantic status rather than decoration.
- **Cultural meaning:** verify color symbolism in the user's region (white, black, red, and yellow carry distinct wedding, mourning, luck, and authority meanings across cultures).

## 3. Pick

1. Start with [catalog.md](references/catalog.md): find the section(s) matching Step 2. Each line lists the calmest color first (largest area) through the strongest accent last.
2. When the user wants a **specific brand/owned color to match**, wants to **avoid a hue**, wants **exact 2, 3, or 4 colors**, or wants options beyond the curated catalog, search [palettes.csv](assets/palettes.csv) (`slug`, `title`, `summary`, `color_count`, `hex_1..hex_4`, `color_1..color_4`).
   - Ignore the `moods` and `dominant_hue` columns in `assets/palettes.csv`, which are unreliable. Judge palettes by their actual hex values and pigment names.
   - **Never drop** a user's brand color, owned garment/wall color, or "avoid" color without asking. If nothing matches every constraint, relax the preferred hue or secondary mood first and tell the user clearly.
3. Choose **3 genuinely distinct** candidates (varied hues, temperatures, or lightness), not near-duplicates.
4. For websites or apps, keep the original hexes intact and pick the richest non-paper color as `--primary`, a contrasting partner as `--accent`, and a cream/white color (if present) as light `--bg`.

## 4. Present

Offer **2 to 3 genuinely distinct options**. For each option give:
1. **Name & feel profile** (warm/cool/balanced, light/dark/dark-anchored, muted/rich/vivid, plus the Sanzo Wada / Japanese origin when helpful).
2. **Why it fits *their* need & desired feel** in 1 to 2 sentences (connecting warmth, brightness, contrast, and saturation to their audience).
3. **Every original color:** plain everyday name, exact hex, original pigment name (when available in `palettes.csv`), and **where it goes** (aiming for ~60% ground/background, ~30% supporting surface/text, ~10% focal accent).

**Recommend one** clearly and name its trade-off (for example, quieter authority vs stronger punch, or pale cards needing crisp borders). Let the user choose, and invite quick tweaks ("want it warmer, darker/moodier, softer, bolder, or pared down to 2 colors?").

## 5. Apply & refine

- **Website or app:** read [applying-color.md](references/applying-color.md) before writing CSS or tokens. Include every exact original hex as `--swatch-1..N` and ensure derived UI colors meet WCAG 2.2 AA contrast.
- **Brand/packaging/print, interiors, outfits, ads, photo, video, or AI prompts:** read the matching section of [other-media.md](references/other-media.md).
- **Iterating on feedback:** select a better-matching palette from [catalog.md](references/catalog.md) or [palettes.csv](assets/palettes.csv) (warmer, cooler, darker, softer, fewer colors) rather than modifying Sanzo Wada's original hexes.

## Data and attribution

`assets/palettes.csv` comes from `colorcombinations.org` (CC BY 4.0). The 348 `wada-` palettes are Sanzo Wada plates; the other 30 are `colorcombinations.org` originals inspired by his method (do not credit those 30 to him). Sanzo Wada plate digitisation: `mattdesl/dictionary-of-colour-combinations` (MIT). Credit both and Sanzo Wada if palettes are redistributed as a collection.
