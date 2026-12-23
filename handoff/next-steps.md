# Next steps

## Right now (Mo)
1. Push this repo: `git push -u origin main` (Claude is not allowed to push).
2. Set your membership in the `routrr` org to **Public** (routrr → People) so the badge shows on your profile; pin `routrr/plugins`.
3. Add the marketplace and try decs-web in Claude Code and on claude.ai (see `setup-other-machine.md`).
4. Record what worked on each surface in `logs/worklog.md`.

## decs-web v0.2 (from the build spec; pick and match)
| Item | What | Notes |
|---|---|---|
| Surface check | Confirm per surface (Claude Code, Cowork web/mobile, Desktop chat, web chat, mobile chat): hook fired, skill script ran, network egress, Python version | Write `docs/SURFACES.md` |
| Deterministic scorer | `skills/verify/scripts/decs_w.py`, Python stdlib only: fetch pages itself, check the quote is really on the page, group same-site/syndicated copies, weight by source authority and freshness, score and label, write a hash receipt | Claude writes `claims.json`, the script scores it; Claude never edits scores |
| Stop hook | Block a turn once if it needed a search and none happened (modes `on`/`strict`); never loop | Claude Code / Cowork only |
| Ledger + `/decs-web:stats` | Log turns, report % of turns with search (target ≥ 80%) | |
| Tests + CI | Engine tests, hook fixture tests, `claude plugin validate`, version-bump check in GitHub Actions | |
| Calibration | 50 hand-labelled claims; tune thresholds for VERIFIED precision ≥ 0.95 | |

The detailed algorithm (formulas, thresholds, receipt format) is in the private spec in `notes/`. Porting code from Mo's private `zebra-po-automation` repo into this public repo needs Mo's OK first.

## Later plugins
- Add each new plugin as `plugins/<name>/` plus one entry in `.claude-plugin/marketplace.json`.
- Bump `version` in both files on every release.

## Open items
- Windows behaviour of the hooks: untested.
- Whether claude.ai marketplace sync needs the Claude GitHub App for a public repo: check on first add.
- Renew `routrr.com` before 2027-08-20.
