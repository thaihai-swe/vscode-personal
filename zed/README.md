# Zed configuration

This directory is the live Zed config on this machine:

```
~/.config/zed -> <repo>/zed
```

Tracked here: `settings.json` and all 17 themes in `themes/`. Themes were converted from the VS Code themes in `../themes/`; supported VS Code preferences were mapped from `../vs-code-setting.jsonc` into `settings.json`.
Not tracked: `prompts/` (binary prompt-library database), `*.bak-*` backups.

## New machine

```bash
git clone https://github.com/thaihai-swe/vscode-personal.git ~/vscode-personal
~/vscode-personal/scripts/zed-restore.sh
```

Then install Zed, reinstall the `html` and `nord` extensions from the
Extensions page, and restart Zed. Theme mode is `system`, so it uses **Zed Dark** in dark appearance and
**Zed Light** in light appearance. The converted themes are available from
Zed’s theme picker.

## Back up changes

```bash
~/vscode-personal/scripts/zed-backup.sh
```

It commits only `zed/` changes and pushes to `origin`.
