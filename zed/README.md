# Zed configuration

This directory is the live Zed config on this machine:

```
~/.config/zed -> <repo>/zed
```

Tracked here: `settings.json`, `themes/` (including Nord Arctic and Zed Light).
Not tracked: `prompts/` (binary prompt-library database), `*.bak-*` backups.

## New machine

```bash
git clone https://github.com/thaihai-swe/vscode-personal.git ~/vscode-personal
~/vscode-personal/scripts/zed-restore.sh
```

Then install Zed, reinstall the `html` and `nord` extensions from the
Extensions page, and restart Zed. Theme mode is `system`, so it uses
**Nord Arctic** in dark appearance and **Zed Light** in light appearance.

## Back up changes

```bash
~/vscode-personal/scripts/zed-backup.sh
```

It commits only `zed/` changes and pushes to `origin`.
