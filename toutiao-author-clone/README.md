# Toutiao Author Clone V1

This directory is the Git-safe project package for the Toutiao author-clone workflow based on Piaodang Wugenshu.

## What is included

- `rules/`: author profile, style pack, sample pools, and desk contract
- `prompts/`: role prompts for topic selection, curation, drafting, review, and formatting
- `checklists/`: role-specific quality gates
- `protocols/`: coordinator protocol and execution flow
- `config-templates/`: OpenClaw-ready templates with relative or example paths only
- `ingestion/`: Git-safe article ingestion and purification pipeline
- `docs/`: human-readable design notes
- `tests/`: real chain test inputs, outputs, and postmortems

## What is intentionally excluded

- tokens and secrets
- provider credentials
- runtime logs and caches
- session stores
- machine-specific absolute paths
- NAS mount paths and local workstation paths
- deployment-only garbage files

## Five-role order

1. `topic_selector`
2. `material_curator`
3. `writer`
4. `reviewer`
5. `formatter`

## Recommended import order

1. `rules/`
2. `prompts/`
3. `checklists/`
4. `protocols/`
5. `config-templates/`
6. `tests/`
7. `docs/`

## Quick start

1. Read `RUNBOOK.md`.
2. Copy the files under `config-templates/workspace-context/` into your target workspace context.
3. Merge one of the JSONC templates under `config-templates/` into your own OpenClaw config.
4. Load `rules/`, `prompts/`, `checklists/`, and `protocols/` into the workspace.
5. Run the first chain using the test assets under `tests/`.
