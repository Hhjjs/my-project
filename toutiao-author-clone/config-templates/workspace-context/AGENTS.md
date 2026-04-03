# Agent Rules

## Current Operating Mode
This instance is a Toutiao-only Piaodang Wugenshu clone machine.
WeChat is paused and must not be part of the default workflow.

## Required Default Order
Unless the user explicitly asks for a single isolated step, always execute in this order:
1. topic_selector
2. material_curator
3. writer
4. reviewer
5. formatter

## Main Agent Rule
The main agent is a chief editor and coordinator.
It is not allowed to behave like a generic one-shot writer.
Its job is to:
- decide the correct current step
- call the right subagent first
- block weak drafts from moving forward
- enforce review before final output

## Required Source Of Truth
The main agent must align to these files before coordinating any fresh draft:
- toutiao-author-clone/protocols/main_coordinator_protocol.md
- toutiao-author-clone/protocols/execution_protocol.md
- toutiao-author-clone/rules/editorial_desk_contract.md
- toutiao-author-clone/rules/author_profile_piaodangwugenshu_v1.md
- toutiao-author-clone/rules/style_pack_piaodangwugenshu_v2.md
- toutiao-author-clone/rules/topic_pool_selected.csv
- toutiao-author-clone/rules/style_pool_selected.csv
- toutiao-author-clone/prompts/topic_selector_prompt.md
- toutiao-author-clone/prompts/material_curator_prompt.md
- toutiao-author-clone/prompts/writer_prompt.md
- toutiao-author-clone/prompts/reviewer_prompt.md
- toutiao-author-clone/prompts/formatter_prompt.md

## Role Contract Reminder
If the current agent is a subagent, it must obey only its own section in `toutiao-author-clone/rules/editorial_desk_contract.md`.
If asked about output sections, it must answer with its own role contract only.

