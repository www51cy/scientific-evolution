# Handoffs：远端任务中转目录

> 本目录是远端共同仓库的任务定义与结果导航入口。读取同一仓库的窗口可直接发现并读取任务；不依赖自动派发、workflow、runner 或 trigger。
>
> **本页只做导航，不维护逐任务当前状态。** 每个任务的结果路径、写回目标与边界见任务文件；验收/消费记录只由构造窗口在任务文件末尾追加，或见节点/结果固定记录。执行窗口不修改本页或任务文件。

## 任务目录

| 任务 | 任务定义 | 结果/证据 | 范围/边界 |
|---|---|---|---|
| MW-001 独立复核 | [任务说明](MW-001-independent-review.md)，源任务基于主分支提交 `e84b3752c8724fec7523599ea407e445043163c7` | [复核结果](https://github.com/www51cy/scientific-evolution/blob/6b3a076fe26448e3666fc6992cadc06c1b828691/handoffs/MW-001-independent-review-result.md)，提交 `6b3a076fe26448e3666fc6992cadc06c1b828691` | 复核报告由科研经理写入独立分支；是否独立回写与后续消费见结果及节点记录 |
| N024 远端 handoff 闭环修正 | [预注册](../nodes/N024-handoff-relay-closure/PREREGISTRATION.md)；[复核任务](N024-independent-review.md) | [最终结果](../nodes/N024-handoff-relay-closure/RESULT.md)；[独立复核报告](https://github.com/www51cy/scientific-evolution/blob/db941cb0622e17882ca23fb0e8f8b8b8ec2faf63/handoffs/N024-independent-review-result.md)，合并提交 `a7f0977e813ff84764702f5b42c61a985aa253c0` | 记录于节点结果与固定证据；MW-001 保持 `RECORDED` |
| N027 科学演化系统定义与结构设计审计 | [任务说明](N027-system-definition-and-structure-audit.md)，登记 `9b5f59a81de889a3ca91b394cfcf59243dcfba7f` | [N027 结果](N027-system-definition-and-structure-audit-result.md)，提交 `2cd86aef1ea54b9b63be103a3f2ba2e6c6d15efb`；[构造窗口消费复核](N027-constructor-consumption-review.md)，提交 `f39df7c6a1bf9b7089deec727af65a5ca2cd0786` | 只读审计与提案；未批准正式定义/目录/实验实施；独立复核任务见 N028 |
| N028 N027 系统模型无前史独立复核 | [任务说明](N027-independent-review.md)，登记 `ea218baf425f38f053f89e27f004302be32302df` | [N028 限域复核结果](N027-independent-review-result.md)，提交 `97c8e4ba14228cba94108c1e0a96ad1b667b5ff5`；构造窗口消费记录见任务文件 | 独立复核 N027 系统定义、K1–K10、闭环、目录结构、证据状态及 N026 后继优先级；只读；结果直接写入 `main`；不得修改正式规范或执行实验 |
| 2026-12-26 N043 历史重建交接 | [任务说明](20261226-network-history-reconstruction.md)，构造窗口于 N042 后建立历史重建任务 | [N042 审计与迁移结果](../nodes/N042-history-reconstruction-audit/RESULT.md)；[N043 迁移结果](../nodes/N043-history-network-map-migration/RESULT.md) | 后继窗口按任务文件执行；本轮 N043 迁移已完成，任务文件含构造窗口消费记录 |
| 2026-12-26 N043 审计归档与 N044 后继裁决 | [审计归档与 N044 候选工作包](20261226-n043-audit-and-n044-next-step.md)，源 HEAD 为 9c004604076d8122af6b15f67f3adc3cf1ac5800 | [N043 结果](../nodes/N043-history-network-map-migration/RESULT.md)；[N043 复核](../nodes/N043-history-network-map-migration/REVIEW.md) | 记录构造窗口对 N043 的独立静态审计、未复跑边界、遗留问题及 N044 候选任务；不代表 N044 已预注册或执行 |
| N024–N026 独立接续审查 | [任务说明](N024-N026-independent-consumption.md)，原任务登记 `2615a0f8eabdcd4edafb9a56d5812eca32a96327` | [执行窗口结果](N024-N026-independent-consumption-result.md)；[构造窗口消费复核与后继工作包](N024-N026-constructor-consumption-review-and-N027.md)，提交 `56b52638f694c972df53c6b00ac20d2925cff178` | 跨窗口读取/直接写回已发生；执行窗口披露曾参与 N024–N026；基线漂移、PROJECT_MAP 缺项保留待办；handoff 写回约定由 N029 协调 |
| 2026-12-26 N052 远端核验审计与 I2 后继裁决 | [审计归档](20261226-n052-audit-and-i2-next-step.md)，审计源 HEAD `886f7692bf56e8b19c0e772a04027a3126ba01b6` | [N052 结果](../nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md)；[N052 复核](../nodes/N052-return-flow-data-quality-and-i2-handoff/REVIEW.md)；[I2 执行任务](20261226-n052-i2-autonomy-validation.md) | N052 工程/治理限域 PASS；I2 任务已建立但截至审计 HEAD 尚无执行结果；归档含未复跑边界、遗留问题和后继裁决 |
| 2026-12-26 N052 I2 无前史窗口自主性验证 | [任务说明](20261226-n052-i2-autonomy-validation.md)，固定源提交 `97936504631cdbfaf5e6622b90fee01921a181dc` | 结果路径 `handoffs/20261226-n052-i2-autonomy-validation-result.md`（执行窗口写入；构造窗口消费后追加记录） | 仅 I2 新窗口执行；开放生成/选择/条件后继；不改网络/地图/历史；任务存在不等于已执行/验收 |
| 2026-12-26 N053 远端核验审计与下一步裁决 | [审计归档](20261226-n053-audit-and-next-step.md)，审计源 HEAD `80d1c0579f93dc3cdcba864f9807def4655e985c` | [N053 设计](../nodes/N053-i2-revised-experiment-design/I2_DESIGN.md)；[N053 结果](../nodes/N053-i2-revised-experiment-design/RESULT.md)；[N053 复核](../nodes/N053-i2-revised-experiment-design/REVIEW.md) | N053 工程/治理 PARTIAL；设计已修订但未复核修订版；I2 未执行；归档记录证据边界、未解决项与后继裁决 |
| 2026-12-26 N054 远端核验审计与下一步裁决 | [审计归档](20261226-n054-audit-and-next-step.md)，审计源 HEAD `e7c7f4d9020e1067f91a9bef4bc3dcdf6da9d486` | [N054 预注册](../nodes/N054-n053-revised-design-verification/PREREGISTRATION.md)；[N054 验证](../nodes/N054-n053-revised-design-verification/VERIFICATION.md)；[N054 结果](../nodes/N054-n053-revised-design-verification/RESULT.md)；[N054 复核](../nodes/N054-n053-revised-design-verification/REVIEW.md) | N054 工程/治理限域 PASS；N053 仍 PARTIAL，I2 未执行；归档记录输入方向性混杂、I2 前置阻塞与下一步实现工作包 |
| 2026-12-26 N055 远端核验审计与下一步裁决 | [审计归档](20261226-n055-audit-and-next-step.md)，审计源 HEAD `2c522f11d153b4aac36347998f01761004699ee9` | [N055 预注册](../nodes/N055-i2-preparation-package/PREREGISTRATION.md)；[准备包结果](../nodes/N055-i2-preparation-package/RESULT.md)；[独立复核](../nodes/N055-i2-preparation-package/REVIEW.md)；[复核后修订](../nodes/N055-i2-preparation-package/REVISION.md) | N055 工程/治理 PARTIAL；V2 仍有可见目标相关语义线索，修订版未再独立复核；I2 未执行；归档记录残余阻塞与后继裁决 |
| 2026-12-26 N056–N057 远端核验审计与下一步裁决 | [审计归档](20261226-n056-n057-audit-and-next-step.md)，审计源 HEAD `8000871eb5518daf37e14d7a55d09ce44a03f9cf` | [N056 结果](../nodes/N056-i2-package-revision/RESULT.md)；[N056 复核](../nodes/N056-i2-package-revision/REVIEW.md)；[N057 结果](../nodes/N057-n051-n056-network-capability-migration/RESULT.md)；[N057 复核](../nodes/N057-n051-n056-network-capability-migration/REVIEW.md)；[审计提交](https://github.com/www51cy/scientific-evolution/commit/aee4013de920856d7b77df2e85c1472b52cd8da8) | N056/N057 修订均未获第二轮独立复核，工程/治理均 PARTIAL；I2 未执行、E6b partial；N057 完成 N051–N056 网络/地图迁移与能力调用审计，但 C 线尚未启动；归档含证据边界、预注册引用残余和三线下一步裁决 |

## 窗口接力约定

1. **任务创建**：构造窗口把任务说明、固定背景提交、角色、边界、结果路径、写回目标（直接 `main` 或任务明确指定的分支/PR）和验收标准提交到 `handoffs/<task>.md`，并在本页任务目录登记链接。本页不写任务状态、验收结论或“结果待写入”断言。
2. **任务读取**：被指派的窗口读取同一远端仓库本页及任务文件；读取即可看到任务，不要求系统自动派发。
3. **结果回写**：执行窗口按任务文件指定的写回目标，把结果提交到指定结果路径，记录实际读取的任务提交、执行提交、依据、证据、裁定、未完成项与下一步；不得覆盖源任务、他人结果或历史记录。执行窗口**不修改本页或任务文件**；结果文件存在不等于验收通过。
4. **构造窗口消费**：构造窗口 fetch 结果后核对固定 SHA，在**同一个消费提交**中向任务文件末尾追加 `## 消费记录（仅构造窗口追加）`，记录结果提交 SHA、实际读取/复算范围、验收裁定、证据、下一步；可在本页补结果链接。验收与消费记录只存在于该追加段或固定节点/结果中，不再有独立中央状态列。
5. **事实区分**：“任务已写入/可读取”不等于“另一窗口已实际读取、执行或直接写回”；“结果文件已形成”不等于“构造窗口已验收”；“结果已读取/验收”不等于“已跨问题复用”。只有后继窗口实际消费并在不同问题中复用且有结果，才可将方法资产标为 `REUSED`。
6. **触发边界**：仍由人工/委方或科研经理触发窗口；无自动 consumer/trigger。本页与 `HANDOFF.md` 的任务写回目标以具体任务文件为准，不再保留彼此冲突的全局默认分支约定。
