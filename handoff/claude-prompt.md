# Prompt to continue in a new Claude Code session

Open Claude Code in the repo folder and paste:

```
You're continuing work on the routrr/plugins repo: a Claude plugin marketplace named "routrr" with one plugin so far, decs-web v0.1.0 (light).

First read, in order: handoff/README.md, handoff/context.md, handoff/next-steps.md, STATE.md, logs/worklog.md, docs/decs-web.md. Then run `python3 -m unittest discover tests` and `claude plugin validate .` and tell me the results.

Rules for this repo:
- It's public. Never commit secrets, personal details, company-internal information, or the private notes/ folder.
- Plugin `name` values never change; use displayName for labels. Bump version in plugin.json and marketplace.json on every release.
- Check platform facts against the current docs (code.claude.com/docs) before coding, and note any difference in docs/.
- Log every step in logs/worklog.md and keep STATE.md current.
- Don't push unless I ask.

Then ask me which next step from handoff/next-steps.md to start.
```
