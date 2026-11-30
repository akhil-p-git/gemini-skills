# gemini-skills

Global agent personas, native Antigravity subagents, skill playbooks, and portable `SKILL.md` packs for **Antigravity**, **Gemini CLI**, **Claude Code**, **Codex**, and compatible AI coding agents.

## What's Included

### 1. Universal Agent Roster & Playbooks (`AGENTS.md`)
Always-on global instructions (kept well under Antigravity's 24 KB limit) providing 18 specialist personas you can invoke by name or let auto-route:
- **Engineering:** `@architect`, `@builder` (TDD), `@debugger`, `@reviewer`, `@security`, `@ios`, `@backend`
- **Game Dev & Creative:** `@godot` / `@gamedev`, `@gamedesign`, `@lorekeeper`, `@techart`
- **Finance & Business:** `@finance`, `@indiebiz`
- **Religion, Philosophy & Humanities:** `@theologian`, `@philosopher`
- **Research, Writing & Productivity:** `@researcher`, `@coach`, `@editor`

### 2. Native Specialist Subagents (`plugins/gemini-skills-agents/agents/` — 7 subagents)
Auto-discovered by Antigravity (and optionally Claude Code) as invokable specialist subagents:
- **iOS & Apple Platforms:** `ios-swiftui-architect`, `ios-qa-tester`, `ios-a11y-appstore-auditor`
- **Core Engineering:** `software-planner`, `code-reviewer`, `tdd-debugger`
- **Node & TypeScript Backend:** `typescript-backend-engineer`

### 3. Portable On-Demand Skills (`skills/` — 119 skills)
Loaded progressively on demand across every project:
- **iOS, SwiftUI & Apple Platforms (`twostraws`, `AvdLee`, `dpearson2699/swift-ios-skills`):** `swiftui-pro`, `swiftui-expert-skill`, `swift-concurrency`, `swift-testing-expert`, `swiftdata`, `storekit`, `swiftui-liquid-glass`, `swift-architecture`, `ios-accessibility`, `ios-networking`, `push-notifications`, `authentication`, `swift-security`, `ios-simulator`, `app-store-review`.
- **Node.js, TypeScript & Vitest (`Paldom/node-skills`, `PaulRBerg/agent-skills`):** `node-typescript`, `node-testing`, `node-lint`, `node-ci`, `vitest`, `code-polish`, `fresh-eyes-sweep`.
- **Official Anthropic Essentials (`anthropics/skills`):** `frontend-design` (anti-AI-slop UI), `webapp-testing` (Playwright QA), `mcp-builder`, `doc-coauthoring`, `pdf`, `docx`, `xlsx`, `pptx`, `skill-creator`.
- **Frontend & Web Performance (`vercel-labs/agent-skills`):** `vercel-react-best-practices`, `vercel-composition-patterns`, `web-design-guidelines`, `writing-guidelines`.
- **Database Engineering (`supabase/agent-skills`):** `supabase-postgres-best-practices`.
- **Security, Auditing & Advanced Testing (`trailofbits/skills`):** `audit-context-building`, `differential-review`, `sharp-edges`, `supply-chain-risk-auditor`, `agentic-actions-auditor`, `spec-to-code-compliance`, `modern-python`, `property-based-testing`, `mutation-testing`, `diagramming-code`, `review-walkthrough`, `code-maturity-assessor`, `second-opinion`.
- **Engineering, Debugging & Review (`obra/superpowers`):** `brainstorming`, `writing-plans`, `executing-plans`, `test-driven-development`, `systematic-debugging`, `requesting-code-review`, `receiving-code-review`, `using-git-worktrees`, `verification-before-completion`, `subagent-driven-development`, etc.
- **Game Development & Godot 4 (`gamedev-skills/awesome-gamedev-agent-skills`):** Full Godot 4 suite (`godot-gdscript`, `godot-nodes-scenes`, `godot-2d-movement`, `godot-tilemap`, `godot-shaders`, `godot-gdscript-headless-testing`, `godot-export`, etc.) + core disciplines (`rpg`, `dialogue-systems`, `game-feel`, `camera-systems`, `create-game-assets`, `save-systems`, `audio-design`, `steam-publish`, `itch-publish`).
- **Finance & Markets (`RKiding/Awesome-finance-skills`):** `alphaear-deepear-lite`, `alphaear-news`, `alphaear-predictor`, `alphaear-reporter`, `alphaear-logic-visualizer`, `alphaear-sentiment`, `alphaear-signal-tracker`, `alphaear-stock`, etc.
- **Religion & Theology (`ronanguilloux/skill-theo`):** `theo-exegese-juive-pardes`, `theo-rethorique-semitique`, `theo-rethorique-synchronique`, `theo-robert-alter-analyse`.
- **Philosophy & Humanities (`tizzy916/humanities-writing-companion`):** `humanities-writing-companion`.
- **Developer Utilities:** `new-project`, `ship-check`, `a11y-audit`, `source-command-*`.

## Setup on Any Machine (Arch Linux, macOS, etc.)

```bash
git clone https://github.com/akhil-p-git/gemini-skills.git ~/gemini-skills
cd ~/gemini-skills
chmod +x setup-gemini-skills.sh
./setup-gemini-skills.sh
```

This symlinks:
- `AGENTS.md` → `~/.agents/AGENTS.md`, `~/.gemini/config/AGENTS.md`, `~/.gemini/GEMINI.md`, and `~/.claude/rules/universal-agents.md`
- `skills/*` → `~/.agents/skills/` and `~/.gemini/config/skills/`
- `plugins/gemini-skills-agents` → `~/.gemini/config/plugins/gemini-skills-agents` (7 native Antigravity subagents)

## Updating Skills

```bash
cd ~/gemini-skills && git pull && ./setup-gemini-skills.sh
```
