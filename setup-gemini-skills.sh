#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Setting up gemini-skills from: $REPO_DIR"

mkdir -p "$HOME/.agents/skills" "$HOME/.gemini/config/skills"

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

echo "Linked AGENTS.md and $count global skills into ~/.agents and ~/.gemini/config."
