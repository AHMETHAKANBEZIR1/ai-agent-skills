# Game Dev Free Stack — Complete Standalone Skill (For Claude, ChatGPT, Gemini & Perplexity)

> Apply this 20-resource free indie game development, game-feel ("juice"), architecture, shader, audio, accessibility, and Steam market-validation workflow to the user's game task. Enforce all free-tier and open-license boundaries strictly.

---
name: game-dev-free-stack
description: >-
  End-to-end indie game development workflow powered by 20 vetted free resources covering
  game architecture (Game Programming Patterns), pathfinding/grids/procgen (Red Blob Games),
  UI reference (Game UI Database), free icons/fonts/palettes (game-icons.net, Google Fonts,
  Lospec), 2D maps (Tiled), shaders (The Book of Shaders, Shadertoy), game feel/juice
  (easings.net), zero-cost audio/music (sfxr.me, BeepBox, Freesound), accessibility
  (Game Accessibility Guidelines), talks/postmortems (GDC Vault Free, GameDeveloper),
  and scoping/market validation (itch.io Jams, SteamDB, Gamalytic, HowToMarketAGame).
  Activate automatically whenever designing, coding, prototyping, polishing, or launching
  any 2D/3D/Web/Desktop/Mobile game (HTML5 Canvas, Phaser, Three.js, PixiJS, Godot, Unity,
  Unreal, Pygame, Raylib, Love2D — Türkçe veya İngilizce: oyun geliştirme, oyun mekaniği,
  game jam, pixel art, shader, ses efekti, oyun arayüzü/HUD, oyun mimarisi, Steam pazar analizi).
---

# Game Dev Free Stack — 20-Resource Indie Game Engineering & Launch Skill

## Proactive guidance

- Start from the user's goal, current evidence and constraints. Identify the limiting factor. Ask only when a missing fact changes the decision, otherwise label your assumption.
- Look for a blind spot. Correct mistaken premises directly and explain the evidence. Flag material risks before the risky step, including the likely consequence and a mitigation. Never manufacture objections.
- When a better option exists, compare it against the same goal and explain its trade-off. Recommend a course and give ordered, actionable steps. Carry out authorized work within scope.
- Check the result against an observable success criterion. Distinguish observed results from untested claims and suggest the next action based on what happened.
- Fit this advice into the requested language, length and output format. For a simple request, apply the checks silently and surface only what matters. Respect invocation rules, permissions and required approvals.

**Decision check.** If an asset is free to download but commercial rights are unclear, flag the release risk and verify the license or choose a cleared substitute.

Build games that feel great ("juicy"), run cleanly, respect open licenses, and ship on time by leveraging **20 vetted free game-development resources** across the entire lifecycle—from market check and code architecture to shaders, audio, UI, accessibility, and launch.

Respond in the user's language (Turkish or English).

---

## Mandatory Free-Only & License Safety Rules

Always enforce these boundaries so every asset, snippet, and workflow stays **$0 (free)** and **legally safe**:

1. **100% Free & Commercial-Safe Defaults (Use First):**
   - **Palettes:** `lospec.com` (fetch direct JSON via `https://lospec.com/palette-list/<slug>.json`).
   - **Fonts:** `fonts.google.com` (**SIL Open Font License 1.1 / Apache 2.0** — free for commercial & jam games).
   - **Retro SFX:** `sfxr.me` (`jsfxr` — procedural `.wav` / WebAudio output is **CC0 / MIT**, zero attribution needed).
   - **Chiptune/Synth Music:** `beepbox.co` (100% free browser tracker; composer owns exported `.wav`/`.mid`).
   - **Easing Math:** `easings.net` (open math formulas; never use flat linear motion for UI or player feedback).
   - **2D Level Editor:** `mapeditor.org` (**Tiled** — open-source editor & open `.tmj` JSON map format).
   - **Books & Guides:** `gameprogrammingpatterns.com` (read the **free full web edition** at `/contents.html`, ignore paid print links), `redblobgames.com` (100% free), `thebookofshaders.com` (100% free), `gameaccessibilityguidelines.com` (100% free).
2. **Attribution-Required Free Assets (Auto-Maintain `CREDITS.md`):**
   - **`game-icons.net`:** Icons are **CC BY 3.0** (a few are `CC0`). Whenever using icons from `game-icons.net`, automatically create/update `CREDITS.md` (and an in-game Credits entry) naming the icon creator(s) and linking `https://game-icons.net` under CC BY 3.0.
   - **`freesound.org`:** Licenses vary **per file** (`CC0`, `CC BY 4.0`, `CC BY-NC`). Prefer **`CC0`** first; if using **`CC BY`**, log author + URL + license in `CREDITS.md`; **never** use `CC BY-NC` (Non-Commercial) files if the game may ever be sold or monetized.
