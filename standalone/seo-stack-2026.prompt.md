# SEO Stack 2026 — Complete Standalone Skill (For Claude, ChatGPT, Gemini & Perplexity)

> Apply the complete 11-pillar 2026 SEO & AI Search (GEO/AEO) framework below to the user's request. Connect all relevant folders rather than working in a single isolated SEO silo.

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


---

# 2026 SEO Stack — 11-Pillar Deep Playbooks

Detailed execution rules for each of the 11 folders in the 2026 SEO Stack.

---

## 1. Keywords
- **Finding Them:** Mine 4 real sources before opening keyword tools: (a) customer support/sales objections & community threads (Reddit, HN, GitHub issues), (b) Google Search Console existing impression queries (`positions 8–25`), (c) competitor top traffic pages & sitemaps, (d) autocomplete / People Also Ask / LLM follow-up prompts.
- **Volume + Difficulty Reality Check:** Zero-volume or `10–100/mo` bottom-funnel queries in B2B/SaaS/AI tools frequently convert 10x better than `10,000/mo` informational vanity terms. Evaluate SERP strength by checking *who* ranks in top 5 (forum threads, outdated docs, or weak subpages = green light).
- **Search Intent Alignment:** Classify every cluster into:
  - *Informational* (`how to`, `what is`, benchmarks, tutorials)
  - *Commercial Investigation* (`best X for Y`, `X vs Y`, `X alternatives`, `X pricing/review`)
  - *Transactional* (`free X generator`, `convert X to Y`, `download/signup`, tool landing page)
  - *Navigational* (brand/product docs)
  **Rule:** Match the dominant SERP asset type. If Google ranks interactive tools for a query, a 2,000-word blog post will not win — ship a lightweight interactive tool page.
- **Low-Competition Wins & Competitor Gaps:** Target queries where competitors lack dedicated pages, or where Reddit/Quora/outdated 2023 posts sit in top 5.
- **Clustering by Topic:** Group keywords that share `≥3–4` identical URLs in top-10 Google results into **one single canonical page**. Separate pages for near-identical intents cause keyword cannibalization.

---

## 2. On-Page
- **Titles + Meta Descriptions:**
  - `<title>`: `50–60` characters. Front-load primary keyword + specific differentiator (`2026`, benchmark, free tool, speed/outcome). Avoid boilerplate site-name prefixes.
  - `<meta name="description">`: `140–155` characters. State the concrete answer/outcome and who it is for to maximize CTR.
- **Headings + URLs:**
  - Exactly one `<h1>` matching the core user promise.
  - `<h2>` and `<h3>` structured around real sub-questions and comparison axes (never generic `Introduction` / `Conclusion` headers).
  - URLs: short, lowercase, hyphenated, evergreen slugs (`/ai-voice-cloning-api`, never `/blog/2026/12/25/post-123-final-v2`).
- **Internal Links:**
  - Every new page needs **3–5 incoming internal links** from relevant existing pages and **3–5 outgoing internal links** to sibling spokes, parent pillar hubs, and conversion pages.
  - Use specific descriptive anchor text (`"selective ASR reprocessing benchmarks"`), never `"click here"` or `"read more"`.
- **Image Alt Text:** Describe the visual information + functional context concisely (`"Latency vs WER tradeoff chart for Turkish Whisper models"`), compress as WebP/AVIF with explicit `width` and `height`.
- **Schema (JSON-LD):** Match visible page content strictly:
  - SaaS / Developer Tool → `SoftwareApplication` + `Organization`
  - Comparisons / Guides → `Article` + `BreadcrumbList` (+ `FAQPage` only for genuine on-page FAQs)
  - E-commerce / Marketplace → `Product` with real `offers` / `aggregateRating`
- **Featured Snippets:** Immediately beneath target `<h2>` question headings, provide a **40–55 word direct definition paragraph**, a `<ol>` step list, or a clean HTML `<table>`.

---

## 3. Technical
- **Crawling + Indexing:**
  - Critical content, links, titles, and JSON-LD must be present in initial server-rendered / static HTML (SSR/SSG) rather than injected late after client-side fetches.
  - Audit GSC *Pages → Why pages aren't indexed* (`Crawled - currently not indexed` signals thin/duplicate value or weak internal linking; `Discovered - currently not indexed` signals crawl budget / orphan architecture).
- **Sitemaps + `robots.txt`:**
  - `sitemap.xml`: Include **only** `200 OK`, indexable, canonical URLs. Update `<lastmod>` only when meaningful content changes.
  - `robots.txt`: Point to `Sitemap: https://domain.com/sitemap.xml`. Block internal search/filter/admin traps, **never** block CSS/JS bundles needed for rendering, and consciously allow AI search retrieval bots (`OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`) if you want AI citations.
