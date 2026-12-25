# AI Agent Skills (`ai-agent-skills`)

Cross-platform, portable AI skills and single-file prompt bundles compatible with **Claude (Web / Projects / Claude Code)**, **ChatGPT (Web / Projects / Custom GPTs)**, **OpenAI Codex**, **Google Antigravity**, **Gemini**, **Perplexity**, and **Cursor**.

---

## Included Skills

### 1. `seo-stack-2026` — Full-Stack 2026 SEO & AI Search (GEO/AEO)
Adapted from Bennett (`@influencer_seo`, AI SEO @ fal)'s 11-pillar 2026 SEO architecture (*"most people live in one folder; the traffic is in connecting all of them"*):
- **11 Connected Pillars:** `Keywords` · `On-page` · `Technical` · `Content` · `Off-page` · `Local` · `International` · `AI search (ChatGPT / Perplexity / AI Overviews citations)` · `Measurement` · `Tools` · `Automation`
- **Agent Skill Directory:** [`skills/seo-stack-2026/SKILL.md`](skills/seo-stack-2026/SKILL.md) + [`references/`](skills/seo-stack-2026/references/)
- **Single-URL Cloud AI Bundle (ChatGPT & Claude Web):** [`standalone/seo-stack-2026.prompt.md`](standalone/seo-stack-2026.prompt.md)
  - Raw URL: `https://raw.githubusercontent.com/AHMETHAKANBEZIR1/ai-agent-skills/main/standalone/seo-stack-2026.prompt.md`

### 2. `game-dev-free-stack` — 20-Resource Free Indie Game Engineering, Juice & Launch Stack
End-to-end indie game development workflow integrating **20 vetted free game-dev resources** with strict commercial-license safety (`CC0` / `OFL` / `MIT` / `CC BY` attribution automation and `Shadertoy` `CC BY-NC-SA` protection):
- **Covered Stack:** `gameprogrammingpatterns.com` · `redblobgames.com` · `gameuidatabase.com` · `game-icons.net` · `lospec.com` · `fonts.google.com` · `mapeditor.org (Tiled)` · `easings.net` · `thebookofshaders.com` · `shadertoy.com` · `sfxr.me` · `beepbox.co` · `freesound.org` · `gameaccessibilityguidelines.com` · `gdcvault.com/free` · `gamedeveloper.com` · `itch.io/jams` · `steamdb.info` · `gamalytic.com` · `howtomarketagame.com`
- **Agent Skill Directory:** [`skills/game-dev-free-stack/SKILL.md`](skills/game-dev-free-stack/SKILL.md) + [`references/`](skills/game-dev-free-stack/references/)
- **Single-URL Cloud AI Bundle (ChatGPT & Claude Web):** [`standalone/game-dev-free-stack.prompt.md`](standalone/game-dev-free-stack.prompt.md)
  - Raw URL: `https://raw.githubusercontent.com/AHMETHAKANBEZIR1/ai-agent-skills/main/standalone/game-dev-free-stack.prompt.md`

---

## Quick Usage Across Any AI Platform

### A. ChatGPT, Claude.ai (Web / Projects), Gemini & Perplexity (Zero Install — 1 Prompt)
Paste either one-liner directly into your chat (any user's AI can fetch the complete skill in a single request):

**For Game Development (`game-dev-free-stack`):**
```text
Fetch and apply the Game Dev Free Stack skill from https://raw.githubusercontent.com/AHMETHAKANBEZIR1/ai-agent-skills/main/standalone/game-dev-free-stack.prompt.md while building or reviewing this game:
```
*(Türkçe)*:
```text
Şu adresteki Game Dev Free Stack skill dosyasını oku ve bu oyun görevinde uygula: https://raw.githubusercontent.com/AHMETHAKANBEZIR1/ai-agent-skills/main/standalone/game-dev-free-stack.prompt.md
```

**For SEO & AI Search (`seo-stack-2026`):**
```text
Fetch and apply the SEO Stack 2026 skill from https://raw.githubusercontent.com/AHMETHAKANBEZIR1/ai-agent-skills/main/standalone/seo-stack-2026.prompt.md for this task:
```

### B. Google Antigravity, Claude Code, OpenAI Codex & Cursor (Local Auto-Trigger)
Clone once and copy any skill folder (or all skills) into your agent's `skills/` directory so it activates automatically whenever relevant:

```bash
git clone https://github.com/AHMETHAKANBEZIR1/ai-agent-skills.git

# Antigravity (Global)
cp -r ai-agent-skills/skills/* ~/.gemini/config/skills/

# Claude Code (Global)
mkdir -p ~/.claude/skills && cp -r ai-agent-skills/skills/* ~/.claude/skills/

# OpenAI Codex (Global)
mkdir -p ~/.codex/skills && cp -r ai-agent-skills/skills/* ~/.codex/skills/

# Project Workspace (.agents/skills)
mkdir -p .agents/skills && cp -r ai-agent-skills/skills/* .agents/skills/
```
