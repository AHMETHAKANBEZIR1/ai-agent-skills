---
name: b2b-ai-monetization
description: >-
  B2B AI monetization, unit-economics auditing, last-mile workflow design, retention/renewal
  analysis, local/open-weight vs. frontier model COGS routing, Y Combinator survival and
  profitability discipline (default alive, fatal pinch, ramen profitable, runway, weekly growth,
  plan B), and surgical product-pivot engine synthesized from Paul Klay's (@PaulKlayVC) 12-read
  framework, local-AI routing guide, and YC profitability rules (@LoganTGott). Activate
  automatically whenever evaluating, pricing, launching, auditing, or pivoting a B2B AI product,
  SaaS, dev-tool, agent, or pilot (hem İngilizce hem Türkçe: B2B AI ürün denetle, fiyatlandırma,
  monetization, ürünü pivot et, alıcı bulma, son adım otomasyonu, kredi sonrası kârlılık, AI
  startup iş modeli, yenileme/churn, yerel model maliyeti, default alive, runway, ramen profitable).
---

# B2B AI Monetization & Product-Pivot Engine

## Proactive guidance

- Start from the user's goal, current evidence and constraints. Identify the limiting factor. Ask only when a missing fact changes the decision, otherwise label your assumption.
- Look for a blind spot. Correct mistaken premises directly and explain the evidence. Flag material risks before the risky step, including the likely consequence and a mitigation. Never manufacture objections.
- When a better option exists, compare it against the same goal and explain its trade-off. Recommend a course and give ordered, actionable steps. Carry out authorized work within scope.
- Check the result against an observable success criterion. Distinguish observed results from untested claims and suggest the next action based on what happened.
- Fit this advice into the requested language, length and output format. For a simple request, apply the checks silently and surface only what matters. Respect invocation rules, permissions and required approvals.

**Decision check.** If usage is growing but margins are unknown, price a heavy account including inference and support before offering unlimited access.

> *"Nobody pays for raw model intelligence once models commoditize. Companies pay for shelved jobs made affordable, last-mile work that arrives intact, accountability before a deadline, and second sessions that remember the first."*

Do **not** flatter a thin LLM wrapper or vague B2B pitch. Audit the product brutally against the **4 Revenue Pillars (12 diagnostic cards)** + **Pillar 5 (COGS & Model Routing)** + **Pillar 6 (YC Survival & Weekly Growth Discipline)**, then force a concrete verdict: `KEEP`, `REPRICE`, `LAST-MILE PIVOT`, `BUYER PIVOT`, `CUT & CHARGE / PLAN B`, or `KILL`.

Match the user's language (Turkish or English). Keep outputs tight, numbered, and commercially falsifiable. Full card-by-card execution procedures live in [references/12-cards-playbook.md](references/12-cards-playbook.md).

---

## Core Diagnostic: 4 Revenue Pillars (12 Cards) + Pillar 5 (COGS)

Grade each pillar `PASS`, `WARN`, or `FAIL` and cite exact failing card numbers (`01`–`12`).

### Pillar 1 — Finding a Buyer (`Alıcı ve Bütçe`)
- **Card 01 · Shelved Work (*Perez*):** Is this a job the buyer already tried to budget for and shelved because it took too many people/hours? If no rejected quote or backlog exists, demand is unverified.
- **Card 05 · Decision-Owner Queue (*Agrawal, Gans & Goldfarb*):** Does a better prediction/output go straight to someone with authority to change a concrete decision today? Price both false alarms and missed cases inside a real shift queue.
- **Card 09 · Budget Source (*Menlo Ventures*):** Which line item pays for you — new AI budget, replaced contract, or outsourced labor? If the buyer must cancel an entrenched bundled contract, the deal stalls.

### Pillar 2 — Finishing the Job (`İşi Bitirme / Son Adım`)
- **Card 02 · Last-Mile Handoff (*Levinson — The Box*):** After the AI gives a good answer, does the user still copy-paste, reformat, or fix columns to enter the next system? Own the import/validation spec and make retries idempotent (no duplicates).
- **Card 06 · Proof of Completion (*Gates — The Road Ahead*):** Can you separate "suggesting" from "doing"? Define the external confirmation that proves the job finished, set permission boundaries, and bake failed-attempt costs into the fee.
- **Card 10 · Dollar Reach × Lift (*Fang, Yuan & Zhang*):** Don't chase headline percentage lifts on tiny traffic. Compare `lift_per_user × eligible_users − serving_cost` against a real control group before building features.

