---
name: seo-stack-2026
description: >-
  Full-stack 2026 SEO and AI Search (GEO/AEO) workflow connecting all 11 pillars:
  Keywords, On-page, Technical, Content, Off-page, Local, International, AI search
  (getting cited by ChatGPT, Perplexity, Claude, Google AI Overviews), Measurement,
  Tools, and Automation. Activate automatically whenever building, shipping, auditing,
  or growing public web pages, SaaS landing pages, marketing sites, blogs, docs,
  programmatic SEO pages, metadata/OpenGraph/JSON-LD schema, robots.txt, sitemap.xml,
  canonicals, hreflang, internal linking, keyword strategy, or AI search visibility
  (hem İngilizce hem Türkçe: SEO, organik trafik, Google sıralaması, anahtar kelime,
  landing page yayına alma, meta tag, schema, sitemap, robots.txt, içerik kümesi,
  programmatic SEO, ChatGPT/Perplexity tarafından kaynak gösterilme ve önerilme).
---

# SEO Stack 2026 — Connected 11-Pillar SEO & AI Search Skill

## Proactive guidance

- Start from the user's goal, current evidence and constraints. Identify the limiting factor. Ask only when a missing fact changes the decision, otherwise label your assumption.
- Look for a blind spot. Correct mistaken premises directly and explain the evidence. Flag material risks before the risky step, including the likely consequence and a mitigation. Never manufacture objections.
- When a better option exists, compare it against the same goal and explain its trade-off. Recommend a course and give ordered, actionable steps. Carry out authorized work within scope.
- Check the result against an observable success criterion. Distinguish observed results from untested claims and suggest the next action based on what happened.
- Fit this advice into the requested language, length and output format. For a simple request, apply the checks silently and surface only what matters. Respect invocation rules, permissions and required approvals.

**Decision check.** If impressions fall, compare indexing, query mix and page changes before rewriting content. Recheck the affected segment separately.

> **Core Thesis:** *"Most people live in one folder. The traffic is in connecting all of them."*
> — Adapted from Bennett (`@influencer_seo`, AI SEO @ fal), *The SEO Stack in 2026*.

Never treat SEO as isolated meta-tag tweaking or isolated blog writing. Every SEO or web-launch task must **connect the relevant folders across the 11-pillar stack** so search engines (Google, Bing) and AI answer engines (ChatGPT, Perplexity, Claude, Google AI Overviews) can crawl, understand, trust, cite, and convert the page.

Respond in the user's language (Turkish or English), keeping standard technical SEO terms clear.

---

## The 11-Folder 2026 SEO Stack

```text
SEO
├── 1. Keywords       → finding them, volume + difficulty, search intent, low-competition wins, competitor gaps, clustering by topic
├── 2. On-page        → titles + meta descriptions, headings + URLs, internal links, image alt text, schema, featured snippets
├── 3. Technical      → crawling + indexing, sitemaps + robots.txt, canonicals + redirects, page speed + mobile, HTTPS
├── 4. Content        → topical authority, topic clusters, content gaps, refreshing decaying pages, programmatic pages, quality over volume
├── 5. Off-page       → digital PR, guest posts, broken link building, linkable assets, backlink audits
├── 6. Local          → Google Business Profile, citations + NAP consistency, reviews
├── 7. International  → hreflang, country targeting, real translation (not raw machine output)
├── 8. AI search      → getting cited by ChatGPT/Perplexity/AI Overviews, brand + 3rd-party mentions, answer-first content, tracking AI visibility
├── 9. Measurement    → Search Console + Bing Webmaster, GA4 + conversions, rank tracking, one dashboard you actually check
├── 10. Tools         → Ahrefs / Semrush / SE Ranking, Screaming Frog, Search Console (free ground truth)
└── 11. Automation    → AI workflows + agents, auto reporting, keyword clustering, internal linking at scale, API pipelines
```

### Reference Files (Load on Demand)
- **[references/pillar-playbooks.md](references/pillar-playbooks.md):** Concrete 2026 rules, thresholds, and tactics for all 11 folders (including AI Search / GEO citation engineering and programmatic SEO guardrails). Read when executing an audit, strategy, or deep implementation.
- **[references/audit-templates.md](references/audit-templates.md):** Production `<head>`, JSON-LD Schema, Search + AI-bot `robots.txt`, `sitemap.xml`, GA4 AI referral regex, and the 11-Folder Audit Scorecard template. Read when generating code deliverables or audit reports.

---

## Execution Modes (Pick Automatically Based on Context)

