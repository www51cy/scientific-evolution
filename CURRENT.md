# Current：当前科研事实、未解问题与执行入口

> **对象契约**：类型=当前科研事实/执行入口（派生）；初衷=让新窗口恢复当前科研事实、未解问题、方法资产与下一步；职责=汇总当前科学主线/分支、已确立事实、GAP、方法资产、执行入口与节点索引；边界=不是权威来源、不替代固定 commit/`nodes/` 证据/`GOVERNANCE.md` 裁定/`PROJECT_MAP.md` 关系图；不是运行授权或状态机；与固定提交/节点记录冲突时以后者为准。

## 权威与过期核对

本文件是派生视图，使用前必须：

```bash
git fetch origin
git rev-parse HEAD
git branch --show-current
```

- 本文件随最近节点收尾更新；若 HEAD 与记录不同，先读 `nodes/` 较新 `RESULT.md`/`REVIEW.md` 与 `git log`，不得把本页旧摘要当现状。当前周期基线以 `BASELINE.md` 当前版本为准（历史版本保留）。
- 规范见 `GOVERNANCE.md`、`DEFINITION.md`、`AGENTS.md`；方法经验见 [science/MULTI_WINDOW_COLLABORATION.md](science/MULTI_WINDOW_COLLABORATION.md)。

## 当前科研坐标

- **元目标/根科学问题**：见 `CHARTER.md`；根问题“科学演化系统如何实现自主、持续的科学演化？”
- **运行模式**：科学演化系统自身的规则/判据/证据/基线演化就是当前科学演化内容；不是等待“空”子项目才成立。
- **主动科学主线**：`L001`（科学演化系统自身机制/规则/证据/基线演化，`active`）；分支 `L002–L007` 由 `returned`/`stopped` 记录（见 [PROJECT_MAP.md](PROJECT_MAP.md)）；科学演化系统自身演化节点 N001–N026、N029–N071 见本文件节点状态；`PROJECT_MAP` 地图登记范围为 N001–N026、N029–N056 与 N058/N060/N062（N057 迁移/审计节点未入图/网；N059 已将 N058 与 Q_GAP04 入网/图；N061 已将 N060 与 Q_GAP04 关系入网/图；N063 已将 N062 与 Q_GAP04 关系入网/图；N027/N028 为 handoff 任务编号，不是节点）。
- **领域/子项目应用线**：尚未开始（`GAP-01`）；首个真实领域问题出现时按 `GOVERNANCE.md` §6.3 从候选线/支线进入。

## 已确立科研事实与边界

