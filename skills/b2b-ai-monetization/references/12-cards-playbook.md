# B2B AI Monetization — 12-Card Playbook & Local Model Routing Reference

Distilled from Paul Klay's (`@PaulKlayVC`, BeginVC) *"12 reads on making money with AI"* series (Dec 24, 2026) and companion local-AI guide. Use these step-by-step drills during product audits, pricing reviews, and pivots.

---

## Pillar 1 — Finding a Buyer

### 01/12 — *Technological Revolutions and Financial Capital* (Carlota Perez)
- **Thesis:** Infrastructure crashes leave usable tracks behind; value comes when businesses execute jobs that were previously too expensive.
- **6-Step Procedure:**
  1. Start with a job someone turned down (shelved due to headcount or hours); get the original estimate.
  2. Break the quote into steps; re-price only AI-capable steps, keep original cost on the rest.
  3. Obtain a copy of the rejected brief, deliver one sample piece, and have the brief's author check it against original requirements.
  4. Add review, fixes, and second-pass hours back into the price.
  5. Find the approval threshold the buyer could have accepted and compare against full delivery cost now.
  6. Reopen the old quote with one paid batch (a paid order proves price stood in the way).
- **Start Today:** Find 1 unaffordable project → re-price with today's tools → send a revised quote.
- **Key Question:** *Which job did a customer want badly enough to price out, but couldn't afford to start?*

### 05/12 — *Power and Prediction* (Ajay Agrawal, Joshua Gans & Avi Goldfarb, 2022)
- **Thesis:** Predictions only sell when routed directly into the queue of someone with authority to act on them.
- **6-Step Procedure:**
  1. Start with a concrete decision made yesterday (approve/reject/review) and capture what the team knew *then*.
  2. Strip post-decision notes, final labels, and outcomes before running the model.
  3. Count only decisions that would *actually change* (ignore better scores that yield the same action).
  4. Price both error types: missed-case cost vs. false-alarm investigation time.
  5. Cap alerts to what reviewers can finish in one shift and compare caught cases vs. baseline queue.
  6. Pitch the person who owns that shift queue using monthly extra value caught in the same hours.
- **Start Today:** Pull closed cases → remove post-decision info → compare equal-size queues.
- **Key Question:** *Who would do something different tomorrow if your model were right today?*

### 09/12 — *The State of Enterprise AI* (Menlo Ventures, 2025)
- **Thesis:** Enterprise AI growth comes heavily from **new budgets (55%)** and displaced services/outsourcing, not solely canceling existing software (22%).
- **6-Step Procedure:**
  1. Trace who approved the team's most recent AI invoice and how it reached finance.
  2. Identify the funding bucket: new allocation, canceled contract, or outsourced labor.
  3. *New money:* count turned-away backlog requests and unit value from last month.
  4. *Replacement:* check renewal date and confirm the cost isn't buried inside a bundle.
  5. *Outsourced:* read the full invoice — your price must cover every post-draft check and revision the supplier performs.
  6. Write one measurable outcome and review date directly into the finance approval sentence.
- **Start Today:** Ask who approved the last AI purchase → identify the funding account → draft the finance-approval sentence.
- **Key Question:** *Can the buyer pay you without canceling anything they already use?*

---

## Pillar 2 — Finishing the Job

### 02/12 — *The Box* (Marc Levinson, 2006)
- **Thesis:** Standardized container locks unlocked global shipping; standardized handoffs unlock B2B AI value.
- **6-Step Procedure:**
  1. Watch the user's screen *after* the AI produces a usable answer and start the clock.
  2. Log every paste, date reformat, and column rename required by the destination system.
  3. Grab one redacted accepted export to derive field names, allowed values, and layout specs.
  4. Replay a *rejected* import — flag broken fields and explain fixes before submission.
  5. Test idempotency: send the same record twice and verify it updates cleanly without duplicates.
  6. Quote based on records that arrive intact with zero manual retyping.
- **Start Today:** Record 1 post-reply workflow → collect 1 accepted + 1 rejected file → run both through the same import test.
- **Key Question:** *If the answer is already good, why is someone still copying it into another window?*

