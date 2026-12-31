# UI Design Craft — Complete Standalone Skill (For Claude, ChatGPT, Gemini & Perplexity)

> Unified, zero-script, open-licensed (MIT/Apache-2.0) anti-slop UI/UX, landing page, dashboard, AI-agent component, motion, and self-review skill synthesized from 9 audited open-source repositories.

---
name: ui-design-craft
description: >-
  Unified, security-audited, zero-script UI/UX design craft skill synthesized from
  9 MIT/Apache-2.0 open-source design skills (affectui free patterns, impeccable,
  ui-ux-pro-max, taste-skill, no-slop-ui, anthropics/frontend-design, no-slop-design,
  hallmark, and emilkowalski/skills). Activate automatically whenever designing, building,
  redesigning, polishing, animating, or auditing web/mobile UIs, landing pages, brand
  sites, dashboards, tables, forms, AI-agent interfaces, design tokens, or CSS/React
  components — eliminating generic AI slop (Türkçe: arayüz tasarla, landing page yap,
  dashboard tasarla, UI/UX düzelt, animasyon ekle, tasarım incele, AI slop temizle).
---

# UI Design Craft — Unified Anti-Slop Design, Motion & Review Skill

## Proactive guidance

- Start from the user's goal, current evidence and constraints. Identify the limiting factor. Ask only when a missing fact changes the decision, otherwise label your assumption.
- Look for a blind spot. Correct mistaken premises directly and explain the evidence. Flag material risks before the risky step, including the likely consequence and a mitigation. Never manufacture objections.
- When a better option exists, compare it against the same goal and explain its trade-off. Recommend a course and give ordered, actionable steps. Carry out authorized work within scope.
- Check the result against an observable success criterion. Distinguish observed results from untested claims and suggest the next action based on what happened.
- Fit this advice into the requested language, length and output format. For a simple request, apply the checks silently and surface only what matters. Respect invocation rules, permissions and required approvals.

**Decision check.** If a polished screen hides its primary action on mobile, test the smallest viewport and keyboard focus before refining motion.

Synthesized strictly from **9 open-licensed (`MIT` / `Apache-2.0`), security-audited** upstream skills — **zero third-party scripts**, **zero paid tiers/APIs**. Always honor the user's brief, existing design system, language, and accessibility requirements first.

Respond in the user's language (Turkish or English).

---

## 0. Pre-Flight & Surface Mode Calibration
Before writing markup or CSS, ask one governing question: **"Was this chosen, or did it happen?"** Anything that merely defaulted (generic font, unsolicited purple glow, placeholder copy) gets replaced by an intentional choice grounded in the subject domain.

Pick the surface mode first:
- **`Persuade / Brand`** (landing pages, product/marketing sites, portfolios): Bold point of view, 3-second offer clarity, one dominant visual or typographic anchor per screen, category-native section anatomy.
- **`Operate / Read`** (dashboards, tables, forms, docs, settings, AI-agent UIs): Precision, restraint, scannable hierarchy, familiar controls, unburied primary actions, complete interactive states.

---

## 1. The Non-Negotiable Floor (Every Screen, Every Stack)

1. **Tokenized Design System (`:root`):** Declare colors, typography, radii, and spacing as semantic CSS custom properties (`--bg`, `--surface`, `--fg`, `--muted`, `--accent`, `--border`). No ad-hoc literal hex/font drift past the token block.
2. **GPU-Safe Transitions Only:** Never write `transition: all`. Never animate `width`, `height`, `top`, or `left`. Animate only GPU-composited properties (`transform`, `opacity`, `clip-path`).
3. **Zero Overflow & Grid Safety:** Apply `overflow-x: clip` on `html` and `body` (never `100vw` scroll leaks). Use `minmax(0, 1fr)` on image/content grid tracks and `min-width: 0; overflow-wrap: break-word` on display headings.
4. **Focus & Reduced Motion:** Every interactive control gets an instant, visible `:focus-visible` indicator. Every animation honors `@media (prefers-reduced-motion: reduce)`.
5. **Complete Operational States:** Every interactive view/data component must handle `loading`, `empty`, `error`, `disabled`, and `mobile` viewports cleanly.
6. **Zero AI-Slop Clichés:** No unsolicited purple/indigo glow gradients, no uniform 3-card icon grids where real category anatomy fits better, no nested card-inside-card soup, and no filler aspirational marketing copy.

---

