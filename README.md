<p align="center">
  <img src="assets/banner.svg" width="420" alt="wada-colors swatches" />
</p>
<p align="center">
  <em>~ Real palettes. Never generic AI colors.</em>
</p>
<p align="center">
  An agent skill that picks from 378 Sanzo Wada and Japanese palettes based on what you are making and how you want it to feel
</p>

<p align="center">
  <a href="https://github.com/Zorax-Dev/wada-colors">
    <img src="https://img.shields.io/github/stars/Zorax-Dev/wada-colors?style=flat-square&color=FDF4EC&label=Stars" />
  </a>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/Palettes-378-1B2A4E?style=flat-square" />
  <img src="https://img.shields.io/badge/Contrast-WCAG%20AA-3A7D7B?style=flat-square" />
  <img src="https://img.shields.io/badge/Source-Sanzo%20Wada-9A2A2A?style=flat-square" />
  <img src="https://img.shields.io/badge/Install-npx%20skills-5E4A8C?style=flat-square" />
</p>
<p align="center">
  <a href="#installation">Installation</a>&nbsp;&nbsp;&nbsp;
  <a href="#usage">Usage</a>&nbsp;&nbsp;&nbsp;
  <a href="#options">Options</a>&nbsp;&nbsp;&nbsp;
  <a href="#credits">Credits</a>
</p>

<br />

<h2 id="installation">
  <a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.herokuapp.com?font=Lexend&weight=900&size=28&pause=1000&color=1B2A4E&width=435&height=41&lines=INSTALLATION" alt="Typing SVG" /></a>
</h2>