### 06/12 — *The Road Ahead* (Bill Gates, Nathan Myhrvold & Peter Rinearson, 1995)
- **Thesis:** Bots suggest; agents complete with verifiable external confirmation — which changes what you can charge.
- **6-Step Procedure:**
  1. Define the external proof of completion with the buyer *before* quoting.
  2. Draw the permission boundary (read-only vs. hold vs. human-approval-before-spend).
  3. Present exact terms (time, total cost, cancellation) at the last reversible step.
  4. Verify by reading the final state back from the destination system (never trust model confidence alone).
  5. Handle missing confirmations by checking the original request before retrying; escalate ambiguities to a human.
  6. Divide total attempt + escalation costs by **billable confirmed completions**.
- **Start Today:** Write completion proof → test a post-approval timeout → check for duplicate guards before retry.
- **Key Question:** *What evidence would a customer accept as proof that you earned your fee?*

### 10/12 — *Generative AI and Sales Productivity* (Lu Fang, Zhe Yuan, Kaifu Zhang et al., 2026)
- **Thesis:** In a 44,614-shopper retail study, presale chat lifted sales `16.3%` (`27.4¢`/shopper) vs. search `2.9%` (`6.48¢`/shopper) — reach can beat headline percentage lift (`4.23×` crossover before costs).
- **6-Step Procedure:**
  1. Check the control group (gap in service vs. replacing an existing human).
  2. Convert percentages into currency per eligible user.
  3. Compute the crossover multiple where the smaller-lift, wider-reach feature wins.
  4. Count unique eligible users for each feature over the same window.
  5. Run randomized assignment including non-buyers in the denominator.
  6. Multiply extra sales by gross margin and subtract returns, model calls, and staff time.
- **Start Today:** Count monthly users for top 2 features → compute `$` per eligible user → subtract serving costs.
- **Key Question:** *Which small improvement reaches enough people to beat your biggest percentage gain?*

---

## Pillar 3 — Pricing the Work

### 03/12 — *The Big Switch* (Nicholas Carr, 2008)
- **Thesis:** When electricity became a utility, rival factories bought the same power; when AI commoditizes, raw model access stops earning margin.
- **6-Step Procedure:**
  1. Draw two invoices: (a) raw model/tool spend, (b) total promised steps including fixes.
  2. Zero out the model bill — list sales, cleanup, QA, and support still required to deliver.
  3. Run the brief through the base model (with permission) and save the unedited output.
  4. Annotate every diff between raw output and client-accepted deliverable by the mistake it prevented.
  5. Split pricing into two tiers: raw **draft** vs. **checked deliverable** with explicit SLA/fix terms.
  6. Track tier uptake and actual QA hours (one extra revision round can erase the premium).
- **Start Today:** Open last approved job → highlight post-generation edits → price checks as a separate line item.
- **Key Question:** *If your client got the same model for free tomorrow, which line on your invoice would they keep?*

### 07/12 — *Better Than Free* (Kevin Kelly, 2008)
- **Thesis:** Scarcity shifts from information to timing, verification, interpretation, and accountability.
- **6-Step Procedure:**
  1. Identify the decision deadline and the latest moment delivery still changes the outcome.
  2. Offer an early checked brief before the meeting alongside the full report on schedule.
  3. Put a named accountable owner behind exact source passages and post-delivery corrections.
  4. Charge separately for interpretation tied to the client's active plan/assumptions.
  5. Test *one* paid upgrade at a time while holding core deliverable fixed.
  6. Lock in upgrades that generate profitable repeat orders.
- **Start Today:** Pick 1 deadline-bound report → check when the client stops reading → quote 1 paid upgrade.
- **Key Question:** *Which part of your work loses most of its value if it arrives a day late?*

### 11/12 — *The Future Workforce Index* (Jennifer Brett & Tong Lin — Upwork, 2026)
- **Thesis:** GenAI/creative contracts surged `+90%` YoY (Q1 2026) while earnings per contract dipped `-13%`. Speed pays only when *total end-to-end hours* drop faster than price.
- **6-Step Procedure:**
  1. Compare two jobs of matching scope, usage rights, and revision terms.
  2. Start the clock *before* drafting (include pitching, calls, setup, feedback chasing).
  3. Compute break-even time (`-13%` fee needs `-13%` total hours, e.g., `78 min` saved on a `10h` job).
  4. Subtract platform fees, model bills, and contractor costs before dividing by total hours.
  5. Pinpoint the single costliest revision and check if upfront direction approval prevents it.
  6. Price in stages: approved direction first, then batches, with direction changes billed separately.
