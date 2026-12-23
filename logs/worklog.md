# Worklog (newest at the bottom, times IST)

## 2026-12-21 to 2026-12-23: naming
- Domain and name search (registry RDAP/WHOIS + DNS pre-filter), results in the session scratchpad only (not kept). Findings: no real-word .com up to 13 letters on our themes; unbought candidates kept private (not in this public repo); owner already holds `routrr.com` (expires 2027-08-20, renew before).
- Decision (Mo): umbrella name **routrr**; marketplace name `routrr`; plugin IDs stay stable, use `displayName` for labels.

## 2026-12-23: GitHub org
- GitHub refused to convert the personal account `routrr` ("Your personal account cannot be converted to an organization").
- Mo renamed personal account `routrr` -> `routrr-legacy` (web UI).
- Mo created org `routrr` from mohsin-turki (web UI). Verified: `gh api users/routrr` -> type Organization, created 2026-12-23T09:22:20Z; `gh api orgs/routrr/memberships/mohsin-turki` -> role admin, state active.
- `routrr-legacy/routrr-app`: one starter commit, size 0. Decision (Mo): leave it; not transferred.

## 2026-12-23 14:56: repo + local folder (Claude, approved by Mo)
- `gh repo create routrr/plugins --public --description "routrr: Claude plugin marketplace"` -> https://github.com/routrr/plugins (public, empty).
- `mv "~/Repo Folder for My Plugins (Rename with best fit repo name)" ~/routrr-plugins`
- `git init -b main`; local `user.name mohsin-turki`, `user.email <id>+mohsin-turki@users.noreply.github.com` (GitHub no-reply, so commits link to mohsin-turki without exposing an address); `git remote add origin https://github.com/routrr/plugins.git`. Nothing committed or pushed.
- Edited `DECS-W_v1_Build_Spec.md` §4: repo `routrr/plugins`, public, marketplace `routrr`; GitHub App note changed to a Phase 0 check.
- Created `logs/worklog.md`, `docs/where-things-live.md`, `STATE.md`.
- Open: the spec says "private"; repo was created public. The source repo to port (`mohsin-turki/zebra-po-automation`) is PRIVATE; porting it into a public repo would publish that code. Mo to decide.

## 2026-12-23 15:40: light v0.1.0 (Claude; Mo: "pick and match", "proceed with light version and push", repo public)
- Decision (Claude, delegated by Mo): repo stays **public**. Private material kept out: the 3 source docs moved to `notes/` (gitignored). zebra-po-automation (private) is NOT ported in v0.1.
- Built: `.claude-plugin/marketplace.json` (name routrr), `plugins/decs-web/` (plugin.json v0.1.0, hooks.json, scripts/common.py, on_session_start.py, on_prompt_submit.py, directive.txt, skills verify/expert-role/web/role, README, LICENSE, logo.png), root README/LICENSE/.gitignore, tests/test_hooks.py, docs/decs-web.md.
- Platform facts checked against https://code.claude.com/docs/en/plugins-reference, /hooks, /plugins/marketplace-reference (2026-12-23): only `name` required in plugin.json; `icon` lives in plugin.json only; hooks.json wraps events in a top-level "hooks" key; additionalContext via hookSpecificOutput.
- Logo: original design (router: one input, three outputs). The GitHub "logo claude" search had 7 small repos, mostly Anthropic's Claude logo, which we must not use. `rsvg-convert -w 512 -h 512 assets/logo.svg -o assets/logo.png`.
- Results: `python3 -m unittest discover tests` → 12 tests OK. `claude plugin validate .` and `claude plugin validate ./plugins/decs-web` → Validation passed.
- Not done: `git push` is blocked for Claude by Mo's auto-mode rules; Mo pushes.

## 2026-12-23 16:05: handoff folder (Claude; Mo asked)
- Created `handoff/` (README, context, setup-other-machine, next-steps, claude-prompt) for continuing on the work laptop or in a new session.
- Removed an unbought domain name from this worklog before the first push (amended the unpushed first commit), so it isn't published.

## 2026-12-23 16:20: org avatar (Claude; Mo asked for an org profile picture)
- Re-ran the GitHub search "logo claude" (sorted by stars): 7 repos, top has 1 star; mostly Anthropic's Claude logo (trademark, can't use), unlicensed test repos, another brand's kit, and one paid fal.ai logo generator. None usable, so the original routrr logo is the org picture.
- `assets/avatar.svg` (logo without rounded corners; GitHub rounds avatars) → `rsvg-convert -w 1024 -h 1024 assets/avatar.svg -o assets/avatar.png`.
- Upload is manual: GitHub has no API for org profile pictures. routrr org → Settings → Profile → Profile picture → Upload.
