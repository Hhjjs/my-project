# Author Ingestion Pipeline

This subpackage builds Git-safe author-clone assets from either:

- a list of article URLs
- a list of local article files

The pipeline is designed to avoid storing large full-text article bodies inside the repository.

## What the pipeline does

1. fetch or read source articles
2. clean the article body
3. deduplicate similar articles
4. extract topic patterns
5. extract headline, opening, progression, and ending formulas
6. extract banned phrases and frequent expressions
7. generate author-clone artifacts that the Toutiao stack can use directly

## What the repo stores

- source indexes
- fingerprints
- structured sample summaries
- derived author profile
- derived style pack
- derived topic pool
- derived style pool
- banned phrases
- prompt inputs
- pipeline docs, schemas, and templates

## What the repo does not store

- large raw article bodies
- private tokens
- runtime caches
- logs
- machine-specific absolute paths

## Entry point

Use:

`python toutiao-author-clone/ingestion/scripts/build_author_clone_assets.py --help`

## Refresh command

To rebuild and sync the generated author package in one command, use:

`python toutiao-author-clone/ingestion/scripts/refresh_author_package.py --help`
