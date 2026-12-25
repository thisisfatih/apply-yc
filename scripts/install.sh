#!/usr/bin/env bash
# Universal installer for apply-yc across Claude Code, Cursor, OpenAI Codex CLI, Google Antigravity (agy), and GitHub Copilot.
#
# Usage:
#   ./scripts/install.sh --all              # Auto-detect installed tools and link skills
#   ./scripts/install.sh --cursor           # Install skills into ~/.cursor/skills/
#   ./scripts/install.sh --codex            # Install skills into ~/.codex/skills/ and ~/.agents/skills/
#   ./scripts/install.sh --agy              # Install as native plugin at ~/.gemini/config/plugins/apply-yc
#   ./scripts/install.sh --copilot          # Install skills into ~/.copilot/skills/ (Copilot CLI & IDE)
#   ./scripts/install.sh --claude           # Print Claude Code plugin install commands (or symlink with --symlink)
#   ./scripts/install.sh --project /path    # Wire apply-yc into a specific startup repository

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"

link_skills_into() {
  local target_dir="$1"
  mkdir -p "$target_dir"
  for skill_path in "$SKILLS_DIR"/*; do
    [ -d "$skill_path" ] || continue
    local name
    name="$(basename "$skill_path")"
    local dest="$target_dir/apply-yc-$name"
    ln -sfn "$skill_path" "$dest"
  done
  echo "OK: linked $(ls -1d "$SKILLS_DIR"/*/ | wc -l | tr -d ' ') skills into $target_dir"
}

install_cursor() {
  link_skills_into "$HOME/.cursor/skills"
  echo "Cursor ready: open any startup repo in Cursor and say 'Help me apply to YC with this repo'."
}

install_codex() {
  link_skills_into "$HOME/.codex/skills"
  link_skills_into "$HOME/.agents/skills"
  echo "Codex ready: open any startup repo in Codex CLI and say 'Help me apply to YC with this repo'."
}

install_agy() {
  local plugins_dir="$HOME/.gemini/config/plugins"
  mkdir -p "$plugins_dir"
  ln -sfn "$REPO_ROOT" "$plugins_dir/apply-yc"
  echo "OK: linked native Antigravity plugin at $plugins_dir/apply-yc"
  echo "Antigravity (agy) ready: open any startup repo and say 'Help me apply to YC with this repo'."
}

install_copilot() {
  link_skills_into "$HOME/.copilot/skills"
  echo "GitHub Copilot ready: open any startup repo in VS Code or Copilot CLI and say 'Help me apply to YC with this repo'."
}

install_claude() {
  local use_symlink="${1:-false}"
  if [ "$use_symlink" = "true" ]; then
    link_skills_into "$HOME/.claude/skills"
  else
    echo "For Claude Code, run:"
    echo "  claude plugin marketplace add thisisfatih/apply-yc"
    echo "  claude plugin install apply-yc@apply-yc"
    echo "(Or run './scripts/install.sh --claude --symlink' to link directly into ~/.claude/skills/)"
  fi
}

install_project() {
  local proj="$1"
  if [ ! -d "$proj" ]; then
    echo "FAIL: project directory not found: $proj" >&2
    exit 1
  fi
  mkdir -p "$proj/.cursor/rules" "$proj/.agents" "$proj/.github"
  cp "$REPO_ROOT/.cursor/rules/apply-yc.mdc" "$proj/.cursor/rules/apply-yc.mdc"
  cp "$REPO_ROOT/.github/copilot-instructions.md" "$proj/.github/copilot-instructions.md"
  cat > "$proj/.agents/skills.json" <<EOF
{
  "entries": [
    {
      "path": "$SKILLS_DIR"
    }
  ]
}
EOF
  echo "OK: wired apply-yc into $proj (.cursor/rules/apply-yc.mdc + .github/copilot-instructions.md + .agents/skills.json)"
}

if [ $# -eq 0 ]; then
  echo "Usage: $0 [--all | --cursor | --codex | --agy | --copilot | --claude [--symlink] | --project <dir>]"
  exit 1
fi

DO_ALL=false
DO_CURSOR=false
DO_CODEX=false
DO_AGY=false
DO_COPILOT=false
DO_CLAUDE=false
SYMLINK_CLAUDE=false
PROJECT_DIR=""

while [ $# -gt 0 ]; do
  case "$1" in
    --all) DO_ALL=true ;;
    --cursor) DO_CURSOR=true ;;
    --codex) DO_CODEX=true ;;
    --agy|--antigravity) DO_AGY=true ;;
    --copilot|--github-copilot) DO_COPILOT=true ;;
    --claude) DO_CLAUDE=true ;;
    --symlink) SYMLINK_CLAUDE=true ;;
    --project)
      shift
      PROJECT_DIR="${1:-}"
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
  shift
done

if [ -n "$PROJECT_DIR" ]; then
  install_project "$PROJECT_DIR"
fi

if [ "$DO_ALL" = "true" ]; then
  installed_any=false
  if [ -d "$HOME/.cursor" ] || command -v cursor >/dev/null 2>&1; then
    install_cursor
    installed_any=true
  fi
  if [ -d "$HOME/.codex" ] || command -v codex >/dev/null 2>&1; then
    install_codex
    installed_any=true
  fi
  if [ -d "$HOME/.gemini" ] || command -v agy >/dev/null 2>&1; then
    install_agy
    installed_any=true
  fi
  if [ -d "$HOME/.copilot" ] || command -v copilot >/dev/null 2>&1; then
    install_copilot
    installed_any=true
  fi
  if [ -d "$HOME/.claude" ] || command -v claude >/dev/null 2>&1; then
    install_claude "$SYMLINK_CLAUDE"
    installed_any=true
  fi
  if [ "$installed_any" = "false" ]; then
    echo "No local agent config dirs found. Run with explicit flags: --cursor, --codex, --agy, --copilot, or --claude."
  fi
else
  if [ "$DO_CURSOR" = "true" ]; then install_cursor; fi
  if [ "$DO_CODEX" = "true" ]; then install_codex; fi
  if [ "$DO_AGY" = "true" ]; then install_agy; fi
  if [ "$DO_COPILOT" = "true" ]; then install_copilot; fi
  if [ "$DO_CLAUDE" = "true" ]; then install_claude "$SYMLINK_CLAUDE"; fi
fi
