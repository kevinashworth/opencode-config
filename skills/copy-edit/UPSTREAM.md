# Copy-edit provenance

Imported 2026-12-29 from [focusconsulting/copy-edit-skill](https://github.com/focusconsulting/copy-edit-skill),
commit [`3a3c16b7ff74200cc187c53add20fc40e134d658`](https://github.com/focusconsulting/copy-edit-skill/tree/3a3c16b7ff74200cc187c53add20fc40e134d658)
(2026-10-20). [MIT](LICENSE), copyright 2026 Focus Consulting.

`LICENSE` comes from the repository root and `standard.md` from
`skills/copy-edit/`. Both are unchanged. No plugin installation or network
access is required.

## Local adaptations

- `copyedit.py`, `test_copyedit.py` and `copy-edit.example.toml`: use
  `.copy-edit/config.toml` for optional sweep exclusions. The helper
  upgrades the original generated ignore rules to allow tracking this file.
- `copyedit.py`: extend the JavaScript/TypeScript marker table to `.jsx`,
  `.tsx`, `.cjs`, `.mts` and `.cts`. Keep the diff table in `SKILL.md`
  in sync. `test_javascript_typescript.py` supplements the upstream tests.
- `javascript-typescript.md`: local safeguards for documentation types,
  semantic tags, tooling directives and JSX. Both reviewer and parent
  apply them alongside the unchanged upstream standard.
- `SKILL.md`: explicit OpenCode mention, skill-relative resources, project-root
  commands, native delegation with the standard inline, and review-only exit
  after `list`. Use an unstaged diff when the index has no changes. Guard
  mixed changes, paths and matches; report misses instead of editing by hand.
  No commit hooks or automatic staging.
- `../../agents/copy-editor.md`: V2 subagent permissions limited to read,
  grep and glob, inherited model, original report grammar.
- `../../opencode.json`: allow the skill by ID after the default deny.
  Upstream plugin manifests are omitted.

## Updating

1. Clone upstream separately. Record the candidate SHA and date with
   `git log -1 --format='%H %cI'`. Review the diff from the pin above,
   including licensing, scripts and tests, before executing anything.
2. Copy the two unchanged files from their paths above. Merge helper, test
   and example changes, preserving the config path and marker table. Port workflow and
   agent changes manually, retaining the local adaptations. Check that the
   report grammar still agrees with the parser.
3. From this config repository run `python3 -m pytest skills/copy-edit`
   with pytest installed. Exercise `partition`, `list` and `apply` on a
   disposable repo with staged and unstaged changes. Repeat the
   [manual checks](../../README.md#copy-edit) in a fresh OpenCode session.
4. Update the pin, dates and adaptation notes here. Commit the reviewed files.