- **Start Today:** Pick 2 comparable paid jobs → compute true net hourly rate → add a price for direction changes.
- **Key Question:** *How much faster did you finish the whole job, including the hours after the draft was ready?*

---

## Pillar 4 — Winning a Renewal

### 04/12 — *Railroaded* (Richard White, 2011)
- **Thesis:** Credits and launch discounts mask unprofitable pilots the way bond proceeds masked empty railroad traffic.
- **6-Step Procedure:**
  1. Separate real customer cash from vendor credits, partner grants, and launch discounts.
  2. Calendar *both* expiry dates: free-compute end date and trial-price end date.
  3. Rebuild last month's full bill at post-credit rates (calls, retries, storage, support hours).
  4. Rank accounts by cost per completed job — flag unlimited plans that bleed on heavy users.
  5. Send a regular-rate renewal quote *while the pilot runs* and identify who approves it.
  6. Track customer renewal **and** post-subsidy gross profit separately.
- **Start Today:** Mark both expiry dates → re-cost 1 account at full rate → send renewal terms early.
- **Key Question:** *When the credits run out on both sides, who still wants this deal?*

### 08/12 — *The Diamond Age* (Neal Stephenson, 1995)
- **Thesis:** Repeat willingness to pay comes from continuity — reducing what the user repeats on session #2.
- **6-Step Procedure:**
  1. With permission, inspect two consecutive requests and flag everything repeated.
  2. Save one approved correction as an explicit, editable/deletable preference.
  3. Blind-test the next fresh task (from scratch vs. with saved preference).
  4. Measure approval time and repeated edits (cosmetic personalization saves zero work).
  5. Track hidden human QA minutes needed to maintain quality for returning accounts.
  6. Keep user preferences portable and ask returning clients what they'd actually miss.
- **Start Today:** Find 1 edit repeated twice → save it with permission → compare both versions on job #2.
- **Key Question:** *On the second job, what can your customer skip because you did the first one?*

### 12/12 — *We Studied 3,500+ AI-Powered Apps* (RevenueCat, 2026)
- **Thesis:** Across `3,519` AI app configs, top 30% achieved `57.9%` first monthly renewal vs. `30.2%` for bottom 30% — winners separate by the second bill.
- **6-Step Procedure:**
  1. Take one full cohort month of first-time payers on the same plan; wait until renewal completes.
  2. Divide successful second payments by cohort size; isolate failed cards, cancels, and plan changes.
  3. Identify the *second finished job* on a different day (not merely app opens).
  4. Ask churned users whether the underlying job ever recurred (separate one-offs from bad product).
  5. A/B test a saved setup on half of new payers and track second-job / second-bill lift.
  6. Deduct usage + support costs; offer one-time pricing if the need is genuinely episodic.
- **Start Today:** Export 1 full month of first payers → count second payments → ask 1 churned user when the need returned.
- **Key Question:** *What happens in your customer's life that makes them need you a second time?*

---

## Pillar 5 — Local / Open-Weight vs. Frontier Model Routing

Key economics & risk observations highlighted in Paul Klay's companion guide:
- **Capability lag:** Small open-weight models lag frontier roughly **11 months** on average (5–7 months on context-grounded coding/scientific reasoning vs. ~28 months on ungrounded factual recall).
- **Production shift:** Open-weight token share grew rapidly on multi-provider gateways (OpenRouter `28% → 72%`, Vercel AI Gateway `7% → 56%` in reported 2026 snapshots) as teams switched routine tasks away from frontier pricing.
- **Privacy, legal & audit risks:** Cloud chat logs can be discovered in litigation or lack privilege; government content requests rise sharply; third-party resellers can silently substitute smaller models (audit cited `11/24` identity failures). Security/forensic tasks may also hit hosted refusals.

