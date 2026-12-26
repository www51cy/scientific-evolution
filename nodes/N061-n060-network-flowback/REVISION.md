# N061 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N061 独立复核（1/1 轮 I1，`PARTIAL`）发现的逐项文档/口径修订；职责=保留旧/新状态、依据与可比状态；边界=不改网络/地图/测试/预注册/旧复核对象；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N061 工程/治理维持 `PARTIAL`，科学/经验 `N/A`。

## 1. 复核对象与依据

- 复核记录：`nodes/N061-n060-network-flowback/REVIEW.md#sha256:2338ce62cbe4a342f79d5e0fa87ded972377b2005ec27919956eb253990542a9`（对象提交 `1b006d3c356e67081412148223e060723d7a5bfb`）。
- 复核裁定：`PARTIAL`（无 BLOCKER/MAJOR；2 MINOR、3 NOTE；核心回流/哈希/旧记录保护/测试通过且实际复跑：validate 84/113/8、verify-capabilities 7/8 PASS、19 网络测试 OK、check_docs OK、5 工具测试 OK）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `1b006d3c356e67081412148223e060723d7a5bfb` → 更新后的 `RESULT.md` 在收尾提交固定）

1. **MINOR-1 RESULT §2 陈旧标题** → 更新后的 `RESULT.md` §2 标题改为“实施摘要与固定引用”，删除“（产品提交待固定）”；旧版 `RESULT.md#sha256:0424ef11...` 保留于提交 `1b006d3...`。
2. **MINOR-2 N060 `scope` 引文非原文** → 更新后的 `RESULT.md` §2 按网络字段逐字引用实际 `scope`：“给定条件下固定 6 快照/11 注入受控研究；H1–H4/H6 限域支持、H5 D7 阴性；复核 1/1 PARTIAL，MAJOR 以复核后 baseline 补充记录、MINOR/NOTE 修订未再复核；非真实领域/不证明 E6b/I2/自主闭环”；“候选规则未采纳、GAP-04 未关闭、Q_GAP04 仍 open_partial”另列为 `summary`/边界，不改网络字段。
3. **NOTE-3 叙述缩写** → 更新后的 `RESULT.md` 将叙述中 `f66c71f...` 等统一为完整 40 位提交 `f66c71f0e7ed90ec5d818c681f0bf2232f327d98`（正式证据引用保持完整 commit+path+SHA）；预注册旧文本保留于 git 历史（未再改预注册）。
4. **NOTE-4 待复跑注记** → 更新后的 `RESULT.md` §3 标注独立复核已实际复跑全部校验/测试通过（见 REVIEW §4），保留原待办记录作为历史说明，不静默覆盖。
5. **NOTE-5 CURRENT 摘要滞后** → 更新后的 `CURRENT.md` 同步：第22行节点状态范围写为 N029–N061（含 N058/N060），GAP-07 更新为 N001–N056 历史 + N058/N060 研究节点、N057 未入图/网；N061 状态改为最终 `PARTIAL` 与 README/状态表一致。
6. **可选后续**：N060 节点 `source_refs` 增补 `results.json` 等未在本节点改动（避免改变已复核网络对象）；记为后续迁移节点可选项。N060 `PARTIAL/SUPPORTED_LIMITED`、Q_GAP04 `open_partial`、GAP-04 开放、规则未采纳、E6b/I2 等状态不变。

## 3. 保留与复评

- 旧提交 `1b006d3...`、旧 RESULT/CURRENT/README 保留于 git 历史；network.json（`a4f0d519...`）、PROJECT_MAP（`6e81540d...`）、test_network（`a5989907...`）、预注册均未改；保护文件/历史/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N061 工程/治理 `PARTIAL`，科学/经验 `N/A`；N060 `PARTIAL/SUPPORTED_LIMITED`（限固定 6 快照/11 注入/候选规则；D7 未解决；规则未采纳；GAP-04 未关闭）、N058 `PARTIAL/REFUTED`、N059 `PARTIAL`、N053/N055/N056/N057 `PARTIAL`、N054 限设计文档 `PASS` 不变；E6b `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；MW-001 `RECORDED`；GAP-01 未开始。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后文档或按审计 §7 执行 C 线下一轮（D7/R9_CONTENT 误报/更大语料/跨仓库）、B 线 N056 修订复核、A 线工具清单/lifecycle/分支归属/跨问题复用；发现新事实错误按 `GOVERNANCE.md` §6.2 再修订保留旧版。
