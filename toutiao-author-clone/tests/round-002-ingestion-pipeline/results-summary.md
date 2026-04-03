# Results Summary

## Dry-run result

- retained articles: 34
- dedupe pass: completed
- output generation: completed
- Git-safe path check: passed

## Verified outputs

- article index
- structured article records with excerpts only
- generated author profile
- generated style pack
- generated topic pool
- generated style pool
- generated banned phrases
- generated prompt inputs

## First exposed issue

The first exposed issue was not pipeline failure but signal pollution:

- publication boilerplate and date noise were leaking into the high-frequency phrase list

## Single-point fix applied

Only the ingestion cleaner was tightened:

1. strip publication/date/statement boilerplate lines
2. suppress date-heavy and boilerplate n-grams
3. preserve relative `source_ref` values instead of machine-specific absolute paths