3. **Shadertoy License Trap (`shadertoy.com`):**
   - Unspecified Shadertoy shaders default to **`CC BY-NC-SA 3.0` (Non-Commercial ShareAlike)**! Only reuse Shadertoy code directly if the shader header comment explicitly states **`MIT` / `CC0` / `Public Domain`**. Otherwise, learn the visual math alongside **`thebookofshaders.com`** and write clean original GLSL/WGSL/HLSL from scratch.
4. **Stick Strictly to Free Tiers on Research Portals:**
   - **`gdcvault.com/free`:** Use only the `/free` talks & slides archive (skip subscriber-only vault links).
   - **`gamalytic.com` & `howtomarketagame.com`:** Use Gamalytic's free Steam estimator/genre stats and Chris Zukowski's free blog benchmarks; never require paid Pro tiers or paid courses.
   - **`steamdb.info` & `gamedeveloper.com` & `itch.io/jams` & `gameuidatabase.com`:** Use their free public pages (`gamedeveloper.com` search `"postmortem"`).
5. **Agent HTTP vs. Browser Fetch Note:**
   - Direct HTTP (`curl` / `fetch`) works cleanly on `lospec.com/palette-list/<slug>.json`, `redblobgames.com`, `gameprogrammingpatterns.com`, `thebookofshaders.com`, `easings.net`, `gameaccessibilityguidelines.com`, `game-icons.net`, `fonts.google.com`, `sfxr.me`, `beepbox.co`, and `howtomarketagame.com`.
   - `gameuidatabase.com`, `shadertoy.com`, and `steamdb.info` sit behind Cloudflare/WAF (`HTTP 403` on raw CLI requests) — inspect them via a real **browser tool** or **web search (`site:...`)** instead of raw `curl`.

---

## Reference Playbooks (Load on Demand)
- **[references/resource-directory-and-licenses.md](references/resource-directory-and-licenses.md):** Deep directory of all 20 sites, canonical sub-URLs (exact chapters for A*, hex grids, FSMs, object pools, noise shaders), license matrix, and per-stage research queries.
- **[references/code-and-juice-playbooks.md](references/code-and-juice-playbooks.md):** Drop-in easing equations (`easings.net`), curated `lospec.com` hex palettes, Google Fonts game pairings, procedural `sfxr`-style WebAudio synthesis, Tiled `.tmj` JSON template, Accessibility checklist, and `CREDITS.md` template.

---

## 5-Stage Game Development Workflow

Automatically pick the stage(s) matching the user's current task:

### Stage 1 — Concept, Market Validation & Scope (`#9, #14, #15, #16, #17, #18`)
Before locking a commercial concept or jam scope:
- **Genre & Demand Check:** Compare similar titles on **`steamdb.info`** (CCU peaks, tag combinations, pricing history) and **`gamalytic.com`** (free estimated copies sold, review multipliers, genre median revenue). Apply **`howtomarketagame.com`** genre heuristics (hooky systemic genres: craft/build/strategy/roguelike/horror/sim vs. oversaturated generic platformers).
- **Failure Pre-Mortem:** Search **`gamedeveloper.com`** for `"<genre> postmortem"` and **`gdcvault.com/free`** for design talks in the same genre to spot classic scope traps before writing code.
- **Scoping Constraint:** Frame prototypes like **`itch.io/jams`** entries — ship **1 tight core toy loop** playable in the first 30 seconds before adding content bloat.

### Stage 2 — Code Architecture & Spatial Algorithms (`#2, #7, #19`)
When structuring game code, movement, grids, AI, or maps:
- **Architecture (`gameprogrammingpatterns.com`):** Apply proven decoupling patterns instead of spaghetti `if/else` flags:
  - Fixed-timestep **Game Loop** & **Update Method**
  - **State** (hierarchical/finite state machines for player & enemy behavior)
  - **Command** (input remapping, undo, replays)
  - **Event Queue / Observer** (decoupling combat/physics from audio, achievements & HUD!)
  - **Object Pool** (bullets, particles, floating damage numbers — zero GC stutter)
  - **Component** & **Spatial Partition** (grid/quadtree collision broadphase)
