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