- **Canonicals + Redirects:**
  - Every indexable page emits a self-referencing `<link rel="canonical" href="...">` enforcing one protocol (`https`), one host (`www` vs apex), and one trailing-slash convention.
  - Use single-hop `301` redirects for moved URLs; eliminate `302` leaks, redirect chains (`A → B → C`), and internal links pointing to redirected URLs.
- **Page Speed + Mobile (Core Web Vitals):**
  - Targets: **`LCP ≤ 2.5s`**, **`INP ≤ 200ms`**, **`CLS ≤ 0.1`**.
  - Preload/prioritize hero LCP asset (`fetchpriority="high"`), lazy-load below-the-fold media, defer non-critical third-party scripts, verify mobile viewport and tap-target spacing.
- **HTTPS:** Enforce HTTPS everywhere (`301` from HTTP, HSTS header, zero mixed-content assets).

---

## 4. Content
- **Topical Authority & Topic Clusters:** Own a niche completely before expanding horizontally. Build a **Pillar Hub** covering the domain map and link bidirectionally to deep **Spoke Pages** answering every sub-problem, integration, comparison, and edge case.
- **Content Gaps:** Compare your cluster map against user journey stages (Problem Unaware → Solution Compare → Implementation/API Docs → Troubleshooting).
- **Refreshing Decaying Pages:** Every quarter, pull pages whose GSC clicks or impressions dropped `≥20%` over 90 days vs prior 90 days. Update outdated screenshots/stats/code, add missing sub-intents from GSC queries, tighten the intro to answer-first, and re-promote internally.
- **Programmatic Pages (with Quality Guardrails):**
  - Valid pSEO patterns: `[Tool A] vs [Tool B]`, `[Use Case] templates`, `[Format A] to [Format B] converter`, `[Integration] + [Product] workflow`, `[City/Language] benchmarks`.
  - **Hard Rule — Quality Over Volume:** Never ship 1,000 mad-libs pages swapping one noun. Every programmatic page must combine **unique structured data/metrics/examples/interactive utility** that genuinely solves that specific query; `noindex` or prune combinations lacking sufficient data.

---

## 5. Off-Page
- **Linkable Assets (Highest Leverage):** Ship free micro-tools, calculators, live industry trackers, original benchmark studies, or open-source templates/repos that journalists, bloggers, and developers naturally cite.
- **Digital PR:** Turn proprietary product/research data into concise data stories with embeddable charts.
- **Guest Posts & Partnerships:** Contribute deeply technical or practitioner pieces to real ecosystems your buyers read (never link-farm sites).
- **Broken Link Building:** Find dead `404` resource links in your niche using Ahrefs/Semrush, ship a superior replacement resource, and notify the maintainer concisely.
- **Backlink Audits:** Monitor referring domain velocity, anchor-text naturalness, and lost links to reclaim (`404` pages on your own site that still have external backlinks → `301` redirect immediately to the closest live page!).

---

## 6. Local *(When Product/Business Has Physical or Regional Presence)*
- **Google Business Profile (GBP):** Exact primary + secondary categories, complete services/products, UTM-tagged website & booking links, weekly real photos, seeded Q&A.
- **Citations + NAP Consistency:** Identical **Name, Address, Phone** formatting across GBP, Apple Business Connect, Bing Places, local chambers, and vertical directories.
- **Reviews:** Systematic post-delivery review request flow + prompt, helpful owner responses naturally reflecting service context.

---

## 7. International *(When Serving Multiple Languages or Countries)*
- **`hreflang`:** Reciprocal `hreflang` tags (every locale links to every other locale **plus itself**, plus `x-default` fallback) via `<head>` or XML sitemap.
- **Country Targeting:** Prefer clean subdirectories (`example.com/tr/`, `example.com/de/`) on a single strong domain over fragmented fresh ccTLDs unless legal/local-trust requirements dictate otherwise.
- **Real Translation, Not Just Machine Output:** Adapt keyword research per language (direct literal translations often have zero search volume!), localize currency/examples/regulations/idioms, and have native-level editorial review.

---

## 8. AI Search (GEO / AEO — Getting Cited by ChatGPT, Perplexity, Claude & AI Overviews)
- **How LLM Retrieval Picks Citations:** AI search engines decompose user prompts into fan-out web queries (heavily leveraging Bing & Google indexes + direct crawlers), retrieve top passages, and synthesize answers favoring **clear entity definitions, high information density, verifiable numbers, and multi-source consensus**.
- **Answer-First Content:**
  - Put the direct, quotable answer in the first `2–3` sentences of the page and under each `<h2>`.
  - Use explicit **comparison tables** (`Feature | Option A | Option B | Best For`), **pros/cons**, **concrete pricing/latency/accuracy numbers**, and **first-hand benchmarks**. LLMs extract structured tables and crisp factual claims far more reliably than narrative fluff.
