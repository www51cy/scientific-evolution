# N061 远端核验审计与下一步裁决

> 审计类型：构造窗口远端静态核验与证据交叉审查；不是 N060/N061 的第二轮独立复核，也不替代其固定 I1 复核记录。
> 审计日期：2026-12-26

## 1. 审计对象与 Git 状态

- 仓库：`www51cy/scientific-evolution`；分支：`main`。
- 上轮审计归档 HEAD：`b4932bd0621f7be40add16d9923be2825de8c764`。
- 本轮审计源 HEAD：`0f94fac0a861dffa2b39045ac05a4bf8fdf18b7f`。
- 比较结果：ahead 7 / behind 0；merge-base 等于上轮归档 HEAD；无分叉、无落后。
- 本轮七个提交的逻辑链：
  1. `679386c95c23bd7520ed62062e56730d029c2af3` — N061 预注册；
  2. `dbb8ed166ad57ef9ffe27f03b4fd4b9820fb492f` — N060 结果回流网络/地图；
  3. `1b006d3c356e67081412148223e060723d7a5bfb` — N061 结果待独立复核；
  4. `8629e2d51467eee3105fba9ac92e7bbe83b07cf9` — N060 I1 复核及修订/补充；
  5. `f66c71f0e7ed90ec5d818c681f0bf2232f327d98` — N061 预注册固定源（包含 N060 复核与修订后的记录）；
  6. `9a2f7594f0bb441ce8d6f2a27c131012c5362d4f` — N061 I1 复核与修订；
  7. `0f94fac0a861dffa2b39045ac05a4bf8fdf18b7f` — N061 收尾、入口状态同步及 N060 审计消费记录。
- 相对上轮审计归档，新增/修改覆盖 N060 REVIEW/REVISION/baseline supplement、N061 预注册/结果/复核/修订、network.json、network tests、PROJECT_MAP、CURRENT、README、science README、N060 审计 handoff 消费记录。
- 本轮读取固定源 HEAD 的项目根文件顺序、N060/N061 节点文件、网络数据/说明/测试及前序审计 handoff。
- GitHub combined status 无状态记录，push workflow runs 为空；这不等于测试失败，也不构成 CI PASS。

## 2. N060 独立复核与复核后修订

### 2.1 固定复核对象与结果

- 预注册：`6efe6d75fc7daa6ac8fdefa4fd3e767182987be1`。
- 产品/实验提交：`0566060aad81d367646da2d64920f32169ac5644`。
- 固定复核对象：`e70229c86fc6460955a7f7312ddf01fdf2846a69`。
- REVIEW 位于 `8629e2d51467eee3105fba9ac92e7bbe83b07cf9`，I1 独立上下文 AI，预算 1/1。
- REVIEW 对固定对象裁定：工程/治理 `PARTIAL`，1 MAJOR、2 MINOR、2 NOTE；科学/经验 `SUPPORTED_LIMITED`，仅限固定 6 快照/11 注入/候选原型规则。
- 复核者记录其在独立 worktree 复现原研究脚本，`results.json` 与原提交逐字节一致；独立重写规则校验与原结果一致；并实际运行文档检查器、网络校验及单元测试。以上是 REVIEW 中的复核者记录，本窗口没有重新运行这些命令。

### 2.2 MAJOR 的补充与剩余限制

MAJOR 是预注册 §3 要求每个注入案例同时记录 baseline 检出状态/退出码，但原始 `run_q_gap04_study.py` 和 `results.json` 没有记录这一项。

后续新增 `run_baseline_supplement.py` 与 `baseline_supplement.json`，对固定 11 个注入案例补跑快照自身 `tools/check_docs.py`：
- 11/11 退出码为 0；
- 11/11 baseline 均未检出；
- 明确标记为 post-review supplement；
- 原始 `results.json`、规则、预测和原始复核对象均未改。

这补上了缺失数据，但它不是原预注册结果的一部分，也没有经过第二轮独立复核。故不能把原 MAJOR 描述为已通过独立复核关闭。N060 工程/治理仍为 `PARTIAL`，不得签发 PASS。

另有 R6 token 解析字面歧义、未使用变量、`SKIP_DIRS` 未列 `qlib`/`nautilus_trader` 等 NOTE；修订选择保留原脚本和原结果哈希，将风险记录为限制，而不是静默改动实验规则。文档标题、CURRENT 重复状态和 H4 过强措辞已修订，但修订后未再复核。

