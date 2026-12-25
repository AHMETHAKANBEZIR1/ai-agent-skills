# 20 Free Game Development Resources — Directory, Canonical URLs & License Matrix

Complete operational reference for all 20 vetted resources in `game-dev-free-stack`.

---

## Quick License & Access Matrix

| # | Resource | Category | Free Status | Commercial License / Caveat | Agent Fetch Mode |
|---|---|---|---|---|---|
| 1 | `https://game-icons.net` | 4,000+ SVG/PNG Game Icons | 100% Free | **CC BY 3.0** (some CC0) → **Must credit authors in `CREDITS.md`** | Direct HTTP / Download |
| 2 | `https://www.redblobgames.com` | Pathfinding, Hex Grids, Procgen | 100% Free | Tutorials free; sample code mostly **Apache 2.0 / CC0** | Direct HTTP |
| 3 | `https://www.gameuidatabase.com` | 55,000+ Game UI Screenshots | 100% Free | Reference/inspiration only (do not rip copyrighted art) | Browser / Web Search (`403` on raw CLI) |
| 4 | `https://www.shadertoy.com` | GLSL Shaders + Live Code | 100% Free | **Default is CC BY-NC-SA 3.0 (Non-Commercial!)** unless header says MIT/CC0 | Browser / Web Search (`403` on raw CLI) |
| 5 | `https://gameaccessibilityguidelines.com` | Accessibility Checklist | 100% Free | Free industry standard guideline | Direct HTTP |
| 6 | `https://easings.net` | Animation & Juice Curves | 100% Free | Open math formulas (**GPLv3 site, math itself uncopyrightable**) | Direct HTTP / Built-in Playbook |
| 7 | `https://www.mapeditor.org` | Tiled 2D Level Editor | 100% Free | Open Source; exported `.tmj`/`.tmx` maps 100% free for commercial games | Direct HTTP / `.tmj` JSON |
| 8 | `https://lospec.com` | Pixel Art Palettes & Tools | 100% Free | Direct JSON API `lospec.com/palette-list/<slug>.json`; palettes free to use | Direct HTTP JSON |
| 9 | `https://www.gamedeveloper.com` | Postmortems & Dev Articles | 100% Free | Free editorial articles (search `"postmortem"`) | Direct HTTP / Web Search |
| 10 | `https://sfxr.me` | Procedural Retro Sound Effects | 100% Free | `jsfxr` (**MIT**); generated `.wav` sounds are **CC0 / Public Domain** | Direct HTTP / WebAudio |
| 11 | `https://www.beepbox.co` | Browser Chiptune Music Synth | 100% Free | **MIT** tool; user owns 100% of original music composed & exported | Direct HTTP / Browser |
| 12 | `https://freesound.org` | Community Sound Effects | 100% Free | **Check per file!** Filter for **`CC0`** (best) or **`CC BY`** (credit in `CREDITS.md`); avoid `CC BY-NC` | Direct HTTP / Browser |
| 13 | `https://fonts.google.com` | Open Game Fonts | 100% Free | **SIL Open Font License 1.1 / Apache 2.0** (100% commercial-safe) | Direct HTTP / Google Fonts CSS |
| 14 | `https://gdcvault.com/free` | Free GDC Talks & Slides | Free Archive | Stick strictly to **`/free`** section (ignore paid Vault subscription talks) | Direct HTTP / Web Search |
| 15 | `https://itch.io/jams` | Weekly Game Jams Calendar | 100% Free | Free jam participation & theme/constraint inspiration | Direct HTTP |
| 16 | `https://steamdb.info` | Steam CCU, Pricing & Tags | 100% Free | Public market research data (respect ToS, no bulk scraping) | Browser / Web Search |
| 17 | `https://gamalytic.com` | Steam Sales & Revenue Estimates | Freemium | Use the **free tier** (sales estimates, review ratios, genre medians) | Direct HTTP / Browser |
| 18 | `https://howtomarketagame.com` | Indie Marketing Benchmarks | Free Blog | Use Chris Zukowski's **free blog articles & benchmarks** (skip paid courses) | Direct HTTP |
| 19 | `https://gameprogrammingpatterns.com` | Code Architecture Book | Free Web Book | Read **100% free full web book** at `/contents.html` | Direct HTTP |
| 20 | `https://thebookofshaders.com` | Interactive GLSL Textbook | 100% Free | Free educational textbook; write clean shaders from first principles | Direct HTTP |

