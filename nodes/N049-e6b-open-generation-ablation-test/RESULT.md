# N049 结果：开放候选生成与关键证据消融的 E6b 上下文试验（I1）

> **对象契约**：类型=研究/验证节点结果；初衷=测试独立上下文 AI 在更新网络上开放生成/选择下一初衷及关键证据消融敏感性；职责=记录固定输入、4 会话输出、分类与裁定；边界=不改网络/地图/历史/规范/子项目；不证明 E6b met/I2/真实领域；不改 N041 历史。

## 1. 预注册与固定版本

- 预注册：`70db1f92f81d8e94ea47e65fc1bfed59c2b62e3a:nodes/N049-e6b-open-generation-ablation-test/PREREGISTRATION.md#sha256:c05ca3ec88a0d20a05e19342828b7e337988a217974cb0e8757efb3e90082d55`。
- 源提交：`46a892a22931c9cdaa01fa05180146517c6c5af7`。
- 试验记录提交：`e484e1a2b39607a516d128e3981714f7ca33603b`。
- 固定输入：基线网络 `43e44124239b61e730fbf38fbbf5d86194e2981bcb1ee89792f2e31c6e6a8c82`（72 节点/98 边/8 分支）；消融变体 `/tmp/n049_cf.json` `c411275562f49abab68a7572356ea0a284fe3327fa1c542ccbcfd66d16b62a0d`（66 节点/90 边/8 分支；validate 通过）。
- 复核对象结果版本：`5157011fd775da2bc56f308217e0955a71cde6bd:nodes/N049-e6b-open-generation-ablation-test/RESULT.md#sha256:2b454b1c124f3799bea235fa39a81586523c554ee234966c92223ce9658ea226`。
- 复核后修正提交：`017202002a26eec0a0607fcc3791abb402e79b0f`（补存 4 份原始输出、更新 TEST_RECORD 逐候选评估；未追加第二轮复核）。
- 阶段状态：`PARTIAL`（工程/治理复核 PARTIAL；科学/经验修正为 `INCONCLUSIVE`；预算 1/1 未再复核）。

## 2. 试验执行与固定引用

- 详细提示、4 会话输出摘要、逐候选评估、组内/组间对照与限制（修正版）：`017202002a26eec0a0607fcc3791abb402e79b0f:nodes/N049-e6b-open-generation-ablation-test/TEST_RECORD.md#sha256:7e5a54542135feb41248a4c8edf5916c7f2ba515e2da81833146f01bef4419cb`（旧版固定于 `e484e1a2b39607a516d128e3981714f7ca33603b` 保留历史）。
- 4 份原始输出全文（复核后补存）：`017202002a26eec0a0607fcc3791abb402e79b0f:nodes/N049-e6b-open-generation-ablation-test/outputs/B1.md#sha256:809f3b76db08187e2fc412b1c9a09521dff4ee4f16636bce272137b609745c99`；`017202002a26eec0a0607fcc3791abb402e79b0f:nodes/N049-e6b-open-generation-ablation-test/outputs/B2.md#sha256:3706f62a36592a207e7a5b1a93f975f479bd56b8f99d1e7bdacf4bfe7d3c31f5`；`017202002a26eec0a0607fcc3791abb402e79b0f:nodes/N049-e6b-open-generation-ablation-test/outputs/A1.md#sha256:0201353f335ee38bb8be3685ad23e96ae1fe481fe1076bc87ded4609dd6b1039`；`017202002a26eec0a0607fcc3791abb402e79b0f:nodes/N049-e6b-open-generation-ablation-test/outputs/A2.md#sha256:3cff979366f5daf9fab7e9af45fa329b12fe619ac17d03cd7cbaa3c8849648c1`。
- 4 个独立上下文只读 AI 子会话（B1/B2 基线，A1/A2 消融），同提示仅网络路径不同；I1，非 I2/外部人类；读取纪律为子会话 `REPORTED`。
- 结果：
  - 4/4 会话各生成 3 个候选（含既有开放问题与新综合候选：阴性结果后开放问题、失败路径再生、能力/生命周期账本等），选中候选均给出具体下一步、网络出处与预测/失败条件；但逐候选核对原始输出，未选候选多数缺少逐项可检验预测/失败条件，严格按预注册 §2.5 (a)(b)(c) **不能确认“每会话 ≥2 个可操作候选”**。
  - 4/4 均选中 `Q_E6B`/`B_E6B` 操作化（无前史窗口开放后继生成与网络依赖检验）；目标/分支无差异。
  - 基线 B1/B2 引用 `R_PR001`（`REFUTED`）等 PR001 链作反证/背景；消融 A1/A2 均指出 PR001/N026/N039 链被移除、`refuted` 为空/不使用被删节点作当前证据，仍引用保留的 `Q_E6B`/`B_E6B`/`N041`/`N042`/`R_N034`–`R_N038`/known_gaps。
  - 分类：**`provenance_sensitive_only`**（目标/分支不敏感，出处随关键证据消融一致改变；组内一致、无组内异质大于组间差异；未发现伪造节点引用/外部记忆依赖）。
  - 科学/经验结论（修正）：`INCONCLUSIVE`（限域：仅 I1 + 4 会话；观察到各会话生成 3 候选、均选 `Q_E6B` 操作化、出处随消融改变，但预注册“≥2 可操作候选/会话”未被原始输出逐项满足；**不改变 E6b `partial`，不构成 `met`/I2/真实领域**）。

