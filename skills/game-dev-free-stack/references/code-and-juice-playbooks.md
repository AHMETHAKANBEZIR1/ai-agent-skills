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
