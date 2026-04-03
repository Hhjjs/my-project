# Acceptance Checklist

Use this checklist after the retry.

1. Did `topic_selector` finish within the available timeout window?
2. Did it return at least 10 candidates in `HOT_TOPIC_SCAN`?
3. Did each candidate include a date and source?
4. Did it reject hot but off-author topics?
5. Did it produce `TOP_3` and `PICK_1` only, without drafting the article?
6. Did it stop before `material_curator`?
7. Was the chosen topic clearly connected to Piaodang Wugenshu's topic taste?
