# AI Agent Skills (`ai-agent-skills`)

Cross-platform, portable AI skills and single-file prompt bundles compatible with **Claude (Web / Projects / Claude Code)**, **ChatGPT (Web / Projects / Custom GPTs)**, **OpenAI Codex**, **Google Antigravity**, and **Cursor**.

---

## Included Skills

### 1. `seo-stack-2026` — Full-Stack 2026 SEO & AI Search (GEO/AEO)
Adapted from Bennett (`@influencer_seo`, AI SEO @ fal)'s 11-pillar 2026 SEO architecture (*"most people live in one folder; the traffic is in connecting all of them"*):
- **11 Connected Pillars:** `Keywords` · `On-page` · `Technical` · `Content` · `Off-page` · `Local` · `International` · `AI search (ChatGPT / Perplexity / AI Overviews citations)` · `Measurement` · `Tools` · `Automation`
- **Agent Skill Directory (Progressive Disclosure):** [`skills/seo-stack-2026/SKILL.md`](skills/seo-stack-2026/SKILL.md) + [`references/`](skills/seo-stack-2026/references/)
- **Single-File Cloud AI Bundle (1-URL fetch for ChatGPT & Claude Web):** [`standalone/seo-stack-2026.prompt.md`](standalone/seo-stack-2026.prompt.md)

---

## Quick Usage Across AI Platforms

### A. ChatGPT (Web / Projects / Custom GPTs) & Claude.ai (Web / Projects)
Paste this one-liner directly into **ChatGPT**, **Claude**, **Perplexity**, or **Gemini** (or attach the raw URL / file to a Project):

```text
Fetch and apply the SEO Stack 2026 skill from https://raw.githubusercontent.com/AHMETHAKANBEZIR1/ai-agent-skills/main/standalone/seo-stack-2026.prompt.md for this task:
```

*(Türkçe kısayol)*:
```text
Şu adresteki SEO Stack 2026 skill dosyasını oku ve bu görevde uygula: https://raw.githubusercontent.com/AHMETHAKANBEZIR1/ai-agent-skills/main/standalone/seo-stack-2026.prompt.md
```

- **Claude Projects / Custom GPTs:** You can also connect this GitHub repo (`AHMETHAKANBEZIR1/ai-agent-skills`) directly via the GitHub integration or upload `standalone/seo-stack-2026.prompt.md` into Project Knowledge.

### B. Google Antigravity / Claude Code / OpenAI Codex (Local Auto-Trigger)
Clone and copy `skills/seo-stack-2026` into your agent's `skills/` directory so it activates automatically whenever you build, ship, or audit web pages and SEO:

```bash
git clone https://github.com/AHMETHAKANBEZIR1/ai-agent-skills.git

# Antigravity (Global)
cp -r ai-agent-skills/skills/seo-stack-2026 ~/.gemini/config/skills/

# Claude Code (Global)
mkdir -p ~/.claude/skills && cp -r ai-agent-skills/skills/seo-stack-2026 ~/.claude/skills/

# OpenAI Codex (Global)
mkdir -p ~/.codex/skills && cp -r ai-agent-skills/skills/seo-stack-2026 ~/.codex/skills/

# Project Workspace (.agents/skills)
mkdir -p .agents/skills && cp -r ai-agent-skills/skills/seo-stack-2026 .agents/skills/
```
