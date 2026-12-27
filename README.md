# Scientific Evolution

> **对象契约**：类型=项目入口说明；初衷=说明项目当前起点与阅读顺序；职责=指向当前活跃文档与目录；边界=不替代文书本身，不记录科学结论或运行状态。

## 元目标

见 [CHARTER.md](CHARTER.md)：

> 从空白开始，建设一个能够自主、持续实现科学演化的系统。
>
> 每一个新的开始都必须有可核验的出处；同时系统必须能够依据自身裁定结果、约束、证据或缺口，生成并选择至少部分后继研究问题、候选或步骤；外部可提供初始方向、输入或选择部分步骤，但不能所有后继均由外部指定。

## 上游来源

科学深化的最初发源地是 `/root/chatgpt_asm`（代数状态机 ASM）。其 `science/MULTI_WINDOW_COLLABORATION.md`（上游工作区文件 SHA-256 `3f5a327cc1f72649c26c481ed78582b688040abf87fda7e1e542b7da0204295c`）与 `AGENTS.md` §58（上游工作区文件 SHA-256 `6c0ea4e2fd66cf4fb9e22b74c7e586cb5b68340c3069bd60129277259c93f46b`）等作为上游经验参考（`REPORTED`，非本仓库固定证据）；本仓库根结构与规则独立演化，不自动等同适用，是否吸收须经当前项目的证据与独立复核检验，不宣称已验证或 `REUSED`。

## 当前阶段

旧阶段在“科学演化”尚未定义之前形成的治理、账本、状态、裁定与校验结构已从活跃目录删除，仅保留元目标、顶层目录与子项目结构。

节点复核与裁定以下表及各节点 `RESULT.md`/`REVIEW.md` 为准（独立上下文 AI 复核，非外部人类审计）：

