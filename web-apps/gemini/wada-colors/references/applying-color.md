# Applying a palette

## Token roles

| Token | Use | Not for |
|---|---|---|
| `--swatch-1..N` | exact untouched Wada palette colors (for illustrations, section accents, borders) | altering or dropping original palette hues |
| `--bg` | page background (use the palette's cream/white paper hex in light mode if it has one) | |
| `--surface` | cards, inputs, menus, alternate sections (match temperature to `--bg`, slightly darker in light mode or slightly lighter in dark mode) | |
| `--text` | headings and body | |
| `--text-muted` | captions, help text, input borders | disabled state |
| `--border` | decorative dividers | input or control edges (too faint) |
| `--primary` | main button and active state fill (prefer richest non-paper color from the palette) | small text on `--bg` if contrast is under 4.5:1 |
| `--on-primary` | `#ffffff` or `#000000` (whichever hits higher contrast on `--primary`) | |
| `--link` | links, outline buttons, focus ring (darkened in light mode or lightened in dark mode to hit 4.5:1) | |
| `--accent` | badges, highlights, illustration | text, or the only signal of anything |
| `--on-accent` | `#ffffff` or `#000000` on `--accent` | |
| `--error` `--success` `--warning` | status only (choose muted red, green, amber meeting 4.5:1) | branding |

## Proportion

About 60% bg, 30% surface and text, 10% primary plus accent. One primary button per view. Extra palette colors go to illustration or section tints.

## Accessibility (WCAG 2.2 AA, not optional)

- Normal text 4.5:1. Large text (24px, or 18.66px bold), control edges, icons and focus rings 3:1.
- Never alter the original `--swatch-1..N` hexes. If a dark `--primary` or `--accent` disappears against a dark background (under 3:1), create a lifted dark-mode fill and note `/* lifted from #xxxxxx for 3:1 dark contrast */`.
- In light mode, if a pale `--primary` or `--accent` blends into `--bg`, add a `--text-muted` border so the edge stays visible.
- Never color alone: errors get an icon and text, links in body copy get an underline.
- Always a visible focus style: `:focus-visible { outline: 2px solid var(--link); outline-offset: 2px; }`
- Text over images or gradients: check the lightest and darkest point, or add a solid scrim.

## States

Derive, do not pick new colors. Mix away from the label color, so label contrast only goes up:

- White `--on-primary`: hover `color-mix(in oklab, var(--primary) 90%, black)`, pressed 82%.
- Black `--on-primary`: same with `white`.
- Disabled: `opacity: .5` plus the `disabled` attribute.

## Light and dark

Emit light and dark using `@media (prefers-color-scheme: dark)` unless the user asks for light-only or dark-only. Add a manual theme toggle only if asked.

## Charts

Brand palettes are not data palettes. Use a color-blind-safe series scale and label series directly.

## Before handing over

- Confirm every original Sanzo Wada hex is listed unchanged.
- View in grayscale: is the main action still the most prominent thing?
- Check contrast on both light and dark screens (4.5:1 for text, 3:1 for UI/large text).
- If the user asks for a mood shift (warmer, softer, darker, fewer colors), pick a better-matching palette from `references/catalog.md` or `assets/palettes.csv` rather than inventing random hexes.
