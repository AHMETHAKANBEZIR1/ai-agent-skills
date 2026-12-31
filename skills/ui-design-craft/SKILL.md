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
