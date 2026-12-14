# Server Setup Runbook (VPS + FCC + Claude Code)

Filled in step by step as each stage is built and verified. Only verified steps are recorded here.

## Target architecture
- Small Linux VPS, always on
- FCC proxy running as a service, listening on localhost only
- Claude Code launched via `fcc-claude` inside tmux
- GitHub is the hub; agents push to `agent/*` branches, never `main`
- Phone access: Tailscale + SSH + tmux
- Local machine: normal clone; pull agent branches, push your own

## Steps
- [ ] 1. Choose and create the VPS
- [ ] 2. Harden the server (non-root user, SSH keys, firewall)
- [ ] 3. Install Tailscale on server, PC and phone
- [ ] 4. Install Git, tmux, Node, Claude Code, uv
- [ ] 5. Install FCC and configure providers (DeepSeek first)
- [ ] 6. Run FCC as a service; point Claude Code at it
- [ ] 7. GitHub access (deploy key) and clone the template
- [ ] 8. Phone SSH client + tmux workflow
- [ ] 9. Safe unattended runs (permissions, worktrees)
- [ ] 10. Backups and updates
