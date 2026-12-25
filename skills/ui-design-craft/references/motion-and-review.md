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