## 2. Surface Playbooks (Load on Demand)
Read **[references/surface-playbooks.md](references/surface-playbooks.md)** when building:
- **Landing & Brand Pages** (3-second hero clarity, category anatomy, single anchor, plain copy)
- **Dashboards, Tables & Forms** (unburied actions, `tabular-nums`, crisp hierarchy, neutral surface palette)
- **AI Agent & Product Components** (free `affectui`-style agent runs, tool-call cards, traces, approvals, token/cost indicators)
- **Moodboard-First & Token Setup** (domain-grounded palettes, typography pairings, WCAG contrast)
- **UX Essentials** (`≥44px` touch targets, predictable navigation, consistent spacing scale)

---

## 3. Motion Engineering & Self-Review Loop (Load on Demand)
Read **[references/motion-and-review.md](references/motion-and-review.md)** when:
- Adding or debugging UI animations (Emil Kowalski's motion gate: *Should this animate at all?*, durations, curves, interruptibility, 60fps performance)
- Reviewing/auditing an existing or freshly built UI (8-point pre-ship critique fixing the biggest defect first across desktop & mobile)

---

## 4. Upstream Attribution & Security Audit
Full source list, licenses (`MIT` / `Apache-2.0`), excluded items (`#2 design-anti-slop` no license; all external scripts & paid tiers omitted), and audit record live in **[references/sources-and-security-audit.md](references/sources-and-security-audit.md)**.


---

# UI Design Craft — Surface Playbooks

Concrete execution rules by UI surface type. Load only the section matching the current build.

---

## 1. Landing & Brand Pages (`taste-skill` + `hallmark` + `frontend-design`)
- **3-Second Opening:** State what it is, who it is for, and the single primary action cleanly above the fold.
- **One Dominant Anchor:** Let one real visual artifact (interactive preview, product screenshot, diagram, or strong typographic centerpiece) dominate each screen. Never clutter the hero with 4 competing badges and floating cards.
- **Category-Native Anatomy:** Build the page around what visitors actually come to do (demo/try, inspect pricing, read specs, book, compare) rather than a robotic default of `Hero → 3 Icon Boxes → Metrics → Testimonials → Email Strip`.
- **Plain, Concrete Copy:** Replace empty buzzwords (*"Revolutionize your workflow seamlessly"*) with concrete mechanisms, numbers, and verbs. Keep hero body copy to 1 short paragraph.
- **Typography Discipline:** Pair one intentional display face with one clean body face. Keep headings free of random single-italic-word gimmicks. Constrain reading lines to `60–72ch`.
- **Layout Cleanliness:** Avoid excessive pill-badge soup, unrequested side-stripes, and heavy nested shadows. Use spacing, alignment, and subtle surface contrast to separate sections.

---

## 2. Dashboards, Tables & Forms (`no-slop-ui` + `ui-ux-pro-max-skill`)
- **Unburied Primary Actions:** Place the screen's top 1–2 actions in consistent top-right or inline toolbar positions—never hide core actions inside obscure overflow menus or below long scrolling headers.
- **Scannable Tables:**
  - Align text left, numbers right, status badges consistently.
  - Set `font-variant-numeric: tabular-nums` on every metric, currency, ID, timestamp, and table column.
  - Keep column count lean (combine secondary metadata cleanly as muted sub-lines when tight).
  - Add horizontal scroll wrapper (`overflow-x: auto`) around wide tables so the page never overflows.
- **Restrained Color Priority:** Default operational surfaces to calm neutral backgrounds (`90%+`), crisp borders, high-contrast body text, and **one primary accent** plus semantic status colors (`success`, `warning`, `danger`) reserved strictly for real state meaning.
- **Forms:** Explicit `<label>` paired with every input, clear validation right next to the field (not only a top toast), sensible autocomplete attributes, and inline error recovery that preserves typed values.
- **Required States:** Always ship realistic `loading` skeletons/indicators, actionable `empty` states (explaining what to do next), recoverable `error` messages, and `disabled` styles.

---

## 3. AI Agent & Product Components (`affectui` Free Patterns)
When designing interfaces for AI workflows, chat, or agentic products (self-contained, accessible React/HTML with dark mode + reduced motion):
- **Agent Runs & Sub-Agent Trees:** Indented timeline/tree with status icon (`running`, `done`, `blocked`, `failed`), elapsed duration (`tabular-nums`), and expandable step detail—never raw JSON dumps by default.
- **Tool-Call Cards:** Compact collapsed header (`tool name` + concise target/summary + duration/status) expanding cleanly to inspect inputs/outputs.
- **Traces & Token/Cost Waterfalls:** Horizontal duration bars aligned to one timeline showing latency breakdown (`TTFT`, tool execution, synthesis) plus token counts and estimated cost clearly separated.
- **Approvals & Checkpoints:** High-clarity action preview showing *exact* side effects before confirming destructive/external actions (`Approve` vs `Cancel` clearly distinguished; never disguise destructive actions as primary safe buttons).
- **AI Composer & Thinking States:** Clear submit/stop toggle, subtle calm streaming indicator (no distracting pulsing rainbows), and explicit source citations linked directly to evidence.

---

## 4. Moodboard-First & Design Tokens (`no-slop-design` + `frontend-design`)
- **Domain Grounding First:** Before writing UI code for a new brand/product, define a concise 4-line brief:
  1. Audience & language
  2. Visual references / material feel (e.g., *editorial print*, *precision lab instrument*, *warm workshop*)
  3. Token palette (background, surface, border, primary text, muted text, 1 accent, semantic states)
  4. Typography pairing & spacing rhythm (`4px` / `8px` scale)
- **Accessibility Contrast:** Verify body text contrast `≥ 4.5:1` (`≥ 3:1` for large headings and UI boundaries/icons) in both light and dark themes.
- **Real Assets Over Generic SVGs:** Never invent noisy placeholder icons or fake portraits; use crisp consistent icon sets or clean geometric/typographic marks.

---

## 5. UX Essentials (`ui-ux-pro-max-skill`)
- Minimum interactive touch target: **`44 × 44px`** on mobile (`32–36px+` with generous spacing on dense desktop toolbars).
- Keep navigation predictable, highlight active route clearly, and support browser back/forward state on filtered views.
- Confirm destructive actions explicitly or offer undo where safe.


---

# Motion Engineering & Post-Build Self-Review

## Part A — Motion Polish & 60fps Performance (`emilkowalski/skills`)

Apply motion decisions strictly in this order:

### 1. Gate: Should This Animate at All?
Skip animation entirely when an interaction happens **dozens of times per minute** (keyboard navigation, rapid table filtering/sorting, typing, switching power-user tabs). Zero animation on high-velocity tools is a craft success, not a missing feature.

### 2. Purpose
Animate only to do real cognitive work:
- **Spatial continuity:** Explain where a drawer, modal, or panel came from and went.
- **State change clarity:** Confirm an action registered (toggle, copy checkmark, toast).
- **Hierarchy & attention:** Subtly guide eyes without distracting from reading.

### 3. Cheapest Tool & GPU-Only Properties
- Prefer pure **CSS transitions / keyframes** over JS animation libraries for simple state shifts.
- Animate **only** `transform`, `opacity`, and `clip-path`.
- **Never animate:** `width`, `height`, `top`, `left`, `margin`, `padding`, `filter: blur()` on large areas, or `transition: all`.

### 4. Curves, Durations & Exits
- **Micro-interactions** (buttons, tooltips, hover/press): `120–200ms`, `cubic-bezier(0.22, 1, 0.36, 1)` (`ease-out`).
- **UI transitions** (drawers, dropdowns, modals, accordions): `200–320ms` enter; **exits ~20–30% faster** (`150–220ms`) so the UI never feels sluggish.
- **Press feedback:** Subtle `transform: scale(0.97)` on `:active` gives instant tactile feel.
- **Origin-aware popovers:** Set `transform-origin` to the trigger button rather than center scaling disconnectedly.
- **Interruptibility:** Use CSS transitions or springs so rapid re-toggling smoothly reverses direction instead of snapping or queuing.
- **Reduced motion:** Wrap non-essential motion in `@media (prefers-reduced-motion: no-preference)` or neutralize transforms/durations under `reduce`.

### 5. Frame-Budget Performance Check
- Avoid animating dozens of large shadowed cards simultaneously.
- Promote only actively animating elements if profiling reveals jank (do not spam `will-change` globally).
- Keep box-shadow static or crossfade an opacity pseudo-element instead of repainting heavy blur shadows every frame.

---

## Part B — Post-Build Self-Review Critique (`impeccable` + `no-slop-ui` + `hallmark`)

Before marking any UI task complete, review actual rendered output (desktop + mobile widths) and **fix the biggest defect first** — never polish border colors while layout hierarchy is broken.

### 8-Point Pre-Ship Audit Checklist
1. **The Floor:** `:root` tokens used consistently? Zero `transition: all`? `overflow-x: clip` + `min-width: 0`? `:focus-visible` + `prefers-reduced-motion` wired?
2. **3-Second Clarity (Landing/Brand) or Unburied Action (App):** Is the primary promise or action unmistakable on first glance?
3. **Anti-Slop Check:** Does any section look like default AI output (purple glows, repetitive 3-box grids, generic buzzwords, nested bordered cards)? Replace with domain-specific structure.
4. **Typography & Numbers:** Clear scale contrast? Line length comfortable (`60–72ch`)? `tabular-nums` applied to numbers/tables?
5. **Contrast & Accessibility:** Readable contrast (`≥4.5:1` body)? Labels on all inputs? State never conveyed by color alone?
6. **States & Responsiveness:** `loading`, `empty`, `error`, and `disabled` handled? Clean reflow at `~390px` mobile without clipped controls or horizontal scrolling?
7. **Motion Restraint:** Fast, GPU-only, interruptible, and absent on rapid repetitive actions?
8. **Console & Cleanliness:** Zero console errors, zero broken images/icons, zero dead links or dummy Lorem Ipsum copy.


---

# Sources, Licenses & Security Audit (`ui-design-craft`)

Audited on **2026-12-25** read-only via GitHub API and static pattern scanning (`prompt injection`, `curl/wget | sh`, credential paths, zero-width obfuscation, large base64 blobs, paid/Pro tier gating).

**Hard Security & License Policy Applied:**
- **Zero third-party executable scripts** (`.sh`, `.cmd`, `.py`, `.js`, `.mjs`) were copied or executed.
- **Zero paid/Pro tiers or paid third-party APIs** were included.
- Only **distilled, pure-Markdown design rules** from verified `MIT` and `Apache-2.0` repositories were synthesized.

---

## Included Repositories (9 / 10 — Open License & Security Clean)

| # | Repository | License | Stars | What Was Synthesized | Excluded Parts |
|---|---|---|---|---|---|
| 1 | [flohoeller/affectui](https://github.com/flohoeller/affectui) | `MIT` | ~2.4k | Free AI-agent UI patterns (runs, trees, tool calls, traces, approvals) | Pro plan components & pricing links |
| 3 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `Apache-2.0` | ~131k | Surface mode calibration (*Persuade/Experience* vs *Operate/Read*), brief-wins rule, self-review loop | CLI/browser scripts (`544` files) |
| 4 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `MIT` | ~171k | Core UX hierarchy, spacing, touch targets, responsive essentials | Python/API scripts & paid logo generators |
| 5 | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | `MIT` | ~133k | Landing page art direction, 3-second clarity, single anchor, plain language | Shell/JS scripts & asset kits (`716` files) |
| 6 | [LeoStehlik/no-slop-ui](https://github.com/LeoStehlik/no-slop-ui) | `MIT` | ~321 | Dashboard & table ergonomics, unburied actions, restrained palette, explicit states | `validate_skill_repo.py` |
| 7 | [anthropics/skills](https://github.com/anthropics/skills) (`frontend-design`) | `Apache-2.0` | ~212k | Grounding aesthetics in subject matter, intentional typography, restraint & critique | Other non-UI skills & scripts |
| 8 | [agshinrajabov/no-slop-design](https://github.com/agshinrajabov/no-slop-design) | `MIT` | ~71 | Moodboard/brief-before-pixels (*"Was this chosen, or did it happen?"*), semantic tokens, contrast discipline | Python helper scripts (`9` files) |
| 9 | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | `MIT` | ~73k | *"The Floor"* non-negotiable CSS/HTML engineering rules & category-authentic brand anatomy | Eval/serve scripts (`50` files) |
| 10 | [emilkowalski/skills](https://github.com/emilkowalski/skills) | `MIT` | ~68k | Motion gate (*Should this animate?*), GPU-only properties, durations/curves, 60fps performance | None (`0` scripts upstream) |

---

## Excluded Repository (1 / 10)

| # | Repository | Reason Excluded |
|---|---|---|
| 2 | `prathameshagrawal/design-anti-slop` | Security scan clean, but **no `LICENSE` file (`None` / All Rights Reserved)**. Excluded from reuse for clean open-source legal hygiene. |
