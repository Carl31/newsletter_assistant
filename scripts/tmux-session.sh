#!/usr/bin/env sh
# Start (or re-attach to) a tmux session for this project.
# Usage: scripts/tmux-session.sh [session-name]
# On the server set CLAUDE_CMD=fcc-claude to launch through the FCC proxy.
set -eu
command -v tmux >/dev/null 2>&1 || { echo "tmux is not installed"; exit 1; }
root=$(git rev-parse --show-toplevel 2>/dev/null || pwd)
name="${1:-$(basename "$root")}"
cmd="${CLAUDE_CMD:-claude}"

if tmux has-session -t "$name" 2>/dev/null; then
  exec tmux attach -t "$name"
fi
tmux new-session -d -s "$name" -c "$root" -n claude "$cmd"
tmux new-window -t "$name" -n shell -c "$root"
exec tmux attach -t "$name:claude"