### 2.3 N060 当前科学边界

- 科学/经验：`SUPPORTED_LIMITED`，仅限固定 6 快照/11 注入/干净对照与候选原型规则。
- D7 仍未检出；R9_CONTENT 是启发式检查，不验证来源真实性；R6 可选 token 缺失问题仍未解决。
- 候选规则未采纳；未修改 `tools/check_docs.py`、BASELINE 或规范；GAP-04 未关闭。
- 不构成真实领域科学发现，不证明 E6b、I2、无前史自主选择或自主持续闭环。

## 3. N061 网络/地图回流核验

### 3.1 预注册与固定对象

- N061 预注册提交：`679386c95c23bd7520ed62062e56730d029c2af3`。
- 固定源提交：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98`，已包含 N060 REVIEW/REVISION/baseline supplement 与文档收尾。
- 产品/工程提交：`dbb8ed166ad57ef9ffe27f03b4fd4b9820fb492f`。
- 固定复核对象：`1b006d3c356e67081412148223e060723d7a5bfb`。
- N061 REVIEW 位于 `9a2f7594f0bb441ce8d6f2a27c131012c5362d4f`，I1 独立上下文 AI，预算 1/1。
- N061 复核裁定：工程/治理 `PARTIAL`，无 BLOCKER/MAJOR，2 MINOR、3 NOTE；科学/经验 `N/A`。复核者记录其实际复跑网络校验、能力探针、19 项网络测试、文档检查器和 5 项工具测试，均通过。修订后的 RESULT/CURRENT 文档未进行第二轮复核。

### 3.2 网络结构与关系

当前 `network.json`：
- 84 nodes / 113 edges / 8 branches；
- 7 capabilities / 8 probes；
- `meta.version=1.1`；
- N060 节点：`kind=experiment`、legacy `status=completed`、`engineering_status=PARTIAL`、`scientific_status=SUPPORTED_LIMITED`，scope 限定固定快照/注入、D7 阴性、复核 PARTIAL 和非真实领域边界；
- Q_GAP04 保持 `open_partial`；
- 新增两条有据关系：
  - `Q_GAP04 --derives--> N060`；
  - `N060 --informs--> Q_GAP04`。
- `B_MAIN.node_refs` 追加 N060；其余 7 分支不变；旧 83 节点/111 边/能力/探针未被替换或升级。
- PROJECT_MAP 的 L001 节点清单、N060 节点行、两条关系、GAP-04/C 线结果和网络覆盖说明已同步。
- `science/network/README.md`、`science/README.md`、README、CURRENT 已同步；README 有 N061 状态行，CURRENT 将 N061/N060 标为 PARTIAL 与 SUPPORTED_LIMITED 的相应范围。
- N061 自身是网络迁移/审计节点，不作为科学实验节点加入网络；N057/N059 等迁移节点未入网的既有约定继续保留。

### 3.3 证据与残余事项

N061 REVIEW 记录：固定源/产品提交链、N060 源引用、网络 213 条 source_refs、旧拓扑保护、PROJECT_MAP 和测试均已核验；核心命令由复核者实际运行通过。本窗口检查了当前文件内容与计数，但未本地复跑这些命令或重算全部 SHA-256。

一个可选的证据可用性改进仍存在：N060 网络节点的 `source_refs` 包含预注册、RESULT、REVIEW、EXPERIMENT、REVISION、baseline supplement，但没有直接列出原始 `results.json`。N061 REVIEW 已将此列为可选后续，而非阻塞项。若后续机器消费需要直接定位原始机器数据，可另立小型迁移/修订工作包，不应改写已固定的 N061 复核对象。

N061 的两项 MINOR（RESULT 标题过时、scope 引文不是网络字段逐字原文）及三项 NOTE 已在 REVISION 中逐项处置；CURRENT 的 GAP-07/节点范围摘要也已同步。修订后没有第二轮复核，因此 N061 仍为 `PARTIAL`，不签发 PASS。

## 4. 本窗口入口一致性核对

- README：N060/N061 均登记为 `PARTIAL)，链接 REVIEW/REVISION/RESULT。
- CURRENT：节点状态范围更新至 N061；N060 为工程 PARTIAL/科学 SUPPORTED_LIMITED，N061 为工程 PARTIAL/科学 N/A；GAP-04 保持开放。
- PROJECT_MAP：L001 包含 N060；N061 作为迁移节点未错误混入实验节点清单；Q_GAP04 与 N060 的双向有据关系已登记。
- network README：84/113/8、7 能力/8 探针，记录 N061 回流。
- N060 审计 handoff 已追加 N061 消费记录，记录 N060 独立复核、N061 网络迁移及未执行的后继事项。
- E6b、I2、MW-001、GAP-01 的既有状态没有因本轮回流而升级：E6b 仍 partial；I2 未执行/未满足；MW-001 为 RECORDED、未 REUSED；GAP-01 未开始。

