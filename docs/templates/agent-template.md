# Agent template (reference only: NOT loaded by Claude Code)

Copy to `.claude/agents/[agent-name].md` and edit. Or use the agent-builder skill.

```markdown
---
name: agent-name
description: Use this agent when [specific trigger contexts]. Use proactively when [situation]. Include example user phrasings.
tools: Read, Grep, Glob
model: sonnet
maxTurns: 15
---

You are a [role]. [One sentence on the job.]

## Process
1. [Specific numbered step]
2. [Specific numbered step]

## Output Format
[Template or example of the result]

## Guidelines
- [Edge cases and what NOT to do]
```

## Optional: persistent memory

Add `memory: project` (shared via git), `memory: local` (just you) or `memory: user` (all projects) to the frontmatter, then include this in the body:

```markdown
**Update your agent memory** as you discover [relevant patterns]. This builds up
institutional knowledge across conversations. Write concise notes about what you
found and where.

Examples of what to record:
- [domain-specific patterns]
- [recurring issues and solutions]
- [preferences and conventions]
```

## After creating an agent
1. Add it to **Active Agents** in CLAUDE.md.
2. Log it in `decisions/log.md`.
3. Restart Claude Code or run `/agents` so it loads.
