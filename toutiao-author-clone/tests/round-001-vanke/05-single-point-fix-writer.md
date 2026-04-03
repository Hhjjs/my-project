# Round 001 Single-Point Fix: Writer

## Why writer was chosen

The first exposed role failure in the real chain was the writer.

The earliest hard failure was numeric drift:

- approved fact: `29 billion yuan`
- wrong draft output: `2900亿`

This is a stronger failure than style drift because it breaks fact safety immediately.

## Fix scope

Only patch the writer role.
Do not refactor other roles in this round.

## Patch goals

1. force exact number-and-unit fidelity
2. force the public-misread correction earlier in the draft
3. reduce report-style stacking
