# Project Map：科学演化系统自身的演化关系图

> **对象契约**：类型=科学演化关系图（派生视图）；初衷=记录根项目自身如何提出问题、产生证据/反证、修正定义与规则并形成后继，避免把机制演化记录成工单或误判为空；职责=记录根科学问题、科学主线 L001、分支 L002–L007、节点归属、E/D/I/N 关系与 GAP/UNKNOWN；边界=不是权威来源、不是运行授权、不是许可/状态机，不替代 `nodes/` 固定证据与 `GOVERNANCE.md`；与固定提交/节点记录冲突时以后者为准。

## 1. 根与科学问题

- **根目的**（[CHARTER.md](CHARTER.md)）：从空白开始，建设一个能够**自主、持续**实现科学演化的系统；每个新开始有可核验出处，且系统须依据自身结果/约束/证据/缺口生成并选择至少部分后继。
- **根科学问题**：**科学演化系统如何实现自主、持续的科学演化？**
  该问题不是等子项目出现才开始：本仓库对“科学演化”的定义、判据、治理、证据规则、协作、基线与关系图的提出—检验—反驳—修订，就是科学演化系统自身的科学演化。
- **当前主动科学主线**：`L001` — 科学演化系统自身机制/规则/证据/基线的持续演化（`active`）。
- **当前基线**：见 [BASELINE.md](BASELINE.md)（基线版本与升级状态以 `BASELINE.md` 当前记录为准；历史版本保留）。

## 2. 科学主线与分支

N001–N018 为首次追溯节点；N019–N026、N029–N050 由 N030/N031/N036/N043/N048/N051 依据节点预注册/结果补登记与修正（N043 补 N036–N042 节点行与 L007 的 N019 引用，N048 补 N043–N047，N051 补 N048–N050，N057 补 N051–N056；旧记录不改写）。每条线记录最小字段：`line_id / line_type / parent_line / question / origin_ref / status / node_refs / current_state / transition_ref`。

| line_id | 类型 | 父线 | 承载问题 | `origin_ref`（来源） | 状态 | 节点 | 当前状态 | `transition_ref`（转换/结果） |
|---|---|---|---|---|---|---|---|---|
| `L001` | mainline | 根科学问题 | 科学演化系统自身机制/规则/证据/基线如何持续演化 | `CHARTER.md` 元目标与根科学问题；`nodes/N001-define-scientific-evolution/PREREGISTRATION.md`、`nodes/N002-governance/PREREGISTRATION.md`、`nodes/N003-structure/PREREGISTRATION.md` | `active` | N001, N002, N003, N023, N025, N026, N029, N030, N031, N032, N033, N034, N035, N036, N037, N038, N039, N040, N041, N042, N043, N044, N045, N046, N047, N048, N049, N050, N051, N052, N053, N054, N055, N056, N058, N060, N062 | 定义 E1–E6、治理、结构职责已建立；N023 建立 science 资产层/方法继承；N025/N029 依固定结果自述归主线；N026 PR001 `REFUTED`；N030 PARTIAL→N031 基线 v6；N032 完整性审计（PARTIAL）；N033 设计提案；N034 合成因果闭环 `SUPPORTED`；N035 思维自修订原型 `SUPPORTED`；N036 一致性合并/基线 v7；N037/N038/N039 限域 `SUPPORTED`；N040 科研推演网络种子；N041 网络修正/反事实 `INCONCLUSIVE`；N042 历史重建审计（限定 PASS）；N043 迁入 N036–N042 活动；N044 消费验证/缺口审计（工程 PARTIAL，I1 消费限域）；N045 状态语义最小实施；N046 N009 迁移/非法状态测试；N047 迁入 18 个剩余历史活动；N048 迁入 N043–N047；N049 I1 E6b 开放/消融试验（PARTIAL/INCONCLUSIVE）；N050 严格复制（PASS/SUPPORTED 限 I1，E6b 仍 partial）；N051 迁入 N048–N050/地图覆盖（PASS 限域）；N052 成果回流/数据质量/I2 handoff 任务（PASS 限域，未执行 I2）；N053 I2 设计修订（PARTIAL，复核后修订未再复核）；N054 N053 修订版设计文档层面独立验证（PASS 限域，不改 N053 PARTIAL）；N055 I2 准备包（PARTIAL，复核后修订未再复核）；N056 准备包修订/V2 语义边界/源 SHA fail-closed（PARTIAL，复核后修订未再复核）；N058 C 线给定条件下受控研究（工程 PARTIAL/科学 REFUTED：复合假设否证、R9 局部支持、D7 未解决；非真实领域）；N060 Q_GAP04 第二轮受控研究（工程 PARTIAL/科学 SUPPORTED_LIMITED 限固定 6 快照/11 注入/候选规则；D7 未解决；规则未采纳、GAP-04 未关闭；非真实领域）；N062 Q_GAP04 第三轮受控研究（工程 PARTIAL/科学 SUPPORTED_LIMITED 限固定 8 快照/16 注入/候选规则；R7 仅窄矛盾、R9_STRONG 仍启发式、D7 一般语义未解决；规则未采纳、GAP-04 未关闭；非真实领域）；主线继续 active | 奠基节点 `N001/N002/N003 RESULT.md`；`N023/N025/N026/N029/N030/N031/N032/N033/N034/N035/N036/N037/N038/N039/N040/N041/N042/N043/N044/N045/N046/N047/N048/N049/N050/N051/N052/N053/N054/N055/N056/N058/N060/N062 RESULT.md` 与各自 REVIEW；当前 active，无归档主线；分支返回按 L002–L007 `transition_ref`；2026-12-26 科研经理三线裁决见 N057 输入归档；C 线 N058 结果与 Q_GAP04 回流见 N058/N059；N060 结果回流见 N060/N061；N062 结果回流见 N062/N063 |
| `L002` | branch | L001 | 出处与自主性：如何区分并同时保留“可核验出处”和“系统自主生成/选择后继” | `nodes/N004-provenance-revision/PREREGISTRATION.md`（委方纠正，REPORTED/记录）；`nodes/N016-autonomy-e6/PREREGISTRATION.md`（目标偏差独立裁定） | `returned` | N004, N005, N006, N016, N017 | N004/N005 失败并停止；N006 PASS 返回出处规则；N016 失败、N017 PASS 恢复自主+出处双维度并更新基线 v2 | `N006 RESULT.md`、`N017 RESULT.md` 结果返回 L001；`N016 REVIEW.md`/`N017 REVIEW.md` 复核记录；旧线/失败记录保留 |
| `L003` | branch | L001 | 证据与版本完整性：如何强制固定 commit + SHA-256、防止模板遗漏 | `nodes/N007-hash-evidence-binding/PREREGISTRATION.md`（委方指出的固定版本/哈希要求） | `returned` | N007, N008 | N007 核心规则通过但模板缺口 PARTIAL 停止；N008 PASS 修复模板，规则返回主线 | `N007 RESULT.md`、`N008 RESULT.md` 与 `N007/N008 REVIEW.md`；旧失败记录保留 |
| `L004` | branch | L001 | 拒绝性判断与修订开放性：如何避免用“当前无证据/现行规则”冻结改变 | `nodes/N009-revision-openness/PREREGISTRATION.md`（实际错误与 N009 复核） | `returned` | N009 | N009 PASS，加入暂定判断、拒绝性结论可推翻规则，返回主线 | `N009 RESULT.md`/`REVIEW.md`；规则并入 `GOVERNANCE.md` §6.4、`AGENTS.md`、模板 §11 |
| `L005` | branch | L001 | 是否吸收上游 §58 五问：差异、失败审计与决策规则 | `nodes/N010-five-question-evaluation/PREREGISTRATION.md`（上游 `/root/chatgpt_asm/AGENTS.md` §58，REPORTED；N009 后评估需求） | `stopped` | N010, N011 | N010 PARTIAL 停止；N011 PASS 修复精度，科学/经验裁定 `INCONCLUSIVE`；暂不直接吸收，保留复评条件 | `N010 RESULT.md`、`N011 RESULT.md`、`N011 EVALUATION-FIXED.md`；停止不等于永久关闭，复评触发见修正版 §5 |
| `L006` | branch | L001 | 远端多窗口协作、默认只读与文档检查器能力边界 | `nodes/N012-multi-window-collaboration/PREREGISTRATION.md`（上游多窗口经验 + 当前缺口）；`nodes/N024-handoff-relay-closure/PREREGISTRATION.md` | `returned` | N012, N013, N015, N024 | N012 PASS 多窗口入口；N013 PASS 角色默认只读与检查器；N015 PASS 首经验周期测得检查器检出边界；N024 PASS（限定范围）handoff 闭环，结果返回主线 | `N012/N013/N015/N024 RESULT.md` 与复核记录；N013 fail-open/D6–D9 漏检保留 GAP-04；多窗口经验未宣称 REUSED |
| `L007` | branch | L001 | 参照基线版本、可升级/回退与科学演化关系图 | `nodes/N014-baseline-v1/PREREGISTRATION.md`（基线/升级裁决）；`nodes/N018-map-lines/PREREGISTRATION.md`（用户指出节点与主线/支线不契合、需要 map）；`nodes/N019-map-actual-evolution/PREREGISTRATION.md`、`nodes/N020-map-evidence-fix/PREREGISTRATION.md`、`nodes/N021-entry-fix/PREREGISTRATION.md`、`nodes/N022-state-cleanup/PREREGISTRATION.md` | `returned` | N014, N018, N019, N020, N021, N022 | N014 PASS 基线 v1→N017 v2；N018 PASS 关系图/线规则并建立 v3；N019 修正“系统自身演化也是科学对象”；N019/N020/N021 为 PARTIAL 停止记录；N022 PASS 统一入口表述并建立基线 v4 | `N014/N018/N019/N020/N021/N022 RESULT.md` 与各自 REVIEW；`BASELINE.md` 升级记录；旧失败记录保留 |

