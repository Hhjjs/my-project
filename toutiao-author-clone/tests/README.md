# Tests

This directory stores real chain test cases, not synthetic prompt snippets.

Recommended structure:

- one round per directory
- keep inputs, outputs, and postmortems together
- record the first exposed role failure before any fix

Current baseline:

- `round-001-vanke/`: first real chain test for the Vanke 2025 loss topic
- `round-002-ingestion-pipeline/`: first dry run for the author article ingestion and purification pipeline
