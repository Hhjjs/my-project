# Tests

This directory stores real chain test cases, not synthetic prompt snippets.

Recommended structure:

- one round per directory
- keep inputs, outputs, and postmortems together
- record the first exposed role failure before any fix

Current baseline:

- `round-001-vanke/`: first real chain test for the Vanke 2025 loss topic
- `round-002-ingestion-pipeline/`: first dry run for the author article ingestion and purification pipeline
- `round-003-author-package-refresh/`: first one-command refresh from ingestion outputs to generated author package assets
- `round-004-topic-selector-auto-search/`: first timeout fix round for lightweight hot-topic search plus author-fit filtering