> 线归属最初是对 N001–N018 记录的**首次追溯派生**；N019–N026、N029–N050 的归属由 N030/N031/N036/N043/N048/N051 依据其预注册/结果补登记与修正，N051–N056 由 N057 依据固定结果补登记，N058 由 N059 依据固定结果补登记，N060 由 N061 依据固定结果补登记，N062 由 N063 依据固定结果补登记；旧节点原始记录未改。N043 补 N036–N042，N048 补 N043–N047，N051 补 N048–N050，N057 补 N051–N056，N059 补 N058 研究节点与下一轮问题 Q_GAP04，N061 补 N060 研究节点与 Q_GAP04<->N060 关系，N063 补 N062 研究节点与 Q_GAP04<->N062 关系；网络已覆盖 N001–N056 历史活动/过程 + N058/N060/N062 C 线研究节点（部分以结果/过程节点表示；N057 迁移/审计节点未入图/网）。若未来证据显示某归属或关系不成立，按 `GOVERNANCE.md` §6.2/§6.3 修订并保留旧图。`L005` 为 `stopped`，不代表问题永久关闭；复评触发条件见 `nodes/N011-five-question-evaluation-fix/EVALUATION-FIXED.md`。

## 3. 关系类型与已登记关系

科研关系区分四类（来自上游经验；本项目只登记有节点/文档来源的关系）：

- **E 展开**：父问题/目标逻辑上产生子问题或定义任务；
- **D 裁决**：结果、缺口或反证明确驱动下一行动/修订；
- **I 继承**：前序结论、定义、规则、证据或基线实际进入后继产物；
- **N 自然历程**：仅在同一冻结规则/连续自然演化内成立；当前该项目尚无此类型证据，故不登记 N 边。

