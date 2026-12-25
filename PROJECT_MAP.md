# Project Map：科学演化系统自身的演化关系图

> **对象契约**：类型=科学演化关系图（派生视图）；初衷=记录根项目自身如何提出问题、产生证据/反证、修正定义与规则并形成后继，避免把机制演化记录成工单或误判为空；职责=记录根科学问题、科学主线 L001、分支 L002–L007、节点归属、E/D/I/N 关系与 GAP/UNKNOWN；边界=不是权威来源、不是运行授权、不是许可/状态机，不替代 `nodes/` 固定证据与 `GOVERNANCE.md`；与固定提交/节点记录冲突时以后者为准。

## 1. 根与科学问题

- **根目的**（[CHARTER.md](CHARTER.md)）：从空白开始，建设一个能够**自主、持续**实现科学演化的系统；每个新开始有可核验出处，且系统须依据自身结果/约束/证据/缺口生成并选择至少部分后继。
- **根科学问题**：**科学演化系统如何实现自主、持续的科学演化？**
  该问题不是等子项目出现才开始：本仓库对“科学演化”的定义、判据、治理、证据规则、协作、基线与关系图的提出—检验—反驳—修订，就是科学演化系统自身的科学演化。
- **当前主动科学主线**：`L001` — 科学演化系统自身机制/规则/证据/基线的持续演化（`active`）。
- **当前基线**：见 [BASELINE.md](BASELINE.md)（基线版本与升级状态以 `BASELINE.md` 当前记录为准；历史版本保留）。

## 2. 科学主线与分支

全部 N001–N018 为科学演化系统自身演化节点，不再标为“非科学历史”；每条线记录最小字段：`line_id / line_type / parent_line / question / origin_ref / status / node_refs / current_state / transition_ref`。

| line_id | 类型 | 父线 | 承载问题 | `origin_ref`（来源） | 状态 | 节点 | 当前状态 | `transition_ref`（转换/结果） |
|---|---|---|---|---|---|---|---|---|
| `L001` | mainline | 根科学问题 | 科学演化系统自身机制/规则/证据/基线如何持续演化 | `CHARTER.md` 元目标与根科学问题；`nodes/N001-define-scientific-evolution/PREREGISTRATION.md`、`nodes/N002-governance/PREREGISTRATION.md`、`nodes/N003-structure/PREREGISTRATION.md` | `active` | N001, N002, N003 | 定义 E1–E6、治理、结构职责已建立；N001–N003 为奠基主线段，后续分支结果返回并更新其规则/基线 | 奠基节点 `N001/N002/N003 RESULT.md`；当前 active，无归档主线；分支返回按 L002–L007 `transition_ref` |
| `L002` | branch | L001 | 出处与自主性：如何区分并同时保留“可核验出处”和“系统自主生成/选择后继” | `nodes/N004-provenance-revision/PREREGISTRATION.md`（委方纠正，REPORTED/记录）；`nodes/N016-autonomy-e6/PREREGISTRATION.md`（目标偏差独立裁定） | `returned` | N004, N005, N006, N016, N017 | N004/N005 失败并停止；N006 PASS 返回出处规则；N016 失败、N017 PASS 恢复自主+出处双维度并更新基线 v2 | `N006 RESULT.md`、`N017 RESULT.md` 结果返回 L001；`N016 REVIEW.md`/`N017 REVIEW.md` 复核记录；旧线/失败记录保留 |
| `L003` | branch | L001 | 证据与版本完整性：如何强制固定 commit + SHA-256、防止模板遗漏 | `nodes/N007-hash-evidence-binding/PREREGISTRATION.md`（委方指出的固定版本/哈希要求） | `returned` | N007, N008 | N007 核心规则通过但模板缺口 PARTIAL 停止；N008 PASS 修复模板，规则返回主线 | `N007 RESULT.md`、`N008 RESULT.md` 与 `N007/N008 REVIEW.md`；旧失败记录保留 |
| `L004` | branch | L001 | 拒绝性判断与修订开放性：如何避免用“当前无证据/现行规则”冻结改变 | `nodes/N009-revision-openness/PREREGISTRATION.md`（实际错误与 N009 复核） | `returned` | N009 | N009 PASS，加入暂定判断、拒绝性结论可推翻规则，返回主线 | `N009 RESULT.md`/`REVIEW.md`；规则并入 `GOVERNANCE.md` §6.4、`AGENTS.md`、模板 §11 |
| `L005` | branch | L001 | 是否吸收上游 §58 五问：差异、失败审计与决策规则 | `nodes/N010-five-question-evaluation/PREREGISTRATION.md`（上游 `/root/chatgpt_asm/AGENTS.md` §58，REPORTED；N009 后评估需求） | `stopped` | N010, N011 | N010 PARTIAL 停止；N011 PASS 修复精度，科学/经验裁定 `INCONCLUSIVE`；暂不直接吸收，保留复评条件 | `N010 RESULT.md`、`N011 RESULT.md`、`N011 EVALUATION-FIXED.md`；停止不等于永久关闭，复评触发见修正版 §5 |
| `L006` | branch | L001 | 远端多窗口协作、默认只读与文档检查器能力边界 | `nodes/N012-multi-window-collaboration/PREREGISTRATION.md`（上游多窗口经验 + 当前缺口）；`nodes/N014-baseline-v1/PREREGISTRATION.md` 之前经验 | `returned` | N012, N013, N015 | N012 PASS 多窗口入口；N013 PASS 角色默认只读与检查器；N015 PASS 首经验周期测得检查器检出边界，结果返回主线 | `N012/N013/N015 RESULT.md` 与 `REVIEW.md`；N013 fail-open/D6–D9 漏检保留 GAP-04；多窗口经验未宣称 REUSED |
| `L007` | branch | L001 | 参照基线版本、可升级/回退与科学演化关系图 | `nodes/N014-baseline-v1/PREREGISTRATION.md`（基线/升级裁决）；`nodes/N018-map-lines/PREREGISTRATION.md`（用户指出节点与主线/支线不契合、需要 map） | `returned` | N014, N018 | N014 PASS 基线 v1→N017 v2；N018 PASS 关系图/线规则并建立 v3；N019/N020 为 PARTIAL 停止记录；当前待复核节点与状态以 `CURRENT.md`/`README.md` 为准；后续复核 PASS 后按规则归入 L007 | `N014 RESULT.md`、`N018 RESULT.md`；`BASELINE.md` 升级记录；N019/N020 PARTIAL 记录保留；后续复核 PASS 后按 `BASELINE.md` 升级规则建 v4 |

