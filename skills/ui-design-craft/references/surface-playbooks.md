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