- **Brand + 3rd-Party Mentions (Off-Site Co-Occurrence):**
  - If only your own domain says you are the best `X`, LLMs discount it. Earn authentic presence across **3rd-party ground-truth surfaces**: GitHub repos/awesome-lists, Reddit discussions, Hacker News, YouTube tutorials (transcripts are indexed!), Product Hunt, G2/Capterra, Wikipedia/Wikidata (if notable), and independent `"Best X tools"` roundups.
- **Machine & Bot Accessibility:**
  - Ensure `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`, `Google-Extended` (if citation desired), and `Bingbot` are allowed in `robots.txt` and not blocked by overly aggressive WAF/bot challenges on public docs/blog routes.
  - Provide clean `/llms.txt` on developer/documentation sites summarizing canonical doc URLs.
- **Tracking AI Visibility:**
  - Maintain a fixed **20–30 buyer-prompt benchmark set** (e.g., *"best API for real-time image generation"*, *"fastest Turkish ASR model"*). Test monthly across ChatGPT (with Search), Perplexity, Claude, Gemini, and Google AI Overviews; track **Citation Presence (%)**, **Cited URLs** (yours vs 3rd-party reviews), and **Positioning Accuracy**.

---

## 9. Measurement
- **Search Console + Bing Webmaster Tools:** Verify both on Day 1. Submit `sitemap.xml` to both (Bing Webmaster Tools directly improves discoverability for Bing-backed AI search).
- **GA4 + Conversions:** Track real business outcomes (`sign_up`, `demo_booked`, `api_key_created`, `purchase`) attributed by **First User / Session Landing Page** — traffic without conversions is vanity. Create a custom channel group for **AI Search Referrals**.
- **Rank Tracking:** Track rankings at the **topic-cluster level** (primary + 3–5 representative cluster terms), not isolated single keywords.
- **One Dashboard You Actually Check:** Build a single 1-page view (Looker Studio / PostHog / script output) checked weekly in 5 minutes:
  1. Non-brand Organic Clicks & CTR (GSC)
  2. Organic + AI Referral Conversions (GA4)
  3. Top 5 Gaining & Top 5 Decaying URLs (90d vs prior 90d)
  4. New Referring Domains & 3rd-Party Mentions
  5. AI Prompt Citation Score (monthly check)

---

## 10. Tools
- **Google Search Console + Bing Webmaster Tools:** Free, first-party ground truth — always start here before trusting third-party traffic estimates.
- **Screaming Frog:** Crawl staging and live sites to catch broken links (`404`), redirect chains, duplicate/missing titles, canonical mismatches, render issues, and orphan pages.
- **Ahrefs / Semrush / SE Ranking:** Competitor keyword gaps, SERP overlap analysis, backlink gap discovery, broken-link reclamation, and rank tracking.

---

## 11. Automation
- **AI Workflows + Agents:** Use agents for SERP research synthesis, GSC query-to-page gap mapping, structured brief generation, schema generation, and technical QA — never for unreviewed mass content spam.
- **Auto Reporting:** Weekly scheduled pull from GSC API + GA4 Data API flagging sudden indexing drops, `>20%` click decay, or breakout queries (`high impressions, CTR < 2%` → rewrite title/meta!).
- **Keyword Clustering:** Automate grouping raw keyword exports via SERP URL overlap or embeddings + cosine similarity.
- **Internal Linking at Scale:** Script scans across Markdown/CMS corpus to match entity/topic mentions against canonical target URLs and suggest contextual anchor insertions.
- **API Pipelines:** Connect `GSC API` + `Bing Webmaster API` + crawler output into your codebase/vault so content refreshes and technical fixes run as continuous engineering loops.


---

# SEO Stack 2026 — Audit Templates & Production Snippets

## 1. Full 11-Folder SEO & AI Search Audit Scorecard

Use this structure when delivering an SEO audit:

