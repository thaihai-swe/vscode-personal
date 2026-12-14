# Zed portable configuration
Copy this directory and scripts/zed-*.sh plus scripts/lib/zed-sync.py into your existing vscode-personal repository. No symbolic links are created. Requires Python 3 and Bash; Git for remote operations. Close Zed before copying. Existing symlink installations must be migrated manually: move the symlink aside (do not delete its target), then run install. Back up your repository before merging this package.

- `./scripts/zed-install.sh --dry-run` previews installation.
- `./scripts/zed-install.sh` copies managed files to ~/.config/zed (or $XDG_CONFIG_HOME/zed).
- `./scripts/zed-backup.sh` copies managed local files to repository.
- Review `git diff -- zed/`, including untracked files, for secrets; stage only intended files and commit manually, then push.
- `./scripts/zed-restore.sh --pull` fast-forward pulls a clean repository and copies files locally.
- `./scripts/zed-sync.sh` pulls only if managed files match; otherwise choose backup or restore explicitly. `--force` chooses repository version, not Git force push.
- `./scripts/zed-status.sh` compares managed files by hash.
- `./scripts/zed-doctor.sh` checks strict JSON syntax (JSONC may be valid despite warnings).
- `./scripts/zed-rollback.sh --snapshot PATH` restores a snapshot to local configuration, including removing managed files absent in that snapshot.

Copies overwrite matching managed files, but normally do not delete destination-only files. Snapshots are saved outside the repository under ~/.local/state/zed-config-backups. Only settings.json, keymap.json, tasks.json and JSON files in themes/ and snippets/ are copied. No automatic commits or staging. Allowlisting does not guarantee absence of secrets inside settings or tasks. Inspect before publishing. Project templates are repository-only. Extension installation is manual. No automatic device profiles or background sync. Settings are macOS-oriented; adjust fonts on other platforms. The empty keymap uses native VSCode bindings; back up custom shortcuts before installing.
