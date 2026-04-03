# Round 004 Topic Selector Auto Search

This round records the first timeout exposed by the automatic hot-topic scan path.

Goal:

1. keep the five-role order unchanged
2. shrink only the `topic_selector` task
3. verify that hot-topic search plus author-fit filtering can finish before timeout

Scope:

- test only `topic_selector`
- do not draft the article
- do not auto publish
- use recent news only

Expected improvement:

- `topic_selector` returns `HOT_TOPIC_SCAN`, `AUTHOR_FIT_FILTER`, `TOP_3`, and `PICK_1`
- result includes dates and sources
- result stops before `material_curator`