```markdown
## 2026 SEO Stack Audit: <Project / Domain>

### Executive Diagnosis (Broken Cross-Folder Connections)
- **Biggest Bottleneck:** <e.g., Technical rendering / crawl block / intent mismatch / zero AI-citation surfaces>
- **Fastest 30-Day Win:** <concrete connection between 2+ folders>

### 11-Folder Scorecard
| # | Folder | Status | Key Evidence Found | Highest-Impact Fix |
|---|---|---|---|---|
| 1 | Keywords | 🟢/🟡/🔴 | ... | ... |
| 2 | On-page | 🟢/🟡/🔴 | ... | ... |
| 3 | Technical | 🟢/🟡/🔴 | ... | ... |
| 4 | Content | 🟢/🟡/🔴 | ... | ... |
| 5 | Off-page | 🟢/🟡/🔴 | ... | ... |
| 6 | Local | 🟢/🟡/🔴/⚪ | ... | ... |
| 7 | International | 🟢/🟡/🔴/⚪ | ... | ... |
| 8 | AI Search (GEO) | 🟢/🟡/🔴 | ... | ... |
| 9 | Measurement | 🟢/🟡/🔴 | ... | ... |
| 10 | Tools | 🟢/🟡/🔴 | ... | ... |
| 11 | Automation | 🟢/🟡/🔴 | ... | ... |

### Prioritized Execution Roadmap (Impact × Speed)
1. **[P0 — Ship Today]** ...
2. **[P0 — Ship Today]** ...
3. **[P1 — This Week]** ...
4. **[P1 — This Week]** ...
5. **[P2 — Compounding Loop]** ...
```

---

## 2. Production `<head>` + JSON-LD Reference Template

```html
<title>Primary Keyword — Specific Outcome or Differentiator | Brand</title>
<meta name="description" content="Direct 140–155 char outcome-driven summary answering the search intent and stating who it's built for." />
<link rel="canonical" href="https://example.com/clean-topic-slug" />

<!-- International (only if multi-language; include self + x-default) -->
<link rel="alternate" hreflang="en" href="https://example.com/clean-topic-slug" />
<link rel="alternate" hreflang="tr" href="https://example.com/tr/temiz-konu-slug" />
<link rel="alternate" hreflang="x-default" href="https://example.com/clean-topic-slug" />

<!-- OpenGraph & Social -->
<meta property="og:type" content="website" />
<meta property="og:title" content="Primary Keyword — Specific Outcome | Brand" />
<meta property="og:description" content="Concise value proposition for social and chat unfurls." />
<meta property="og:url" content="https://example.com/clean-topic-slug" />
<meta property="og:image" content="https://example.com/og/clean-topic-slug.png" />
<meta name="twitter:card" content="summary_large_image" />

<!-- JSON-LD Structured Data (SoftwareApplication + Organization example) -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#organization",
      "name": "BrandName",
      "url": "https://example.com",
      "sameAs": [
        "https://github.com/org",
        "https://x.com/brand",
        "https://www.linkedin.com/company/brand"
      ]
    },
    {
      "@type": "SoftwareApplication",
      "name": "ProductName",
      "applicationCategory": "DeveloperApplication",
      "operatingSystem": "Web",
      "url": "https://example.com/clean-topic-slug",
      "description": "Clear factual entity definition matching visible on-page copy.",
      "publisher": { "@id": "https://example.com/#organization" }
    }
  ]
}
</script>
```

---

## 3. Search + AI Search Ready `robots.txt`

Allows Google, Bing, and major AI answer/citation crawlers while blocking internal private/admin paths:

```txt
User-agent: *
Allow: /
Disallow: /api/
Disallow: /admin/
Disallow: /dashboard/

# Explicit allow for Search & AI Citation Retrieval Bots
User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

Sitemap: https://example.com/sitemap.xml
```

*(Note: If you want to appear in ChatGPT Search citations while opting out of foundation-model pretraining, keep `OAI-SearchBot` and `ChatGPT-User` set to `Allow: /` while configuring `GPTBot` separately according to your data policy.)*

---

## 4. Answer-First Page Section Blueprint (For Featured Snippets + AI Citations)

```markdown
# H1: Exact Problem / Topic Promise

**TL;DR / Direct Answer (40–55 words):** <Crisp, factual definition or verdict with 1–2 concrete numbers so Google Featured Snippets, ChatGPT, and Perplexity can cite this passage verbatim.>

## Comparison / Decision Matrix
| Solution / Approach | Latency / Cost / Metric | Best For | Key Tradeoff |
|---|---|---|---|
| ... | ... | ... | ... |

## How It Works / Step-by-Step Implementation
1. **Step 1:** ...
2. **Step 2:** ...
```

---

## 5. GA4 AI Search Referral Channel Regex

Use this regex in GA4 (`Session source`) to isolate traffic arriving from AI answer engines:

```regex
^(.*chatgpt\.com|.*openai\.com|.*perplexity\.ai|.*claude\.ai|.*gemini\.google\.com|.*copilot\.microsoft\.com|.*you\.com|.*phind\.com)$
```