| 关系 | 类型 | 内容 | 来源/证据 |
|---|---|---|---|
| 根科学问题 → N001 | E | 从“科学演化系统如何实现”展开到“什么是科学演化（E1–E6）” | `nodes/N001-define-scientific-evolution/PREREGISTRATION.md`；`DEFINITION.md` |
| N001 → N002 | I/E | 定义 E1–E6 成为治理规则输入 | `nodes/N002-governance/PREREGISTRATION.md`；`GOVERNANCE.md` |
| N001 + N002 → N003 | I/E | 定义与治理推出目录/子项目职责与证据引用 | `nodes/N003-structure/PREREGISTRATION.md`；`STRUCTURE.md` |
| N004 → N005 → N006 | D/I | N004 复核 PARTIAL 推动 N005；N005 PARTIAL 推动 N006；N006 PASS 修订定义并返回主线 | `N004/N005/N006 REVIEW/RESULT.md` |
| N007 → N008 | D/I | N007 模板缺口停止，N008 修复并返回 hash 规则 | `N007/N008 REVIEW/RESULT.md` |
| N009 | D/I（外部错误触发） | 拒绝性判断缺少否证条件导致修正，加入可推翻规则并返回主线 | `nodes/N009-revision-openness/PREREGISTRATION.md`；`RESULT.md` |
| N010 → N011 | D/I | N010 证据/引用精度 PARTIAL 推动 N011 修复；`INCONCLUSIVE` 保留 | `N010/N011 REVIEW/RESULT.md` |
| N012 → N013 | D/I | N012 复核缺角色默认只读规则 + 审计发现漂移 → N013 检查器与默认规则 | `nodes/N013-root-docs-check/PREREGISTRATION.md`；`N012 REVIEW.md` |
| N013 → N015 | D/I | N013 检查器 fail-open/覆盖边界推动固定快照九类缺陷试验 | `nodes/N015-first-empirical-cycle/PREREGISTRATION.md`；`EXPERIMENT.md` |
| N016 → N017 | D/I | N016 入口不一致 PARTIAL 推动 N017 修复；N017 PASS 恢复自主+出处双维度并建立基线 v2 | `N016/N017 REVIEW/RESULT.md` |
| N019 → N020 → N021 → N022 | D/I | N020/N021 修复尝试 PARTIAL 停止，N022 PASS 统一入口表述并建立基线 v4 | `N020/N021/N022 RESULT.md`；`N022 PREREGISTRATION.md` |
| N024 → N025 | D/I | N024 独立复核/结果指出 STRUCTURE 未定义 `handoffs/`，N025 预注册与结果补职责 | `N025 PREREGISTRATION.md`；`N024/N025 RESULT.md` |
| N024 handoff 索引 + N027 handoff 索引滞后 → N029 | D/I | N024 建立 handoff 索引，N027 结果出现后索引仍写 `OPEN/待写入` 暴露重复状态缺陷；N029 改为纯导航 + 构造窗口追加消费记录（N027 为 handoff 任务，不是节点） | `N029 PREREGISTRATION.md` §1；`N029 RESULT.md`；`handoffs/N027-constructor-consumption-review.md` |
| N025 → N026 | D/I（部分） | N025 结果给出回到 GAP-02/GAP-01 的下一步方向；N026 主要出处为 PR001 固定结果，不把 N025 写成单一原因 | `N026 PREREGISTRATION.md` §1；`N025 RESULT.md` §6/§8；PR001 固定引用 |
| N030 → N031 | D/I | N030 复核 PARTIAL 阻断（N025/N029 线归属错误），N031 修正并建立基线 v6 | `N030 REVIEW.md`；`N031 PREREGISTRATION.md`；`N031 RESULT.md` |
| N030/N031 → N032 | D/I | N032 审计针对 N030/N031 遗留的地图归因/节点覆盖与入口一致性缺口 | `N032 PREREGISTRATION.md`；`N032 RESULT.md` §2/§3 |
| N032 → N033 | D/I | N032 审计下一步与 N028 复核缺口引出 N033 运行与自演化设计提案 | `N033 PREREGISTRATION.md` §1；`N032 RESULT.md` §6/§7 |
| N033 → N034 | D/I | N033 的 E1–E6 核验矩阵/因果干预要求引出 N034 受控闭环对照实验 | `N034 PREREGISTRATION.md` §1；`N033 DESIGN.md` §5/§9 |
| N034 → N035 | D/I | N034 的受控闭环结果与“科学演化是思维过程”澄清引出 N035 反例/反思/自修订原型 | `N035 PREREGISTRATION.md` §1；`N034 RESULT.md` §7 |
| N018 → N019 | D 纠正 | N018 地图把系统自身历史标 `non_science_history`；委方纠正后 N019 修正为科学演化对象 | `N019 PREREGISTRATION.md` §1；`N018/N019 RESULT.md` |
| N032/审计 → N036 | D/I | N032 审计下一步与远端审计 D1–D4 引出 N036 合并修复、N033 九项修订裁决与基线 v7 | `N036 PREREGISTRATION.md` §1；`N032/N036 RESULT.md`；`handoffs/AUDIT-20261225-a21c2f1.md` |
| N033 → N036 | I/D | N036 消费 N033 REVIEW 九项修订并作裁决；未采纳 N033 设计为权威 | `N036 PREREGISTRATION.md`；`N036 RESULT.md`；`N033 REVIEW.md` |
| N036 → N037 | D/I | N036 下一步：停止纯治理、推进多候选问题/表示/方法选择；委方“思维过程”要求并行输入 | `N037 PREREGISTRATION.md` §1；`N036 RESULT.md` §7 |
| N037 → N038 | D/I | N037 审计指出变化固定第 5 次/边际 EIG 耦合；N038 做未知变化时点/全联合 EIG | `N038 PREREGISTRATION.md` §1；`N037 RESULT.md` |
| N038 → N039 | D/I | N038 审计建议停止同构玩具、拆分 A/B、优先 PR001 固定阴性证据 | `N039 PREREGISTRATION.md` §1；`N038 RESULT.md`；`handoffs/AUDIT-20261225-8b06ae2.md` |
| N039/审计 + 委方网络定义 → N040 | D（外部主导候选） | N039 审计建议停止 PR001 微调并拆 A/B；委方科研推演网络定义为并行决定性新出处 | `N040 PREREGISTRATION.md` §1；`N039 RESULT.md` |
| N040 → N041 | D/I | N040 结果下一步：修正网络、AI 使用与上下文反事实 | `N041 PREREGISTRATION.md` §1；`N040 RESULT.md` §7 |
| N041 + 远端交接 → N042 | D/I | N041 PARTIAL/INCONCLUSIVE 与远端归档任务交接历史重建审计；委方触发执行 | `N042 PREREGISTRATION.md` §1；`handoffs/20261226-network-history-reconstruction.md` |
| N042 → N043 | D/I | N043 执行 N042 RESULT/CURRENT_POSITION 候选 A：迁入 N036–N042 历史；委方触发执行 | `N043 PREREGISTRATION.md` §1；`N042 RESULT.md` §9 |
| N043 → N044 | D/I | N044 由 N043 审计归档与 N044 handoff 引出独立上下文消费验证/剩余缺口审计 | `N044 PREREGISTRATION.md` §1；`handoffs/20261226-n043-audit-and-n044-next-step.md` |
| N044 → N045 | D/I | N045 执行 N044 RESULT/REVIEW：核验 3 项阻塞修正并实施状态语义 | `N045 PREREGISTRATION.md` §1；`N044 RESULT.md` §9；`N044 REVIEW.md` |
| N045 → N046 | D/I | N046 执行 N045 RESULT/REVIEW 下一步：补 N009 缺口与非法状态字段测试 | `N046 PREREGISTRATION.md` §1；`N045 RESULT.md` §9；`N045 REVIEW.md` |
| N046 → N047 | D/I | N047 执行 N046 RESULT/REVIEW 下一步：迁入 18 个剩余历史活动 | `N047 PREREGISTRATION.md` §1；`N046 RESULT.md` §9；`N046 REVIEW.md` |
| N047 → N048 | D/I | N048 执行 N047 下一步：迁入 N043–N047 并同步地图覆盖 | `N048 PREREGISTRATION.md` §1；`N047 RESULT.md` §8 |
| N048 → N049 | D/I | N049 执行 N048/N044 建议：I1 开放候选生成/PR001 消融试验 | `N049 PREREGISTRATION.md` §1；`N048 RESULT.md` §8；`N044 CONSUMPTION_TEST.md` §4.2 |
| N049 → N050 | D/I | N050 修正 N049 两个方法缺陷并严格复制 4 会话试验 | `N050 PREREGISTRATION.md` §1；`N049 RESULT.md` §8–9；`N049 REVIEW.md` |
| N049/N050 → Q_E6B | I（限域试验） | N049/N050 I1 会话用于检验 E6b 开放生成/消融；E6b 仍 `partial`，不构成 met/I2 | `N049/N050 RESULT.md` §3/§6；`N050 REVIEW.md` |
| N050 → N051 | D/I | N051 执行 N050 下一步：N048–N050 活动迁入网络与 PROJECT_MAP 覆盖 | `N051 PREREGISTRATION.md` §1；`N050 RESULT.md` §9；`science/network/network.json` |
| N051 → N052 | D/I | N052 在 N051 后按远端审计下一步做 GAP-02 回流/数据质量清理与 I2 handoff 任务（未执行 I2） | `N052 PREREGISTRATION.md` §1；`N051 RESULT.md` §8；`N052 RESULT.md` §1–2 |
| N052 → N053 | D/I | N053 在 N052 后按 I2 后继裁决修订无前史 I2 设计（设计不执行） | `N053 PREREGISTRATION.md` §1；`N052 RESULT.md` §8；`handoffs/20261226-n052-audit-and-i2-next-step.md` |
| N053 → N054 | D/I | N054 独立验证 N053 修订版设计文档（不改 N053 PARTIAL） | `N054 PREREGISTRATION.md` §1；`N053 REVISION.md`；`handoffs/20261226-n053-audit-and-next-step.md` |
| N054 → N055 | D/I | N055 执行 N054 审计 §7：I2 验证准备包实现（不执行 I2） | `N055 PREREGISTRATION.md` §1；`N054 RESULT.md`；`handoffs/20261226-n054-audit-and-next-step.md` |
| N055 → N056 | D/I | N056 执行 N055 审计 §7：准备包 V2 语义边界、源 SHA fail-closed 与修订（不执行 I2） | `N056 PREREGISTRATION.md` §1；`N055 RESULT.md`；`handoffs/20261226-n055-audit-and-next-step.md` |
| N015 → N058 | I/D | N015 固定快照 D6–D9 漏检/未测误报率构成 N058 研究缺口；2026-12-26 N058 审计 §8.2 触发 C 线给定条件研究 | `N058 PREREGISTRATION.md` §1；`N015 EXPERIMENT.md` §4；`handoffs/20261226-n058-audit-and-next-step.md` |
| N058 → Q_GAP04 | I/D | N058 复合假设 REFUTED（R9 局部支持/H1/H3 否证）导出下一轮问题：R9 扩展评估/D8 形态/R6 版本感知/D7 语义；未执行 | `N058 RESULT.md` §4/§10；`N058 EXPERIMENT.md` §4 |
| Q_GAP04 → N060 | D/I | N060 按 Q_GAP04 与 N059 复核审计 §下一步 2 执行第二轮受控研究（扩展 6 快照/11 注入/干净对照）；不表示 Q_GAP04 已解决 | `N060 PREREGISTRATION.md` §1；`handoffs/20261226-n059-review-audit-and-next-step.md` §下一步 2 |
| N060 → Q_GAP04 | I/D | N060 限域结果部分回应 Q_GAP04（R6/R8/R9 形态在固定快照可区分；D7 未解决）；Q_GAP04 保持 open_partial、GAP-04 未关闭 | `N060 RESULT.md` §2/§6；`N060 EXPERIMENT.md` §3–4 |
| Q_GAP04 → N062 | D/I | N062 按 Q_GAP04 与 N061 审计 §6.2 执行第三轮机制边界研究（8 快照/16 注入）；不表示 Q_GAP04 已解决 | `N062 PREREGISTRATION.md` §1；`handoffs/20261226-n061-audit-and-next-step.md` §6.2 |
| N062 → Q_GAP04 | I/D | N062 限域结果部分回应 Q_GAP04（R6_PARSE/R7_CLAIM/R8/R9_STRONG/子模块边界在固定快照可区分；D7 一般语义未解决）；Q_GAP04 保持 open_partial、GAP-04 未关闭 | `N062 RESULT.md` §2/§4；`N062 EXPERIMENT.md` §3–4 |
| N015/N026/N034/N035/N037/N038/N039 → N040 | I（能力/原型进入清单） | N040 将检查器/固定数据分析/原型脚本登记能力节点并实际探针运行；不等于科学能力 | `N040 PREREGISTRATION.md` §2；`N040 RESULT.md`；`science/network/network.json` |
| 分支返回 L001 | I | L002–L007 通过/停止结果进入主线规则、判据、基线或复评条件 | 各节点 `RESULT.md`；`BASELINE.md` 升级记录 |

