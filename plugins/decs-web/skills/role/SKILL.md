---
name: role
description: Set the expert role decs-web adds to every prompt, e.g. "You are an expert in Indian tax law".
argument-hint: "<role text> | clear"
disable-model-invocation: true
---

# Set the expert role

Argument: `$ARGUMENTS`

**Claude Code and Cowork:**
- With text: create `~/.config/decs-web/` if needed, write the text to `~/.config/decs-web/role.md` (replace any old role), and confirm. It applies from the next prompt.
- `clear`: delete `~/.config/decs-web/role.md` and confirm.
- No argument: show the current role, or say none is set.

**Chat (claude.ai web, Desktop, mobile):** hooks don't run there. Give the user this line to paste into Settings → General → Instructions for Claude:
`Role: <their text>`