> 线归属是对既有 N001–N018 记录的**首次追溯派生**；旧节点原始记录未改。若未来证据显示某归属或关系不成立，按 `GOVERNANCE.md` §6.2/§6.3 修订并保留旧图。`L005` 为 `stopped`，不代表问题永久关闭；复评触发条件见 `nodes/N011-five-question-evaluation-fix/EVALUATION-FIXED.md`。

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

N019/N020 为 PARTIAL 停止记录；当前待复核节点与状态以 `CURRENT.md`/`README.md` 为准；复核 PASS 后归入 L007 并更新本表。

## 3.2 科研成果与方法资产

| 成果/资产 | 内容摘要 | 状态/证据 |
|---|---|---|
| `MW-001` 多窗口科研协作 | 共同历史、角色独立（构造/复核）、生产性验证、成果实际继承、连续推演、失败识别、科研认识与机器能力分账、跨轮方法继承 | `RECORDED`（未在本仓库 `REUSED`）；[science/MULTI_WINDOW_COLLABORATION.md](science/MULTI_WINDOW_COLLABORATION.md)；来源上游 `REPORTED` |
| 首个经验周期 N015 | 固定快照九类缺陷注入：D1–D5 检出、D6–D9 未检出；`SUPPORTED` 仅限九类/固定快照 | [EXPERIMENT.md](nodes/N015-first-empirical-cycle/EXPERIMENT.md)、[results.json](nodes/N015-first-empirical-cycle/results.json)、[RESULT.md](nodes/N015-first-empirical-cycle/RESULT.md) |
| 定义与判据 E1–E6/E6a/E6b | 必要条件/合成规则与 X1–X4 盲评；自主+出处双维目标 | [DEFINITION.md](DEFINITION.md)、[N016 CASES](nodes/N016-autonomy-e6/CASES.md)、[N016 RESULT](nodes/N016-autonomy-e6/RESULT.md)、[N017 RESULT](nodes/N017-autonomy-e6-fix/RESULT.md) |
| 证据与基线 v1–v4 | 完整 commit+SHA-256；基线版本升级/回退与历史保留 | [GOVERNANCE.md](GOVERNANCE.md) §4.1.1、[BASELINE.md](BASELINE.md)、[N014 RESULT](nodes/N014-baseline-v1/RESULT.md)、[N022 RESULT](nodes/N022-state-cleanup/RESULT.md) |
| 根项目科研资产索引 | 科研内容/方法经验/审计入口 | [science/README.md](science/README.md) |

- 这些成果/方法挂在 L001–L007 演化线中；不新增虚构边/权重。方法 `MW-001` 尚未在本仓库实际复用，不得标 `REUSED`；节点如需继承，按 `GOVERNANCE.md` §2.2/模板 §13 记录。

## 4. GAP / UNKNOWN 台账

| ID | 内容 | 状态/边界 |
|---|---|---|
| GAP-01 | 首个真实领域/子项目应用科学主线尚未开始；当前科学演化对象是根系统自身机制 | 不是“无科学演化”；未来从真实领域问题开启候选/支线 |
| GAP-02 | E6b（系统自主生成并选择至少部分后继）尚无真实经验周期检验 | X1–X4 仅为规则盲评；N001–N018 多由外部纠正/审计触发，需真实周期检验 |
| GAP-03 | §58 五问吸收为 `INCONCLUSIVE`，无已记录失败/决策改变证据 | 暂不吸收；复评触发见 N011 `EVALUATION-FIXED.md` |
| GAP-04 | N013 文档检查器存在 fail-open 及 D6–D9 漏检（阅读顺序、语义措辞、短哈希、来源段缺失） | N015 已测边界；若升级基线须按规则候选改进，不能以检查器通过替代独立复核 |
| GAP-05 | N001–N003 复核轮次 3/2/2 对预算 1/1/1，历史偏差未追认 | 保留原记录，不追溯补造；后续遵守 §5.5 |
| GAP-06 | L001–L007 线归属为对既有节点的追溯派生，旧节点原记录未包含 line_id | 关系证据见上表；如证据不足按 §6.2/§6.3 修订并保留旧图 |

## 5. 维护与权威

- 本图是派生/导航视图；节点结果/线转换发生后按 `GOVERNANCE.md` §6.2/§6.3 更新，记录旧/新关系与依据；旧线、旧失败、旧阴性结果保留。
- 本图与固定 commit、`nodes/*/RESULT.md`、`GOVERNANCE.md` 冲突时，以固定提交与节点记录为准；不得用本图覆盖证据/阴性结果。
- 本图不作为运行授权或权限来源；节点/线数量、图漂亮或检查器通过不构成科学演化证明。
