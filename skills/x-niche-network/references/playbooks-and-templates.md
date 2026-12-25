# X Niche Network — Playbooks, Templates & Ecosystem Audit

Companion reference for `x-niche-network`. Replace `[brackets]` strictly with real numbers and real work — never fabricate benchmarks or experience.

---

## 1. Ready-to-Use Proof-of-Work Templates (EN & TR)

### Format A — Benchmark / Before → After
- **EN:**
  > Tested `[single change]` on `[model / pipeline]` (`[CPU/GPU]`).
  >
  > - Before: `[metric A]`
  > - After: `[metric B]`
  > - Caveat: `[one honest limit]`
  >
  > Anyone else hitting `[specific bottleneck]` here?
  *(1st reply: GitHub repo / repro script + environment details.)*
- **TR:**
  > `[model / akış]` üzerinde `[tek değişiklik]` test ettim (`[donanım]`).
  >
  > - Önce: `[ölçüm A]`
  > - Sonra: `[ölçüm B]`
  > - Sınır: `[dürüst kısıt]`
  >
  > Aynı darboğaza takılan var mı?

### Format B — Honest Bug / Failure Teardown
- **EN:**
  > Spent `[X]` hours debugging why `[unexpected failure]` happened in `[stack]`.
  >
  > Root cause: `[1 plain sentence]`.
  > Fix: `[1 line or screenshot]`.
  >
  > Leaving this here in case it saves someone else a night — curious how you guard against this in prod?

### Format C — Reproducible Mini-Artifact
- **EN:**
  > Built a tiny `[open-source / script]` to solve `[specific pain]` in `[stack]` without `[bloated dependency]`.
  >
  > Runs locally in `[time]` on `[hardware]`. Screenshot/output below.
  > What edge case would break this on your setup?
  *(1st reply: Repo link + MIT license + 2-line quickstart.)*

### Format D — Mon / Wed / Fri Build Arc
- **Mon (Plan):** *"This week I'm testing `[specific hypothesis]` on `[project]`. Biggest unknown: `[hurdle]`. Will post the real numbers Friday."*
- **Wed (Work):** *"[15s clip / screenshot] Midway note: `[what surprised you or broke]`."*
- **Fri (Result):** *"Shipped `[vX.Y / experiment]`. Measured `[metric]` on `[hardware]`. Next week: `[one next step]`. Link in reply."*

---

## 2. High-Signal Technical Reply Templates

1. **Empirical Add:**
   > *"Ran into this exact behavior on `[setup/hardware]` — `[metric]` stayed flat until we changed `[specific parameter]`. Did you measure `[related variable]` too?"*
2. **Sharp Clarifying Question:**
   > *"Super clean breakdown. Curious on `[specific edge case]`: does `[A]` still hold once `[B / batch / memory / latency]` scales up, or does it flip?"*
3. **Tiny Artifact / Fix:**
   > *"Hit the same snag last week — wrapping `[step]` with `[minimal fix]` avoided it on `[version/device]`. Happy to share the 10-line repro if helpful."*
4. **Contrasting Data Point:**
   > *"Interesting — we saw the opposite on `[smaller/different dataset or hardware]`: `[metric A]` vs `[metric B]`. Likely because of `[hypothesis]`?"*

**Banned replies:** *"Great post!"*, *"100% agree!"*, *"So valuable, thanks for sharing!"*, *"Check out my product!"*, or AI-polished multi-paragraph essays.

---

## 3. Warm DM Scripts (3 Sentences Max)

### Script 1 — Value / Repro Share (No Ask)
> Hey `[Name]` — saw your post about `[exact issue]`.
> I ran a quick test on `[similar setup]` and got `[concrete observation]`; sharing the snippet in case it saves debugging time: `[link]`.
> No need to reply — just thought it might be useful.

### Script 2 — Peer Feedback After 2–3 Public Replies
> Hey `[Name]` — really enjoyed our back-and-forth on `[topic]` this week.
> I'm wrapping up `[project/experiment]` (`[1-line scope]`) and your note on `[detail]` changed how I benchmark it.
> If you ever have 2 minutes to glance at `[specific question / 1 screenshot]`, would love your honest take (totally fine if busy).

### Script 3 — Founder / Builder Respectful Note
> Hey `[Name]` — I've been following your `[product/post]` work on `[specific bottleneck]`.
> Built a small open-source reproduction / edge-case fix for `[exact pain]`: `[link]`.
> Sharing in case it's useful to your team — happy to tweak or close anything if off-base.

---

## 4. Private X List Curation Rubric (`20–30` Accounts)
Keep **one private list** (no noise, no algorithm clutter):
- `12–18` **Peers (`1K–30K`):** Post real code/experiments at least 2×/week and actually reply to comments.
- `5–8` **Founders / Target Engineers:** Companies in your target technical domain (e.g., inference, dev-tools, B2B AI).
- `3–5` **Maintainers / Benchmark Authors:** Upstream OSS maintainers and evaluators whose threads attract sharp practitioners.

**Prune monthly:** Remove accounts that post only hype, never reply, or drift off your niche.

---

## 5. Weekly 20-Minute/Day Low-Burnout Schedule
| Day | 10 min (Replies) | 5 min (Close Loops) | 5 min (Post) |
|---|---|---|---|
| Mon | 3–4 technical replies on X List | Answer comments on own posts | Plan / hypothesis post (optional) |
| Tue | 3–4 technical replies | Answer comments | — |
| Wed | 3–4 technical replies | Answer comments | Raw mid-week clip/finding |
| Thu | 3–4 technical replies | Answer comments | — |
| Fri | 3–4 technical replies | Answer comments | Shipped result + metric + 1st-reply link |
| Weekend | 1–2 warm DMs (only if earned) | Prune X List if needed | Rest / zero forced posting |

---

## 6. Why This Skill Exists (Gap vs. Existing GitHub X Skills)
Public GitHub X-growth `SKILL.md` repos reviewed on Dec 25, 2026 largely fall into three buckets:
1. **Marketing/competitor-audit suites** (e.g., `alirezarezvani/claude-skills`, `doodledood/claude-code-plugins`) — heavy corporate strategy scripts, overkill for solo builders.
2. **Thread/calendar generators** (e.g., `sergebulaev/x-skills`) — strong formatting, less emphasis on mutual-graph replies and warm DMs.
3. **Bot/CLI automation workflows** (e.g., `Lord1Egypt/awesome-skill-forge`, automated posting scripts) — violate authenticity and risk mutes, spam flags, and negative algorithmic penalties on small accounts.
*(Closest developer-first sibling: `Nitin-cyperpunk/X-Growth-Automation`, focused on authentic engineering lessons.)*

`x-niche-network` fills the exact gap: **human-only, zero-bot niche relationship building** anchored in Proof-of-Work, mutual reply loops, and value-first DMs — complementing (not replacing) `x-tweet-hooks`.