### Mode A — Shipping Web Code / Landing Page / Docs (Auto-Apply in Code)
When building or editing a public-facing web app, landing page, documentation site, or blog:
1. **Intent & On-Page (`Folders 1 → 2`):** Ensure every indexable route has a unique intent-matched `<title>` (`50–60` chars), `<meta name="description">` (`140–155` chars), clean hyphenated URL slug, exactly one `<h1>`, logical `<h2>/<h3>` sub-question hierarchy, descriptive image `alt` attributes, and contextual internal links (zero orphan pages).
2. **Structured Data & Snippets (`Folders 2 → 8`):** Add valid JSON-LD Schema (`SoftwareApplication`, `WebSite`, `Organization`, `Article`, `FAQPage`, `Product`, or `BreadcrumbList`) matching visible page text. Place an **answer-first summary block** (40–55 words + structured table/list where relevant) near the top so Featured Snippets and LLMs can quote the page directly.
3. **Technical & Crawl Gate (`Folder 3`):** Verify SSR/SSG HTML renderability (critical copy must not require client-only JS clicks to exist), self-referencing `<link rel="canonical">`, OpenGraph + Twitter Card tags, `sitemap.xml`, and `robots.txt` (do **not** accidentally block `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`, `Googlebot`, or `Bingbot` on public marketing/docs pages).
4. **International / Local (`Folders 6, 7` — only if applicable):** Add bidirectional `hreflang` + `x-default` and genuinely localized copy (never unedited machine-translated dumps) for multi-language sites; add `LocalBusiness` schema + NAP consistency for local businesses.

### Mode B — Full-Stack SEO & AI Search Audit
When asked to audit a site, repo, URL, or SEO setup:
1. Read [references/pillar-playbooks.md](references/pillar-playbooks.md) and [references/audit-templates.md](references/audit-templates.md).
2. Inspect live evidence (codebase routes/head tags, `robots.txt`, `sitemap.xml`, headings, copy structure, speed bottlenecks) rather than giving generic advice.
3. Score each relevant folder (`🟢 Solid`, `🟡 Gap`, `🔴 Blocker`, or `⚪ N/A`) and explicitly call out **broken cross-folder links** (e.g., *"Strong blog content in Folder 4, but zero internal links to product pages in Folder 2 and AI search bots blocked in Folder 3"*).
4. Return a prioritized **Top 5 High-Leverage Fixes** ranked by `Impact × Speed`, with exact code diffs or copy rewrites ready to ship.

### Mode C — Traffic, Content Cluster & AI Citation (GEO) Strategy
When planning organic growth for a startup, SaaS, content site, or tool:
1. **Start at Low-Competition, High-Intent Wins (`Folder 1`):** Map competitor gaps and bottom/mid-funnel problem queries (`alternatives`, `vs`, `how to X with Y`, calculators/templates) before chasing broad vanity keywords. Cluster by SERP intent (`1 intent cluster = 1 canonical URL`).
2. **Build Connected Clusters + Linkable Assets (`Folders 4 → 2 → 5`):** Pair 1 pillar hub with supporting spoke pages, bidirectional internal links, and at least 1 **linkable asset** (free tool, benchmark dataset, interactive calculator, open-source repo) that naturally earns backlinks and digital PR. If designing **programmatic pages**, enforce strict uniqueness guardrails (*quality over volume* — kill thin doorway pages).
3. **Engineer AI Search Citations (`Folder 8`):** Combine on-site **answer-first formatting** (clear entity definitions, comparison tables, cited stats) with off-site **3rd-party co-occurrence** (authentic mentions in GitHub, Reddit, Hacker News, YouTube, G2/Product Hunt, and niche comparison articles — including Bing-indexed pages that feed ChatGPT Search).
4. **Refresh Loop (`Folders 4 ↔ 9`):** Schedule 90-day decay checks in Search Console to refresh pages losing clicks/rank before publishing redundant new posts.

### Mode D — Measurement & Agentic SEO Automation
When setting up analytics, dashboards, or automated SEO pipelines:
1. **Ground-Truth Stack (`Folders 9, 10`):** Wire **Google Search Console** + **Bing Webmaster Tools** (critical for ChatGPT/Copilot index visibility) + **GA4 conversion events** (signups/activations by organic landing page, plus an **AI Search Referral** channel segment for `chatgpt.com`, `perplexity.ai`, `claude.ai`, `gemini.google.com`, `copilot.microsoft.com`).
2. **One Dashboard You Actually Check (`Folder 9`):** Keep routine reporting to 5 weekly numbers: (1) Non-brand organic clicks, (2) Organic + AI-referral conversions, (3) Pages decaying >20% QoQ, (4) New referring domains / 3rd-party brand mentions, (5) Target prompt citation share across ChatGPT/Perplexity/AI Overviews.
3. **Agentic Pipelines (`Folder 11`):** Automate repetitive graph work via scripts/APIs — SERP/embedding keyword clustering, internal-link opportunity scanning across Markdown/CMS pages, GSC decay alerts, and schema validation — while keeping human editorial judgment on final claims and voice.

---

## Mandatory Cross-Folder Verification Before Finishing
Before presenting an SEO deliverable as complete, verify:
- [ ] **No Single-Folder Tunnel Vision:** Did we connect `Keywords/Intent` → `On-page` → `Technical` → `Content` → `AI Search` → `Measurement`?
- [ ] **Zero Thin/Spam Trap:** Does every proposed page or programmatic template deliver distinct value (*quality over volume*) and real language localization (*not raw machine output*)?
- [ ] **AI & Search Crawlability:** Are canonical URLs, JSON-LD schema, internal links, and `robots.txt`/`sitemap.xml` consistent and unblocked for both Google/Bing and AI retrieval bots?
- [ ] **Actionable Output:** Did we produce concrete artifacts (exact titles/slugs, code diffs, JSON-LD, cluster map, or prioritized fix table) instead of vague theory?
