# Data Contract

## article_index.csv

One row per retained article.

Fields:

- `article_id`
- `source_type`
- `source_ref`
- `title`
- `published_at`
- `author_hint`
- `body_chars`
- `paragraph_count`
- `dedupe_group`
- `kept`

## article_records.jsonl

One structured JSON record per retained article.

Includes:

- metadata
- title signals
- opening excerpt
- ending excerpt
- paragraph statistics
- phrase signals
- fingerprints

This file should store excerpts and structure, not full bodies.

## Generated clone artifacts

The generator writes:

- author profile
- style pack
- topic pool
- style pool
- banned phrases
- high-frequency phrases
- prompt inputs
