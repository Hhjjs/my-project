# Package Scope

This directory is the version-controlled engineering skeleton for the Toutiao author-clone work.

It is intended to be copied into an OpenClaw workspace or adapted into another orchestration stack.

Design goals:
- single-platform focus: Toutiao only
- single-author focus: Piaodang Wugenshu
- multi-role workflow: topic -> curate -> draft -> review -> format
- Git-safe by default

Non-goals:
- provider secrets
- runtime state snapshots
- logs
- deployment-specific host paths
- machine-bound configuration