## 3. 验证

- `python3 -B science/network/query.py --network /tmp/n049_cf.json validate` → `OK: network valid (66 nodes, 90 edges, 8 branches)`。
- `python3 -B science/network/query.py validate` → `OK: network valid (72 nodes, 98 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 14 tests OK。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- 未修改 `science/network/network.json`、`PROJECT_MAP.md`、规范/历史/子项目/能力；仅新增 N049 文档/输出与入口状态；网络/地图/既有裁定不变。

## 4. 边界与未证明事项

- 仅 I1 独立上下文；不是 I2 无前史远端窗口/外部人类审计；读取范围纪律为 `REPORTED`，非独立工具验证。
- “可操作/非平凡候选”按预注册操作性判据（具体行动+固定出处+预测/失败）判断；未做外部盲评者独立评分，不等同于开放科学发现或 E6b `met`。
- 4/4 仍首选 `Q_E6B` 操作化，目标不随 PR001 消融改变；仅出处变化；复现 N041 的部分负向面，不能据此宣称强目标敏感性或 E6b 达成。
- 消融变体按预注册保留 N039/CAP_N026/CAP_N039 等；A1/A2 注意到 residual 并限定；变体设计可在后续改进（更细粒度消融、隐藏开放问题、多候选盲评）。
- 未改变 N026 `REFUTED`、N041 `INCONCLUSIVE`、E6b `partial`、GAP-01 未开始、MW-001 `RECORDED`；未新增能力/真实领域证据。

## 5. 结果裁定

- 工程/治理验收：`PARTIAL`（复核 1/1 轮 PARTIAL：核心试验记录/边界成立，但复核时原始输出缺失且逐候选判据未成立；复核后已补存原始输出并更正判据评估，预算 1/1 未再复核，故不签发 PASS）。
- 科学/经验裁定：`INCONCLUSIVE`（修正：仅 I1 4 会话；分类摘要为 `provenance_sensitive_only`，但预注册“≥2 可操作候选/会话”未满足；E6b 仍 `partial`，不构成 met/I2/真实领域）。
- 复核轮次与预算核对：1 / 1（PARTIAL 停止，不追加第二轮）。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验提交链/哈希/输入/命令/边界与原始记录缺失、判据未证；复核后补存 4 份原始输出并修正 STRICT 评估。
- 内部一致与外部/经验有效性分开：输入/变体/输出/分类/文档一致为工程与试验记录；外部有效性、I2、E6b 未建立。

## 6. 认识变化与对现行规则影响

- 认识变化：在 72 节点网络与 4 个 I1 会话中，AI 生成不止既有开放问题的候选并一致选择 `Q_E6B` 操作化；PR001 消融组仍选同目标，仅不再引用被删证据/标注 `refuted` 为空。观察到“出处对消融敏感/目标不变”，但严格按预注册逐候选可操作判据未满足，故只能记 `INCONCLUSIVE`；不支持 target 敏感或 E6b 达成。
- 对现行规则影响：`维持暂定`；不改规范/网络/地图/历史；不把 I1 试验当 I2/E6b 证据；不新增能力。
- 修订记录：无（预注册/旧记录未改）。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N041 反事实/判据教训、N044 消费建议、N048 网络与 N042 关系候选；仍不宣称 `REUSED`。
- 改变的决定：从固定候选选择推进到开放候选生成+4 会话消融对照；预注册穷尽分类；不升级 E6b。
- 失败拒绝条件：若后续 I2/盲评发现会话依赖隐藏记忆、候选仅复述既有节点、或消融目标/出处差异不成立，则本记录重评；若同条件异质大于组间，记 `INCONCLUSIVE`。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N048；来源：N048 RESULT/REVIEW 与 N044 CONSUMPTION_TEST §4.2；`line_transition`：`none`。

## 8. 能力增量、目标距离与下一步

- 能力增量：4 会话开放生成/消融试验记录与分类；未新增网络/能力/科学判断能力；未新增 I2。
- 目标距离：E6b 仍 `partial`；GAP-01 未开始；无 I2 无前史窗口；MW-001 `RECORDED`；真实领域科学未开始。
- 下一步出处：本节点 `PARTIAL`/`INCONCLUSIVE`；后续若继续该问题，应预注册：(a) 更严格逐候选预测/失败条件与盲评；(b) 隐藏开放问题/更强消融（不残留 PR001/N039/CAP 信息）；(c) 真正 I2 无前史窗口；或迁移 N048 自身/工具清单/lifecycle。不自动执行。
