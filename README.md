# Claude Code Project Template

A reusable starting point for any Claude Code project: the WAT framework (Workflows, Agents, Tools), agent and skill builders, a safety hook, and helper scripts for worktrees and tmux.

## Start a new project
1. On GitHub, **Use this template**, or `git clone` this repo and delete `.git`, then `git init`.
2. `sh scripts/init-project.sh "my-project"`: creates `.env`, fills in the project name, logs the start.
3. Edit **Project Config** in `CLAUDE.md`.
4. Start Claude Code in the folder.

## What's inside
| Path | Purpose |
|------|---------|
| `CLAUDE.md` | Operating instructions + registry of skills and agents |
| `.claude/skills/agent-builder` | Edit, audit and tune sub-agents conversationally |
| `.claude/skills/skill-builder` | Build, audit and tune skills |
| `.claude/agents/reviewer.md` | Read-only reviewer example |
| `.claude/settings.json` | Shared permissions + safety hook |
| `.claude/hooks/guard.*` | Blocks pushes to main, force-push, `rm -rf` on broad targets, reading `.env` |
| `workflows/`, `tools/` | SOPs and the scripts they call |
| `scripts/` | `init-project.sh`, `new-worktree.sh`, `tmux-session.sh` |
| `docs/SETUP.md` | VPS + FCC runbook |
| `docs/templates/` | Agent template |

## Working with agents safely
- Interactive work: normal permission prompts.
- Parallel or unattended work: `sh scripts/new-worktree.sh <task>` gives an isolated branch `agent/<task>`.
- Long sessions: `sh scripts/tmux-session.sh` (set `CLAUDE_CMD=fcc-claude` on the server).

## Windows note
Scripts are POSIX shell; run them from Git Bash or WSL. The hook needs Python (`python3` or `python`) on PATH.