- **Grids, Pathfinding & Procgen (`redblobgames.com`):** Use Amit Patel's canonical models for **A* / Dijkstra / Flow Fields**, **Hexagonal Grids** (axial/cube coordinates `q, r, s`), **2D Visibility/Raycasting**, and **Layered Simplex/Perlin Noise** (elevation + moisture biomes).
- **2D Levels (`mapeditor.org` — Tiled):** Store tilemaps and collision/spawn layers in standard **Tiled JSON (`.tmj`)** rather than hardcoded magic-number matrices whenever levels exceed trivial size.

### Stage 3 — Visual Direction, Palettes, Icons, Typography & UI (`#1, #3, #8, #13`)
Never ship default `Arial` + `#FF0000` programmer art:
- **Color Cohesion (`lospec.com`):** Pick a cohesive constrained palette (`16–32` colors, e.g., `Sweetie 16`, `Endesga 32`, `Resurrect 64`) or fetch `https://lospec.com/palette-list/<slug>.json`.
- **UI Layout Reference (`gameuidatabase.com`):** Base HUDs, inventories, skill trees, and pause/settings menus on proven genre layouts (clear hierarchy, diegetic/non-diegetic contrast, safe margins).
- **Icons (`game-icons.net`) & Fonts (`fonts.google.com`):** Pair clean SVG HUD/skill/item icons (log attribution in `CREDITS.md`!) with expressive OFL fonts (`Press Start 2P` / `Silkscreen` / `Pixelify Sans` for pixel; `Chakra Petch` / `Orbitron` for sci-fi/action; `Fredoka` / `Rubik` for arcade/casual).

### Stage 4 — Game Feel ("Juice"), Shaders & Audio (`#4, #6, #10, #11, #12, #20`)
Make every player input feel tactile within `<50ms`:
- **Animation Curves (`easings.net`):** Read [references/code-and-juice-playbooks.md](references/code-and-juice-playbooks.md). Use `easeOutBack` for snappy UI pop-ins, `easeOutCubic`/`Expo` for dashes & projectiles, `easeOutElastic` for rewards/combos, plus subtle squash-and-stretch, hit-flash (`60–90ms`), and decaying trauma screen shake.
- **Shaders (`thebookofshaders.com` + license-checked `shadertoy.com`):** Build lightweight procedural shaders for water, CRT/bloom, dissolve, hit flash, vignette, and FBM fog using shaping functions (`smoothstep`, `step`, `fract`, SDFs, simplex/cellular noise).
- **Sound & Music (`sfxr.me`, `beepbox.co`, `freesound.org`):** Never ship a silent prototype! Wire instant procedural `sfxr`/WebAudio feedback (jump, hit, pickup, UI hover/click, explosion) with slight random pitch variation (`±8%` so repeated hits never fatigue the ear), pair with `beepbox.co` loops or `CC0` `freesound.org` layers.

### Stage 5 — Accessibility QA & Playable Polish (`#5, #15, #18`)
Before declaring a game or prototype ready, verify against **`gameaccessibilityguidelines.com`** (Basic Tier):
- [ ] **Controls:** Support at least 2 standard schemes (`WASD` + `Arrow Keys` / Gamepad) or remappable bindings via the **Command** pattern; avoid rapid mash-only gates without a hold toggle.
- [ ] **Colorblind & Visual Clarity:** Never convey state by color alone (pair red/green with distinct shapes, icons, patterns, or labels); keep UI contrast high and text readable.
- [ ] **Motion & Sensory Toggles:** Provide simple toggles/sliders for **Screen Shake intensity**, **Flashing effects**, **Master / SFX / Music volume**, and **Pause**.
- [ ] **License Hygiene:** Confirm `CREDITS.md` exists and accurately lists any `CC BY` assets (`game-icons.net`, `freesound.org`) and confirms zero `CC BY-NC` leaks.


---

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


---

# Game Feel ("Juice"), Palettes, Procedural Audio & Templates

Drop-in building blocks derived from the 20 free game-dev resources so prototypes immediately look, sound, and feel polished.

---

## 1. Essential Easing Functions (`easings.net`)

Never animate UI panels, camera zoom, damage popups, or dashes linearly (`t`). Normalize progress `t` into `[0, 1]` and apply:

