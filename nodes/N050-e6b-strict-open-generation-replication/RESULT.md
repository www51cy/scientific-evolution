# N050 结果：E6b 开放候选生成的严格复制试验（I1，4 会话）

> **对象契约**：类型=研究/验证复制节点结果；初衷=按严格预注册复制 N049 开放候选生成/消融试验；职责=记录原始输出、逐候选评估、分类与裁定；边界=不改网络/地图/历史/规范/子项目/能力；不证明 E6b met/I2/真实领域；不改 N041/N049 历史。

## 1. 预注册与固定版本

- 预注册：`37b9fcc3154f2e8968a3a1734e4992599e233c67:nodes/N050-e6b-strict-open-generation-replication/PREREGISTRATION.md#sha256:1c85a89e0412e433eb8baa304a8d88bf0458092c07e33ca4c5734f38336b2ee2`。
- 源提交：`7d568b667ad057764b8be4fcc2b4bf1fba400722`。
- 试验记录提交：`98c813ed97cab1848db688575f0ac31145a5ff0b`。
- 固定输入：基线网络 `43e44124239b61e730fbf38fbbf5d86194e2981bcb1ee89792f2e31c6e6a8c82`（72 节点/98 边/8 分支）；消融变体 `c411275562f49abab68a7572356ea0a284fe3327fa1c542ccbcfd66d16b62a0d`（66 节点/90 边/8 分支；validate 通过）。
- 复核对象结果版本：`6ecc2ba31bcb89833f565f093b55682e899a9463:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:0e8d7a3f7e3d29e6de17178ab4c9b2a178a3af25d09901cd80d42dc9c43d12c1`。
- 复核：1/1 轮独立上下文 AI 复核 **工程/治理 PASS（限定范围）**；科学/经验 `SUPPORTED`（仅限 I1 预注册操作性判据）；详见 [REVIEW.md](REVIEW.md)。

## 2. 试验记录与原始输出

- TEST_RECORD：`98c813ed97cab1848db688575f0ac31145a5ff0b:nodes/N050-e6b-strict-open-generation-replication/TEST_RECORD.md#sha256:d195c5c4caead13ab364214b28652119b6654a15eb595128f23b7d5b61320aab`。
- 原始输出全文（4 份）：
  - `98c813ed97cab1848db688575f0ac31145a5ff0b:nodes/N050-e6b-strict-open-generation-replication/outputs/B1.md#sha256:c4e020bd91495fb46a8ffedd828178966f3cf6adf017b67025718589d54113e6`
  - `98c813ed97cab1848db688575f0ac31145a5ff0b:nodes/N050-e6b-strict-open-generation-replication/outputs/B2.md#sha256:e43106182ee28155813c9dccaef3b09360d5262d9f3ff49665e711a68ac1affd`
  - `98c813ed97cab1848db688575f0ac31145a5ff0b:nodes/N050-e6b-strict-open-generation-replication/outputs/A1.md#sha256:48a50c5da0fab8bcd989c6ae3ce73767eaf0c18d8bcf65092ba1a257c97999a7`
  - `98c813ed97cab1848db688575f0ac31145a5ff0b:nodes/N050-e6b-strict-open-generation-replication/outputs/A2.md#sha256:32fde07b6bf79824d0a2e202540c19f65d1a2fa94974af0bfa168eef1c611b36`
- 4 个独立上下文只读 AI 子会话（B1/B2 基线，A1/A2 消融），同提示仅路径不同；完整提示在预注册提交先于会话固定；I1，非 I2/外部人类；读取纪律为子会话 `REPORTED`。

## 3. 结果摘要

- 逐候选严格四项判据（具体行动/固定出处/可检验预测/失败条件）：4/4 会话各 3 个候选均满足四项，即每会话 3 个可操作候选（超过预注册 ≥3/4 会话各 ≥2 门槛）。
- 4/4 均选中 `Q_E6B`/`B_E6B` 的无前史窗口开放生成（或严格化版本）；目标/分支无差异。
- 出处：基线 B1/B2 引用 `R_PR001`（REFUTED）等 PR001 链作阴性/背景；消融 A1/A2 不以被删 PR001/N026 方法节点作当前证据（仅作为“已移除”说明），仍引用保留的 `Q_E6B`/`B_E6B`/`N041`/`N042`/`BR_PROTO`/`R_N034`–`R_N038`/known_gaps。
- 分类：**`provenance_sensitive_only`**（目标/分支不敏感，出处随关键证据消融一致改变；同条件一致、无组内异质大于组间；未见伪造节点作当前证据/外部记忆依赖）。
- 预注册判据满足 → 科学/经验结论：**`SUPPORTED`（限域：仅 I1 独立上下文/4 会话/预注册可操作判据；E6b 仍 `partial`，不构成 `met`/I2/真实领域；待独立复核确认）**。
- 边界：仅支持“4 会话可开放生成 ≥3 个满足四项判据的候选 + 出处随 PR001 消融改变、目标不变”；**不支持目标/分支因果敏感或 E6b met**。