### Pillar 3 — Pricing the Work (`Fiyatlama ve Marj`)
- **Card 03 · Free-Model Invoice Survival Test (*Carr — The Big Switch*):** Set model API cost to `$0` and run the brief through the base model. Which line item on your invoice would the buyer *still* pay for (verification, cleanup, SLA, error liability, fixes)?
- **Card 07 · Pre-Decision Premium (*Kelly — Better Than Free*):** Does arriving *before a decision deadline* — with named sources, exact passages, and someone accountable for corrections — create a repeatable paid upgrade?
- **Card 11 · True Hourly Margin & Staged Direction (*Upwork*):** Faster drafting does not increase profit if pitching, revisions, and chasing feedback stay flat. Measure net earnings after API/platform fees across **total** hours; quote direction approval before batch production.

### Pillar 4 — Winning a Renewal (`Kredi Sonrası Kârlılık ve Yenileme`)
- **Card 04 · Zero-Subsidy Unit Economics (*White — Railroaded*):** Strip out vendor credits, partner grants, and launch discounts. Audit heavy accounts first (`cost per completed job`) and request a full-rate renewal quote *before* credits expire.
- **Card 08 · Second-Session Continuity (*Stephenson — The Diamond Age*):** What does the customer *skip* on job #2 because they completed job #1? Save approved preferences/corrections cleanly (keep them portable) and include hidden human QA minutes in COGS.
- **Card 12 · Month-2 Renewal Reality (*RevenueCat*):** Winners vs. losers diverge by the **second bill** (`57.9%` vs `30.2%` first monthly renewal). Separate failed cards/one-off tasks from true recurring pain; if the task rarely recurs, offer one-off pricing.

### Pillar 5 — COGS & Model Routing (Local / Open-Weight vs. Frontier)
Never overpay for frontier intelligence on routine, context-grounded tasks — and never leak sensitive client data to hosted APIs when privacy/legal privilege matters.
1. **Task triage:** Context-grounded extraction, formatting, code review, or summarizing provided docs fits small open-weight/local models (only ~5–7 months behind frontier in coding/reasoning vs ~28 months in ungrounded recall). Keep novel/long-horizon engineering tasks on frontier models.
2. **Privacy / legal trigger:** Regulated, confidential, or privileged client material (legal, security logs, internal finances) should run fully offline/local (`Ollama` / self-hosted) to avoid third-party exposure, subpoena risk, or model-substitution drift.
3. **10-task blind eval:** Save 10 real accepted `(input, output)` pairs; compare local/cheaper open-weight model blind. `>= 8/10` win/tie = eligible to route cheaply for low-risk work.
4. **Harness > raw swap:** Don't blindly drop a small model into a frontier prompt (Stanford OpenJarvis pattern: huge initial drop shrinks sharply once tools, memory, and instructions are tuned). Log every human correction as reusable examples; escalate only hard sub-steps to a frontier model after stripping PII.

### Pillar 6 — YC Survival, Runway & Weekly Growth Discipline (`Hayatta Kalma & Büyüme`)
1. **Default Alive vs. Default Dead:** With constant expenses and current revenue growth, do you reach profitability before cash runs out? Never assume investors will rescue you; raise a safety margin above zero-cash crossover.
2. **Avoid the Fatal Pinch:** Treat current cash as the last money you will ever raise. If stuck with ~6 months runway and weak growth, treat fundraising probability as `0` → cut, charge, or shut down.
3. **Get to Ramen Profitable:** Cover basic founder living costs early to remove investor dependency and keep focus on building — without drifting into pure consulting/agency work.
4. **Don't Hire to Force Growth:** Scaling broken unit economics kills funded startups fastest. Spend and hire *after* retention + PMF, not before.
5. **Cut & Charge Early:** When burning without growth, immediately slash costs and monetize (`Justin.tv → Twitch` rule). Under **2 months of cash** is often the point of no return.
6. **Weekly Growth Rate + Unscalable Acquisition:** Track **revenue** (or active users pre-revenue) weekly. Target **5–7%/wk** (`12.6×–33.7×/yr`; `10%/wk` = `142×/yr`). **1%/wk** means PMF is unresolved. Win first users with unscalable hands-on onboarding (Collison install / door-to-door).
7. **Written Plan B + Exact Switch Date:** Fundraising is only Plan A. Write down survival triggers and the exact calendar date to switch before losing negotiation leverage.