**未知/未证实关系**：不登记为实线；保留为 `GAP/UNKNOWN`，不补造边、权重或完整因果图。

## 3.1 节点归属与证据表

| 节点 | 线 | 预注册 | 结果 | 裁定/结果摘要 |
|---|---|---|---|---|
| N001 | L001 | [`nodes/N001-define-scientific-evolution/PREREGISTRATION.md`](nodes/N001-define-scientific-evolution/PREREGISTRATION.md) | [`nodes/N001-define-scientific-evolution/RESULT.md`](nodes/N001-define-scientific-evolution/RESULT.md) | PASS；定义科学演化 |
| N002 | L001 | [`nodes/N002-governance/PREREGISTRATION.md`](nodes/N002-governance/PREREGISTRATION.md) | [`nodes/N002-governance/RESULT.md`](nodes/N002-governance/RESULT.md) | PASS；从定义推出治理 |
| N003 | L001 | [`nodes/N003-structure/PREREGISTRATION.md`](nodes/N003-structure/PREREGISTRATION.md) | [`nodes/N003-structure/RESULT.md`](nodes/N003-structure/RESULT.md) | PASS；结构职责 |
| N004 | L002 | [`nodes/N004-provenance-revision/PREREGISTRATION.md`](nodes/N004-provenance-revision/PREREGISTRATION.md) | [`nodes/N004-provenance-revision/RESULT.md`](nodes/N004-provenance-revision/RESULT.md) | PARTIAL 停止；出处/自主性修订首轮 |
| N005 | L002 | [`nodes/N005-provenance-fix/PREREGISTRATION.md`](nodes/N005-provenance-fix/PREREGISTRATION.md) | [`nodes/N005-provenance-fix/RESULT.md`](nodes/N005-provenance-fix/RESULT.md) | PARTIAL 停止；修复未彻底 |
| N006 | L002 | [`nodes/N006-provenance-completion/PREREGISTRATION.md`](nodes/N006-provenance-completion/PREREGISTRATION.md) | [`nodes/N006-provenance-completion/RESULT.md`](nodes/N006-provenance-completion/RESULT.md) | PASS；完成 E4/E6/盲评/勘误修复 |
| N007 | L003 | [`nodes/N007-hash-evidence-binding/PREREGISTRATION.md`](nodes/N007-hash-evidence-binding/PREREGISTRATION.md) | [`nodes/N007-hash-evidence-binding/RESULT.md`](nodes/N007-hash-evidence-binding/RESULT.md) | PARTIAL 停止；规则通过但模板缺口 |
| N008 | L003 | [`nodes/N008-hash-template-fix/PREREGISTRATION.md`](nodes/N008-hash-template-fix/PREREGISTRATION.md) | [`nodes/N008-hash-template-fix/RESULT.md`](nodes/N008-hash-template-fix/RESULT.md) | PASS；模板哈希证据字段 |
| N009 | L004 | [`nodes/N009-revision-openness/PREREGISTRATION.md`](nodes/N009-revision-openness/PREREGISTRATION.md) | [`nodes/N009-revision-openness/RESULT.md`](nodes/N009-revision-openness/RESULT.md) | PASS；暂定判断/拒绝性结论 |
| N010 | L005 | [`nodes/N010-five-question-evaluation/PREREGISTRATION.md`](nodes/N010-five-question-evaluation/PREREGISTRATION.md) | [`nodes/N010-five-question-evaluation/RESULT.md`](nodes/N010-five-question-evaluation/RESULT.md) | PARTIAL 停止；§58 INCONCLUSIVE |
| N011 | L005 | [`nodes/N011-five-question-evaluation-fix/PREREGISTRATION.md`](nodes/N011-five-question-evaluation-fix/PREREGISTRATION.md) | [`nodes/N011-five-question-evaluation-fix/RESULT.md`](nodes/N011-five-question-evaluation-fix/RESULT.md) | PASS；精度修复，INCONCLUSIVE |
| N012 | L006 | [`nodes/N012-multi-window-collaboration/PREREGISTRATION.md`](nodes/N012-multi-window-collaboration/PREREGISTRATION.md) | [`nodes/N012-multi-window-collaboration/RESULT.md`](nodes/N012-multi-window-collaboration/RESULT.md) | PASS；多窗口协作入口 |
| N013 | L006 | [`nodes/N013-root-docs-check/PREREGISTRATION.md`](nodes/N013-root-docs-check/PREREGISTRATION.md) | [`nodes/N013-root-docs-check/RESULT.md`](nodes/N013-root-docs-check/RESULT.md) | PASS；默认只读与文档检查器 |
| N014 | L007 | [`nodes/N014-baseline-v1/PREREGISTRATION.md`](nodes/N014-baseline-v1/PREREGISTRATION.md) | [`nodes/N014-baseline-v1/RESULT.md`](nodes/N014-baseline-v1/RESULT.md) | PASS；基线 v1 与升级规则 |
| N015 | L006 | [`nodes/N015-first-empirical-cycle/PREREGISTRATION.md`](nodes/N015-first-empirical-cycle/PREREGISTRATION.md) | [`nodes/N015-first-empirical-cycle/RESULT.md`](nodes/N015-first-empirical-cycle/RESULT.md) | PASS；检查器检出边界 SUPPORTED |
| N016 | L002 | [`nodes/N016-autonomy-e6/PREREGISTRATION.md`](nodes/N016-autonomy-e6/PREREGISTRATION.md) | [`nodes/N016-autonomy-e6/RESULT.md`](nodes/N016-autonomy-e6/RESULT.md) | PARTIAL 停止；入口不一致 |
| N017 | L002 | [`nodes/N017-autonomy-e6-fix/PREREGISTRATION.md`](nodes/N017-autonomy-e6-fix/PREREGISTRATION.md) | [`nodes/N017-autonomy-e6-fix/RESULT.md`](nodes/N017-autonomy-e6-fix/RESULT.md) | PASS；双维度修订与基线 v2 |
| N018 | L007 | [`nodes/N018-map-lines/PREREGISTRATION.md`](nodes/N018-map-lines/PREREGISTRATION.md) | [`nodes/N018-map-lines/RESULT.md`](nodes/N018-map-lines/RESULT.md) | PASS；关系图与线规则、基线 v3 |
| N019 | L007 | [`nodes/N019-map-actual-evolution/PREREGISTRATION.md`](nodes/N019-map-actual-evolution/PREREGISTRATION.md) | [`nodes/N019-map-actual-evolution/RESULT.md`](nodes/N019-map-actual-evolution/RESULT.md) | PARTIAL 停止；地图字段/入口待修（N020 承接） |
| N020 | L007 | [`nodes/N020-map-evidence-fix/PREREGISTRATION.md`](nodes/N020-map-evidence-fix/PREREGISTRATION.md) | [`nodes/N020-map-evidence-fix/RESULT.md`](nodes/N020-map-evidence-fix/RESULT.md) | PARTIAL 停止；地图证据字段/入口状态修订未通过 |
| N021 | L007 | [`nodes/N021-entry-fix/PREREGISTRATION.md`](nodes/N021-entry-fix/PREREGISTRATION.md) | [`nodes/N021-entry-fix/RESULT.md`](nodes/N021-entry-fix/RESULT.md) | PARTIAL 停止；N020 残留入口矛盾修复未通过 |
| N022 | L007 | [`nodes/N022-state-cleanup/PREREGISTRATION.md`](nodes/N022-state-cleanup/PREREGISTRATION.md) | [`nodes/N022-state-cleanup/RESULT.md`](nodes/N022-state-cleanup/RESULT.md) | PASS；入口待复核/升级表述统一，建立基线 v4 |
| N023 | L001 | [`nodes/N023-science-collab/PREREGISTRATION.md`](nodes/N023-science-collab/PREREGISTRATION.md) | [`nodes/N023-science-collab/RESULT.md`](nodes/N023-science-collab/RESULT.md) | PASS；science 资产层、科研 CURRENT/HANDOFF 与方法继承，建立基线 v5 |
| N024 | L006 | [`nodes/N024-handoff-relay-closure/PREREGISTRATION.md`](nodes/N024-handoff-relay-closure/PREREGISTRATION.md) | [`nodes/N024-handoff-relay-closure/RESULT.md`](nodes/N024-handoff-relay-closure/RESULT.md) | PASS（限定范围）；远端 handoff 发现与回写闭环修正 |
| N025 | L001 | [`nodes/N025-handoffs-structure/PREREGISTRATION.md`](nodes/N025-handoffs-structure/PREREGISTRATION.md) | [`nodes/N025-handoffs-structure/RESULT.md`](nodes/N025-handoffs-structure/RESULT.md) | PASS（限定范围）；STRUCTURE.md 定义 `handoffs/` 职责 |
| N026 | L001 | [`nodes/N026-pr001-successor-cycle/PREREGISTRATION.md`](nodes/N026-pr001-successor-cycle/PREREGISTRATION.md) | [`nodes/N026-pr001-successor-cycle/RESULT.md`](nodes/N026-pr001-successor-cycle/RESULT.md) | 工程/治理 PASS（限定范围）；科学/经验 `REFUTED`；PR001 受控后继经验周期 |
| N029 | L001 | [`nodes/N029-handoff-state-protocol/PREREGISTRATION.md`](nodes/N029-handoff-state-protocol/PREREGISTRATION.md) | [`nodes/N029-handoff-state-protocol/RESULT.md`](nodes/N029-handoff-state-protocol/RESULT.md) | PASS（限定范围）；handoff 纯导航 + 构造窗口追加消费记录协议 |
| N030 | L001 | [`nodes/N030-baseline-v6-map-sync/PREREGISTRATION.md`](nodes/N030-baseline-v6-map-sync/PREREGISTRATION.md) | [`nodes/N030-baseline-v6-map-sync/RESULT.md`](nodes/N030-baseline-v6-map-sync/RESULT.md) | PARTIAL 停止；地图补登记/基线 v6 尝试因线归属冲突被复核阻断 |
| N031 | L001 | [`nodes/N031-baseline-v6-map-fix/PREREGISTRATION.md`](nodes/N031-baseline-v6-map-fix/PREREGISTRATION.md) | [`nodes/N031-baseline-v6-map-fix/RESULT.md`](nodes/N031-baseline-v6-map-fix/RESULT.md) | PASS（限定范围）；修正 N025/N029 归属并建立基线 v6 |
| N032 | L001 | [`nodes/N032-repository-integrity-audit/PREREGISTRATION.md`](nodes/N032-repository-integrity-audit/PREREGISTRATION.md) | [`nodes/N032-repository-integrity-audit/RESULT.md`](nodes/N032-repository-integrity-audit/RESULT.md) | PARTIAL（限定范围）；全项目完整性审计与派生入口修复；未运行本地检查器/单测 |
| N033 | L001 | [`nodes/N033-scientific-evolution-design/PREREGISTRATION.md`](nodes/N033-scientific-evolution-design/PREREGISTRATION.md) | [`nodes/N033-scientific-evolution-design/RESULT.md`](nodes/N033-scientific-evolution-design/RESULT.md) | PASS（限定范围，提案）；运行与自演化详细设计，未采纳 |
| N034 | L001 | [`nodes/N034-causal-loop-experiment/PREREGISTRATION.md`](nodes/N034-causal-loop-experiment/PREREGISTRATION.md) | [`nodes/N034-causal-loop-experiment/RESULT.md`](nodes/N034-causal-loop-experiment/RESULT.md) | 工程/治理 PASS（限定范围）；科学/经验 `SUPPORTED`（仅合成任务）；最小因果闭环对照 |
| N035 | L001 | [`nodes/N035-thinking-evolution-prototype/PREREGISTRATION.md`](nodes/N035-thinking-evolution-prototype/PREREGISTRATION.md) | [`nodes/N035-thinking-evolution-prototype/RESULT.md`](nodes/N035-thinking-evolution-prototype/RESULT.md) | 工程/治理 PASS（限定范围）；科学/经验 `SUPPORTED`（仅受控原型）；从空白思维/自修订原型 |
| N036 | L001 | [`nodes/N036-consistency-merge/PREREGISTRATION.md`](nodes/N036-consistency-merge/PREREGISTRATION.md) | [`nodes/N036-consistency-merge/RESULT.md`](nodes/N036-consistency-merge/RESULT.md) | 工程/治理 PASS（限定）；地图/入口一致性、N033 九项裁决与基线 v7 |
| N037 | L001 | [`nodes/N037-method-question-selection/PREREGISTRATION.md`](nodes/N037-method-question-selection/PREREGISTRATION.md) | [`nodes/N037-method-question-selection/RESULT.md`](nodes/N037-method-question-selection/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 `SUPPORTED`（仅受控原型）；方法/问题选择 |
| N038 | L001 | [`nodes/N038-full-joint-change-detection/PREREGISTRATION.md`](nodes/N038-full-joint-change-detection/PREREGISTRATION.md) | [`nodes/N038-full-joint-change-detection/RESULT.md`](nodes/N038-full-joint-change-detection/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 `SUPPORTED`（仅合成任务）；全联合变化检测/EIG |
| N039 | L001 | [`nodes/N039-pr001-method-selection/PREREGISTRATION.md`](nodes/N039-pr001-method-selection/PREREGISTRATION.md) | [`nodes/N039-pr001-method-selection/RESULT.md`](nodes/N039-pr001-method-selection/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 `SUPPORTED`（仅 PR001 固定数据）；候选方法选择 |
| N040 | L001 | [`nodes/N040-research-network-core/PREREGISTRATION.md`](nodes/N040-research-network-core/PREREGISTRATION.md) | [`nodes/N040-research-network-core/RESULT.md`](nodes/N040-research-network-core/RESULT.md) | 工程/治理 PASS（限定）；科研推演网络种子、查询与能力清单；科学/经验 N/A |
| N041 | L001 | [`nodes/N041-network-use-counterfactual/PREREGISTRATION.md`](nodes/N041-network-use-counterfactual/PREREGISTRATION.md) | [`nodes/N041-network-use-counterfactual/RESULT.md`](nodes/N041-network-use-counterfactual/RESULT.md) | 工程/治理 PARTIAL（1/1 复核 PARTIAL）；科学/经验 `INCONCLUSIVE`；AI 上下文反事实负向/限域 |
| N042 | L001 | [`nodes/N042-history-reconstruction-audit/PREREGISTRATION.md`](nodes/N042-history-reconstruction-audit/PREREGISTRATION.md) | [`nodes/N042-history-reconstruction-audit/RESULT.md`](nodes/N042-history-reconstruction-audit/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 N/A；N001–N041 历史重建证据审计与迁移建议 |
| N043 | L001 | [`nodes/N043-history-network-map-migration/PREREGISTRATION.md`](nodes/N043-history-network-map-migration/PREREGISTRATION.md) | [`nodes/N043-history-network-map-migration/RESULT.md`](nodes/N043-history-network-map-migration/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 N/A；N036–N042 迁入地图/网络 |
| N044 | L001 | [`nodes/N044-history-network-consumption-validation/PREREGISTRATION.md`](nodes/N044-history-network-consumption-validation/PREREGISTRATION.md) | [`nodes/N044-history-network-consumption-validation/RESULT.md`](nodes/N044-history-network-consumption-validation/RESULT.md) | 工程/治理 PARTIAL（1/1 复核 PARTIAL）；科学/经验 N/A；消费验证/缺口审计（消费结论限 I1） |
| N045 | L001 | [`nodes/N045-status-semantics-implementation/PREREGISTRATION.md`](nodes/N045-status-semantics-implementation/PREREGISTRATION.md) | [`nodes/N045-status-semantics-implementation/RESULT.md`](nodes/N045-status-semantics-implementation/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 N/A；N044 核验与状态语义最小实施 |
| N046 | L001 | [`nodes/N046-n009-migration-and-invalid-status-tests/PREREGISTRATION.md`](nodes/N046-n009-migration-and-invalid-status-tests/PREREGISTRATION.md) | [`nodes/N046-n009-migration-and-invalid-status-tests/RESULT.md`](nodes/N046-n009-migration-and-invalid-status-tests/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 N/A；N009 迁移与非法状态测试 |
| N047 | L001 | [`nodes/N047-remaining-history-network-migration/PREREGISTRATION.md`](nodes/N047-remaining-history-network-migration/PREREGISTRATION.md) | [`nodes/N047-remaining-history-network-migration/RESULT.md`](nodes/N047-remaining-history-network-migration/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 N/A；18 个剩余历史活动迁入网络 |
| N048 | L001 | [`nodes/N048-recent-history-and-map-coverage/PREREGISTRATION.md`](nodes/N048-recent-history-and-map-coverage/PREREGISTRATION.md) | [`nodes/N048-recent-history-and-map-coverage/RESULT.md`](nodes/N048-recent-history-and-map-coverage/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 N/A；N043–N047 迁入与地图覆盖 |
| N049 | L001 | [`nodes/N049-e6b-open-generation-ablation-test/PREREGISTRATION.md`](nodes/N049-e6b-open-generation-ablation-test/PREREGISTRATION.md) | [`nodes/N049-e6b-open-generation-ablation-test/RESULT.md`](nodes/N049-e6b-open-generation-ablation-test/RESULT.md) | 工程/治理 PARTIAL（1/1 复核 PARTIAL）；科学/经验 `INCONCLUSIVE`（限 I1）；开放生成/消融 |
| N050 | L001 | [`nodes/N050-e6b-strict-open-generation-replication/PREREGISTRATION.md`](nodes/N050-e6b-strict-open-generation-replication/PREREGISTRATION.md) | [`nodes/N050-e6b-strict-open-generation-replication/RESULT.md`](nodes/N050-e6b-strict-open-generation-replication/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 `SUPPORTED`（仅 I1 预注册操作性判据；E6b 仍 partial）；严格复制 |
| N051 | L001 | [`nodes/N051-recent-n048-n050-network-map-migration/PREREGISTRATION.md`](nodes/N051-recent-n048-n050-network-map-migration/PREREGISTRATION.md) | [`nodes/N051-recent-n048-n050-network-map-migration/RESULT.md`](nodes/N051-recent-n048-n050-network-map-migration/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 N/A；N048–N050 迁入网络与地图覆盖 |
| N052 | L001 | [`nodes/N052-return-flow-data-quality-and-i2-handoff/PREREGISTRATION.md`](nodes/N052-return-flow-data-quality-and-i2-handoff/PREREGISTRATION.md) | [`nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md`](nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md) | 工程/治理 PASS（限定）；科学/经验 N/A；GAP-02 回流、网络数据质量、I2 handoff 任务（未执行 I2） |
| N053 | L001 | [`nodes/N053-i2-revised-experiment-design/PREREGISTRATION.md`](nodes/N053-i2-revised-experiment-design/PREREGISTRATION.md) | [`nodes/N053-i2-revised-experiment-design/RESULT.md`](nodes/N053-i2-revised-experiment-design/RESULT.md) | 工程/治理 PARTIAL（1/1 复核 PARTIAL，修订未再复核）；科学/经验 N/A；I2 设计修订（不执行） |
| N054 | L001 | [`nodes/N054-n053-revised-design-verification/PREREGISTRATION.md`](nodes/N054-n053-revised-design-verification/PREREGISTRATION.md) | [`nodes/N054-n053-revised-design-verification/RESULT.md`](nodes/N054-n053-revised-design-verification/RESULT.md) | 工程/治理 PASS（限定：设计文档层面；1/1 复核 PASS）；科学/经验 N/A；不改 N053 PARTIAL |
| N055 | L001 | [`nodes/N055-i2-preparation-package/PREREGISTRATION.md`](nodes/N055-i2-preparation-package/PREREGISTRATION.md) | [`nodes/N055-i2-preparation-package/RESULT.md`](nodes/N055-i2-preparation-package/RESULT.md) | 工程/治理 PARTIAL（1/1 复核 PARTIAL，修订未再复核）；科学/经验 N/A；I2 准备包（未执行 I2） |
| N056 | L001 | [`nodes/N056-i2-package-revision/PREREGISTRATION.md`](nodes/N056-i2-package-revision/PREREGISTRATION.md) | [`nodes/N056-i2-package-revision/RESULT.md`](nodes/N056-i2-package-revision/RESULT.md) | 工程/治理 PARTIAL（1/1 复核 PARTIAL，7 项发现修订未再复核）；科学/经验 N/A；V2 语义边界/源 SHA fail-closed；未执行 I2 |
| N058 | L001 | [`nodes/N058-c-line-checker-detection-study/PREREGISTRATION.md`](nodes/N058-c-line-checker-detection-study/PREREGISTRATION.md) | [`nodes/N058-c-line-checker-detection-study/RESULT.md`](nodes/N058-c-line-checker-detection-study/RESULT.md) | 工程/治理 PARTIAL（1/1 复核 PARTIAL，文档/口径发现修订未再复核）；科学/经验 `REFUTED`（复合假设否证；R9 局部支持保留；固定快照/给定条件下、非真实领域）；C 线首轮研究 |
| N060 | L001 | [`nodes/N060-q-gap04-checker-rules-study/PREREGISTRATION.md`](nodes/N060-q-gap04-checker-rules-study/PREREGISTRATION.md) | [`nodes/N060-q-gap04-checker-rules-study/RESULT.md`](nodes/N060-q-gap04-checker-rules-study/RESULT.md) | 工程/治理 PARTIAL（1/1 复核 PARTIAL，MAJOR 以复核后 baseline 补充记录、MINOR/NOTE 修订未再复核）；科学/经验 `SUPPORTED_LIMITED`（限定固定 6 快照/11 注入/候选规则；D7 未解决；规则未采纳、GAP-04 未关闭；非真实领域）；C 线第二轮 Q_GAP04 研究 |
| N062 | L001 | [`nodes/N062-q-gap04-boundaries-study/PREREGISTRATION.md`](nodes/N062-q-gap04-boundaries-study/PREREGISTRATION.md) | [`nodes/N062-q-gap04-boundaries-study/RESULT.md`](nodes/N062-q-gap04-boundaries-study/RESULT.md) | 工程/治理 PARTIAL（1/1 复核 PARTIAL，3 MINOR 文档/入口修订未再复核、2 NOTE 限制）；科学/经验 `SUPPORTED_LIMITED`（限固定 8 快照/16 注入/候选规则；R7 仅窄、R9_STRONG 仍启发式、D7 一般语义未解决；规则未采纳、GAP-04 未关闭）；C 线第三轮 Q_GAP04 研究 |

N019–N021、N030 为 PARTIAL 停止记录；N032、N041、N044、N049、N053、N055、N056 为 PARTIAL；N029 为协作协议修订；`N027`/`N028` 是 handoff 任务编号，不是本表节点；N036–N042 已由 N043 补登记，N043–N047 已由 N048 补登记，N048–N050 已由 N051 补登记，N051–N056 已由 N057 补登记，N058 已由 N059 补登记，N060 已由 N061 补登记，N062 已由 N063 补登记（N057 迁移/审计节点未入图/网）；当前状态以 `CURRENT.md`/`README.md` 与固定节点结果为准。

## 3.2 科研成果与方法资产

| 成果/资产 | 内容摘要 | 状态/证据 |
|---|---|---|
| `MW-001` 多窗口科研协作 | 共同历史、角色独立（构造/复核）、生产性验证、成果实际继承、连续推演、失败识别、科研认识与机器能力分账、跨轮方法继承 | `RECORDED`（未在本仓库 `REUSED`）；[science/MULTI_WINDOW_COLLABORATION.md](science/MULTI_WINDOW_COLLABORATION.md)；来源上游 `REPORTED` |
| 首个经验周期 N015 | 固定快照九类缺陷注入：D1–D5 检出、D6–D9 未检出；`SUPPORTED` 仅限九类/固定快照 | [EXPERIMENT.md](nodes/N015-first-empirical-cycle/EXPERIMENT.md)、[results.json](nodes/N015-first-empirical-cycle/results.json)、[RESULT.md](nodes/N015-first-empirical-cycle/RESULT.md) |
| 定义与判据 E1–E6/E6a/E6b | 必要条件/合成规则与 X1–X4 盲评；自主+出处双维目标 | [DEFINITION.md](DEFINITION.md)、[N016 CASES](nodes/N016-autonomy-e6/CASES.md)、[N016 RESULT](nodes/N016-autonomy-e6/RESULT.md)、[N017 RESULT](nodes/N017-autonomy-e6-fix/RESULT.md) |
| 受控后继经验周期 N026 | PR001 固定数据上 C 调整 OLS 检验得到 `REFUTED`；仅限固定合成数据与预注册规则 | [N026 RESULT](nodes/N026-pr001-successor-cycle/RESULT.md)、[EXPERIMENT](nodes/N026-pr001-successor-cycle/EXPERIMENT.md)、[results.json](nodes/N026-pr001-successor-cycle/results.json) |
| 证据与基线 v1–v5 | 完整 commit+SHA-256；基线版本升级/回退与历史保留；v6 由 N031 承接 N030 PARTIAL 依规则建立；v7 由 N036 后续建立 | [GOVERNANCE.md](GOVERNANCE.md) §4.1.1、[BASELINE.md](BASELINE.md)、[N014 RESULT](nodes/N014-baseline-v1/RESULT.md)、[N022 RESULT](nodes/N022-state-cleanup/RESULT.md)、[N023 RESULT](nodes/N023-science-collab/RESULT.md)、[N031 RESULT](nodes/N031-baseline-v6-map-fix/RESULT.md) |
| 根项目科研资产索引 | 科研内容/方法经验/审计入口 | [science/README.md](science/README.md) |
| 科研推演网络与历史迁移 N040–N063 | 网络种子/只读查询/能力探针；N042 审计、N043/N046/N047/N048/N051/N057 迁入历史活动、N045 状态语义、N044 消费验证、N049/N050 E6b I1 限域试验、N052 数据质量、N053–N056 I2 设计/准备包/修订（均未执行 I2）、N059 迁入 N058 与 Q_GAP04、N061 迁入 N060 与 Q_GAP04<->N060 关系、N063 迁入 N062 与 Q_GAP04<->N062 关系；网络 85 节点/115 边/8 分支（仍非完整历史，部分以结果/过程节点表示；N057 未入网） | [science/network/README.md](science/network/README.md)、[network.json](science/network/network.json)、[N040 RESULT](nodes/N040-research-network-core/RESULT.md)、[N050 RESULT](nodes/N050-e6b-strict-open-generation-replication/RESULT.md)、[N051 RESULT](nodes/N051-recent-n048-n050-network-map-migration/RESULT.md)、[N057 RESULT](nodes/N057-n051-n056-network-capability-migration/RESULT.md) |
| 能力继承审计 N051–N056（N057） | 仅记录实际调用既有工具/固定输入（CAP_CHECKER、未登记网络工具、固定源网络消费）；无新增能力、无跨问题复用；MW-001 仍 RECORDED | [CAPABILITY_INHERITANCE_N051_N056.md](nodes/N057-n051-n056-network-capability-migration/CAPABILITY_INHERITANCE_N051_N056.md)、[N057 RESULT](nodes/N057-n051-n056-network-capability-migration/RESULT.md) |
| C 线首轮受控研究 N058（给定条件下） | 固定 4 快照（S0–S3）D6/D8/D9 候选规则检出与误报评估：复合假设被否证（R8 D8 漏检、R6 S0 旧快照误报）；R9 检测 D9 且干净快照 0 误报（局部支持）；基线复现 D1–D5 检出/D6–D9 未检出；D7 未解决；候选规则未采纳、未改 checker/基线；GAP-04 未关闭 | [N058 EXPERIMENT](nodes/N058-c-line-checker-detection-study/EXPERIMENT.md)、[results.json](nodes/N058-c-line-checker-detection-study/results.json)、[N058 RESULT](nodes/N058-c-line-checker-detection-study/RESULT.md)、[REVIEW](nodes/N058-c-line-checker-detection-study/REVIEW.md) |
| C 线第二轮受控研究 N060（Q_GAP04；给定条件下） | 固定 6 快照（S0–S5）/11 注入/干净对照：R6_VERSION/R8_LINE/R8_REF/R9_CONTENT 干净 0 且对应注入检出；R9_HEAD 不能检出 D9_CONTENT；D7 未检出；复核 PARTIAL（MAJOR 以复核后 baseline 补充记录、MINOR/NOTE 修订未再复核）；科学 SUPPORTED_LIMITED 限固定快照/规则；候选规则未采纳、未改 checker/基线、GAP-04 未关闭 | [N060 EXPERIMENT](nodes/N060-q-gap04-checker-rules-study/EXPERIMENT.md)、[results.json](nodes/N060-q-gap04-checker-rules-study/results.json)、[N060 RESULT](nodes/N060-q-gap04-checker-rules-study/RESULT.md)、[REVIEW](nodes/N060-q-gap04-checker-rules-study/REVIEW.md) |
| C 线第三轮受控研究 N062（Q_GAP04；给定条件下） | 固定 8 快照（S0–S7）/16 注入/干净对照：R6_PARSE/R7_CLAIM/R8_LINE/R8_REF/R9_HEAD/R9_CONTENT/R9_STRONG 干净 0 且对应注入检出（R9_CONTENT 漏检 D9_FAKE、R9_STRONG 检出；R7 仅窄矛盾）；子模块跳过边界 0 vs 1；D7 一般语义未解决；复核 PARTIAL（3 MINOR 修订未再复核）；科学 SUPPORTED_LIMITED 限固定快照/规则；候选规则未采纳、未改 checker/基线、GAP-04 未关闭 | [N062 EXPERIMENT](nodes/N062-q-gap04-boundaries-study/EXPERIMENT.md)、[results.json](nodes/N062-q-gap04-boundaries-study/results.json)、[N062 RESULT](nodes/N062-q-gap04-boundaries-study/RESULT.md)、[REVIEW](nodes/N062-q-gap04-boundaries-study/REVIEW.md) |

- 这些成果/方法挂在 L001–L007 演化线中；不新增虚构边/权重。方法 `MW-001` 尚未在本仓库实际复用，不得标 `REUSED`；节点如需继承，按 `GOVERNANCE.md` §2.2/模板 §13 记录。

## 4. GAP / UNKNOWN 台账

| ID | 内容 | 状态/边界 |
|---|---|---|
| GAP-01 | 首个真实领域/子项目应用科学主线尚未开始；当前科学演化对象是根系统自身机制 | 不是“无科学演化”；未来从真实领域问题开启候选/支线 |
| GAP-02 | E6b（系统自主生成并选择至少部分后继）尚无真实无前史/多轮自主经验周期检验 | X1–X4 仅为规则盲评；N001–N018 多由外部纠正/审计触发；N026 在 PR001 固定数据记录候选选择与 `REFUTED`；N034/N035/N037/N038 仅合成/玩具机制证据；N041 AI 反事实 `INCONCLUSIVE`（目标未变、仅出处变化）；N049 I1 4 会话开放/消融：工程 `PARTIAL`、科学 `INCONCLUSIVE`（原始输出后补、严格逐候选判据未满足）；N050 严格复制 4 会话：`SUPPORTED` 仅限 I1 预注册四项操作性判据（4/4 各 3 可操作候选、均选 `Q_E6B` 开放窗口、分类 `provenance_sensitive_only`；目标/分支未随消融改变）；E6b 仍 `partial`，仍缺 I2 无前史窗口、目标敏感性、多轮自主选择、真实领域验证与 `met` |
| GAP-03 | §58 五问吸收为 `INCONCLUSIVE`，无已记录失败/决策改变证据 | 暂不吸收；复评触发见 N011 `EVALUATION-FIXED.md` |
| GAP-04 | N013 文档检查器存在 fail-open 及 D6–D9 漏检（阅读顺序、语义措辞、短哈希、来源段缺失） | N015 已测边界；N058 C 线受控研究（固定 4 快照、给定条件下）：R9 标题存在性检出 D9 且 4 干净快照 0 误报（局部支持），R8 未检出 N015 D8（否证；D8 变异为独立 commit 行），R6 在 S0 旧快照误报（否证/版本依赖），D7 语义未解决；N059 已将 N058 与 Q_GAP04 登记入网络/地图（N058 节点/2 边）；N060 第二轮（Q_GAP04；6 快照/11 注入/干净对照）：R6_VERSION/R8_LINE/R8_REF/R9_CONTENT 干净均 0 且对应注入检出（R9_HEAD 不能检出 D9_CONTENT），D7 仍未检出；N061 已将 N060 与 Q_GAP04<->N060 登记入网络/地图（84 节点/113 边）；N062 第三轮（8 快照/16 注入）：R6_PARSE/R7_CLAIM/R8_LINE/R8_REF/R9_HEAD/R9_CONTENT/R9_STRONG 干净均 0，各注入按预注册检出（R9_CONTENT 漏检 D9_FAKE，R9_STRONG 检出；R7_CLAIM 仅窄全 PASS 声明矛盾；子模块跳过边界 0 vs 未跳过 1），D7 一般语义仍未解决；N063 已将 N062 与 Q_GAP04<->N062 登记入网络/地图（85 节点/115 边）；候选规则均未采纳、未改 checker/基线，GAP-04 未关闭；若升级基线须按规则候选改进并另行预注册，不能以检查器通过替代独立复核 |
| GAP-05 | N001–N003 复核轮次 3/2/2 对预算 1/1/1，历史偏差未追认 | 保留原记录，不追溯补造；后续遵守 §5.5 |
| GAP-06 | L001–L007 线归属为对既有节点的追溯派生，旧节点原记录未包含 line_id | 关系证据见上表；如证据不足按 §6.2/§6.3 修订并保留旧图 |
| GAP-07 | 科研推演网络仍非完整历史：N001–N056 历史活动/过程 + N058/N060/N062 C 线研究节点已覆盖（N048–N050 由 N051、N051–N056 由 N057、N058 由 N059、N060 由 N061、N062 由 N063 迁入；部分以结果/过程节点表示；N057 迁移/审计节点未入图/网）；N064 实测 `query.py validate` 检出 12 类损坏但漏检 9 类（current_position 悬空引用、edge type/reason、branch status、node kind/title、重复边、meta.version），网络“可核验”仅覆盖结构子集，待后继修复/限定；N015/N040/N041 工具未入能力清单；lifecycle 未实施；部分分支归属未登记；能力继承仅工具调用审计，跨问题复用未证明；E6b I1 试验仍限域 partial，I2 未执行 | 见 N042 审计、N044 缺口审计、N043/N046/N047/N048/N051/N057/N059/N061/N063 迁移与能力继承审计；后续按固定证据逐项迁移，不补造边/能力 |

## 5. 维护与权威

- 本图是派生/导航视图；节点结果/线转换发生后按 `GOVERNANCE.md` §6.2/§6.3 更新，记录旧/新关系与依据；旧线、旧失败、旧阴性结果保留。
- 本图与固定 commit、`nodes/*/RESULT.md`、`GOVERNANCE.md` 冲突时，以固定提交与节点记录为准；不得用本图覆盖证据/阴性结果。
- 本图不作为运行授权或权限来源；节点/线数量、图漂亮或检查器通过不构成科学演化证明。