---

## Deep Canonical Links for Agent Lookup

When implementing tricky game systems, fetch these exact chapters directly:

### A. `redblobgames.com` (Algorithms, Grids & Procedural Worlds)
- **A* Pathfinding (Interactive + Code):** `https://www.redblobgames.com/pathfinding/a-star/introduction.html` and `https://www.redblobgames.com/pathfinding/a-star/implementation.html`
- **Tower Defense / All-to-One Flow Fields:** `https://www.redblobgames.com/pathfinding/tower-defense/`
- **Hexagonal Grids (The Gold Standard Reference):** `https://www.redblobgames.com/grids/hexagons/`
- **2D Visibility & Shadowcasting:** `https://www.redblobgames.com/articles/visibility/`
- **Procedural Map Generation from Noise:** `https://www.redblobgames.com/maps/terrain-from-noise/`
- **Grid Line Drawing & Raycasting:** `https://www.redblobgames.com/grids/line-drawing.html`

### B. `gameprogrammingpatterns.com` (Clean Game Architecture)
- **Full Table of Contents:** `https://gameprogrammingpatterns.com/contents.html`
- **Command (Input Remapping, Undo, AI Commands):** `https://gameprogrammingpatterns.com/command.html`
- **State (Player/Enemy FSMs, Hierarchical & Pushdown Automata):** `https://gameprogrammingpatterns.com/state.html`
- **Observer & Event Queue (Decoupled Audio/UI/Juice Triggers):** `https://gameprogrammingpatterns.com/observer.html` and `https://gameprogrammingpatterns.com/event-queue.html`
- **Game Loop (Fixed Timestep Physics + Interpolated Render):** `https://gameprogrammingpatterns.com/game-loop.html`
- **Component (Avoiding Deep Inheritance Hierarchies):** `https://gameprogrammingpatterns.com/component.html`
- **Object Pool (Zero-Allocation Particles/Projectiles):** `https://gameprogrammingpatterns.com/object-pool.html`
- **Spatial Partition (Fast Broadphase Collision):** `https://gameprogrammingpatterns.com/spatial-partition.html`

### C. `thebookofshaders.com` (GLSL Shaders From Scratch)
- **Shaping Functions (`step`, `smoothstep`, curves):** `https://thebookofshaders.com/05/`
- **Colors & HSB/RGB Mixing:** `https://thebookofshaders.com/06/`
- **2D SDF Shapes & Procedural Borders:** `https://thebookofshaders.com/07/`
- **2D Matrices (Rotate, Scale, Translate UVs):** `https://thebookofshaders.com/08/`
- **Repeating Patterns & Tiling:** `https://thebookofshaders.com/09/`
- **2D Random & Noise (`value`, `gradient`, `simplex`):** `https://thebookofshaders.com/10/` and `https://thebookofshaders.com/11/`
- **Cellular / Voronoi Noise:** `https://thebookofshaders.com/12/`
- **Fractal Brownian Motion (FBM — Clouds, Terrain, Fire, Water):** `https://thebookofshaders.com/13/`

### D. `lospec.com` (Programmatic Palette API)
- Fetch any palette directly as JSON by slug:
  - `https://lospec.com/palette-list/sweetie-16.json`
  - `https://lospec.com/palette-list/pico-8.json`
  - `https://lospec.com/palette-list/endesga-32.json`
  - `https://lospec.com/palette-list/resurrect-64.json`
  - `https://lospec.com/palette-list/oil-6.json`
  - `https://lospec.com/palette-list/apollo.json`

### E. Market, Postmortem & UI Research Queries
- **Postmortems (`gamedeveloper.com`):** Search `site:gamedeveloper.com "postmortem" "<genre>"` to find real budgets, wishlist conversion rates, scope mistakes, and what worked.
- **UI Reference (`gameuidatabase.com`):** Browse by screen filter (`HUD`, `Inventory`, `Skill Tree`, `Dialogue`, `Settings`, `Shop`, `Title Screen`) to benchmark element count and visual hierarchy before coding UI.
- **Indie Marketing (`howtomarketagame.com`):** Check Chris Zukowski's benchmarks on Steam page launch timing (launch Steam page as soon as cohesive visual hook exists), demo play-time median benchmarks, Steam Next Fest timing (enter the Next Fest *closest before* launch, only once!), and genre viability.
