#!/usr/bin/env sh
# Create an isolated worktree + branch for an agent task.
# Usage: scripts/new-worktree.sh <task-name> [base-ref]
set -eu
[ $# -ge 1 ] || { echo "usage: scripts/new-worktree.sh <task-name> [base-ref]"; exit 1; }
name="$1"
base="${2:-HEAD}"
root=$(git rev-parse --show-toplevel)
dir="$root/.claude/worktrees/$name"
git worktree add -b "agent/$name" "$dir" "$base"
echo
echo "Worktree: $dir"
echo "Branch:   agent/$name"
echo "Start Claude there:  cd \"$dir\" && claude"
echo "Clean up later:      git worktree remove \"$dir\""