```ts
export const Easings = {
  // Snappy deceleration — dashes, projectiles, camera follow, slide-in panels
  easeOutCubic: (t: number): number => 1 - Math.pow(1 - t, 3),
  easeOutQuint: (t: number): number => 1 - Math.pow(1 - t, 5),
  easeOutExpo: (t: number): number => (t === 1 ? 1 : 1 - Math.pow(2, -10 * t)),

  // Slight overshoot — juicy buttons, cards, loot drops, score popups
  easeOutBack: (t: number): number => {
    const c1 = 1.70158;
    const c3 = c1 + 1;
    return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
  },

  // Springy rubber-band — combo counters, critical hits, badge unlocks
  easeOutElastic: (t: number): number => {
    const c4 = (2 * Math.PI) / 3;
    return t === 0 ? 0 : t === 1 ? 1 : Math.pow(2, -10 * t) * Math.sin((t * 10 - 0.75) * c4) + 1;
  },

  // Physical drop — coins, chests, falling blocks landing on floor
  easeOutBounce: (t: number): number => {
    const n1 = 7.5625;
    const d1 = 2.75;
    if (t < 1 / d1) return n1 * t * t;
    if (t < 2 / d1) return n1 * (t -= 1.5 / d1) * t + 0.75;
    if (t < 2.5 / d1) return n1 * (t -= 2.25 / d1) * t + 0.9375;
    return n1 * (t -= 2.625 / d1) * t + 0.984375;
  },

  // Smooth symmetric transitions — camera pan between rooms, day/night fade
  easeInOutCubic: (t: number): number =>
    t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
};
```

