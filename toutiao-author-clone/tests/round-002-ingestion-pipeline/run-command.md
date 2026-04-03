# Run Command

Example command used for the dry run:

```bash
python toutiao-author-clone/ingestion/scripts/build_author_clone_assets.py \
  --file-list toutiao-author-clone/ingestion/tmp/piaodang_file_list.txt \
  --output-dir toutiao-author-clone/ingestion/examples/piaodangwugenshu
```

Input mode:

- local file list

Expected output set:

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
