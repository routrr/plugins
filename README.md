<p align="center"><img src="assets/logo.png" width="120" alt="routrr logo"></p>

# routrr plugins

A Claude plugin marketplace. Each plugin lives in `plugins/<name>/`.

| Plugin | What it does | Version |
|---|---|---|
| [`decs-web`](plugins/decs-web/) | Makes Claude search the web before answering and fact-check claims that can go stale, with sources and dates | 0.1.0 (light) |

## Install

**Claude Code**
```
/plugin marketplace add routrr/plugins
/plugin install decs-web@routrr
```

**claude.ai, Desktop, mobile and Cowork:** Settings → Plugins → **Add marketplace** → `routrr/plugins`, with **Sync automatically** on. Don't use "Upload plugin": uploads don't update.

## Develop
```
claude --plugin-dir ./plugins/decs-web   # try a local copy in one session
claude plugin validate .                  # check the marketplace and plugins
python3 -m unittest discover tests        # hook tests (standard library only)
```
Bump `version` in both `plugins/<name>/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` on every release. Plugin `name` values never change; use `displayName` for labels.

## Licence
MIT. See [LICENSE](LICENSE).
