---
title: "routrr/plugins: Claude plugin marketplace (first plugin: decs-web)"
goal: "Monorepo marketplace `routrr` holding Mo's Claude plugins; v1 builds decs-web per notes/DECS-W_v1_Build_Spec.md (local only)."
status: active
updated_at: "2026-12-23T15:45+05:30"
next_step:
  what: "Mo: git push -u origin main from ~/routrr-plugins; then add the marketplace on claude.ai and in Claude Code, and try it."
  who: owner
decisions:
  - {date: "2026-12-23", by: claude (delegated by owner), what: "Repo public; private notes gitignored; v0.1 light build (hooks + skills, no scorer yet)"}
  - {date: "2026-12-23", by: owner, what: "Umbrella name routrr; GitHub org routrr owned by mohsin-turki; repo routrr/plugins; marketplace name routrr"}
  - {date: "2026-12-23", by: owner, what: "Plugin IDs stable forever; use displayName for labels"}
  - {date: "2026-12-23", by: owner, what: "Leave routrr-legacy/routrr-app as is"}
open:
  - id: scorer
    what: "Next version: decs_w.py deterministic scorer + receipts, Stop hook, ledger/stats (spec in notes/, local only). Porting private zebra-po-automation code into this public repo needs Mo's OK."
    waiting_on: owner
  - id: membership-public
    what: "Set mohsin-turki membership in routrr org to Public (People tab)"
    waiting_on: owner
  - id: notes-on-work-laptop
    what: "notes/ (spec, design history, transcript) is gitignored, so the work laptop won't get it from git. Copy it privately, or keep a private repo for notes."
    waiting_on: owner
deadlines:
  - {what: "Renew routrr.com", due: "2027-08-20"}
facts:
  - {what: "routrr is an Organization; mohsin-turki is admin/active", verified_at: "2026-12-23T14:55+05:30"}
  - {what: "routrr/plugins exists, public, empty", verified_at: "2026-12-23T14:56+05:30"}
pointers:
  - handoff/README.md
  - logs/worklog.md
  - docs/where-things-live.md
  - notes/DECS-W_v1_Build_Spec.md (local only)
---
Local repo at ~/routrr-plugins. v0.1.0 light committed on main; push pending (Mo). Tests: 12 OK; plugin validate passed.
