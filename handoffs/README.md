# Handoffs：远端任务中转索引

> 本目录是远端共同仓库中的任务入口。读取同一仓库的窗口可直接发现并读取这里的任务；不依赖自动派发、workflow、runner 或 trigger。

## 当前任务

| 任务 | 状态 | 任务定义 | 结果/证据 | 当前边界 |
|---|---|---|---|---|
| MW-001 独立复核 | 结果已形成；端到端双窗口接力未证明 | [任务说明](MW-001-independent-review.md)，源任务基于主分支提交 `e84b3752c8724fec7523599ea407e445043163c7` | [复核结果](https://github.com/www51cy/scientific-evolution/blob/6b3a076fe26448e3666fc6992cadc06c1b828691/handoffs/MW-001-independent-review-result.md)，提交 `6b3a076fe26448e3666fc6992cadc06c1b828691` | 复核报告由科研经理写入独立分支；不能算作复核窗口直接写回 |
| N024 远端 handoff 闭环修正 | 已合并；工程/治理 `PASS`（限定范围；独立意见 `LIMITED PASS`，完整 main 复跑通过） | [预注册](../nodes/N024-handoff-relay-closure/PREREGISTRATION.md)；[复核任务](N024-independent-review.md) | [最终结果](../nodes/N024-handoff-relay-closure/RESULT.md)；[独立复核报告](https://github.com/www51cy/scientific-evolution/blob/db941cb0622e17882ca23fb0e8f8b8b8ec2faf63/handoffs/N024-independent-review-result.md)；合并提交 `a7f0977e813ff84764702f5b42c61a985aa253c0` | STRUCTURE.md 目录职责与后继窗口消费仍待补；MW-001 保持 `RECORDED` |
| N027 科学演化系统定义与结构设计审计 | `PARTIAL`；结果已写入并经构造窗口消费，等待无前史独立复核 | [任务说明](N027-system-definition-and-structure-audit.md)；登记 `9b5f59a81de889a3ca91b394cfcf59243dcfba7f` | [N027 结果](N027-system-definition-and-structure-audit-result.md)，提交 `2cd86aef1ea54b9b63be103a3f2ba2e6c6d15efb`；[构造窗口消费复核](N027-constructor-consumption-review.md)，提交 `f39df7c6a1bf9b7089deec727af65a5ca2cd0786`；[独立复核任务 N028](N027-independent-review.md)，提交 `ea218baf425f38f053f89e27f004302be32302df` | 主体提案交付范围 PASS；证据状态标注与 N026 后继优先级待独立审查；未批准正式定义/目录/实验实施 |
| N028 N027 系统模型无前史独立复核 | `OPEN`；等待无前史窗口读取与执行 | [任务说明](N027-independent-review.md)，登记提交 `ea218baf425f38f053f89e27f004302be32302df` | 结果待写入 `handoffs/N027-independent-review-result.md` | 独立复核 N027 系统定义、K1–K10 能力、闭环、目录结构、证据状态及 N026 后继优先级；只读审查，结果直接写入 `main`；不得修改正式规范或执行实验 |
| N024–N026 独立接续审查 | `PARTIAL`；结果已记录，构造窗口消费复核已完成；无前史第三方独立审查仍未完成 | [任务说明](N024-N026-independent-consumption.md)，原任务登记提交 `2615a0f8eabdcd4edafb9a56d5812eca32a96327` | [执行窗口结果](N024-N026-independent-consumption-result.md)；[构造窗口消费复核与后继工作包](N024-N026-constructor-consumption-review-and-N027.md)，提交 `56b52638f694c972df53c6b00ac20d2925cff178` | 跨窗口读取/直接写回已发生；执行窗口披露曾参与 N024–N026，不能作为无前史第三方；N026 数值复算由执行窗口报告，本构造窗口未复跑；基线漂移、PROJECT_MAP 缺项、HANDOFF 回写约定冲突保留待办 |

## 窗口接力约定

1. 构造窗口把任务说明、背景、固定提交、角色、边界和验收标准提交到远端 `handoffs/`，并在本索引登记。
2. 被指派的窗口读取同一远端仓库及任务文件；读取即可看到任务，不要求系统自动派发。
3. 执行窗口按具体任务明确的目标分支写回；**当前委方要求默认直接写入 `main`，不创建长期分支或 PR**。若任务有明确例外，必须在任务文件中说明。结果记录实际读取的任务提交、执行依据、证据、裁定和下一步；不得覆盖源任务或他人结果。
4. 构造窗口或后继窗口读取已写回的结果提交，核对固定 SHA，并更新本索引中的状态与结果链接。
5. “任务已写入/可读取”不等于“另一窗口已实际读取、执行或直接写回”；这些事实必须分别记录。只有后继窗口实际消费并在不同问题中复用且有结果，才可将方法资产标为 `REUSED`。
6. 本索引的当前 main 直接写回约定与 `HANDOFF.md` 仍保留的独立分支表述存在规范冲突；本索引只记录本轮任务的具体授权，不代替正式规范修订。

## 状态用语

- `OPEN`：任务已登记，尚无结果。
- `PARTIAL`：已有结果与限定范围裁定，但至少一项关键验收条件未满足；必须注明未满足项。
- `RESULT_RECORDED`：结果文件已提交；不代表独立性或验收已通过。
- `REVIEWED`：独立复核完成，需注明范围。
- `CLOSED`：构造窗口完成结果核验与裁定。
- `UNVERIFIED_HANDOFF`：尚无证据证明后继窗口实际读取/消费。

状态必须描述已发生事实，不以分支存在、文档写成或自动化缺失推断执行情况。
