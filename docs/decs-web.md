# decs-web: what was built, how to verify, how to undo

## Built (v0.1.0 light, 2026-12-23)
- `plugins/decs-web/hooks/hooks.json`: SessionStart (time + role + mode note) and UserPromptSubmit (directive when needed). Both output `hookSpecificOutput.additionalContext` JSON and always exit 0.
- `plugins/decs-web/scripts/`: `common.py` (config, regexes, time), `on_session_start.py`, `on_prompt_submit.py`, `directive.txt` (single source of the instruction text).
- Skills: `verify`, `expert-role`, `web` (mode), `role`.
- Logo: `assets/logo.svg` → `assets/logo.png` (rsvg-convert, 512 px), copied to `plugins/decs-web/logo.png` (`icon` in plugin.json).

## Picked from the build spec (notes/DECS-W_v1_Build_Spec.md), on Mo's call to "pick and match"
Kept: §5.1 directive, §5.2 SessionStart/UserPromptSubmit, §5.4 modes and q:/v: precedence, §5.5 verify flow and labels (judged by rules, not code), §5.6 role.
Deferred: §6–§9 decs_w.py scorer and receipts, Stop hook, PostToolUse ledger, /stats, /setup, §10 Phase 0 surface tests, §12 calibration, CI.
Changed: commands are written as skills (`skills/web`, `skills/role`), as the plugin docs recommend for new plugins (https://code.claude.com/docs/en/plugins-reference, read 2026-12-23).

## Verify
```
python3 -m unittest discover tests     # 12 tests
claude plugin validate .
claude --plugin-dir ./plugins/decs-web # then ask "current gold price"; q: and v: prefixes
```

## Undo
- Uninstall in Claude Code: `/plugin uninstall decs-web@routrr`; remove the marketplace: `/plugin marketplace remove routrr`.
- Settings: delete `~/.config/decs-web/`.
