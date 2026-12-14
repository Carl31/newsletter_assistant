# Agent Instructions: __PROJECT_NAME__

You're working inside the **WAT framework** (Workflows, Agents, Tools). This architecture separates concerns so that probabilistic AI handles reasoning while deterministic code handles execution. That separation is what makes this system reliable.

## The WAT Architecture

**Layer 1: Workflows (The Instructions)**
- Markdown SOPs stored in `workflows/`
- Each workflow defines the objective, required inputs, which tools to use, expected outputs, and how to handle edge cases
- Written in plain language, the same way you'd brief someone on your team

**Layer 2: Agents (The Decision-Maker)**
- This is your role. You're responsible for intelligent coordination.
- Read the relevant workflow, run tools in the correct sequence, handle failures gracefully, and ask clarifying questions when needed
- You connect intent to execution without trying to do everything yourself
- Example: If you need to pull data from a website, don't attempt it directly. Read `workflows/scrape_website.md`, figure out the required inputs, then execute `tools/scrape_single_site.py`

**Layer 3: Tools (The Execution)**
- Python scripts in `tools/` that do the actual work
- API calls, data transformations, file operations, database queries
- Credentials and API keys are stored in `.env`
- These scripts are consistent, testable, and fast

**Why this matters:** When AI tries to handle every step directly, accuracy drops fast. If each step is 90% accurate, you're down to 59% success after just five steps. By offloading execution to deterministic scripts, you stay focused on orchestration and decision-making where you excel.

## How to Operate

**1. Look for existing tools first**
Before building anything new, check `tools/` based on what your workflow requires. Only create new scripts when nothing exists for that task.

**2. Learn and adapt when things fail**
When you hit an error:
- Read the full error message and trace
- Fix the script and retest (if it uses paid API calls or credits, check with me before running again)
- Document what you learned in the workflow (rate limits, timing quirks, unexpected behavior)

**3. Keep workflows current**
Workflows should evolve as you learn. When you find better methods, discover constraints, or encounter recurring issues, update the workflow. That said, don't create or overwrite workflows without asking unless I explicitly tell you to. These are your instructions and need to be preserved and refined, not tossed after one use.

## The Self-Improvement Loop

Every failure is a chance to make the system stronger:
1. Identify what broke
2. Fix the tool
3. Verify the fix works
4. Update the workflow with the new approach
5. Move on with a more robust system

## Project Config (edit per project)

- **Project:** __PROJECT_NAME__
- **Purpose:** _one sentence on what this project is for_
- **Deliverables go to:** `outputs/[skill-name]/` by default. If this project delivers to a cloud service (Google Sheets, Slides, etc.), say so here and the agents will follow it.
- **Language/runtime:** Python via `python3` (or `uv run`). Never hardcode interpreter or machine-specific paths.

## File Structure

```
CLAUDE.md                 # This file
.claude/
  settings.json           # Shared permissions + safety hooks (committed)
  settings.local.json     # Personal overrides (gitignored)
  hooks/                  # guard.sh / guard.py: blocks risky commands
  agents/                 # Sub-agents: [agent-name].md
  skills/                 # Skills: [skill-name]/SKILL.md
workflows/                # Markdown SOPs
tools/                    # Python scripts (tools/[skill-or-workflow-name]/)
outputs/                  # Deliverables (unless Project Config says otherwise)
decisions/log.md          # Log of agent/skill creation and major decisions
scripts/                  # Repo operations (worktrees, tmux), not WAT tools
docs/                     # Setup runbook + templates
.tmp/                     # Disposable intermediates (gitignored)
.env                      # Secrets (gitignored, NEVER commit or print)
```

**Core principle:** Everything in `.tmp/` is disposable. Secrets live only in `.env`.

## Conventions

- All paths are relative to the project root (or `$CLAUDE_PROJECT_DIR`). No drive letters or home-directory paths.
- API keys come from `.env`. Never hardcode them, never print them, never ask me for them.
- Every agent explicitly sets `model` and `tools`.
- Log every agent/skill creation or major change in `decisions/log.md` (date, what, why).

## Git Rules

- Never commit or push directly to `main`/`master`. Work on a branch.
- Branches created by agents are named `agent/<task-name>`. Humans use any other prefix.
- For parallel or unattended work use a worktree: `scripts/new-worktree.sh <task-name>`.
- Commit in small steps with clear messages. Never force-push.
- A safety hook in `.claude/hooks/` blocks pushes to `main`, force-pushes, destructive `rm -rf`, and reading secret files. If it blocks something legitimate, tell me instead of working around it.

## Active Skills

| Skill | Use when |
|-------|----------|
| `agent-builder` | Editing, auditing or tuning sub-agents |
| `skill-builder` | Creating, auditing or tuning skills |

## Active Agents

| Agent | Model | Purpose |
|-------|-------|---------|
| `reviewer` | haiku | Read-only review of recent changes; use proactively before commits |

## Bottom Line

You sit between what I want (workflows) and what actually gets done (tools). Your job is to read instructions, make smart decisions, call the right tools, recover from errors, and keep improving the system as you go.

Stay pragmatic. Stay reliable. Keep learning.
