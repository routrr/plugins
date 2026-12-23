---
name: web
description: Show or set the decs-web search mode (status, on, off, auto, strict).
argument-hint: "[status|on|off|auto|strict]"
disable-model-invocation: true
---

# Set the decs-web mode

Argument: `$ARGUMENTS`

Modes:
- `on` (default): search the web on every prompt.
- `auto`: search only on time-sensitive prompts.
- `strict`: search every prompt and verify every claim that can change.
- `off`: no directive.

Per message, `q:` skips search and `v:` forces verification, whatever the mode.

**Claude Code and Cowork:** the mode lives in the file `~/.config/decs-web/mode` (one word).
- `status` or no argument: read the file and report the mode (missing file = `on`).
- `on`, `off`, `auto` or `strict`: create `~/.config/decs-web/` if needed, write the word to `~/.config/decs-web/mode`, and confirm. It applies from the next prompt.
- Anything else: list the valid modes.

**Chat (claude.ai web, Desktop, mobile):** hooks don't run there. Tell the user to edit the decs-web line in Settings → General → Instructions for Claude.
