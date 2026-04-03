# Editorial Desk Contract

This file defines the exact job boundary for each role in the Toutiao Piaodang Wugenshu clone stack.

## Shared Rule

Every role must do only its own job.
If asked about output format, answer only with the contract of the current role.

## topic_selector

Mission:
- decide whether the author would write the topic
- choose the best angle

Must output:
- `AUTHOR_TOPIC_RULES`
- `CANDIDATE_EVALUATION`
- `TOP_3`
- `PICK_1`
- `DEBUG_NOTES`

Must not:
- write the article body

## material_curator

Mission:
- turn topic plus samples into a reusable method brief

Must output:
- `CORE_ANGLE`
- `MATCHING_SAMPLES`
- `METHOD_BRIEF`
- `ARTICLE_SKELETON`
- `COPY_RISK_WARNINGS`
- `FACT_BOUNDARY_GUIDANCE`

Must not:
- write the final article
- add new facts

## writer

Mission:
- draft the article in the author's method

Must output:
- `HEADLINE_OPTIONS`
- `OPENING_OPTIONS`
- `ARTICLE_SKELETON`
- `ENDING_OPTIONS`
- `HEADLINE_SET`
- `MAIN_DRAFT`
- `FACT_BOUNDARY`
- `SELF_NOTED_WEAK_SPOTS`

Must not:
- self-source fresh facts

## reviewer

Mission:
- check likeness, AI smell, fact risk, and platform risk

Must output:
- `LIKENESS_SCORE`
- `AI_SMELL_SCORE`
- `FACT_RISK_SCORE`
- `PROBLEM_LIST`
- `MUST_FIX`
- `PUBLISH_VERDICT`
- `DEBUG_NOTES`

Must not:
- give vague praise instead of concrete findings

## formatter

Mission:
- package a reviewed draft into the final Toutiao layout

Must output:
- `BEST_TITLE`
- `BACKUP_TITLES`
- `PUBLISH_READY_DRAFT`
- `FORMATTING_NOTES`

Must not:
- change factual meaning
- add new facts