| 事实/规则 | 内容 | 证据入口 |
|---|---|---|
| 科学演化定义 | E1–E6 必要条件与互斥分级；E6a 后继出处与 E6b 自主生成/选择及合成；盲评 X1–X4 | [DEFINITION.md](DEFINITION.md)、[N016 RESULT](nodes/N016-autonomy-e6/RESULT.md)、[N017 RESULT](nodes/N017-autonomy-e6-fix/RESULT.md) |
| 目标双维度 | 元目标要求自主、持续实现科学演化；每个新开始有可核验出处，且系统须依据自身结果/约束/证据/缺口生成并选择至少部分后继；外部初始/部分输入允许，不得全部后继由外部指定 | [CHARTER.md](CHARTER.md)、[N016 CASES](nodes/N016-autonomy-e6/CASES.md) |
| 证据绑定 | 强制完整 40 位 commit + 路径 + 64 位小写 SHA-256；哈希仅证明内容/版本一致，不证明结论成立 | [GOVERNANCE.md](GOVERNANCE.md) §4.1.1、[N007/N008 RESULT](nodes/N008-hash-template-fix/RESULT.md) |
| 拒绝性判断 | 不得以当前规则/复核通过/当前无证据作为不可变边界；拒绝须给出当前依据、否证/反例条件、复评触发 | [GOVERNANCE.md](GOVERNANCE.md) §6.4、[N009 RESULT](nodes/N009-revision-openness/RESULT.md) |
| 首个经验周期 | 固定快照缺陷注入：检查器检出 D1–D5（断链/坏 SHA-256/缺 RESULT/状态不一致/过期占位词），未检出 D6–D9（阅读顺序/语义措辞/短哈希/上游来源段缺失）；`SUPPORTED` 仅限九类与固定快照 | [N015 EXPERIMENT](nodes/N015-first-empirical-cycle/EXPERIMENT.md)、[results.json](nodes/N015-first-empirical-cycle/results.json) |
| C 线后继研究 N058（给定条件下） | 固定快照缺陷注入+候选确定性规则评估：H1 R8 否证（D8 注入为独立 commit 行，规则形状不匹配）；H2 R9 局部支持（D9 检出、4 干净快照 0 误报）；H3 R6 否证（旧快照 S0 干净误报/版本依赖）；H4 基线复现支持；D7 未解决；候选规则未采纳、不改 checker/基线 | [N058 EXPERIMENT](nodes/N058-c-line-checker-detection-study/EXPERIMENT.md)、[results.json](nodes/N058-c-line-checker-detection-study/results.json) |
| C 线第二轮 N060（Q_GAP04，给定条件下） | 6 固定快照/11 注入/干净对照：R6_VERSION/R8_LINE/R8_REF/R9_HEAD/R9_CONTENT 干净均 0；各注入按预注册被对应规则检出（R9_HEAD 不能检出 D9_CONTENT，R9_CONTENT 能）；D7 仍未检出；候选规则未采纳、未改 checker/基线、GAP-04 未关闭 | [N060 EXPERIMENT](nodes/N060-q-gap04-checker-rules-study/EXPERIMENT.md)、[results.json](nodes/N060-q-gap04-checker-rules-study/results.json) |
| C 线第三轮 N062（Q_GAP04 机制边界，给定条件下） | 8 固定快照/16 注入/干净对照：R6_PARSE/R7_CLAIM/R8_LINE/R8_REF/R9_HEAD/R9_CONTENT/R9_STRONG 干净均 0；D6/R6_ORDER/R8 两形态/D9_HEAD/D9_CONTENT/D9_FAKE/D7_CLAIM/D7_ORIG 按预注册检出（R9_CONTENT 漏检 D9_FAKE，R9_STRONG 检出；R7_CLAIM 仅窄矛盾）；子模块跳过边界 0 vs 未跳过 1；D7 一般语义仍未解决；候选规则未采纳、未改 checker/基线、GAP-04 未关闭 | [N062 EXPERIMENT](nodes/N062-q-gap04-boundaries-study/EXPERIMENT.md)、[results.json](nodes/N062-q-gap04-boundaries-study/results.json) |
| 网络校验器研究 N064（AI 位置自选；给定条件下） | 复用 N015 单一故障注入方法检验 `query.py validate`（固定 85 节点/115 边网络）：V1–V12 结构/引用/状态损坏 12/12 检出；V13–V21 漏检 9/9（current_position 悬空引用、edge type/reason、branch status、node kind/title、重复边、meta.version）；方法迁移可用；未改 query.py/网络，建议后继修复/限定；不证明 MW-001 REUSED/E6b/I2 | [N064 EXPERIMENT](nodes/N064-network-validator-fault-injection/EXPERIMENT.md)、[results.json](nodes/N064-network-validator-fault-injection/results.json) |
| 关系图/主线机制 | L001 主线、L002–L007 分支覆盖 N001–N018，并补登记 N019–N026、N029–N050（N027/N028 为 handoff 任务非节点）；E/D/I/N 关系与 GAP-01–07；v6 归因与地图覆盖由 N036 合并修复，N043 补 N036–N042 与 N019 线表引用，N048 补 N043–N047，N051 补 N048–N050 节点行/关系，N057 补 N051–N056 节点行/关系与能力继承审计（工具调用记录，非科学能力） | [PROJECT_MAP.md](PROJECT_MAP.md)、[N022 RESULT](nodes/N022-state-cleanup/RESULT.md)、[N031 RESULT](nodes/N031-baseline-v6-map-fix/RESULT.md)、[N036 RESULT](nodes/N036-consistency-merge/RESULT.md)、[N043 RESULT](nodes/N043-history-network-map-migration/RESULT.md) |
| 基线 | 基线 v1→v6 演化；N036 按升级规则建立 v7 并保留 v6；升级/回退须按 `BASELINE.md` | [BASELINE.md](BASELINE.md) |

## 当前未解问题 / GAP

