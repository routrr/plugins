# Context

## What routrr is
- **routrr** is the umbrella name for Mo's Claude plugins and tools. "Router" fits a hub that sends each job to the right plugin.
- GitHub org: https://github.com/routrr, owned and managed from the personal account **mohsin-turki**.
- This repo, **routrr/plugins**, is a Claude plugin **marketplace** named `routrr`. Each plugin lives in `plugins/<name>/`. Installs read `<plugin>@routrr`.
- Domain `routrr.com` is owned (renew before 2027-08-20).

## What's built (v0.1.0, "light")
First plugin: **decs-web**, which makes Claude act like a careful fact-checker.
- **Hooks** (Claude Code, Cowork): SessionStart adds the time (UTC/IST), the role and the mode. UserPromptSubmit adds the search-first directive. `q:` skips search, `v:` forces verification, and local-code prompts skip.
- **Skills:** `verify` (search, primary sources, verbatim quotes from fetched pages, verdict table with labels), `expert-role`, `web` (mode: status/on/off/auto/strict), `role`.
- Settings: `~/.config/decs-web/mode` and `~/.config/decs-web/role.md`.
- 12 stdlib unittest tests; `claude plugin validate` passes.
- Original logo: `assets/logo.svg` (router: one input, three outputs; cyan→violet on navy).

Chat surfaces (claude.ai web, Desktop, mobile) ignore hooks, so there the behaviour comes from the skill plus a line in Settings → General → Instructions for Claude (see `plugins/decs-web/README.md`).

## Decisions (date, who, why)
| Date | By | Decision | Why |
|---|---|---|---|
| 2026-12-23 | Mo | Umbrella name **routrr**; marketplace name `routrr` | Already owns routrr.com; broad enough for future plugins |
| 2026-12-23 | Mo | GitHub org `routrr` owned by mohsin-turki | Brand URL matches the domain; one login; shows on mohsin-turki's profile via pins, public membership and contributions |
| 2026-12-23 | Mo | Old personal account renamed `routrr` → `routrr-legacy`; its empty `routrr-app` repo left as is | GitHub refused to convert that account into an org, so the name was freed by renaming, then the org was created |
| 2026-12-23 | Mo | Plugin `name` values never change; use `displayName` for labels | Renaming a plugin or marketplace changes install IDs (`plugin@marketplace`) |
| 2026-12-23 | Claude (delegated) | Repo **public**; private design notes kept out (gitignored `notes/`) | Portfolio + simple sync; nothing private published |
| 2026-12-23 | Mo | Build spec is a guide, not a contract: "pick and match" | Ship a light version first |
| 2026-12-23 | Claude | Commands written as skills (`skills/web`, `skills/role`) | Plugin docs recommend skills for new plugins |

## Facts checked against docs (2026-12-23)
- Plugin manifest: only `name` is required; `icon` goes in `plugin.json` only. https://code.claude.com/docs/en/plugins-reference
- Hooks: `hooks/hooks.json` wraps events in a top-level `"hooks"` key; context is injected with `hookSpecificOutput.additionalContext`; exit 0 = success. https://code.claude.com/docs/en/hooks
- Marketplace: `name`, `owner`, `plugins[]` required; relative sources start with `./`. Reserved marketplace names include anything that looks official (e.g. `claude-code-plugins`) and the `claudeai-` prefix. https://code.claude.com/docs/en/plugins/marketplace-reference
- A plugin rename can be migrated with the `renames` map in marketplace.json; a marketplace rename has no documented migration. https://code.claude.com/docs/en/plugins/host-marketplace
- GitHub: renamed usernames become free for anyone to claim; repo transfers redirect old URLs; transfers to another personal account need email acceptance within one day. https://docs.github.com/en/account-and-profile/concepts/username-changes , https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository

## Not in this repo (on purpose)
- The full build spec, design history and the original chat transcript: in `notes/` on the Mac only (gitignored).
- Domain-name research and unbought candidates: kept private so nobody registers them first.
