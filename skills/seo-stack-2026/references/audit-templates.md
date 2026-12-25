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
