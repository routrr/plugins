# decs-web (light, v0.1.0)

Makes Claude act like a careful fact-checker: search the web before answering, prefer primary and recent sources, and give a verdict for every claim that can go stale.

> **What it proves:** that a claim is backed by fresh, independent, reputable sources. **Not** that the claim is true.

## Install everywhere
1. **Add the marketplace** with Sync automatically on: claude.ai → Settings → Plugins → Add marketplace → `routrr/plugins`. In Claude Code: `/plugin marketplace add routrr/plugins`, then `/plugin install decs-web@routrr`.
2. **Chat surfaces** (web, Desktop, mobile) don't run hooks. Paste this into Settings → General → Instructions for Claude:
   > Search the web on every prompt before answering, unless I start with "q:" or it's purely about my own files/code. For facts that can change, use the decs-web verify skill and show its verdict table. "v:" = always verify.
3. **Claude Code / Cowork:** nothing more to do. The hooks add the directive, the time and your role each turn.

## Use
| You type | Effect |
|---|---|
| any question | Claude searches first (mode `on`) |
| `q: ...` | No search this turn |
| `v: ...` | Search and verify every claim, with a verdict table |
| `/decs-web:web status\|on\|off\|auto\|strict` | Show or set the mode (Claude Code / Cowork) |
| `/decs-web:role You are an expert in ...` | Set the expert role added to every prompt |

Settings live in `~/.config/decs-web/` (`mode`, `role.md`).

## What's in v0.1 (light)
- Hooks (Claude Code, Cowork): SessionStart adds the time (UTC and IST) and role; UserPromptSubmit adds the directive when the turn needs it.
- Skills: `verify` (fact-check workflow and labels), `expert-role`, `web`, `role`.

**Not yet:** the deterministic DECS-W scorer with hash receipts, the Stop hook that blocks a turn with no search, the turn ledger and `/stats`, calibration. Labels in v0.1 are judged by the rules in the verify skill.

## Notes
- Hook scripts are Python 3 standard library only. They try `python3`, then `python`. Not yet tested on Windows.
- The verify skill never runs code from fetched pages and never bypasses paywalls or bot walls.
- Credits: the fact/projection split follows ideas from `frmoretto/clarity-gate` (CC BY 4.0). Source-admission ideas borrowed (not copied) from `genli-ai/market-research-skills` (MIT) and `fdaudens/claude-fact-checker-skill` (MIT).
