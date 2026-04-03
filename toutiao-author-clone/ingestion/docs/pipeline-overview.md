# Pipeline Overview

## Input modes

- `--url-list`: newline-separated list of article URLs
- `--file-list`: newline-separated list of local article files
- both may be used together

## Processing stages

1. source intake
2. body cleaning
3. fingerprinting
4. duplicate collapse
5. structural signal extraction
6. derived artifact generation

## Primary outputs

- `article_index.csv`
- `article_records.jsonl`
- `dedupe_report.json`
- `author_profile.generated.md`
- `style_pack.generated.md`
- `topic_pool.generated.csv`
- `style_pool.generated.csv`
- `banned_phrases.generated.txt`
- `high_frequency_phrases.generated.txt`
- `prompt_inputs.generated.json`

## Git-safe rule

Keep the raw working set under ignored workspace folders.
Commit only indexes, structured summaries, and derived artifacts.