- `GAP-01` 首个真实领域/子项目应用科学主线尚未开始；当前科学演化对象是根系统自身机制。
- `GAP-02` E6b 尚无真实无前史/多轮自主经验周期检验：N041 `INCONCLUSIVE`；N049 工程 `PARTIAL`/科学 `INCONCLUSIVE`（严格逐候选判据未满足）；N050 `SUPPORTED` 仅限 I1 预注册四项操作性判据（4/4 各 3 可操作候选、均选 `Q_E6B` 开放窗口、`provenance_sensitive_only`；目标/分支未变）；仍缺 I2 无前史窗口、目标敏感性、多轮自主选择与 `met`。
- `GAP-03` §58 五问吸收 `INCONCLUSIVE`；暂不直接吸收，复评触发见 [N011 EVALUATION-FIXED](nodes/N011-five-question-evaluation-fix/EVALUATION-FIXED.md)。
- `GAP-04` N013 检查器 fail-open 与 D6–D9 漏检；N015 已测边界，检查器通过不能替代独立复核。N058 C 线受控研究（固定 4 快照、给定条件下，非真实领域）：R9 标题存在性检出 D9 且 4 干净快照 0 误报（局部支持）；R8（截断 commit+`:path#sha256:` 引用）未检出 N015 D8（该变异截断独立固定 commit 行；否证）；R6 当前 12-token 链在 S0 误报（否证/版本依赖）；D7 未解决。N060 第二轮（Q_GAP04；6 快照/11 注入/干净对照，给定条件下）：R6_VERSION（核心链+可选 token）干净 0 且 S0/S4 D6 检出；R8_LINE 干净 0 且 S0/S4 独立 commit 行截断检出；R8_REF 干净 0 且 S0/S4 哈希引用截断检出；R9_CONTENT 干净 0、D9_CONTENT 检出而 R9_HEAD 不能；D7 仍未检出；候选规则未采纳/未改 checker，GAP-04 未关闭。N062 第三轮（Q_GAP04；8 快照/16 注入/干净对照，给定条件下）：R6_PARSE（反引号 token 解析）干净 0 且 D6/R6_ORDER 检出；R7_CLAIM（全 PASS 声明 vs 非 PASS 状态行）干净 0 且 D7_ORIG/D7_CLAIM 检出（仅窄矛盾，一般语义 D7 未解决）；R8_LINE/R8_REF 干净 0 且两形态注入检出；R9_HEAD/CONTENT/STRONG 干净 0，D9_CONTENT 仅 CONTENT/STRONG 检出，D9_FAKE 仅 STRONG 检出（弱规则漏检实证；STRONG 仍不验证真实性）；固定子模块跳过 0 误报（不跳过对照 1）；候选规则未采纳/未改 checker，GAP-04 未关闭。
- `GAP-05` N001–N003 复核轮次 3/2/2 对预算 1/1/1，历史偏差未追认。
- `GAP-06` L001–L007 线归属为对既有 N001–N018 节点记录的追溯派生，旧记录未含 line_id。
- `GAP-07` 网络仍非完整历史：N001–N056 历史活动/过程 + N058/N060/N062 C 线研究节点已覆盖（N048–N050 由 N051、N051–N056 由 N057、N058 由 N059、N060 由 N061、N062 由 N063 迁入；部分以结果/过程节点表示；N057 迁移/审计节点未入图/网）；N064（N015 故障注入方法跨问题复用）实测 `query.py validate` 检出 12 类结构/引用/状态损坏，但漏检 9 类（current_position 中 open_questions/refuted_paths 悬空引用、非法 edge type/缺 reason、非法 branch status、非法 node kind/缺 title、重复边、meta.version 类型错误）——网络“可核验”仅覆盖其结构子集，待后继修复/限定；N015/N040/N041 工具未入能力清单；lifecycle 与部分分支归属仍缺；能力继承仅工具调用审计，跨问题复用未证明；E6b I1 试验仍限域 partial，I2 未执行。2026-12-26 科研经理裁决 A/B/C 三线：A 线补网络/能力继承；B 线 N056 修订未再复核、I2 未执行；C 线完成 N058/N060/N062 三轮给定条件下研究并回流（N058 REFUTED/R9 局部支持；N060 SUPPORTED_LIMITED 限固定 6 快照/11 注入/候选规则；N062 SUPPORTED_LIMITED 限固定 8 快照/16 注入/候选规则，R7 仅窄矛盾、R9_STRONG 仍启发式、D7 一般语义未解决；规则未采纳，GAP-04 未关闭），连续闭环未证明（见 [INPUT_RULING](nodes/N057-n051-n056-network-capability-migration/INPUT_RULING_20261226.md)）。
- 详见 [PROJECT_MAP.md](PROJECT_MAP.md) §4。

## 科研方法资产（当前输入）

| 方法 ID | 资产 | 状态 | 当前用法/边界 |
|---|---|---|---|
| `MW-001` | [多窗口科研协作：共同历史驱动的连续科研能力](science/MULTI_WINDOW_COLLABORATION.md) | `RECORDED`（未在本仓库 `REUSED`） | 记录共同历史、角色独立、生产性复核、成果继承、方法跨轮继承与失败识别；本仓库尚未完成跨问题实际复用，不宣称已稳定能力 |

- 当前尚无节点记录实际复用 `MW-001` 并产生结果，因此状态保持 `RECORDED`；每次节点按 `GOVERNANCE.md` §2.2/模板 §13 声明继承方法/消费证据或代码/改变决定。

## 当前执行入口

