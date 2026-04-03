# RUNBOOK

## Purpose

This runbook explains how to use the `toutiao-author-clone/` package as a Git-safe delivery for the Toutiao Piaodang Wugenshu clone workflow.

## Directory map

- `rules/`: stable author rules and sample pools
- `prompts/`: role prompts
- `checklists/`: role quality gates
- `protocols/`: coordinator and execution rules
- `config-templates/`: importable templates only, no secrets
- `ingestion/`: fetch/read/clean/dedupe/derive pipeline
- `docs/`: human-readable design notes
- `tests/`: real chain test cases and postmortems

## Five-role order

Default chain:

1. `topic_selector`
2. `material_curator`
3. `writer`
4. `reviewer`
5. `formatter`

## Sync to Feiniu or another target workspace

Use the package as a source bundle, not as a runtime dump.

Suggested sync steps:

1. copy `rules/`, `prompts/`, `checklists/`, and `protocols/` into the target workspace
2. copy `config-templates/workspace-context/AGENTS.md`
3. copy `config-templates/workspace-context/ROLE.md`
4. copy `config-templates/workspace-context/WRITING.md`
5. merge `config-templates/openclaw_toutiao_author_clone.template.jsonc` into the target OpenClaw config
6. adjust only environment-specific values such as provider names, workspace root, and mounted content paths

## Refresh generated author package

Use one command to rebuild ingestion outputs and sync the generated package:

```bash
python toutiao-author-clone/ingestion/scripts/refresh_author_package.py \
  --author-slug piaodangwugenshu \
  --author-name "Piaodang Wugenshu" \
  --file-list toutiao-author-clone/ingestion/tmp/piaodang_file_list.txt
```

This command refreshes:

- `toutiao-author-clone/rules/generated/<author-slug>/`
- `toutiao-author-clone/prompts/generated/<author-slug>/`
- `toutiao-author-clone/docs/generated/`

## Testing method

Use real tasks, not abstract meta questions.

Recommended test order:

1. for manual mode, feed 10 candidate topics to `topic_selector`
2. for auto-topic mode, let `topic_selector` run a lightweight recent-news scan first
3. send the chosen topic to `material_curator`
4. send the brief and approved facts to `writer`
5. send the draft to `reviewer`
6. send the reviewed draft to `formatter`

Use the `tests/round-001-vanke/` assets as the baseline example.
Use `tests/round-004-topic-selector-auto-search/` when the first exposed problem is topic-selector timeout.

## Rollback method

This package does not ship runtime state, so rollback should happen in the target deployment repo or target server.

Recommended rollback steps:

1. restore the previous committed workspace context files
2. restore the previous committed OpenClaw config
3. reload or restart the target container or service
4. rerun the same test case from `tests/` to confirm rollback behavior

## Guardrails

- do not store secrets in this package
- do not commit live logs or runtime session files
- do not commit machine-specific absolute paths
- do not optimize multiple roles at once after a failed first round
- after each failed round, patch only the first exposed role