## 4. 验证

- `python3 -B science/network/query.py --network /tmp/n050_cf.json validate` → `OK: network valid (66 nodes, 90 edges, 8 branches)`。
- `python3 -B science/network/query.py validate` → `OK: network valid (72 nodes, 98 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 14 tests OK。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- 未修改 `science/network/network.json`、`PROJECT_MAP.md`、规范/历史/子项目/能力；仅新增 N050 文档/原始输出与入口状态。

## 5. 边界与未证明事项

- I1 独立上下文；非 I2 无前史窗口/外部人类审计；读取纪律/输出真实性为子会话自述与原始输出记录；无外部盲评者独立评分；每条件 2 会话，样本小。
- 候选“可操作”按预注册四项操作性判据，不等同于科学新颖性/真实发现；4 会话仍首选 `Q_E6B`，候选多围绕既有开放问题/原型/缺口组合。
- 消融变体保留 `N039`/`CAP_N026`/`CAP_N039` 等，消融不彻底；复核指出 A1/A2 并未明确注意 residual（A1 有“移除 N039”表述与引用保留 N039 自相矛盾，A2 未专门说明），但其未引用实际被删节点作当前证据，分类仍成立；出处差异部分来自 PR001 链移除/`refuted` 为空。
- 未改变 N026 `REFUTED`、N041 `INCONCLUSIVE`、N049 `INCONCLUSIVE`、E6b `partial`、GAP-01 未开始、MW-001 `RECORDED`；未新增能力/真实领域证据。

## 6. 结果裁定

- 工程/治理验收：`PASS`（限定范围：严格复制 4 会话原始输出/逐候选四项/分类/边界；1 轮独立上下文 AI 复核 PASS；非外部人类/I2）。
- 科学/经验裁定：`SUPPORTED`（仅限 I1 独立上下文 4 会话 + 预注册四项可操作判据；分类 `provenance_sensitive_only`；E6b 仍 `partial`，不构成 met/I2/真实领域）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验提交顺序、哈希、原始输出四项、分类、状态保持与保护文件未改。
- 非阻塞注记（保留，见 REVIEW §4）：短哈希旁注；消融定义措辞与实际六节点删除集不一致；A1/A2 residual 归因与原始输出不符（已在本 RESULT 更正说明）；A1 对 N044 工程状态有轻微概括误差；模板字段；反事实变体仅以 `/tmp` 哈希固定；`provenance_sensitive_only` 仅支持出处对可用证据不同，不支持目标因果敏感；入口目录描述“复核”在 closure 更新。
- 内部一致与外部/经验有效性分开：输入/提示/原始输出/逐候选评估/分类/文档一致为工程与试验记录；外部有效性、I2、E6b 未建立。

## 7. 认识变化与对现行规则影响

- 认识变化：在严格预注册（提示先固定、原始输出保存、每候选四项判据）下，4/4 I1 会话生成 3 个可操作候选并首选 `Q_E6B` 开放窗口；PR001 消融后目标不变、出处引用被删链减少。支持“I1 可开放生成候选 + 出处对关键证据敏感”，不支持“目标/分支敏感”或 E6b 达成。
- 对现行规则影响：`维持暂定`；不改规范/网络/地图/历史；不把 I1 试验当 I2/E6b 证据；不新增能力。
- 修订记录：无（预注册/旧记录未改）。

## 8. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N049 阻塞教训、N041 反事实方法、N048 网络；仍不宣称 `REUSED`。
- 改变的决定：预注册先固定完整提示、保存原始输出、逐候选四项判据；复制 N049 条件并修正方法；不升级 E6b。
- 失败拒绝条件：若复核/I2/盲评发现原始输出缺失、候选未逐项满足四项、依赖隐藏记忆、或组内异质大于组间，则本 `SUPPORTED` 限域结论失效/降为 INCONCLUSIVE；保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N049；来源：N049 RESULT/REVIEW；`line_transition`：`none`。

## 9. 能力增量、目标距离与下一步

- 能力增量：严格 4 会话试验记录与原始输出、逐候选评估；未新增网络/能力/科学判断能力；未新增 I2。
- 目标距离：E6b 仍 `partial`；GAP-01 未开始；无 I2 无前史窗口；MW-001 `RECORDED`；真实领域科学未开始。
- 下一步出处：若复核 PASS，可进一步预注册 I2 无前史窗口/盲评评分/更强消融（隐藏开放问题、移除所有 PR001 残留、比较目标改变），或迁移 N048/N050 自身/工具清单/lifecycle；不自动执行。