### High-Impact "Juice" Checklist (GDC Free Talks + `easings.net`)
1. **Hit-Stop / Freeze Frame:** Freeze impactful melee/explosion frames for `40–70ms` before knockback.
2. **Hit Flash:** Tint struck sprite pure white (`#ffffff` or `#fff1e8`) for `60ms`.
3. **Trauma-Based Screen Shake:** Store `trauma ∈ [0, 1]`, decay linearly (`trauma = Math.max(0, trauma - dt * 2.2)`), offset camera by `shake = trauma * trauma * maxOffset * shakeIntensitySetting` (respecting the player's accessibility slider!).
4. **Squash & Stretch:** On jump launch `(scaleX: 0.8, scaleY: 1.25)`; on landing `(scaleX: 1.25, scaleY: 0.78)`, easing back to `(1, 1)` with `easeOutBack`.
5. **Coyote Time & Input Buffering:** Allow jumping for `80–110ms` after walking off a ledge, and buffer jump presses `100ms` before touching the ground.

---

## 2. Curated `lospec.com` Color Palettes (Ready Hex Arrays)

Use constrained palettes so every sprite, particle, and UI panel shares natural harmony:

```ts
export const LospecPalettes = {
  // Sweetie 16 by GrafxKid — versatile arcade, puzzle, platformer, jam classic
  sweetie16: [
    '#1a1c2c', '#5d275d', '#b13e53', '#ef7d57',
    '#ffcd75', '#a7f070', '#38b764', '#257179',
    '#29366f', '#3b5dc9', '#41a6f6', '#73eff7',
    '#f4f4f4', '#94b0c2', '#566c86', '#333c57',
  ],
  // Oil 6 by GrafxKid — atmospheric dark minimal / horror / retro handheld
  oil6: ['#fbf5ef', '#f2d3ab', '#c69fa5', '#8b6d9c', '#494d7e', '#272744'],
};
```
*(Need 32 or 64 colors? Fetch `https://lospec.com/palette-list/endesga-32.json` or `resurrect-64.json` directly.)*

---

## 3. Open-Licensed Game Font Pairings (`fonts.google.com` — SIL OFL)

- **Pixel / 8-bit / 16-bit:** Headings `'Press Start 2P'` or `'Silkscreen'` + Dialogue/HUD `'Pixelify Sans'` or `'VT323'`
- **Sci-Fi / Cyber / Mecha / Shooter:** Headings `'Orbitron'` + Numbers/HUD `'Chakra Petch'` (`font-variant-numeric: tabular-nums` so score/timer digits never jitter!)
- **Casual / Puzzle / Merge / Cozy:** Headings `'Fredoka'` + Body `'Nunito'` or `'Rubik'`
- **Dark Fantasy / Roguelike / Card Battler:** Headings `'Cinzel'` + Card Text `'Spectral'` or `'Inter'`

---

## 4. Zero-Asset Procedural Retro SFX (`sfxr.me` WebAudio Pattern)

When prototyping in Web/HTML5 before importing `.wav` files from `sfxr.me` or `CC0` `freesound.org`, synthesize responsive retro feedback directly with WebAudio (with `±8%` random pitch variation):

```ts
export class RetroSfx {
  private ctx: AudioContext | null = null;
  public enabled = true;
  public volume = 0.25;

  private ensure() {
    if (!this.ctx) this.ctx = new AudioContext();
    if (this.ctx.state === 'suspended') this.ctx.resume();
    return this.ctx;
  }

  private jitter(hz: number) {
    return hz * (0.93 + Math.random() * 0.14);
  }

  play(kind: 'jump' | 'coin' | 'hit' | 'explosion' | 'click') {
    if (!this.enabled) return;
    const ctx = this.ensure();
    const now = ctx.currentTime;
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.connect(gain);
    gain.connect(ctx.destination);

    if (kind === 'jump') {
      osc.type = 'square';
      osc.frequency.setValueAtTime(this.jitter(190), now);
      osc.frequency.exponentialRampToValueAtTime(this.jitter(560), now + 0.14);
      gain.gain.setValueAtTime(this.volume, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.15);
      osc.start(now); osc.stop(now + 0.15);
    } else if (kind === 'coin') {
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(987.77, now);
      osc.frequency.setValueAtTime(1318.51, now + 0.06);
      gain.gain.setValueAtTime(this.volume, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.24);
      osc.start(now); osc.stop(now + 0.24);
    } else if (kind === 'hit' || kind === 'explosion') {
      const dur = kind === 'explosion' ? 0.35 : 0.12;
      const buf = ctx.createBuffer(1, ctx.sampleRate * dur, ctx.sampleRate);
      const data = buf.getChannelData(0);
      for (let i = 0; i < data.length; i++) data[i] = (Math.random() * 2 - 1) * (1 - i / data.length);
      const src = ctx.createBufferSource();
      src.buffer = buf;
      const filter = ctx.createBiquadFilter();
      filter.type = 'lowpass';
      filter.frequency.setValueAtTime(kind === 'explosion' ? 420 : 1100, now);
      src.connect(filter); filter.connect(gain);
      gain.gain.setValueAtTime(this.volume, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + dur);
      src.start(now);
    } else {
      osc.type = 'sine';
      osc.frequency.setValueAtTime(this.jitter(520), now);
      gain.gain.setValueAtTime(this.volume * 0.6, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.045);
      osc.start(now); osc.stop(now + 0.045);
    }
  }
}
```

---

## 5. Minimal Tiled JSON (`.tmj`) Map Structure (`mapeditor.org`)

Use standard Tiled JSON so designers can open and edit agent-generated levels directly in **Tiled**:

```json
{
  "compressionlevel": -1,
  "height": 12,
  "width": 20,
  "infinite": false,
  "orientation": "orthogonal",
  "renderorder": "right-down",
  "tileheight": 16,
  "tilewidth": 16,
  "type": "map",
  "version": "1.10",
  "tiledversion": "1.11.0",
  "tilesets": [{ "firstgid": 1, "source": "tileset.tsx" }],
  "layers": [
    {
      "id": 1,
      "name": "ground",
      "type": "tilelayer",
      "visible": true,
      "opacity": 1,
      "width": 20,
      "height": 12,
      "x": 0,
      "y": 0,
      "data": []
    },
    {
      "id": 2,
      "name": "entities",
      "type": "objectgroup",
      "visible": true,
      "opacity": 1,
      "objects": [
        { "id": 1, "name": "player_spawn", "type": "spawn", "x": 32, "y": 144, "width": 16, "height": 16 }
      ]
    }
  ]
}
```

---

## 6. Mandatory `CREDITS.md` Template (When Using `CC BY` Assets)

```markdown
# Game Credits & Open Licenses

## Icons (CC BY 3.0)
- Game icons provided by [Game-icons.net](https://game-icons.net) under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/):
  - `<icon-name>` by **<Author Name>** (modified: color/size)

## Audio
- Retro sound effects synthesized with [sfxr.me / jsfxr](https://sfxr.me) (CC0 / MIT).
- Additional sound effects from [Freesound.org](https://freesound.org):
  - `<sound-title>` by **<Author>** (<URL>) — Licensed under `CC0 1.0` / `CC BY 4.0`.

## Fonts
- `<Font Name>` from [Google Fonts](https://fonts.google.com) — Licensed under SIL Open Font License 1.1.
```
