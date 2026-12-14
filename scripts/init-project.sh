#!/usr/bin/env sh
# Run once after creating a new project from this template.
# Usage: scripts/init-project.sh [project-name]
set -eu
cd "$(dirname "$0")/.."
name="${1:-$(basename "$(pwd)")}"

[ -f .env ] || cp .env.example .env
sed -i.bak "s/__PROJECT_NAME__/$name/g" CLAUDE.md && rm -f CLAUDE.md.bak
chmod +x scripts/*.sh .claude/hooks/*.sh
printf -- "- %s: project '%s' initialised from template.\n" "$(date +%Y-%m-%d)" "$name" >> decisions/log.md

echo "Initialised '$name'."
echo "Next: edit the Project Config section in CLAUDE.md, then start Claude Code in this folder."
