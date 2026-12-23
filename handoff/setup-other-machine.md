# Set up on another machine (e.g. the work laptop)

## 1. Get the code
```
git clone https://github.com/routrr/plugins routrr-plugins
cd routrr-plugins
git config user.name "mohsin-turki"
git config user.email "<your GitHub no-reply address>"   # GitHub → Settings → Emails; keeps commits linked to mohsin-turki
```
Push rights come from being an owner of the `routrr` org. Sign in to GitHub as mohsin-turki on that machine (`gh auth login`).

## 2. Check it works
```
python3 -m unittest discover tests     # on Windows: py -m unittest discover tests
claude plugin validate .
```

## 3. Try the plugin
- Local copy, one session: `claude --plugin-dir ./plugins/decs-web`, then ask something time-sensitive ("current gold price"), then try `q:` and `v:` prefixes.
- Installed from GitHub: `/plugin marketplace add routrr/plugins`, then `/plugin install decs-web@routrr`.

## Windows notes (not yet tested)
- Hook commands run `python3 ...` and fall back to `python ...`. If neither is on PATH, the hooks do nothing (they never block a prompt). Install Python 3.10+ from python.org and tick "Add to PATH", or check `py --version`.
- Settings go to `%USERPROFILE%\.config\decs-web\` (`mode`, `role.md`).
- After the first real test, record the result in `logs/worklog.md` and `STATE.md`.

## Work vs personal
This repo is public. For a work plugin, keep anything company-specific (names, internal URLs, data) in a separate **private** repo or plugin. It can install alongside decs-web, or copy from it (MIT licence).

## Private notes
`notes/` (full build spec, design history) isn't in git. Copy it privately from the Mac if you need it, or ask Mo to move it into a private repo.
