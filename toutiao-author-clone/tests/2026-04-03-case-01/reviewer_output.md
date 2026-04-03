# reviewer output

本文件为 2026-04-03 链路测试归档版，保留 reviewer 的关键判断与放行依据。

## Scores

- LIKENESS_SCORE: 84
- AI_SMELL_SCORE: 26
- FACT_RISK_SCORE: 22

## PROBLEM_LIST

1. v1 标题把技术归因直接写成定论
2. v1 正文把推断写成已确认事实
3. v2 开头画面未明确来源属性，容易被读者误解为官方事实
4. v2 虽已软化，但“不是单点故障”仍偏硬
5. Waymo 旧案例位置在 v2 仍有越界风险

## MUST_FIX

- 标题不得把技术归因写成已确认结论
- 所有 VLA 相关判断必须保留为推断语气
- 旧案例只能留在 comparative/background context
- 开头场景必须明确来源属性或改用官方事实开头

## DEBUG_NOTES

- 漂荡无根树风格命中点：纠偏强、结构判断强、结尾有判词感
- 最大风险点：为了追求锋利，把“结构判断”写成“已确认根因”
- 最有效修复：把技术归因全部降为 reasonable inference，把官方调查介入作为开头钉子

## PUBLISH_VERDICT

- v1: HOLD
- v2: HOLD
- v3: PASS_WITH_CAUTION

## Why v3 passed

- 标题已完成降调
- 正文完成事实 / 推断 / 背景三分离
- 场景开头回到官方事实链
- 对比案例未再冒充本次事实
- 风格仍保持“纠偏 + 结构判断”而不至于变成报告腔
