# Handoffs：远端任务中转索引

> 本目录是远端共同仓库中的任务入口。读取同一仓库的窗口可直接发现并读取这里的任务；不依赖自动派发、workflow、runner 或 trigger。

## 当前任务

| 任务 | 状态 | 任务定义 | 结果/证据 | 当前边界 |
|---|---|---|---|---|
| MW-001 独立复核 | 结果已形成；端到端双窗口接力未证明 | [任务说明](MW-001-independent-review.md)，源任务基于主分支提交 `e84b3752c8724fec7523599ea407e445043163c7` | [复核结果](https://github.com/www51cy/scientific-evolution/blob/6b3a076fe26448e3666fc6992cadc06c1b828691/handoffs/MW-001-independent-review-result.md)，提交 `6b3a076fe26448e3666fc6992cadc06c1b828691` | 复核报告由科研经理写入独立分支；不能算作复核窗口直接写回 |
| N024 远端 handoff 闭环修正 | 已合并；工程/治理 `PASS`（限定范围；独立意见 `LIMITED PASS`，完整 main 复跑通过） | [预注册](../nodes/N024-handoff-relay-closure/PREREGISTRATION.md)；[复核任务](N024-independent-review.md) | [最终结果](../nodes/N024-handoff-relay-closure/RESULT.md)；[独立复核报告](https://github.com/www51cy/scientific-evolution/blob/db941cb0622e17882ca23fb0e8f8b8b8ec2faf63/handoffs/N024-independent-review-result.md)；合并提交 `a7f0977e813ff84764702f5b42c61a985aa253c0` | STRUCTURE.md 目录职责与后继窗口消费仍待补；MW-001 保持 `RECORDED` |
| N024–N026 独立接续审查 | `OPEN`；等待另一台机器的独立后继窗口读取与执行 | [任务说明](N024-N026-independent-consumption.md)，任务提交 `053391d36ae36993c2b88919334d18752281e9b6` | 结果待写入 [指定结果路径](N024-N026-independent-consumption-result.md) | 本任务要求结果直接新增到 `main`，不创建长期分支；审查 N024–N026 系统自身演化、N025 基线问题、N026 复算、E6b 与下一步研究；尚未证明窗口已读取/消费 |

## 窗口接力约定

1. 构造窗口把任务说明、背景、固定提交、角色、边界和验收标准提交到远端 `handoffs/`，并在本索引登记。
2. 被指派的窗口读取同一远端仓库及任务文件；读取即可看到任务，不要求系统自动派发。
3. 执行窗口在独立分支提交结果文件，记录其实际读取的任务提交、执行依据、证据、裁定和下一步；不得覆盖源任务或他人结果。
4. 构造窗口或后继窗口读取结果分支/提交，核对固定 SHA，并更新本索引中的状态与结果链接。
5. “任务已写入/可读取”不等于“另一窗口已实际读取、执行或直接写回”；这些事实必须分别记录。只有后继窗口实际消费并在不同问题中复用且有结果，才可将方法资产标为 `REUSED`。

## 状态用语

- `OPEN`：任务已登记，尚无结果。
- `RESULT_RECORDED`：结果文件已提交；不代表独立性或验收已通过。
- `REVIEWED`：独立复核完成，需注明范围。
- `CLOSED`：构造窗口完成结果核验与裁定。
- `UNVERIFIED_HANDOFF`：尚无证据证明后继窗口实际读取/消费。

状态必须描述已发生事实，不以分支存在、文档写成或自动化缺失推断执行情况。