### 4-Step Routing Protocol
1. **Select tasks to shift (10 min):** Review the last 10 jobs. Route routine, context-provided tasks (drafting, extraction, log triage, code checks) to open-weight/local candidates; keep novel/long-horizon tasks on frontier models.
2. **Test local execution offline:** Install `Ollama` and pick a model matching local VRAM/RAM (e.g., `16 GB RAM` → ~9B Q4 class, `32 GB` unified / `24 GB GPU` → ~30B Q4 class). Disconnect internet once to confirm offline capability for sensitive data. *(No hardware? Route open-weight via gateways like OpenRouter/Vercel, noting you trade offline privacy for portability.)*
3. **Run a 10-task blind eval (20 min):** Replay 10 accepted `(input, output)` pairs through the cheaper/local model without labels. Threshold for low-risk routine work: **`>= 8/10` wins or ties**. Inspect failure cost carefully before switching.
4. **Tune the harness & hybrid escalation:** Do not swap models cold inside an unoptimized prompt/tool loop (Stanford OpenJarvis research showed large cold-swap drops shrinking near cloud baseline after tuning tools, memory, and instructions). Save user corrections as few-shot examples; escalate only hard sub-steps to a frontier model *after* stripping private/PII data.

---

## Pillar 6 — YC Profitability & Survival Discipline (7 Rules)

Sources: Paul Graham (*Default Alive or Default Dead?*, 2015; *The Fatal Pinch*, 2014; *Ramen Profitable*, 2009; *Do Things that Don't Scale*, 2013; *Startup = Growth*, 2012), Michael Seibel (*Why Does Your Company Deserve More Money?*, 2020), Dalton Caldwell (*Advice for Companies With Less Than 1 Year of Runway*, 2019), Trevor Blackwell (*Startup Growth Tool*), Sam Altman & Paul Buchheit — distilled via `@LoganTGott` (Dec 25, 2026).

1. **Know if you're Default Alive:** Holding expenses constant at your current revenue growth rate, do you hit profitability on existing cash? Calculate the area between expense and revenue curves (`Trevor Blackwell` tool) and raise a margin above exact zero-cash crossover. Say *"We're default dead"* out loud as an immediate alarm.
2. **Avoid the Fatal Pinch:** Never combine ~6 months runway, mediocre growth, and a plan to raise your way out. Spending rises, investor standards tighten, and weak momentum self-reinforces. Act as if current funding is the last you'll ever get; inside the pinch, treat fundraising odds as `0` → shut down, make more, or spend less.
3. **Get to Ramen Profitable:** Cover basic founder living costs (classic PG example: `~$3,000/mo` for two frugal founders). Benefits: better terms, investor pull, morale reset (survival becomes default), and no fundraising productivity crash (raising can drop output to `1/3`). Warning: don't slide into pure consulting just to hit the number.
4. **Don't Hire Your Way to Growth:** Premature hiring is the #1 killer of funded startups (Airbnb waited 4 months post-YC to hire #1). Don't scale broken unit economics (`Paul Buchheit`). With 12–15 months runway and no retention + growth, get lean (`Michael Seibel`). Spend after PMF, not before.
5. **If You're Burning, Cut and Charge:** Benchmark case: `Justin.tv` (early 2010: 50 staff, 8 mo runway, 30M MAU, `$4–6M` run rate, flat growth) failed a 4-month raise, cut burn, and doubled down on ads — flipping in **2 months** from `-$250K/mo` burn to `+$100K/mo` profit (`$8M` rev / `$1M` profit that year), buying the runway that built **Twitch**. Red line: under **2 months of cash** is often the point of no return.
6. **Pick a Weekly Growth Rate & Hit It:** Track revenue (or active users pre-revenue) weekly:
   - `5%/wk` = **`12.6×/yr`** (`$1K/mo → $25M/mo` in 4 years)
   - `7%/wk` = **`33.7×/yr`**
   - `10%/wk` = **`142×/yr`**
   - `1%/wk` = **`$1K/mo → $7.9K/mo`** in 4 years (PMF unresolved)
   Win initial users via unscalable actions (Stripe's *Collison installation*: take the laptop and set them up on the spot; Airbnb door-to-door).
7. **Write Down Plan B & the Switch Date:** Even at `>5×/yr` growth, fundraising is only Plan A. Write down exactly how you survive without raising and the exact calendar date to switch. Delaying cuts helps investors/acquirers stall until you lose leverage (`Dalton Caldwell`). Don't lie to yourself — act fast and decisively.