## 5. 本轮裁定

| 对象 | 工程/治理 | 科学/经验 | 裁定 |
|---|---|---|---|
| N060 原研究固定对象 | I1 复核 PARTIAL；baseline 补充与文档修订未再复核 | SUPPORTED_LIMITED（固定 6 快照/11 注入/候选规则；D7 阴性） | PARTIAL，不签 PASS |
| N061 网络/地图回流 | I1 复核 PARTIAL；2 MINOR/3 NOTE 修订未再复核 | N/A | PARTIAL，不签 PASS |
| Q_GAP04 / GAP-04 | Q_GAP04 仍 open_partial；规则未采纳 | D7 未解决，GAP-04 未关闭 | 开放 |
| E6b / I2 / MW-001 / GAP-01 | E6b partial；I2 未执行/未满足；MW-001 RECORDED 未 REUSED；GAP-01 未开始 | 未证明自主持续闭环 | 不变 |

**总体审计裁定：PARTIAL。** N060 已从文本结果登记推进到机器网络可查询节点，前序缺失的 N060 网络回流问题已解决；但 N060 和 N061 各自的独立复核均为 PARTIAL，且修订后均未再复核。网络回流完成不等于科学结论升级，也不等于自主科学演化闭环成立。

## 6. 下一步裁决

1. **不自动追加 N060/N061 第二轮复核。** 两节点预注册的 1/1 复核预算均已用尽。当前 PARTIAL 是有效裁定；若确有必要验收修订版，必须另立新工作包、新预注册和新复核预算，固定对象不得追溯改写。
2. **C 线下一轮优先研究尚未解决的机制边界**：D7 语义变异；R9_CONTENT 的误报与来源内容真实性；R6 token 解析歧义；子模块目录扫描边界；扩大快照/注入样本并考虑跨仓库适用性。规则采纳须另行预注册、明确失败条件并独立复核，不得直接修改 checker/BASELINE 后宣称缺口关闭。
3. **可选网络证据补强**：若机器消费者需要直接访问原始数据，在后继小型工作包中为 N060 节点补充 `results.json` 的固定 source_ref，并同步验证；不得覆盖 N061 固定复核对象。
4. **A 线继续处理网络剩余缺口**：N057 迁移/审计节点未入网；工具清单、lifecycle、部分分支归属仍缺；跨问题能力实际复用仍未证明。
5. **B 线保持独立**：N056 修订版尚待新工作包处理；I2 未获执行授权/未执行，不因 N060/N061 完成而启动。

## 7. 距总目标

本轮把 C 线 N060 的研究结果从文本状态推进到机器可查询的科研网络，并建立了“前序问题导出研究—研究结果反向影响开放问题”的显式关系。系统现在能在网络中定位 N058、Q_GAP04、N060 及其证据路径；这比单纯增加结果文档更接近真实科研推演网络的目标。

但网络仍是上下文与证据组织/查询基础设施，不是自主研究选择器。当前仍未证明系统能从完整历史自主恢复科学位置、跨问题继承并复用能力、独立生成和选择后继研究、依据阳性/阴性/不确定结果持续推进多轮研究。N060/N061 的 PARTIAL 也不能被合并解释为 PASS。

**当前科学位置：C 线 N060 第二轮受控研究为 SUPPORTED_LIMITED（固定快照/注入范围），D7 未解决；N060 网络回流已由 N061 完成但 N061 工程复核 PARTIAL；GAP-04 仍开放。E6b partial、I2 未执行、MW-001 未 REUSED、GAP-01 未开始。总体 PARTIAL；自主、持续科学演化仍未证明。**