Install with `npx skills` directly from GitHub (`Zorax-Dev/wada-colors`). Once installed, it indexes on [skills.sh](https://skills.sh) automatically.

**Install to current project**
```bash
npx skills add Zorax-Dev/wada-colors
```

**Install globally (all projects)**
```bash
npx skills add Zorax-Dev/wada-colors -g
```

**Install for specific agents (Antigravity, Claude Code, Cursor, Codex, etc.)**
```bash
# Antigravity only (global)
npx skills add Zorax-Dev/wada-colors -g -a antigravity

# Pick multiple agents
npx skills add Zorax-Dev/wada-colors -g -a antigravity claude-code cursor

# Install for all detected agents without prompts
npx skills add Zorax-Dev/wada-colors -g --all
```

Supported `-a` agent names include `antigravity`, `claude-code`, `cursor`, `codex`, `gemini-cli`, `opencode`, and `github-copilot` (or `*` for all).

**Preview skill before installing or clone manually**
```bash
npx skills add Zorax-Dev/wada-colors --list
```
```bash
git clone https://github.com/Zorax-Dev/wada-colors.git
cd wada-colors
python3 skills/wada-colors/scripts/palette.py --selftest
```

> [!TIP]
> Add `-y` to skip confirmation prompts, or `-p` to force project level install. Python 3 standard library only, no extra packages needed.

### Web apps (Claude, ChatGPT, Gemini)

| Platform | Setup |
|---|---|
| **Claude.ai (Skills)** | Enable Code Execution and Skills in Settings, then upload [wada-colors.zip](web-apps/wada-colors.zip) under **Settings > Customize > Skills > Upload a skill** |
| **Claude.ai (Projects)** | Paste [INSTRUCTIONS.txt](web-apps/INSTRUCTIONS.txt) into Project Instructions and upload `skills/wada-colors/assets/palettes.csv` + [wada-colors-knowledge.txt](web-apps/wada-colors-knowledge.txt) |
| **ChatGPT Web (GPTs / Projects)** | Paste [INSTRUCTIONS.txt](web-apps/INSTRUCTIONS.txt), enable **Code Interpreter**, and upload `skills/wada-colors/scripts/palette.py`, `skills/wada-colors/assets/palettes.csv`, and [wada-colors-knowledge.txt](web-apps/wada-colors-knowledge.txt) |
| **Gemini Web (Skills)** | Upload the script free [wada-colors-gemini.zip](web-apps/gemini/wada-colors-gemini.zip) (or the [folder](web-apps/gemini/wada-colors)) under **Customize > Skills > Upload** |
| **Gemini Web (Gems)** | Create a Gem, paste [INSTRUCTIONS.txt](web-apps/INSTRUCTIONS.txt), and upload `skills/wada-colors/assets/palettes.csv` + [wada-colors-knowledge.txt](web-apps/wada-colors-knowledge.txt) under **Knowledge** |

<br />

<h2 id="usage">
  <a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.herokuapp.com?font=Lexend+Giga&weight=900&size=29&pause=1000&color=1B2A4E&width=435&height=43&lines=USAGE" alt="Typing SVG" /></a>
</h2>

**With an AI agent**

Tell it what you are building and how it should feel (calm, cozy, dark and moody, vintage, trustworthy, playful, etc.). It keeps Sanzo Wada's original hexes intact and outputs CSS tokens or plain swatches.

**Direct CLI usage**
```bash
# Website CSS tokens (light + dark)
python3 skills/wada-colors/scripts/palette.py --look calm,soft --hue teal

# Dark only UI tokens
python3 skills/wada-colors/scripts/palette.py --look tech,moody --theme dark

# Non web media (outfits, interiors, print, branding, ads, photo)
python3 skills/wada-colors/scripts/palette.py --look warm,cozy --tone light --swatches

# Keep a brand hex and pair it with another hue
python3 skills/wada-colors/scripts/palette.py --look luxury --brand "#0f4c81" --with yellow

# Match around an existing garment, wall, or product color
python3 skills/wada-colors/scripts/palette.py --near "#4C5D3F" --look earthy --swatches
```

<br />

<h2 id="options">
  <a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.herokuapp.com?font=Lexend+Giga&weight=900&size=29&pause=1000&color=1B2A4E&width=435&height=43&lines=OPTIONS" alt="Typing SVG" /></a>
</h2>

**Available looks (`--look`):** `calm`, `soft`, `minimal`, `luxury`, `trustworthy`, `tech`, `earthy`, `fresh`, `playful`, `energetic`, `bold`, `warm`, `cool`, `romantic`, `moody`, `vintage` (plus synonyms like `cozy`, `nordic`, `retro`, `pastel`, `dark`, `autumn`, `bridal`)

| Flag | Values / Purpose |
|---|---|
| `--look` | Comma list of moods or synonyms (`cozy,warm`, `trustworthy,minimal`) |
| `--hue` | `red`, `orange`, `brown`, `yellow`, `green`, `teal`, `blue`, `purple`, `pink` |
| `--with` | Require a second hue alongside `--hue` or `--brand` |
| `--avoid` | Exclude one or more hues |
| `--temp` | `warm`, `cool`, `neutral` |
| `--tone` | `light`, `dark`, `balanced` |
| `--vividness` | `muted`, `balanced`, `vivid` |
| `--colors` | Exact palette size: `2`, `3`, or `4` |
| `--theme` | CSS output mode: `both`, `light`, `dark` |
| `--brand` | Keep your `#rrggbb` color as `--primary` |
| `--near` | Find palettes containing a color close to `#rrggbb` |
| `--swatches` | Plain color names, hexes, area roles, and readable text pairs |

<br />

<h2 id="credits">Credits</h2>

Palette dataset in `skills/wada-colors/assets/palettes.csv`: [colorcombinations.org](https://colorcombinations.org) (CC BY 4.0), containing 348 `wada-` plates from Sanzo Wada's *Dictionary of Color Combinations* (1933) and 30 original Japanese inspired palettes.

Sanzo Wada plate digitisation: [mattdesl/dictionary-of-colour-combinations](https://github.com/mattdesl/dictionary-of-colour-combinations) (MIT).

Repository license: GNU General Public License v3.0 (`LICENSE`).