| 节点 | 产物 | 裁定 |
|---|---|---|
| N001 定义科学演化 | [DEFINITION.md](DEFINITION.md) | `PASS`（[RESULT](nodes/N001-define-scientific-evolution/RESULT.md)） |
| N002 从定义推出治理 | [GOVERNANCE.md](GOVERNANCE.md) | `PASS`（[RESULT](nodes/N002-governance/RESULT.md)） |
| N003 推出结构职责 | [STRUCTURE.md](STRUCTURE.md) | `PASS`（[RESULT](nodes/N003-structure/RESULT.md)） |
| N004 纠正“自主”误读、确立出处要求 | `CHARTER.md` 等修订草案 | `PARTIAL`，1 轮复核后停止（[RESULT](nodes/N004-provenance-revision/RESULT.md)） |
| N005 修复 E6/分级歧义 | `DEFINITION.md` 修订草案 | `PARTIAL`，1 轮复核后停止（[RESULT](nodes/N005-provenance-fix/RESULT.md)） |
| N006 完成 E4/E6/盲评/勘误修复 | [DEFINITION.md](DEFINITION.md)、[GOVERNANCE.md](GOVERNANCE.md)、[ERRATA](nodes/N004-provenance-revision/ERRATA.md) | `PASS`（[RESULT](nodes/N006-provenance-completion/RESULT.md)） |
| N007 强制 commit + SHA-256 证据绑定 | [GOVERNANCE.md](GOVERNANCE.md)、[STRUCTURE.md](STRUCTURE.md) | `PARTIAL`，1 轮后停止（[RESULT](nodes/N007-hash-evidence-binding/RESULT.md)） |
| N008 修复模板哈希证据字段 | [templates/NODE.md](templates/NODE.md) | `PASS`（[RESULT](nodes/N008-hash-template-fix/RESULT.md)） |
| N009 防止现状被当作不可改边界 | [AGENTS.md](AGENTS.md)、[GOVERNANCE.md](GOVERNANCE.md)、[templates/NODE.md](templates/NODE.md) | `PASS`（[RESULT](nodes/N009-revision-openness/RESULT.md)） |
| N010 评估 §58 五问是否吸收 | 评估报告 | `PARTIAL` 后停止；科学裁定 `INCONCLUSIVE`（[RESULT](nodes/N010-five-question-evaluation/RESULT.md)） |
| N011 修复 N010 评估精度 | 评估修正版 | `PASS`；科学裁定 `INCONCLUSIVE`（[RESULT](nodes/N011-five-question-evaluation-fix/RESULT.md)） |
| N012 建立远端多窗口协作入口 | [CURRENT.md](CURRENT.md)、[HANDOFF.md](HANDOFF.md)、[AGENTS.md](AGENTS.md)、[GOVERNANCE.md](GOVERNANCE.md) | `PASS`（[RESULT](nodes/N012-multi-window-collaboration/RESULT.md)） |
| N013 角色默认只读规则与文档校验器 | [HANDOFF.md](HANDOFF.md)、[AGENTS.md](AGENTS.md)、[GOVERNANCE.md](GOVERNANCE.md)、`tools/check_docs.py` | `PASS`（[RESULT](nodes/N013-root-docs-check/RESULT.md)） |
| N014 确立基线 v1 与升级规则 | [BASELINE.md](BASELINE.md) | `PASS`（[RESULT](nodes/N014-baseline-v1/RESULT.md)） |
| N015 首个经验周期：检查器检出边界 | [EXPERIMENT.md](nodes/N015-first-empirical-cycle/EXPERIMENT.md)、`results.json` | `PASS`；科学裁定 `SUPPORTED`（[RESULT](nodes/N015-first-empirical-cycle/RESULT.md)） |
| N016 恢复自主与出处双维度目标 | [CHARTER.md](CHARTER.md)、[DEFINITION.md](DEFINITION.md) | `PARTIAL`，1 轮复核后停止（[RESULT](nodes/N016-autonomy-e6/RESULT.md)） |
| N017 修复 N016 入口一致性并完成双维度修订 | [README.md](README.md)、[CURRENT.md](CURRENT.md)、[BASELINE.md](BASELINE.md) v2 | `PASS`（[RESULT](nodes/N017-autonomy-e6-fix/RESULT.md)） |
| N018 建立科学演化关系图与主线/支线规则 | [PROJECT_MAP.md](PROJECT_MAP.md)、[GOVERNANCE.md](GOVERNANCE.md)、[templates/NODE.md](templates/NODE.md) | `PASS`（[RESULT](nodes/N018-map-lines/RESULT.md)） |
| N019 把关系图改为科学演化系统自身演化真实关系图 | [PROJECT_MAP.md](PROJECT_MAP.md)、[GOVERNANCE.md](GOVERNANCE.md)、[templates/NODE.md](templates/NODE.md) | `PARTIAL`，1 轮复核后停止（[RESULT](nodes/N019-map-actual-evolution/RESULT.md)） |
| N020 补全地图证据字段与入口状态 | [PROJECT_MAP.md](PROJECT_MAP.md)、[HANDOFF.md](HANDOFF.md)、[CURRENT.md](CURRENT.md) | `PARTIAL`，1 轮复核后停止（[RESULT](nodes/N020-map-evidence-fix/RESULT.md)） |
| N021 修复 N020 残留入口矛盾 | [CURRENT.md](CURRENT.md)、[PROJECT_MAP.md](PROJECT_MAP.md)、[README.md](README.md) | `PARTIAL`，1 轮复核后停止（[RESULT](nodes/N021-entry-fix/RESULT.md)） |
| N022 统一入口待复核/升级表述 | [CURRENT.md](CURRENT.md)、[PROJECT_MAP.md](PROJECT_MAP.md)、[HANDOFF.md](HANDOFF.md) | `PASS`（[RESULT](nodes/N022-state-cleanup/RESULT.md)） |
| N023 建立 science 资产层与方法跨轮继承 | [science/README.md](science/README.md)、[science/MULTI_WINDOW_COLLABORATION.md](science/MULTI_WINDOW_COLLABORATION.md)、[CURRENT.md](CURRENT.md)、[HANDOFF.md](HANDOFF.md) | `PASS`（[RESULT](nodes/N023-science-collab/RESULT.md)） |
| N024 远端 handoff 发现与回写闭环修正 | [handoffs/README.md](handoffs/README.md)、[HANDOFF.md](HANDOFF.md)、[CURRENT.md](CURRENT.md) | `PASS`（限定范围）；已合并，完整 main 复跑通过（[RESULT](nodes/N024-handoff-relay-closure/RESULT.md)） |
| N025 在 STRUCTURE.md 定义 handoffs 职责 | [STRUCTURE.md](STRUCTURE.md)、[README.md](README.md)、[CURRENT.md](CURRENT.md)、[HANDOFF.md](HANDOFF.md) | `PASS`（限定范围）；最小结构修订与独立复核通过（[RESULT](nodes/N025-handoffs-structure/RESULT.md)） |
| N026 由 PR001 阴性结果驱动的后继经验周期 | [EXPERIMENT.md](nodes/N026-pr001-successor-cycle/EXPERIMENT.md)、[results.json](nodes/N026-pr001-successor-cycle/results.json) | `PASS`（工程/治理，限定范围）；科学/经验 `REFUTED`，独立复核通过（[RESULT](nodes/N026-pr001-successor-cycle/RESULT.md)） |
| N029 按 chatgpt_asm 模式修正 handoff 索引状态协议 | [handoffs/README.md](handoffs/README.md)、[HANDOFF.md](HANDOFF.md)、[CURRENT.md](CURRENT.md) | `PASS`（限定范围）；纯导航 + 构造窗口追加消费记录，独立复核通过（[RESULT](nodes/N029-handoff-state-protocol/RESULT.md)） |
| N030 修复基线 v5 漂移并补登记 PROJECT_MAP | [BASELINE.md](BASELINE.md)、[PROJECT_MAP.md](PROJECT_MAP.md)、[HANDOFF.md](HANDOFF.md)、[CURRENT.md](CURRENT.md) | `PARTIAL`；独立复核阻断（地图 N025/N029 线归属与节点结果冲突），未建 v6（[RESULT](nodes/N030-baseline-v6-map-sync/RESULT.md)） |
| N031 修正 N025/N029 地图线归属并完成基线 v6 | [PROJECT_MAP.md](PROJECT_MAP.md)、[HANDOFF.md](HANDOFF.md)、[BASELINE.md](BASELINE.md)、[CURRENT.md](CURRENT.md) | `PASS`（限定范围）；修正归属、建立基线 v6（保留 v5），独立复核通过（[RESULT](nodes/N031-baseline-v6-map-fix/RESULT.md)） |
| N032 全项目完整性审计 | [README.md](README.md)、[CURRENT.md](CURRENT.md)、全根仓库跟踪树及节点/接力/工具记录 | `PARTIAL`（限定范围）；修复派生入口遗漏；未执行本地检查器/测试，待独立复核（[RESULT](nodes/N032-repository-integrity-audit/RESULT.md)） |
| N033 科学演化运行与自演化详细设计 | [DESIGN.md](nodes/N033-scientific-evolution-design/DESIGN.md) | `PASS`（限定范围，提案）；运行与自演化详细设计，独立上下文复核通过，未采纳（[RESULT](nodes/N033-scientific-evolution-design/RESULT.md)） |
| N034 最小因果闭环与结果驱动后继对照实验 | [EXPERIMENT.md](nodes/N034-causal-loop-experiment/EXPERIMENT.md)、[results.json](nodes/N034-causal-loop-experiment/results.json) | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅合成任务），独立复核通过（[RESULT](nodes/N034-causal-loop-experiment/RESULT.md)） |
| N035 从空白开始的最小科学思维与自我修正原型 | [trace.md](nodes/N035-thinking-evolution-prototype/trace.md)、[results.json](nodes/N035-thinking-evolution-prototype/results.json) | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅受控原型），独立复核通过（[RESULT](nodes/N035-thinking-evolution-prototype/RESULT.md)） |
| N036 合并修复地图/入口一致性、N033 修订与当前复跑 | [PROJECT_MAP.md](PROJECT_MAP.md)、[CURRENT.md](CURRENT.md)、[science/README.md](science/README.md) | `PASS`（限定范围）；地图/入口一致性、N033 修订裁决、当前复跑与基线 v7，独立复核通过（[RESULT](nodes/N036-consistency-merge/RESULT.md)） |
| N037 多候选表示/方法选择与问题选择原型 | [EXPERIMENT.md](nodes/N037-method-question-selection/EXPERIMENT.md)、[trace.md](nodes/N037-method-question-selection/trace.md) | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅受控原型），独立复核通过（[RESULT](nodes/N037-method-question-selection/RESULT.md)） |
| N038 未知变化时点/规则下的全联合模型选择与查询 EIG | [EXPERIMENT.md](nodes/N038-full-joint-change-detection/EXPERIMENT.md)、[results.json](nodes/N038-full-joint-change-detection/results.json) | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅受控合成任务），独立复核通过（[RESULT](nodes/N038-full-joint-change-detection/RESULT.md)） |
| N039 PR001 固定半真实数据上的候选方法选择 | [EXPERIMENT.md](nodes/N039-pr001-method-selection/EXPERIMENT.md)、[results.json](nodes/N039-pr001-method-selection/results.json) | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅 PR001 固定数据），独立复核通过（[RESULT](nodes/N039-pr001-method-selection/RESULT.md)） |
| N040 科研推演网络最小核心、查询接口与能力清单 | [science/network/README.md](science/network/README.md)、[network.json](science/network/network.json) | `PASS`（工程/治理，限定范围）；科研推演网络/查询/能力探针，独立复核通过（[RESULT](nodes/N040-research-network-core/RESULT.md)） |
| N041 网络修正、AI 实际使用与上下文反事实测试 | [science/network/network.json](science/network/network.json)、[make_counterfactual.py](science/network/make_counterfactual.py) | `PARTIAL`（工程/治理：复核 1/1 轮 PARTIAL，收尾已更正记录但未再复核；科学/经验 `INCONCLUSIVE`；见 [REVIEW](nodes/N041-network-use-counterfactual/REVIEW.md)、[RESULT](nodes/N041-network-use-counterfactual/RESULT.md)） |
| N042 N001–N041 科研历史重建第一轮证据审计 | [PREREGISTRATION](nodes/N042-history-reconstruction-audit/PREREGISTRATION.md) | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N042-history-reconstruction-audit/REVIEW.md)、[RESULT](nodes/N042-history-reconstruction-audit/RESULT.md)） |
| N043 N036–N042 科研历史迁入地图与科研推演网络 | [PROJECT_MAP.md](PROJECT_MAP.md)、[network.json](science/network/network.json) | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N043-history-network-map-migration/REVIEW.md)、[RESULT](nodes/N043-history-network-map-migration/RESULT.md)） |
| N044 历史网络的无前史上下文消费验证与剩余缺口审计 | [PREREGISTRATION](nodes/N044-history-network-consumption-validation/PREREGISTRATION.md) | `PARTIAL`（工程/治理：1/1 轮复核 PARTIAL，3 项阻塞已在修正提交更正但未再复核；科学/经验 `N/A`；见 [REVIEW](nodes/N044-history-network-consumption-validation/REVIEW.md)、[RESULT](nodes/N044-history-network-consumption-validation/RESULT.md)） |
| N045 N044 阻塞修正核验与网络状态语义最小实施 | [network.json](science/network/network.json)、[query.py](science/network/query.py) | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N045-status-semantics-implementation/REVIEW.md)、[RESULT](nodes/N045-status-semantics-implementation/RESULT.md)） |
| N046 N009 历史迁入与非法状态字段校验测试补强 | [network.json](science/network/network.json)、[test_network.py](science/network/test_network.py) | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N046-n009-migration-and-invalid-status-tests/REVIEW.md)、[RESULT](nodes/N046-n009-migration-and-invalid-status-tests/RESULT.md)） |
| N047 剩余历史活动迁入科研推演网络 | [network.json](science/network/network.json)、[test_network.py](science/network/test_network.py) | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N047-remaining-history-network-migration/REVIEW.md)、[RESULT](nodes/N047-remaining-history-network-migration/RESULT.md)） |
| N048 N043–N047 近期历史迁入网络与 PROJECT_MAP 覆盖更新 | [PROJECT_MAP.md](PROJECT_MAP.md)、[network.json](science/network/network.json) | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N048-recent-history-and-map-coverage/REVIEW.md)、[RESULT](nodes/N048-recent-history-and-map-coverage/RESULT.md)） |
| N049 开放候选生成与关键证据消融的 E6b 上下文试验（I1） | [PREREGISTRATION](nodes/N049-e6b-open-generation-ablation-test/PREREGISTRATION.md)、[TEST_RECORD](nodes/N049-e6b-open-generation-ablation-test/TEST_RECORD.md) | `PARTIAL`（工程/治理：复核 1/1 轮 PARTIAL，原始输出已补存、判据已更正但未再复核；科学/经验 `INCONCLUSIVE`（限 I1）；见 [REVIEW](nodes/N049-e6b-open-generation-ablation-test/REVIEW.md)、[RESULT](nodes/N049-e6b-open-generation-ablation-test/RESULT.md)） |
| N050 E6b 开放候选生成的严格复制试验（I1，4 会话） | [PREREGISTRATION](nodes/N050-e6b-strict-open-generation-replication/PREREGISTRATION.md)、[TEST_RECORD](nodes/N050-e6b-strict-open-generation-replication/TEST_RECORD.md) | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `SUPPORTED` 仅限 I1 预注册操作性判据；见 [REVIEW](nodes/N050-e6b-strict-open-generation-replication/REVIEW.md)、[RESULT](nodes/N050-e6b-strict-open-generation-replication/RESULT.md)） |
| N051 N048–N050 近期活动迁入网络与 PROJECT_MAP 覆盖更新 | [PROJECT_MAP.md](PROJECT_MAP.md)、[network.json](science/network/network.json) | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N051-recent-n048-n050-network-map-migration/REVIEW.md)、[RESULT](nodes/N051-recent-n048-n050-network-map-migration/RESULT.md)） |
| N052 成果回流修正、网络数据质量清理与 I2 无前史验证交接 | [PROJECT_MAP.md](PROJECT_MAP.md)、[handoffs/20261226-n052-i2-autonomy-validation.md](handoffs/20261226-n052-i2-autonomy-validation.md) | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；I2 任务未执行；见 [REVIEW](nodes/N052-return-flow-data-quality-and-i2-handoff/REVIEW.md)、[RESULT](nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md)） |
| N053 修订真正 I2 无前史窗口自主性验证设计（仅设计） | [I2_DESIGN.md](nodes/N053-i2-revised-experiment-design/I2_DESIGN.md) | `PARTIAL`（工程/治理：复核 1/1 轮 PARTIAL，1 项阻塞已在修订提交更正但未再复核；科学/经验 `N/A`；见 [REVIEW](nodes/N053-i2-revised-experiment-design/REVIEW.md)、[RESULT](nodes/N053-i2-revised-experiment-design/RESULT.md)） |
| N054 N053 修订版 I2 设计的独立复核验证 | [VERIFICATION.md](nodes/N054-n053-revised-design-verification/VERIFICATION.md) | `PASS`（工程/治理，限定范围：设计文档层面；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；不改变 N053 `PARTIAL`/I2 未执行/E6b `partial`；见 [REVIEW](nodes/N054-n053-revised-design-verification/REVIEW.md)、[RESULT](nodes/N054-n053-revised-design-verification/RESULT.md)） |
| N055 真正 I2 验证的准备包实现（固定变体/遮罩输入/中性任务/评分与执行协议） | [package/manifest.json](nodes/N055-i2-preparation-package/package/manifest.json) | `PARTIAL`（工程/治理：复核 1/1 轮 PARTIAL，3 项阻塞已在修订提交更正但未再复核；科学/经验 `N/A`；不得据此启动 I2；见 [REVIEW](nodes/N055-i2-preparation-package/REVIEW.md)、[RESULT](nodes/N055-i2-preparation-package/RESULT.md)） |
| N056 N055 I2 准备包的后继修订与语义边界/源漂移修复 | [package/manifest.json](nodes/N056-i2-package-revision/package/manifest.json) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，7 项发现已在 `5d1951d7ce811b81ced5a9c858158e3a151422ac` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；不启动 I2；见 [REVIEW](nodes/N056-i2-package-revision/REVIEW.md)、[REVISION](nodes/N056-i2-package-revision/REVISION.md)、[RESULT](nodes/N056-i2-package-revision/RESULT.md)） |
| N057 科研经理三线裁决后 A 线：N051–N056 活动回流网络/地图与机器能力继承审计 | [CAPABILITY_INHERITANCE_N051_N056.md](nodes/N057-n051-n056-network-capability-migration/CAPABILITY_INHERITANCE_N051_N056.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，发现已在 `590360aab3e8597caa3ce8aea9c3591dd1f76427` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；未执行 I2/C 线；见 [REVIEW](nodes/N057-n051-n056-network-capability-migration/REVIEW.md)、[REVISION](nodes/N057-n051-n056-network-capability-migration/REVISION.md)、[RESULT](nodes/N057-n051-n056-network-capability-migration/RESULT.md)） |
| N058 C 线后继研究：确定性规则对 D6/D8/D9 检出与误报评估（给定条件下） | [EXPERIMENT.md](nodes/N058-c-line-checker-detection-study/EXPERIMENT.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，文档/口径发现已在 `77dd94575e181a7ac4cf155365c13ecafecf8a09` 修订但未再复核，不签发 PASS；科学/经验 `REFUTED`（复合假设否证；H2 R9 局部支持保留；固定快照/给定条件下、非真实领域）；见 [REVIEW](nodes/N058-c-line-checker-detection-study/REVIEW.md)、[REVISION](nodes/N058-c-line-checker-detection-study/REVISION.md)、[RESULT](nodes/N058-c-line-checker-detection-study/RESULT.md)） |
| N059 N058 结果回流网络/地图（含 Q_GAP04 下一轮问题）与 N058 勘误 | [network.json](science/network/network.json) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，无 BLOCKER/MAJOR；文档口径发现已在 `0d377a9105c247b81744a8775c64e250faecd196` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N059-n058-network-flowback-and-errata/REVIEW.md)、[REVISION](nodes/N059-n058-network-flowback-and-errata/REVISION.md)、[RESULT](nodes/N059-n058-network-flowback-and-errata/RESULT.md)） |
| N060 Q_GAP04 下一轮 C 线受控研究：版本感知 R6、R8 双形态、R9 标题/内容（给定条件下） | [EXPERIMENT.md](nodes/N060-q-gap04-checker-rules-study/EXPERIMENT.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，MAJOR 以复核后 baseline 补充记录、MINOR/NOTE 修订未再复核，不签发 PASS；科学/经验 `SUPPORTED_LIMITED`（限定固定 6 快照/11 注入/候选规则；非真实领域；D7 未解决；规则未采纳、GAP-04 未关闭）；见 [REVIEW](nodes/N060-q-gap04-checker-rules-study/REVIEW.md)、[REVISION](nodes/N060-q-gap04-checker-rules-study/REVISION.md)、[RESULT](nodes/N060-q-gap04-checker-rules-study/RESULT.md)） |
| N061 N060 结果回流科研推演网络/地图（含 Q_GAP04 关系） | [network.json](science/network/network.json) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，无 BLOCKER/MAJOR；2 MINOR 文档口径发现已在 `9a2f7594f0bb441ce8d6f2a27c131012c5362d4f` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N061-n060-network-flowback/REVIEW.md)、[REVISION](nodes/N061-n060-network-flowback/REVISION.md)、[RESULT](nodes/N061-n060-network-flowback/RESULT.md)） |
| N062 Q_GAP04 第三轮 C 线受控研究：R7 一致性、R9 强内容、R6 token 解析与子模块边界（给定条件下） | [EXPERIMENT.md](nodes/N062-q-gap04-boundaries-study/EXPERIMENT.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，3 MINOR 文档/入口发现已在 `129b427a6f8e20f060d309279e1d5ee591d9f2bf` 修订、2 NOTE 限制记录未再复核，不签发 PASS；科学/经验 `SUPPORTED_LIMITED` 限定固定 8 快照/16 注入/候选规则；R7 仅窄矛盾、R9_STRONG 仍启发式、D7 一般语义未解决；规则未采纳、GAP-04 未关闭；见 [REVIEW](nodes/N062-q-gap04-boundaries-study/REVIEW.md)、[REVISION](nodes/N062-q-gap04-boundaries-study/REVISION.md)、[RESULT](nodes/N062-q-gap04-boundaries-study/RESULT.md)） |
| N063 N062 结果回流科研推演网络/地图（含 Q_GAP04 关系） | [network.json](science/network/network.json) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，无 BLOCKER/MAJOR；3 MINOR 文档/入口发现已在 `c86d83f4dabacf554443a20e22b7239a5c8e0986` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N063-n062-network-flowback/REVIEW.md)、[REVISION](nodes/N063-n062-network-flowback/REVISION.md)、[RESULT](nodes/N063-n062-network-flowback/RESULT.md)） |
| N064 AI 位置自选研究：N015 故障注入方法跨问题复用——网络校验器损坏检出边界（给定条件下） | [EXPERIMENT.md](nodes/N064-network-validator-fault-injection/EXPERIMENT.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，4 MINOR 已修订、3 NOTE 记录未再复核，不签发 PASS；科学/经验 `SUPPORTED_LIMITED` 限定固定网络快照/21 类损坏/当前 validate；方法迁移为 I1 给定条件复用证据；非真实领域；见 [REVIEW](nodes/N064-network-validator-fault-injection/REVIEW.md)、[REVISION](nodes/N064-network-validator-fault-injection/REVISION.md)、[RESULT](nodes/N064-network-validator-fault-injection/RESULT.md)） |
| N065 `bots/` 角色职责卡（科研经理/独立复核/构造窗口） | [bots/README.md](bots/README.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，3 MINOR 文档/入口发现已在 `9835fd2890d4b8305d3e60754ba0f2afa941abc1` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N065-bot-role-definitions/REVIEW.md)、[REVISION](nodes/N065-bot-role-definitions/REVISION.md)、[RESULT](nodes/N065-bot-role-definitions/RESULT.md)） |
| N066 `bots/` 角色卡与项目规范分离（角色卡不承载项目特有规范） | [bots/README.md](bots/README.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，2 MAJOR/4 MINOR 已修订、1 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N066-bot-role-card-separation/REVIEW.md)、[REVISION](nodes/N066-bot-role-card-separation/REVISION.md)、[RESULT](nodes/N066-bot-role-card-separation/RESULT.md)） |
| N067 科研经理角色与科研继承/增量准入判据（AGENTS.md + 角色卡回链 + 模板九问映射） | [AGENTS.md](AGENTS.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，4 MINOR 已修订、2 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N067-research-manager-inheritance-criteria/REVIEW.md)、[REVISION](nodes/N067-research-manager-inheritance-criteria/REVISION.md)、[RESULT](nodes/N067-research-manager-inheritance-criteria/RESULT.md)） |
| N068 `bots/` 长期独立科学顾问组合角色卡（G 组合：五角色/顺序/权限边界） | [bots/scientific-advisory-panel.md](bots/scientific-advisory-panel.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，6 MINOR 已修订、3 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N068-bots-scientific-advisory-panel/REVIEW.md)、[REVISION](nodes/N068-bots-scientific-advisory-panel/REVISION.md)、[RESULT](nodes/N068-bots-scientific-advisory-panel/RESULT.md)） |
| N069 修复 `query.py validate` 已实证的 9 类漏检（九问节点；正反例+历史快照回归） | [PREREGISTRATION](nodes/N069-validator-miss-fix/PREREGISTRATION.md) | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，5 MINOR 已修订、4 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`；见 [REVIEW](nodes/N069-validator-miss-fix/REVIEW.md)、[REVISION](nodes/N069-validator-miss-fix/REVISION.md)、[RESULT](nodes/N069-validator-miss-fix/RESULT.md)） |
| N070 科研网络驱动研究闭环试点（位置→候选→执行→结果→副本回流→第二轮读取；九问） | [EXPERIMENT.md](nodes/N070-network-driven-research-pilot/EXPERIMENT.md) | `PARTIAL`（工程/治理：1/1 轮独立复核 PARTIAL；第二轮真实消费结果/候选运行时生成未证明，不签发 PASS；固定历史位置/R9_STRONG 绕过反例/受控副本查询烟测保留；科学/经验 `N/A`；见 [REVIEW](nodes/N070-network-driven-research-pilot/REVIEW.md)、[RESULT](nodes/N070-network-driven-research-pilot/RESULT.md)） |
| N071 第二轮结果真实消费验证（反事实双臂独立上下文；九问） | [PREREGISTRATION](nodes/N071-second-round-result-consumption/PREREGISTRATION.md) | `PARTIAL`（工程/治理：1/1 独立复核 PARTIAL；科学/经验 `INCONCLUSIVE`；条件/环境泄露与单对无严格归因；正式网络回流暂缓；见 [REVIEW](nodes/N071-second-round-result-consumption/REVIEW.md)、[REVISION](nodes/N071-second-round-result-consumption/REVISION.md)、[RESULT](nodes/N071-second-round-result-consumption/RESULT.md)） |
| N072 中性隔离下的结果消费安慰剂对照实验（预注册阶段；九问） | [PREREGISTRATION](nodes/N072-neutral-result-consumption-placebo/PREREGISTRATION.md) | `PENDING`（仅完成预注册；等待独立预注册审查与明确运行授权；未生成输入/未运行实验；见 [RESULT](nodes/N072-neutral-result-consumption-placebo/RESULT.md)） |

节点状态以本表与各节点 `RESULT.md` 为准；当前节点实施/复核状态以本表最新行为准。现行元目标要求“自主、持续实现科学演化”，并同时要求每个新开始有可核验出处（`CHARTER.md`；N016/N017 修订）；证据引用必须绑定完整 40 位 commit + 路径 + 64 位小写 SHA-256（`GOVERNANCE.md` §4.1.1）；任何拒绝/不改变判断须给出否证与复评条件（`GOVERNANCE.md` §6.4、`AGENTS.md`）；远端多窗口恢复见 [HANDOFF.md](HANDOFF.md)。N004/N005/N007/N010 未通过记录保留；§58 五问评估结论为 `INCONCLUSIVE`：当前暂不直接吸收，复评条件见 N011 RESULT。项目尚未被证明具备科学演化能力；下一步应按 [GOVERNANCE.md](GOVERNANCE.md) §3 选择首个由真实问题或缺口驱动的节点，先预注册再实施。

## 目录与文档

```text
CHARTER.md         项目元目标与修订原则
README.md          本入口说明
DEFINITION.md      科学演化操作性定义（N001/N006/N008）
GOVERNANCE.md      从定义推出的治理规则（N002/N007/N009/N012）
STRUCTURE.md       顶层目录与子项目职责（N003/N007/N008/N025）
AGENTS.md          执行入口：暂定判断、拒绝条件、出处与证据规则、多窗口协作（N009/N012）
CURRENT.md         派生当前状态入口（非权威；见 HANDOFF）
HANDOFF.md         远端多窗口恢复与交接入口
handoffs/README.md 远端任务/结果导航目录（不维护逐任务状态；任务文件与构造消费记录为准）
bots/README.md     角色操作职责卡（科研经理/独立复核/构造窗口；非权威、可修订；见 STRUCTURE §2.5）
BASELINE.md        周期参照基线版本与升级/回退规则
templates/NODE.md  九问节点骨架（含第 11 节对现行规则的影响）
nodes/N001-define-scientific-evolution/  定义节点：预注册、案例集、复核、结果
nodes/N002-governance/                  治理节点：预注册、复核、结果
nodes/N003-structure/                   结构节点：预注册、复核、结果
nodes/N004-provenance-revision/         出处修订：未通过记录与 ERRATA
nodes/N005-provenance-fix/              修复尝试：未通过记录
nodes/N006-provenance-completion/       出处修订完成：预注册、案例、盲评、结果
nodes/N007-hash-evidence-binding/       哈希证据绑定：未通过记录
nodes/N008-hash-template-fix/           模板哈希字段修复：预注册、复核、结果
nodes/N009-revision-openness/           暂定判断/拒绝性结论规则：预注册、案例、复核、结果
nodes/N010-five-question-evaluation/    §58 五问评估：预注册、来源、评估、未通过记录
nodes/N011-five-question-evaluation-fix/ 评估精度修复：预注册、修正版、复核、结果
nodes/N012-multi-window-collaboration/  远端多窗口协作入口：预注册、复核、结果
nodes/N013-root-docs-check/             角色默认只读规则与文档校验器：预注册、复核、结果
nodes/N014-baseline-v1/                 基线 v1 与升级规则：预注册、复核、结果
nodes/N015-first-empirical-cycle/       首个经验周期：检查器检出边界实验（预注册、复核、结果）
nodes/N016-autonomy-e6/                 自主+出处双维度目标与 E6 拆分：预注册、案例
nodes/N017-autonomy-e6-fix/             入口一致性修复与双维度修订收尾：预注册、结果
PROJECT_MAP.md     科学演化关系图（主线/支线/候选线与历史归属；派生非权威）
nodes/N018-map-lines/                   科学演化关系图与主线/支线规则：预注册、结果
nodes/N019-map-actual-evolution/         科学演化系统自身演化关系图修正：预注册、结果
nodes/N020-map-evidence-fix/             地图证据字段与入口状态修复：预注册、结果
nodes/N021-entry-fix/                    N020 残留入口矛盾修复：预注册、结果
nodes/N022-state-cleanup/                入口待复核/升级表述统一：预注册、复核、结果
science/README.md                       科研内容/方法资产/审计索引入口
science/MULTI_WINDOW_COLLABORATION.md   方法经验资产 MW-001（RECORDED，未 REUSED）
nodes/N023-science-collab/              science 资产层与方法跨轮继承：预注册、复核、结果
nodes/N024-handoff-relay-closure/        远端 handoff 发现与回写闭环修正：预注册、最终结果
nodes/N025-handoffs-structure/            handoffs 目录职责最小结构修订：预注册、复核、结果
nodes/N026-pr001-successor-cycle/        PR001 后继经验周期：C 调整检验（预注册、实验、结果）
nodes/N029-handoff-state-protocol/        handoff 索引单写/追加消费记录协议修订：预注册、复核、结果
nodes/N030-baseline-v6-map-sync/          基线 v6 与 PROJECT_MAP 补登记：预注册、复核、结果
nodes/N031-baseline-v6-map-fix/            修正 N025/N029 地图归属与基线 v6：预注册、复核、结果
nodes/N032-repository-integrity-audit/   全项目完整性审计：预注册、结果、待独立复核
nodes/N033-scientific-evolution-design/  科学演化运行与自演化详细设计：预注册、DESIGN、复核、结果
nodes/N034-causal-loop-experiment/       最小因果闭环与结果驱动后继对照实验：预注册、脚本、结果
nodes/N035-thinking-evolution-prototype/ 从空白开始的最小科学思维与自我修正原型：预注册、脚本、轨迹、结果
nodes/N036-consistency-merge/             合并一致性修复与基线 v7：预注册、复核、结果
nodes/N037-method-question-selection/     多候选表示/方法选择与问题选择原型：预注册、脚本、轨迹、结果
nodes/N038-full-joint-change-detection/   全联合模型/变化点推断与查询 EIG：预注册、脚本、结果
nodes/N039-pr001-method-selection/       PR001 固定半真实数据候选方法选择：预注册、脚本、结果
nodes/N040-research-network-core/         科研推演网络最小核心与能力清单：预注册、复核、结果
nodes/N041-network-use-counterfactual/    网络修正、AI 使用与上下文反事实测试：预注册、结果、复核
nodes/N042-history-reconstruction-audit/  N001–N041 科研历史重建证据审计：预注册、活动账、关系/能力/位置草案、复核
nodes/N043-history-network-map-migration/ N036–N042 历史迁入地图与科研推演网络：预注册、结果、复核
nodes/N044-history-network-consumption-validation/ 历史网络独立上下文消费验证与剩余缺口审计：预注册、结果、复核
nodes/N045-status-semantics-implementation/ N044 阻塞修正核验与网络状态语义最小实施：预注册、结果、复核
nodes/N046-n009-migration-and-invalid-status-tests/ N009 历史迁入与非法状态字段校验测试补强：预注册、结果、复核
nodes/N047-remaining-history-network-migration/ 剩余历史活动迁入科研推演网络：预注册、结果、复核
nodes/N048-recent-history-and-map-coverage/ N043–N047 近期历史迁入网络与 PROJECT_MAP 覆盖更新：预注册、结果、复核
nodes/N049-e6b-open-generation-ablation-test/ 开放候选生成与关键证据消融的 E6b 上下文试验（I1）：预注册、结果、复核
nodes/N050-e6b-strict-open-generation-replication/ E6b 开放候选生成的严格复制试验（I1，4 会话）：预注册、原始输出、结果、复核
nodes/N051-recent-n048-n050-network-map-migration/ N048–N050 近期活动迁入网络与 PROJECT_MAP 覆盖更新：预注册、结果、复核
nodes/N052-return-flow-data-quality-and-i2-handoff/ 成果回流修正、网络数据质量清理与 I2 无前史验证交接：预注册、结果、复核
nodes/N053-i2-revised-experiment-design/ 修订真正 I2 无前史窗口自主性验证设计（仅设计）：预注册、结果、复核
nodes/N054-n053-revised-design-verification/ N053 修订版 I2 设计的独立复核验证：预注册、报告、复核
nodes/N055-i2-preparation-package/      真正 I2 验证准备包（固定变体/遮罩输入/中性任务/评分与执行协议）：预注册、包、结果、复核
nodes/N056-i2-package-revision/         N055 I2 准备包后继修订与语义边界/源漂移修复：预注册、包、结果、复核
tools/check_docs.py                     本地文档一致性检查器（链接/SHA-256/节点状态）
tools/test_check_docs.py                检查器测试
tools/neutral_experiment_env/           中性隔离可审计实验执行环境（待独立审计；单次/批量运行、隔离自检、预检证据）
qlib/                        子项目（固定 commit；角色 UNKNOWN，见 STRUCTURE.md）
nautilus_trader/             子项目（固定 commit；角色 UNKNOWN，见 STRUCTURE.md）
scientific_evolution_pilot/  子项目（固定 commit；已发生 PR001 证据载体）
```

## 文档检查

```bash
python3 -B tools/check_docs.py
python3 -B -m unittest tools.test_check_docs -v
```

## 阅读顺序

`README.md` → `CHARTER.md` → `DEFINITION.md` → `GOVERNANCE.md` → `STRUCTURE.md` → `AGENTS.md` → `templates/NODE.md` → `PROJECT_MAP.md` → `science/README.md` → `CURRENT.md` → `HANDOFF.md` → `BASELINE.md` → 当前节点记录。

跨窗口接力时，另读 `handoffs/README.md` 与指定任务文件。
