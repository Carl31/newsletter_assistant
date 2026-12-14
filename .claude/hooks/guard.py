#!/usr/bin/env python3
"""PreToolUse safety guard. Reads the hook JSON on stdin.
Exit 0 = allow. Exit 2 = block (stderr is shown to Claude).
Edit the rules below if they get in your way."""
import json
import re
import shlex
import subprocess
import sys

PROTECTED = {"main", "master"}
# .env, .env.local, credentials.json, token.json (but NOT .env.example)
SECRET_PATH = re.compile(r"(^|[\\/])(\.env(\.(?!example$)[^\\/]*)?|credentials\.json|token\.json)$")
SECRET_IN_CMD = re.compile(r"(?<![\w.-])\.env(?:\.(?!example\b)[\w-]+)?(?![\w.-])")
READER_VERBS = {"cat", "less", "more", "head", "tail", "bat", "grep", "rg", "sed", "awk",
                "cut", "strings", "xxd", "od", "base64", "type", "source", "."}


def block(msg):
    print(f"BLOCKED by .claude/hooks/guard.py: {msg}", file=sys.stderr)
    sys.exit(2)


def current_branch():
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return ""


def check_push(tokens):
    args = tokens[2:]  # after "git push"
    flags = [a for a in args if a.startswith("-")]
    pos = [a for a in args if not a.startswith("-")]
    if any(f in ("--force", "-f", "--mirror") or f.startswith("--force=") for f in flags):
        block("force-push is not allowed.")
    for p in pos[1:]:  # refspecs (first positional is the remote)
        target = p.split(":")[-1].replace("refs/heads/", "").lstrip("+")
        if target in PROTECTED:
            block(f"pushing to '{target}' is not allowed. Push a branch and open a PR.")
    if len(pos) < 2 and current_branch() in PROTECTED:
        block("you are on a protected branch. Create a branch (agent/<task>) first.")


def check_rm(tokens):
    flags = "".join(t for t in tokens[1:] if t.startswith("-") and not t.startswith("--"))
    recursive = "r" in flags.lower() or "--recursive" in tokens
    targets = [t for t in tokens[1:] if not t.startswith("-")]
    danger = {"/", "/*", "~", "~/", "~/*", "$HOME", "$HOME/", ".", "..", "*", ".git"}
    if recursive and any(t in danger for t in targets):
        block("recursive delete of a root/home/project-wide target is not allowed.")


def check_bash(cmd):
    if re.search(r"(curl|wget)[^|]*\|\s*(sudo\s+)?(ba|z)?sh\b", cmd):
        block("piping a download into a shell is not allowed from an agent. Ask the user to run it.")
    for seg in re.split(r"&&|\|\||;|\n|\|", cmd):
        seg = seg.strip()
        if not seg:
            continue
        try:
            tokens = shlex.split(seg)
        except ValueError:
            tokens = seg.split()
        # skip leading VAR=value assignments and sudo
        while tokens and (re.match(r"^\w+=", tokens[0]) or tokens[0] == "sudo"):
            tokens = tokens[1:]
        if not tokens:
            continue
        if tokens[0] == "git" and len(tokens) > 1 and tokens[1] == "push":
            check_push(tokens)
        elif tokens[0] == "rm":
            check_rm(tokens)
        elif tokens[0] in READER_VERBS and SECRET_IN_CMD.search(seg):
            block("reading secret files (.env, credentials) is not allowed.")


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    tool = data.get("tool_name", "")
    inp = data.get("tool_input") or {}
    if tool == "Bash":
        check_bash(inp.get("command", ""))
    else:
        path = inp.get("file_path") or inp.get("notebook_path") or inp.get("path") or ""
        if path and SECRET_PATH.search(path):
            block(f"'{path}' is a secrets file.")
    sys.exit(0)


main()