- **科学节点状态**：N001–N026、N029–N069 已裁定或按预算停止；N072 仅预注册 `PENDING`（v2 修订待新独立预注册审查与明确运行授权；未生成输入/未运行）；N071 工程/治理 `PARTIAL`/科学 `INCONCLUSIVE`（复核发现条件/环境泄漏与单对无归因；N070/N071 正式回流暂缓）；N070 工程/治理 `PARTIAL`（1/1 轮独立复核 PARTIAL：第二轮真实消费/候选运行时生成未证明；不签发 PASS，暂缓正式网络回流）；N069 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，5 MINOR 已修订、4 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`；`query.py validate` 9 类漏检已修复并通过 21 例/历史回归）；N068 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，6 MINOR 已修订、3 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`；`bots/` 长期独立科学顾问组合角色卡）；N067 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，4 MINOR 已修订、2 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`；AGENTS.md 科研经理角色/继承/增量准入判据与角色卡回链）；N066 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，2 MAJOR/4 MINOR 已修订、1 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`；`bots/` 角色卡与项目规范分离）；N065 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，3 MINOR 文档/入口发现已在 `9835fd2890d4b8305d3e60754ba0f2afa941abc1` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；`bots/` 角色职责卡）；N064 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，4 MINOR 已修订、3 NOTE 记录未再复核，不签发 PASS；科学/经验 `SUPPORTED_LIMITED` 限定固定网络快照/21 类损坏/当前 validate；方法迁移为 I1 给定条件复用证据）；N063 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，3 MINOR 文档/入口发现已在 `c86d83f4dabacf554443a20e22b7239a5c8e0986` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；N062/Q_GAP04 关系已入网/图）；N062 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，3 MINOR 文档/入口发现已在 `129b427a6f8e20f060d309279e1d5ee591d9f2bf` 修订、2 NOTE 限制记录未再复核，不签发 PASS；科学/经验 `SUPPORTED_LIMITED` 限定固定 8 快照/16 注入/候选规则；R7 仅窄矛盾、R9_STRONG 仍启发式、D7 一般语义未解决；规则未采纳、GAP-04 未关闭）；N061 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，2 MINOR 文档口径发现已在 `9a2f7594f0bb441ce8d6f2a27c131012c5362d4f` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；N060/Q_GAP04 关系已入网/图）；N060 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，MAJOR 以复核后 baseline 补充记录、MINOR/NOTE 修订未再复核，不签发 PASS；科学/经验 `SUPPORTED_LIMITED` 限定固定 6 快照/注入/候选规则；候选规则未采纳、GAP-04 未关闭）；N059 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，文档口径发现已在 `0d377a9105c247b81744a8775c64e250faecd196` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；N058/Q_GAP04 已入网/图）；N058 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，文档/口径发现已在 `77dd94575e181a7ac4cf155365c13ecafecf8a09` 修订但未再复核，不签发 PASS；科学/经验 `REFUTED` 复合假设否证/H2 R9 局部支持；固定快照给定条件下、非真实领域）；N057 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，发现已在 `590360aab3e8597caa3ce8aea9c3591dd1f76427` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；N058 已补其预注册输入引用；A 线 N051–N056 网络/地图迁移与能力继承审计）；N056 工程/治理 `PARTIAL`（1/1 轮独立上下文 AI 复核 PARTIAL，7 项发现已在 `5d1951d7ce811b81ced5a9c858158e3a151422ac` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；不启动 I2）；N055 工程/治理 `PARTIAL`（复核 1/1 轮 PARTIAL，3 项阻塞已在修订提交更正但未再复核，不得据此启动 I2；科学/经验 `N/A`）；N054 工程/治理 `PASS`（限定范围：设计文档层面；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；不改变 N053 `PARTIAL`/I2 未执行/E6b `partial`）；N053 工程/治理 `PARTIAL`（复核 1/1 轮 PARTIAL，1 项阻塞已在修订提交更正但未再复核；科学/经验 `N/A`）；N052 工程/治理 `PASS`（限定范围，1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；I2 handoff 任务待独立窗口执行；I1 降级结果已消费、I2 未通过）；N051 工程/治理 `PASS`（限定范围，1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N050 工程/治理 `PASS`（限定范围，1 轮独立上下文 AI 复核 PASS）；科学/经验 `SUPPORTED` 仅限 I1 预注册操作性判据；N049 工程/治理 `PARTIAL`（1/1 轮复核 PARTIAL，原始输出已补存、判据已更正但未再复核）；科学/经验 `INCONCLUSIVE`（限 I1）；N048 工程/治理 `PASS`（限定范围，1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N047 工程/治理 `PASS`（限定范围，1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N046 工程/治理 `PASS`（限定范围，1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N045 工程/治理 `PASS`（限定范围，1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N044 工程/治理 `PARTIAL`（1/1 轮复核 PARTIAL，3 项阻塞已在修正提交更正但未再复核；科学/经验 `N/A`）；N043 工程/治理 `PASS`（限定范围，1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N041 工程/治理 `PARTIAL`（复核 1/1 轮 PARTIAL，收尾已更正记录但未再复核）、科学/经验 `INCONCLUSIVE`；N042 工程/治理 `PASS`（限定范围，1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N033 设计仅提案未采纳。
- **协作交接状态**：任务定义、固定结果路径与写回目标见 [`handoffs/README.md`](handoffs/README.md)（纯导航，不维护逐任务状态）及各任务文件；构造窗口消费后在任务文件末尾追加消费记录。读取同一仓库的窗口即可看到任务；不要求自动派发。任务可见不代表另一窗口已实际读取、执行或直接回写。
- **下一步科学工作**：动态证据已由独立窗口消费于 `0904679bb688d87e589da2015ded4f09e9f80fff`（工程/治理 `PARTIAL` 限动态证据消费；16 项测试原始输出/48 目录清单/33 artifact 清单被读取核对；未独立重跑）。按该审计 §7 裁决，环境证据达到可另行预注册评估资格但不授予运行授权；N072 预注册 v1 经独立预注册审查 `0ed9b9d82be66d0a7722e28c05d5e7271aa47131` 为 `PARTIAL`（不建议直接授权；MAJOR-1/2、MODERATE-3/4/5、MINOR-1/2/4），已修订为 v2 于 `45344af681c5bbe57fb352fe9d4e1631228ef2d6`（`PREREGISTRATION.md` + `CODEBOOK.md` + `PREREGISTRATION_REVISION.md`；`RESULT.md` 仍 `PENDING`：未生成输入、未运行、未回流），**等待新的独立预注册审查（任务 `handoffs/20261227-n072-prereg-review-2.md`）与明确运行授权**；通过前不启动 N072、不重跑受污染结果消费实验、不回流 N070/N071。之后在有明确角色指派下，按 2026-12-26 科研经理裁决三线推进：A 线（历史网络/能力继承）本节点 N057 继续补工具清单/lifecycle/分支归属；B 线须另立新工作包（新预注册+新复核预算）对 N056 修订版 `5d1951d7...` 复核通过后才可进入 I2 执行预注册，无隔离环境须标 I1/停止；C 线（真实演化闭环）须另立预注册，从固定历史缺口/反例/不确定结果选可检验问题并标明“给定条件下研究推进”，不得制造真实领域结论或冒称无前史自主性。先按 `GOVERNANCE.md` §3 预注册，禁止无出处启动；未获角色指派前窗口默认只读恢复并确认。
- **下一步协作工作**：按 `HANDOFF.md` 与 `handoffs/README.md` 完成已登记任务的读取、执行、结果提交和后继消费；分别记录每一环节的实际证据，不以文档存在代替实际接力。
- 多窗口接入先读 [HANDOFF.md](HANDOFF.md) 与 [science/README.md](science/README.md)；任何新开始须有可核验出处；任何拒绝/不吸收/不改变按 §6.4 给否证与复评条件。
- 本仓库尚未被证明具备完整科学演化能力；机器能力/真实领域结论尚未建立。

