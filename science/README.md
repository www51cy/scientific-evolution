# Science：科研内容与方法资产入口

> **对象契约**：类型=科研资产索引；初衷=为根项目科学演化系统提供科研结论、经验周期、方法经验与审计报告的集中入口；职责=索引科研资产与来源、状态和证据边界；边界=不是权威来源、不替代 `nodes/` 固定证据、`GOVERNANCE.md` 裁定、`PROJECT_MAP.md` 推演关系或子项目原始数据，不是运行授权或状态机。

## 目录职责

- `science/`：根项目的科研内容、经验周期报告、方法经验资产、独立审计/复算报告索引；
- `nodes/`：节点过程记录（预注册、结果、复核、裁定）；
- 子项目（`qlib/`、`nautilus_trader/`、`scientific_evolution_pilot/`）：实现、数据与原始证据；
- `PROJECT_MAP.md`：科研问题/主线/支线/节点/成果/反证/方法之间的推演关系；
- `CURRENT.md` / `HANDOFF.md`：当前科研事实、未解问题、执行入口与最小交接；
- `BASELINE.md`：规范版本基线。

## 方法与经验资产

| ID | 资产 | 状态 | 说明 |
|---|---|---|---|
| `MW-001` | [多窗口科研协作：共同历史驱动的连续科研能力](MULTI_WINDOW_COLLABORATION.md) | `RECORDED`（未在本仓库 `REUSED`） | 来自上游发源地经验文档；记录共同历史、角色独立、成果继承、方法跨轮继承与失败识别；尚未在本仓库完成跨问题实际复用验证 |

## 已发生的科研/经验成果索引

| 成果 | 内容摘要 | 证据 |
|---|---|---|
| 首个经验周期 N015 | 固定快照上九类缺陷注入：检查器检出 D1–D5（断链、错误 SHA-256、缺文件、状态表不一致、过期占位词），未检出 D6–D9（阅读顺序漂移、语义状态措辞错误、短哈希、上游来源缺失）；科学裁定 `SUPPORTED`（仅限九类与固定快照） | [N015 EXPERIMENT](../nodes/N015-first-empirical-cycle/EXPERIMENT.md)、[results.json](../nodes/N015-first-empirical-cycle/results.json)、[RESULT](../nodes/N015-first-empirical-cycle/RESULT.md) |
| 定义与判据 | E1–E6 必要条件、E6a 后继出处/E6b 自主生成与选择及合成；分级与盲评案例 X1–X4 | [DEFINITION.md](../DEFINITION.md)、[N016 CASES](../nodes/N016-autonomy-e6/CASES.md)、[N016 RESULT](../nodes/N016-autonomy-e6/RESULT.md)、[N017 RESULT](../nodes/N017-autonomy-e6-fix/RESULT.md) |
| 证据与基线演化 | 强制完整 commit + SHA-256；基线 v1→v6 演化，N036 依规则建立 v7；升级/回退规则保留 | [GOVERNANCE.md](../GOVERNANCE.md) §4.1.1、[BASELINE.md](../BASELINE.md)、[N007/N008 RESULT](../nodes/N008-hash-template-fix/RESULT.md)、[N014 RESULT](../nodes/N014-baseline-v1/RESULT.md)、[N036 RESULT](../nodes/N036-consistency-merge/RESULT.md) |
| 科学演化系统自身的关系图 | 当前主线 L001、分支 L002–L007；节点/关系/GAP 当前范围以 `PROJECT_MAP.md` 为准（历史首次追溯 N001–N018；N019–N026、N029–N042 已按固定结果补登记/修正；N027/N028 为 handoff 任务非节点） | [PROJECT_MAP.md](../PROJECT_MAP.md)、[N019–N022 记录](../nodes/N022-state-cleanup/RESULT.md)、[N036 RESULT](../nodes/N036-consistency-merge/RESULT.md) |

| 科研推演网络最小核心（N040–N063） | 根初衷→问题/实验/结果/失败/回流/开放问题/能力节点的机器可读网络、只读查询与能力探针；N042 历史审计、N043 迁入 N032/N033/N036–N042 活动节点、N046 迁入 N009、N047 迁入 N001–N003/N010–N018/N023–N025/N029/N034–N035、N048 迁入 N043–N047、N051 迁入 N048–N050、N057 迁入 N051–N056 并记录能力继承审计（仅工具调用），N052 数据质量修正，N059 迁入 N058 C 线研究节点与 Q_GAP04（REFUTED/R9 局部支持），N061 迁入 N060 C 线第二轮研究节点与 Q_GAP04 关系（SUPPORTED_LIMITED 限域），N063 迁入 N062 C 线第三轮研究节点与 Q_GAP04 关系（SUPPORTED_LIMITED 限域）；仍非完整历史 | [science/network/README.md](network/README.md)、[network.json](network/network.json)、[N043 RESULT](../nodes/N043-history-network-map-migration/RESULT.md)、[N050 RESULT](../nodes/N050-e6b-strict-open-generation-replication/RESULT.md)、[N051 RESULT](../nodes/N051-recent-n048-n050-network-map-migration/RESULT.md)、[N052 RESULT](../nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md)、[N057 RESULT](../nodes/N057-n051-n056-network-capability-migration/RESULT.md)、[N058 RESULT](../nodes/N058-c-line-checker-detection-study/RESULT.md)、[N060 RESULT](../nodes/N060-q-gap04-checker-rules-study/RESULT.md)、[N062 RESULT](../nodes/N062-q-gap04-boundaries-study/RESULT.md) |

## 边界与维护

- 科学资产须链接固定节点/提交/证据；方法经验与实证结果分开标注；`RECORDED` 不能写成 `REUSED`。
- 新科研资产应按 `GOVERNANCE.md` 预注册/证据要求记录；方法资产按 `GOVERNANCE.md` 方法跨轮继承条款更新。
- 本入口是派生导航，不覆盖证据、阴性结果或裁定；与本目录链接的节点/子项目冲突时以固定证据为准。
