#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Setting up gemini-skills from: $REPO_DIR"

mkdir -p "$HOME/.agents/skills" "$HOME/.gemini/config/skills" "$HOME/.gemini/config/plugins"

# Symlink global AGENTS.md across Antigravity, Gemini CLI, and Claude Code
ln -sfn "$REPO_DIR/AGENTS.md" "$HOME/.agents/AGENTS.md"
ln -sfn "$HOME/.agents/AGENTS.md" "$HOME/.gemini/config/AGENTS.md"
ln -sfn "$HOME/.agents/AGENTS.md" "$HOME/.gemini/GEMINI.md"

if [ -d "$HOME/.claude/rules" ]; then
  ln -sfn "$HOME/.agents/AGENTS.md" "$HOME/.claude/rules/universal-agents.md"
fi

# Symlink every skill directory into ~/.agents/skills and ~/.gemini/config/skills
count=0
for skill_dir in "$REPO_DIR"/skills/*/; do
  [ -d "$skill_dir" ] || continue
  skill_name="$(basename "$skill_dir")"
  rm -rf "$HOME/.agents/skills/$skill_name" "$HOME/.gemini/config/skills/$skill_name"
  ln -sfn "${skill_dir%/}" "$HOME/.agents/skills/$skill_name"
  ln -sfn "${skill_dir%/}" "$HOME/.gemini/config/skills/$skill_name"
  count=$((count + 1))
done

# Symlink native Antigravity subagents plugin bundle (no duplicate skills)
agent_count=0
if [ -d "$REPO_DIR/plugins/gemini-skills-agents" ]; then
  rm -rf "$HOME/.gemini/config/plugins/gemini-skills-agents"
  ln -sfn "$REPO_DIR/plugins/gemini-skills-agents" "$HOME/.gemini/config/plugins/gemini-skills-agents"
  for agent_file in "$REPO_DIR"/plugins/gemini-skills-agents/agents/*.md; do
    [ -f "$agent_file" ] || continue
    agent_count=$((agent_count + 1))
    if [ -d "$HOME/.claude/agents" ]; then
      ln -sfn "$agent_file" "$HOME/.claude/agents/$(basename "$agent_file")"
    fi
  done
fi

echo "Linked AGENTS.md, $count global skills, and $agent_count specialist subagents into ~/.agents and ~/.gemini/config."
