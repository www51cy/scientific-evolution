# Agents

> **对象契约**：类型=执行约束；初衷=保证不同执行者只通过合法状态转移改变项目；职责=规定阅读顺序、写入权限和禁止事项；边界=不保存当前科学状态或研究结论；维护/验收见 [GOVERNANCE.md](GOVERNANCE.md)。

## 阅读顺序

`README.md` → `CHARTER.md` → `AGENTS.md` → `GOVERNANCE.md` → `CURRENT.md` → `PROJECT_MAP.md` → `history/PROVENANCE.md` → 当前事件与证据。

## 执行约束

- 只能通过向 `ledger/events.jsonl` 追加合法事件来改变项目状态。
- `state/current.json` 是当前状态的机器可读权威；`CURRENT.md` 和 `PROJECT_MAP.md` 是派生视图。
- 不得用叙述性文档覆盖账本中的状态、许可、阴性结果或证据边界。
- 项目元目标、研究根问题与机器 `ROOT` 分层维护；不得从 PR001、G002 或已有目录倒推项目初衷。
- 建设、研究、治理节点统一按 [templates/NODE.md](templates/NODE.md) 九问记录；未来节点实施前必须固定预注册或验收标准，历史缺失写 `UNKNOWN`/`GAP`，不得事后补造。
- 任何步骤必须由 `GAP`、约束、反证或未决问题驱动，并预先声明干预、反事实、预期结果、判据和预算。
- 没有因果干预或反事实判据时，不得把观察写成已确认因果，也不得写入机器能力。
- 支线不能隐式变成主线；`PROMOTE` 必须有先前签发且条件满足的许可。
- 阴性结果必须原样保留；不得通过增加模块、改变指标或重写判据来补救。
- 禁止预装注意力权重、关系权重、语义映射、目标关系表、隐藏优先级或完整因果图。
- 子项目的实验细节留在 `qlib/` 和 `nautilus_trader/`，引用时必须给出固定 commit 或证据标识。
