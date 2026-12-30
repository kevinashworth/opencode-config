# OpenCode Global Config

This folder contains the global OpenCode configuration for this computer. It is meant to be edited directly when you want to change the default behavior of OpenCode across workspaces.

For more information, see <https://opencode.ai/docs/config/>

## Contents

- `opencode.json`: the main configuration file for ordered V2 permissions and potentially other global settings.
- `package.json`: declares the `@opencode/plugin` dependency used by local plugins.
- `agents/`: custom agent definitions for specialized workflows and tasks.
- `commands/`: custom commands to run from the prompt inside OpenCode.
- `skills/`: custom skill definitions (e.g. code review, atomic commits, etc.).
- `plugins/`: custom plugins that launch every time OpenCode starts.

## Current

### Copy-edit

Restart OpenCode in a Git repository. Type `@copy-edit` and select the
**skill** in the mention menu (`@copy-editor` is its read-only reviewer).
This global skill runs only on request.

```text
@copy-edit
@copy-edit src/ docs/
@copy-edit Review pending changes without applying edits.
@copy-edit docs/ review only
```

With no paths, it reviews staged prose first, falling back to unstaged
tracked changes only when nothing is staged. Paths select whole tracked
files, grouped by ten. For optional sweep exclusions, copy
[`copy-edit.example.toml`](skills/copy-edit/copy-edit.example.toml) to
`.copy-edit/config.toml` in the target repo. Move any existing skip list
to this path. You can commit it to share exclusions with the team.
Naming a skipped path explicitly includes it.

JavaScript and TypeScript reviews cover `.js`, `.jsx`, `.mjs`, `.cjs`,
`.ts`, `.tsx`, `.mts` and `.cts`. The [language-specific guidance](skills/copy-edit/javascript-typescript.md)
protects JSDoc types, TSDoc tags, tool directives and JSX whitespace.
These checks rely on the reviewer; the Python helper matches text.

Review-only writes local findings but leaves source files and the index
alone. Normal runs apply approved prose edits to the **working tree**.
Files with both staged and unstaged edits are reviewed but skipped for
application. Inspect `git diff` before staging. The helper creates or
upgrades `.copy-edit/.gitignore` to ignore everything except `config.toml`,
including `findings.txt` and `runs.log`. It preserves custom ignore rules.

Requires OpenCode V2, Git and Python 3 (3.11+ for TOML; tested on 3.15.3).
OpenCode allows external-directory access to the global `copy-edit/` skill
files. Other external directories still require approval. Delegation,
shell and edit permissions apply separately. The helper uses the standard library. See
[UPSTREAM.md](skills/copy-edit/UPSTREAM.md) for the pinned source, tests and updates.

Manual acceptance check in a disposable repo under the usual nono launcher:

1. Stage a redundant comment alongside a regression explanation. Leave a
   separate tracked file modified. Run the review-only example; check the
   staged scope and compare both Git diffs with their pre-run versions.
2. Run `@copy-edit`. Verify that only redundant prose changes, the explanation
   survives, the index stays intact and scratch files stay out of Git status.
3. Run `@copy-edit src/ docs/ review only` with tracked prose in both
   directories. Confirm whole-file coverage and no new source changes.

### Commands

Currently all commands start with '/resume' and are for my job hunt. These are git-ignored.

### Plugins

The plugins load automatically because they live in the global `/plugins` directory. The V2 loader validates each plugin's default export by shape (`id` plus a `setup` function). Two styles are valid: the `Plugin.define({ id, setup })` helper from `@opencode/plugin`, or a plain object literal export, which keeps single-file plugins self-contained (no dependency on `node_modules`).

#### env-protection

- `plugins/env-protection.js`: a custom plugin that blocks tool reads of `.env` files.
- `setup` registers a handler for the V2 `tool.execute.before` hook. If a `read` tool call targets a path containing `.env`, it throws an error to stop the read.
- The current configuration is intentionally restrictive around sensitive files and shell access: Read access is allowed in general, but reading `.env` and `*.env.*` files are denied. Virtually identical permissions exist in `opencode.json`, so this is another layer of protection.

#### nono-launch-toast

- `plugins/nono-launch-toast/`: a custom plugin with a server part (`index.ts`) and a TUI part (`tui.tsx`). The TUI part displays a toast notification when OpenCode is launched directly, not via a `nono run ...` shell command.

#### reply-in-english

- `plugins/reply-in-english.ts`: a minimal plugin that uses the V2 `session.hook("context")` hook to append a standing instruction to the system prompt so assistant replies stay in English.

## nono-sandbox

`nono` restricts filesystem access. Tool calls that fail should result in an explanation of the failure and some options for resolving it.

The `nono-sandbox` plugin is **not stored in this repo**. It is owned by the nono pack: `nono pull nolabs-ai/opencode` symlinks `plugins/nono-sandbox.ts` from the pack store (under `~/.config/nono/packages/`), and it updates automatically on future `nono pull` runs. A fresh clone therefore needs `nono pull nolabs-ai/opencode` to restore the sandbox guidance. The path is git-ignored so the pack-managed symlink never appears as a stray untracked file.

## Notes

- This repository is a personal configuration directory, not an app project.
- If you change permissions here, the new defaults apply to OpenCode on this machine.

## History of this README

- I created this README, ran `git init` and the first commit on 2026-05-15.
- The `agents/` and `plugins/` directories were added that same first day.
- The `skills/` directory was added on 2026-06-26, containing skill definitions for atomic-commits, audit, code-review, code-simplifier, and grill-me. I have added more since then.
- The `commands/` directory was added on 2026-08-31, but see `.gitignore` - resume commands are local-only (not published).

## Misc notes to self

2026-09-07
To add a plugin that is a folder, use the native V2 `plugins` entry with the directory path. V2 requires configured local paths to be directories and loads `index.ts` from it.
"plugins": [{ "package": "./plugins/foo" }],