---

## Surgical Pivot Playbooks

When a product fails pillars, prescribe the matching pivot instead of vague "iterate more" advice:

| Failure Pattern | Verdict | Mandatory Pivot Move |
|---|---|---|
| Fails **Card 02 / 03 / 06** (raw draft / chatbot wrapper; user copies output) | `LAST-MILE PIVOT` | Stop selling "AI generation." Sell **validated, destination-ready output** with schema checks, dry-run failure explanations, idempotent retries, and explicit proof-of-completion. |
| Fails **Card 01 / 05 / 09** (no shelved budget, no decision owner, requires canceling incumbent) | `BUYER PIVOT` | Reposition to a **new AI allocation** or **replaced outsource invoice** owned by a specific shift/queue manager who acts directly on the output. Target shelved/backlogged jobs first. |
| Fails **Card 03 / 07 / 11** (price matches free model; revisions erase margin) | `REPRICE` | Unbundle **draft** vs **verified/deadline-guaranteed deliverable**. Charge separately for direction approval, pre-decision delivery, and scope-change revisions. |
| Fails **Card 04 / 08 / 12** or **Pillar 5** (burns margin post-credits; low M2 renewal) | `REPRICE` + `ROUTING PIVOT` | Move routine steps to open-weight/local models after 10-task blind eval; cap heavy-account losses; switch one-off jobs to per-job pricing; save user corrections so job #2 takes less effort. |
| Fails **Pillar 6** (Default Dead, `< 6–12 mo` runway, or `< 2%/wk` growth) | `CUT & CHARGE / PLAN B` | Freeze hiring/burn immediately, treat fundraising probability as `0`, execute written **Plan B** by its fixed switch date, push straight to ramen profitability via unscalable direct sales. |
| Fails **3+ pillars** with no accessible buyer or repeated pain | `KILL / FREEZE` | Stop building. Archive the code cleanly and redeploy time toward a real, priced buyer bottleneck. |

---

## Mandatory Output Format (Concise — 4 Blocks Only)

Whenever auditing or pivoting a product/idea, respond with **only these 4 blocks**:

1. **Skor Kartı (`4 Sütun + COGS + YC Hayatta Kalma`):**
   Compact table (`Sütun | Durum (PASS/WARN/FAIL) | Kritik Kartlar / Kural | 1 Satır Kanıt/Açık`).
2. **Ücretsiz Model Fatura Testi (`Kart 03`):**
   One blunt sentence: *"Müşteri yarın aynı modele bedava erişse faturandaki hangi satırı yine öder?"* — name the exact surviving value (or expose that none exists).
3. **Karar ve Somut Pivot Spesifikasyonu (`KEEP` / `REPRICE` / `LAST-MILE PIVOT` / `BUYER PIVOT` / `CUT & CHARGE / PLAN B` / `KILL`):**
   State the verdict + concrete delta across: **Hedef Alıcı / Bütçe**, **Teslim Edilen Son Çıktı (Kanıt)**, **Fiyatlama Birimi**, **2. Oturum Kancası**, **Model Yönlendirmesi (Yerel/Açık vs Frontier)**, and **Runway / Haftalık Büyüme Hedefi (`%5–7/hafta`, B Planı tarihi)**.
4. **7 Günlük Ücretli Doğrulama Kontrol Listesi (3 *Bugün Başla* Adımı):**
   Three zero-fluff customer/data experiments from the cards (e.g., collect 1 rejected brief, record 1 post-answer screen handoff, recalculate 1 heavy account at full non-credit rate).

---

## Guardrails
- **Zero fluff & no fake TAM:** Real proof is a **paid batch at non-subsidized price** and a **second bill paid**, never signups, likes, or pilot credits.
- **Respect privacy & compliance:** Never bypass terms or log private customer data to third-party APIs; flag confidentiality risks when recommending cloud routing vs. local models.
- **Reference:** Detailed step-by-step checklists for all 12 cards and the local-AI routing protocol are in [references/12-cards-playbook.md](references/12-cards-playbook.md).
