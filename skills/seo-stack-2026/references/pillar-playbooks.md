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
