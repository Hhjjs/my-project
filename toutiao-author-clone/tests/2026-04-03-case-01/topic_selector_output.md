# topic_selector output

本文件为 2026-04-03 链路测试的归档整理版，只保留本轮决策结果与关键字段，不回放全部原始搜索细节。

## HOT_TOPIC_SCAN（归档摘要）

1. 自动驾驶事故引发量产路线争议
   - time window: 72h
   - source class: P0 + P1
   - link status: VERIFIED
   - note: 事件本身硬，且容易上升到技术路线与商业化判断
2. 某头部车企发布新辅助驾驶方案
   - source class: P1
   - link status: VERIFIED
   - note: 热度有，但更像产品稿，不够像漂荡无根树会写的“纠偏题”
3. Robotaxi 监管口径收紧预期升温
   - source class: P1
   - link status: VERIFIED
   - note: 有判断空间，但单独成题不如事故主事件有抓手
4. 智驾供应链公司股价异动
   - source class: P2
   - link status: VERIFIED
   - note: 二级市场噪音偏大
5. 某平台披露自动驾驶里程数据
   - source class: P1
   - link status: VERIFIED
   - note: 数据有用，但冲突不够强
6. 海外同类企业旧金山旧案例被重新翻出
   - source class: P1
   - link status: VERIFIED
   - note: 只能做对比材料，不能当主事件
7. 海外行业分析师发文质疑 VLA 路线
   - source class: P1
   - link status: VERIFIED
   - note: 更适合作为推断支撑，不适合当独立主事件
8. 某论坛流传“官方内部结论”
   - source class: P2
   - link status: UNVERIFIED
   - note: 不可进入 TOP_3
9. 自动驾驶相关创业公司融资新闻
   - source class: P1
   - link status: VERIFIED
   - note: 与当前主事件关联弱
10. 交通监管部门提醒加强测试安全
   - source class: P0
   - link status: VERIFIED
   - note: 可作为主事件补充证据

## DEDUPED_EVENT_POOL

1. 主事件：自动驾驶事故引发量产路线重估
   - event type: RAW_EVENT
   - source quality: P0/P1
   - why kept: 既有现场硬信息，又有强误读与强结构判断空间
2. 展开角度：监管反应与商业化预期再定价
   - event type: DERIVED_ANGLE
   - source quality: P1
3. 展开角度：市场把单点事故误读成单一公司公关危机
   - event type: DERIVED_ANGLE
   - source quality: P1
4. 对比材料：Waymo 旧金山旧案例
   - event type: DERIVED_ANGLE
   - source quality: P1
   - note: 仅可做 comparative context

## SUPPORTING_EVIDENCE

- P0 官方通报：确认事故发生、调查启动、流程介入
- P1 深度报道：补充现场细节、涉事车辆状态、行业与资本层反应
- P1 正式评论/行业分析：补充“量产推进速度是否快于治理能力”的讨论

## TOP_3

1. 自动驾驶事故之后，真正被重估的不是一家公司，而是一条量产路径
   - event type: RAW_EVENT
   - why it fits: 最符合漂荡无根树“借一件事纠正大众误读，再抬到结构层面”的选题方式
2. 监管介入之后，市场真正该问的不是情绪，而是商业化边界
   - event type: DERIVED_ANGLE
   - why it fits: 可以承接主事件，但不伪装成独立新事件
3. 很多人盯着事故责任，却忽略了量产叙事里最危险的错位
   - event type: DERIVED_ANGLE
   - why it fits: 适合作为同一主事件下的展开角度

## PICK_1

- best topic: 自动驾驶事故之后，真正被重估的不是一家公司，而是一条量产路径
- event type: RAW_EVENT
- why it wins: 有清晰主事件，有足够硬的事实抓手，有明确的大众误读，也最适合漂荡无根树式“纠偏 + 结构判断”写法
- public misread: 把它当成单点事故、公关危机或单一技术失误
- what material_curator must extract next:
  - 当前主事件的直接已确认事实
  - 现场与调查层面的可追溯信息
  - 市场/行业误读点
  - 可用于 comparison 的旧案例，但不得混入 confirmed facts