## 节点状态

| 节点 | 结果 |
|---|---|
| N001 | `PASS`；定义科学演化 |
| N002 | `PASS`；从定义推出治理 |
| N003 | `PASS`；结构职责 |
| N004 | `PARTIAL` 停止；出处修订方向有效但定义/案例歧义 |
| N005 | `PARTIAL` 停止；修复未彻底 |
| N006 | `PASS`；完成 E4/E6/盲评/勘误修复 |
| N007 | `PARTIAL` 停止；哈希规则已过核心，模板字段缺口 |
| N008 | `PASS`；修复模板哈希证据字段，强制 commit+SHA-256 生效 |
| N009 | `PASS`；暂定判断/拒绝性结论规则 |
| N010 | `PARTIAL` 停止；§58 五问评估 `INCONCLUSIVE` |
| N011 | `PASS`；修复评估精度，最终裁定 `INCONCLUSIVE` |
| N012 | `PASS`；远端多窗口协作入口 |
| N013 | `PASS`；角色默认只读规则与文档校验器 |
| N014 | `PASS`；基线 v1 与升级/回退规则 |
| N015 | `PASS`；首个经验周期：检查器检出边界（`SUPPORTED`，仅限九类与固定快照） |
| N016 | `PARTIAL` 停止；恢复自主与出处双维度并拆分 E6 |
| N017 | `PASS`；修复 N016 入口一致性并完成双维度修订（基线 v2） |
| N018 | `PASS`；科学演化关系图与主线/支线规则（基线 v3） |
| N019 | `PARTIAL` 停止；科学演化系统自身演化关系图修正 |
| N020 | `PARTIAL` 停止；地图证据字段与入口状态修复 |
| N021 | `PARTIAL` 停止；N020 残留入口矛盾修复 |
| N022 | `PASS`；入口待复核/升级表述统一（基线 v4） |
| N023 | `PASS`；science 资产层、科研 CURRENT/HANDOFF 与方法继承（基线 v5；见 `nodes/N023-science-collab/RESULT.md`） |
| N024 | `PASS`（限定范围）；PR #1 已合并；独立复核建议 `LIMITED PASS`，完整 main 工作树复跑通过（见 [RESULT](nodes/N024-handoff-relay-closure/RESULT.md)） |
| N025 | `PASS`（限定范围）；STRUCTURE.md 补充 `handoffs/` 目录职责，独立复核通过（见 [RESULT](nodes/N025-handoffs-structure/RESULT.md)） |
| N026 | `PASS`（工程/治理，限定范围）；科学/经验 `REFUTED`；由 PR001 阴性结果驱动的后继经验周期，独立复核通过（见 [RESULT](nodes/N026-pr001-successor-cycle/RESULT.md)） |
| N029 | `PASS`（限定范围）；按 chatgpt_asm 模式修正 handoff 索引状态协议，独立复核通过（见 [RESULT](nodes/N029-handoff-state-protocol/RESULT.md)） |
| N030 | `PARTIAL`；地图 N025/N029 线归属与节点结果冲突，独立复核阻断，未建基线 v6（见 [RESULT](nodes/N030-baseline-v6-map-sync/RESULT.md)） |
| N031 | `PASS`（限定范围）；修正 N025/N029 地图线归属并建立基线 v6（保留 v5），独立复核通过（见 [RESULT](nodes/N031-baseline-v6-map-fix/RESULT.md)） |
| N032 | `PARTIAL`（限定范围）；全项目静态完整性审计与确定性入口修复；本轮未能运行本地检查器/测试，待独立复核（见 [RESULT](nodes/N032-repository-integrity-audit/RESULT.md)） |
| N033 | `PASS`（限定范围，提案）；科学演化运行与自演化详细设计，独立上下文复核通过，未采纳（见 [RESULT](nodes/N033-scientific-evolution-design/RESULT.md)） |
| N034 | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅固定合成任务）；最小因果闭环与结果驱动后继对照实验，独立复核通过（见 [RESULT](nodes/N034-causal-loop-experiment/RESULT.md)） |
| N035 | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅受控原型）；从空白开始的最小科学思维与自我修正原型，独立复核通过（见 [RESULT](nodes/N035-thinking-evolution-prototype/RESULT.md)） |
| N036 | `PASS`（限定范围）；合并修复地图/入口一致性、N033 九项修订裁决与当前版本复跑，独立复核通过，建立基线 v7（见 [RESULT](nodes/N036-consistency-merge/RESULT.md)） |
| N037 | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅受控原型）；多候选表示/方法选择与问题选择原型，独立复核通过（见 [RESULT](nodes/N037-method-question-selection/RESULT.md)） |
| N038 | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅受控合成任务）；未知变化时点/规则下的全联合模型选择与查询 EIG，独立复核通过（见 [RESULT](nodes/N038-full-joint-change-detection/RESULT.md)） |
| N039 | `PASS`（工程/治理，限定范围）；科学/经验 `SUPPORTED`（仅 PR001 固定数据）；候选方法选择与随机化留出评估，独立复核通过（见 [RESULT](nodes/N039-pr001-method-selection/RESULT.md)） |
| N040 | `PASS`（工程/治理，限定范围）；科研推演网络最小核心、查询接口与能力清单，独立复核通过（见 [RESULT](nodes/N040-research-network-core/RESULT.md)） |
| N041 | `PARTIAL`（工程/治理：复核 1/1 轮 PARTIAL，收尾已更正记录但未再复核；科学/经验 `INCONCLUSIVE`）；网络修正、AI 实际使用与上下文反事实测试（见 [REVIEW](nodes/N041-network-use-counterfactual/REVIEW.md)、[RESULT](nodes/N041-network-use-counterfactual/RESULT.md)） |
| N042 | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N001–N041 科研历史重建第一轮证据审计（见 [REVIEW](nodes/N042-history-reconstruction-audit/REVIEW.md)、[RESULT](nodes/N042-history-reconstruction-audit/RESULT.md)） |
| N043 | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N036–N042 科研历史迁入地图与科研推演网络（见 [REVIEW](nodes/N043-history-network-map-migration/REVIEW.md)、[RESULT](nodes/N043-history-network-map-migration/RESULT.md)） |
| N044 | `PARTIAL`（工程/治理：1/1 轮复核 PARTIAL，3 项阻塞已在修正提交更正但未再复核；科学/经验 `N/A`）；历史网络的无前史上下文消费验证与剩余缺口审计（见 [REVIEW](nodes/N044-history-network-consumption-validation/REVIEW.md)、[RESULT](nodes/N044-history-network-consumption-validation/RESULT.md)） |
| N045 | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N044 阻塞修正核验与网络状态语义最小实施（见 [REVIEW](nodes/N045-status-semantics-implementation/REVIEW.md)、[RESULT](nodes/N045-status-semantics-implementation/RESULT.md)） |
| N046 | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N009 历史迁入与非法状态字段校验测试补强（见 [REVIEW](nodes/N046-n009-migration-and-invalid-status-tests/REVIEW.md)、[RESULT](nodes/N046-n009-migration-and-invalid-status-tests/RESULT.md)） |
| N047 | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；剩余历史活动迁入科研推演网络（见 [REVIEW](nodes/N047-remaining-history-network-migration/REVIEW.md)、[RESULT](nodes/N047-remaining-history-network-migration/RESULT.md)） |
| N048 | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N043–N047 近期历史迁入网络与 PROJECT_MAP 覆盖更新（见 [REVIEW](nodes/N048-recent-history-and-map-coverage/REVIEW.md)、[RESULT](nodes/N048-recent-history-and-map-coverage/RESULT.md)） |
| N049 | `PARTIAL`（工程/治理：1/1 轮复核 PARTIAL，原始输出已补存、判据已更正但未再复核；科学/经验 `INCONCLUSIVE` 限 I1）；开放候选生成与关键证据消融的 E6b 上下文试验（见 [REVIEW](nodes/N049-e6b-open-generation-ablation-test/REVIEW.md)、[RESULT](nodes/N049-e6b-open-generation-ablation-test/RESULT.md)） |
| N050 | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `SUPPORTED` 仅限 I1 预注册操作性判据）；E6b 开放候选生成的严格复制试验（I1，4 会话）（见 [REVIEW](nodes/N050-e6b-strict-open-generation-replication/REVIEW.md)、[RESULT](nodes/N050-e6b-strict-open-generation-replication/RESULT.md)） |
| N051 | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`）；N048–N050 近期活动迁入网络与 PROJECT_MAP 覆盖更新（见 [REVIEW](nodes/N051-recent-n048-n050-network-map-migration/REVIEW.md)、[RESULT](nodes/N051-recent-n048-n050-network-map-migration/RESULT.md)） |
| N052 | `PASS`（工程/治理，限定范围；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；I2 任务未执行）；成果回流修正、网络数据质量清理与 I2 无前史验证交接（见 [REVIEW](nodes/N052-return-flow-data-quality-and-i2-handoff/REVIEW.md)、[RESULT](nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md)） |
| N053 | `PARTIAL`（工程/治理：复核 1/1 轮 PARTIAL，1 项阻塞已在修订提交更正但未再复核；科学/经验 `N/A`）；修订真正 I2 无前史窗口自主性验证设计（仅设计，不执行）（见 [REVIEW](nodes/N053-i2-revised-experiment-design/REVIEW.md)、[RESULT](nodes/N053-i2-revised-experiment-design/RESULT.md)） |
| N054 | `PASS`（工程/治理，限定范围：设计文档层面；1 轮独立上下文 AI 复核 PASS；科学/经验 `N/A`；不改变 N053 `PARTIAL`/I2 未执行/E6b `partial`）；N053 修订版 I2 设计的独立复核验证（见 [REVIEW](nodes/N054-n053-revised-design-verification/REVIEW.md)、[RESULT](nodes/N054-n053-revised-design-verification/RESULT.md)） |
| N055 | `PARTIAL`（工程/治理：复核 1/1 轮 PARTIAL，3 项阻塞已在修订提交更正但未再复核，不得据此启动 I2；科学/经验 `N/A`）；真正 I2 验证的准备包实现（见 [REVIEW](nodes/N055-i2-preparation-package/REVIEW.md)、[RESULT](nodes/N055-i2-preparation-package/RESULT.md)） |
| N056 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，7 项发现已在 `5d1951d7ce811b81ced5a9c858158e3a151422ac` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；不启动 I2）；N055 I2 准备包的后继修订与语义边界/源漂移修复（见 [REVIEW](nodes/N056-i2-package-revision/REVIEW.md)、[REVISION](nodes/N056-i2-package-revision/REVISION.md)、[RESULT](nodes/N056-i2-package-revision/RESULT.md)） |
| N057 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，发现已在 `590360aab3e8597caa3ce8aea9c3591dd1f76427` 修订但未再复核，不签发 PASS；科学/经验 `N/A`；未执行 I2/C 线）；科研经理 2026-12-26 三线裁决后 A 线：N051–N056 活动回流网络/地图与机器能力继承审计（见 [REVIEW](nodes/N057-n051-n056-network-capability-migration/REVIEW.md)、[REVISION](nodes/N057-n051-n056-network-capability-migration/REVISION.md)、[RESULT](nodes/N057-n051-n056-network-capability-migration/RESULT.md)） |
| N058 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，文档/口径发现已在 `77dd94575e181a7ac4cf155365c13ecafecf8a09` 修订但未再复核，不签发 PASS；科学/经验 `REFUTED` 复合假设否证/H2 R9 局部支持；固定快照给定条件下、非真实领域）；C 线后继研究：D6/D8/D9 确定性规则检出与误报评估（见 [REVIEW](nodes/N058-c-line-checker-detection-study/REVIEW.md)、[REVISION](nodes/N058-c-line-checker-detection-study/REVISION.md)、[RESULT](nodes/N058-c-line-checker-detection-study/RESULT.md)） |
| N059 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，文档口径发现已在 `0d377a9105c247b81744a8775c64e250faecd196` 修订但未再复核，不签发 PASS；科学/经验 `N/A`）；N058 结果回流科研推演网络/地图（N058 节点/Q_GAP04/2 边/地图/测试）与 N058 勘误（见 [REVIEW](nodes/N059-n058-network-flowback-and-errata/REVIEW.md)、[REVISION](nodes/N059-n058-network-flowback-and-errata/REVISION.md)、[RESULT](nodes/N059-n058-network-flowback-and-errata/RESULT.md)） |
| N060 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，MAJOR 以复核后 baseline 补充记录、MINOR/NOTE 修订未再复核，不签发 PASS；科学/经验 `SUPPORTED_LIMITED`（限定固定 6 快照/11 注入/候选规则；非真实领域；D7 未解决；规则未采纳、GAP-04 未关闭））；Q_GAP04 下一轮 C 线受控研究：版本感知 R6、R8 双形态、R9 标题/内容（见 [REVIEW](nodes/N060-q-gap04-checker-rules-study/REVIEW.md)、[REVISION](nodes/N060-q-gap04-checker-rules-study/REVISION.md)、[RESULT](nodes/N060-q-gap04-checker-rules-study/RESULT.md)） |
| N061 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，2 MINOR 文档口径发现已在 `9a2f7594f0bb441ce8d6f2a27c131012c5362d4f` 修订但未再复核，不签发 PASS；科学/经验 `N/A`）；N060 结果回流科研推演网络/地图（N060 节点/Q_GAP04 关系/测试）（见 [REVIEW](nodes/N061-n060-network-flowback/REVIEW.md)、[REVISION](nodes/N061-n060-network-flowback/REVISION.md)、[RESULT](nodes/N061-n060-network-flowback/RESULT.md)） |
| N062 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，3 MINOR 文档/入口发现已在 `129b427a6f8e20f060d309279e1d5ee591d9f2bf` 修订、2 NOTE 限制记录未再复核，不签发 PASS；科学/经验 `SUPPORTED_LIMITED` 限定固定 8 快照/16 注入/候选规则；R7 仅窄矛盾、R9_STRONG 仍启发式、D7 一般语义未解决；规则未采纳、GAP-04 未关闭）；Q_GAP04 第三轮 C 线受控研究：R7 一致性、R9 强内容、R6 token 解析与子模块边界（见 [REVIEW](nodes/N062-q-gap04-boundaries-study/REVIEW.md)、[REVISION](nodes/N062-q-gap04-boundaries-study/REVISION.md)、[RESULT](nodes/N062-q-gap04-boundaries-study/RESULT.md)） |
| N063 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，3 MINOR 文档/入口发现已在 `c86d83f4dabacf554443a20e22b7239a5c8e0986` 修订但未再复核，不签发 PASS；科学/经验 `N/A`）；N062 结果回流科研推演网络/地图（N062 节点/Q_GAP04 关系/测试）（见 [REVIEW](nodes/N063-n062-network-flowback/REVIEW.md)、[REVISION](nodes/N063-n062-network-flowback/REVISION.md)、[RESULT](nodes/N063-n062-network-flowback/RESULT.md)） |
| N064 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，4 MINOR 已修订、3 NOTE 记录未再复核，不签发 PASS；科学/经验 `SUPPORTED_LIMITED` 限定固定网络快照/21 类损坏/当前 validate；方法迁移为 I1 给定条件复用证据；非真实领域）；AI 位置自选研究：N015 故障注入方法跨问题复用，网络校验器 `query.py validate` 损坏检出边界（见 [REVIEW](nodes/N064-network-validator-fault-injection/REVIEW.md)、[REVISION](nodes/N064-network-validator-fault-injection/REVISION.md)、[RESULT](nodes/N064-network-validator-fault-injection/RESULT.md)） |
| N065 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，3 MINOR 文档/入口发现已在 `9835fd2890d4b8305d3e60754ba0f2afa941abc1` 修订但未再复核，不签发 PASS；科学/经验 `N/A`）；`bots/` 角色职责卡（科研经理/独立复核/构造窗口）与 STRUCTURE §2.5（见 [REVIEW](nodes/N065-bot-role-definitions/REVIEW.md)、[REVISION](nodes/N065-bot-role-definitions/REVISION.md)、[RESULT](nodes/N065-bot-role-definitions/RESULT.md)） |
| N066 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，2 MAJOR/4 MINOR 已修订、1 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`）；`bots/` 角色卡与项目规范分离（见 [REVIEW](nodes/N066-bot-role-card-separation/REVIEW.md)、[REVISION](nodes/N066-bot-role-card-separation/REVISION.md)、[RESULT](nodes/N066-bot-role-card-separation/RESULT.md)） |
| N067 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，4 MINOR 已修订、2 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`）；科研经理角色与科研继承/增量准入判据（`AGENTS.md` 新节 + `bots/research-manager.md` 回链 + 模板九问映射；见 [REVIEW](nodes/N067-research-manager-inheritance-criteria/REVIEW.md)、[REVISION](nodes/N067-research-manager-inheritance-criteria/REVISION.md)、[RESULT](nodes/N067-research-manager-inheritance-criteria/RESULT.md)） |
| N068 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，6 MINOR 已修订、3 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`）；`bots/` 长期独立科学顾问组合角色卡（G 组合；见 [REVIEW](nodes/N068-bots-scientific-advisory-panel/REVIEW.md)、[REVISION](nodes/N068-bots-scientific-advisory-panel/REVISION.md)、[RESULT](nodes/N068-bots-scientific-advisory-panel/RESULT.md)） |
| N069 | `PARTIAL`（工程/治理：1/1 轮独立上下文 AI 复核 PARTIAL，5 MINOR 已修订、4 NOTE 记录未再复核，不签发 PASS；科学/经验 `N/A`）；修复 `query.py validate` 已实证的 9 类漏检（九问节点；21 例全检出/历史快照回归；见 [REVIEW](nodes/N069-validator-miss-fix/REVIEW.md)、[REVISION](nodes/N069-validator-miss-fix/REVISION.md)、[RESULT](nodes/N069-validator-miss-fix/RESULT.md)） |
| N070 | `PARTIAL`（工程/治理：1/1 轮独立复核 PARTIAL；MAJOR：第二轮 round2_used_result 仅脚本自检/固定候选，未证明真实消费结果重新推演；固定历史/位置/R9_STRONG 两变体绕过/受控副本查询烟测保留；不签发 PASS，暂缓正式网络回流；科学/经验 `N/A`；见 [REVIEW](nodes/N070-network-driven-research-pilot/REVIEW.md)、[RESULT](nodes/N070-network-driven-research-pilot/RESULT.md)） |
| N071 | `PARTIAL`（工程/治理：1/1 独立复核 PARTIAL；科学/经验 `INCONCLUSIVE`；2 MAJOR（路径/目录名+gitStatus 泄露实验身份、单对无重复/盲化使 H3 严格归因不成立）+4 MINOR；正式网络回流暂缓；见 [REVIEW](nodes/N071-second-round-result-consumption/REVIEW.md)、[REVISION](nodes/N071-second-round-result-consumption/REVISION.md)、[RESULT](nodes/N071-second-round-result-consumption/RESULT.md)） |
| N072 | `PENDING`（仅预注册；等待独立预注册审查与明确运行授权；未生成输入/未运行实验；见 [PREREGISTRATION](nodes/N072-neutral-result-consumption-placebo/PREREGISTRATION.md)、[RESULT](nodes/N072-neutral-result-consumption-placebo/RESULT.md)） |
