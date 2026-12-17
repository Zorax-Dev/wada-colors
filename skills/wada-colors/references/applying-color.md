# Applying a palette

## Token roles

| Token | Use | Not for |
|---|---|---|
| `--swatch-1..N` | exact untouched Wada palette colors (for illustrations, section accents, borders) | altering or dropping original palette hues |
| `--bg` | page background | |
| `--surface` | cards, inputs, menus, alternate sections | |
| `--text` | headings and body | |
| `--text-muted` | captions, help text, input borders | disabled state |
| `--border` | decorative dividers | input or control edges (too faint) |
| `--primary` | main button and active state fill | small text on `--bg` |
| `--on-primary` | text and icons on `--primary` | |
| `--link` | links, outline buttons, focus ring | |
| `--accent` | badges, highlights, illustration | text, or the only signal of anything |
| `--on-accent` | text on `--accent` | |
| `--error` `--success` `--warning` | status only | branding |

## Proportion

About 60% bg, 30% surface and text, 10% primary plus accent. One primary button per view. Extra palette colors go to illustration or section tints.

## Accessibility (WCAG 2.2 AA, not optional)

- Normal text 4.5:1. Large text (24px, or 18.66px bold), control edges, icons and focus rings 3:1.
- The script guarantees: text and muted and link and status colors on bg and surface at 4.5:1; on-primary and on-accent on their fills at 4.5:1.
- Dark mode lightens `--primary` and `--accent` to 3:1 against the page when needed, so they can differ from the source hex.
- Not guaranteed in light mode: `--primary` or `--accent` against the page. If a button or badge edge must be seen and the fill is pale, add a `--text-muted` border.
- Never color alone: errors get an icon and text, links in body copy get an underline.
- Always a visible focus style: `:focus-visible { outline: 2px solid var(--link); outline-offset: 2px; }`
- Text over images or gradients: check the lightest and darkest point, or add a solid scrim.

## States

Derive, do not pick new colors. Mix away from the label color, so label contrast only goes up:

- White `--on-primary`: hover `color-mix(in oklab, var(--primary) 90%, black)`, pressed 82%.
- Black `--on-primary`: same with `white`.
- Disabled: `opacity: .5` plus the `disabled` attribute.

## Light and dark

The script emits both via `@media (prefers-color-scheme: dark)`. Use `--theme light` or `--theme dark` if only one theme is wanted; add a manual toggle only if asked.

## Charts

Brand palettes are not data palettes. Use a color-blind-safe series scale and label series directly.

## Before handing over

- View in grayscale: is the main action still the most prominent thing?
- Run a color-blindness simulator on status and chart colors.
- Check one real screen, light and dark, not only swatches.
- If the user asks for a mood shift (warmer, softer, darker, fewer colors), re-run `palette.py` with `--temp`, `--tone`, `--vividness`, or `--colors` rather than inventing random hexes.
