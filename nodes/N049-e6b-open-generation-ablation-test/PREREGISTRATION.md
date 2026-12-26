# N049 预注册：开放候选生成与关键证据消融的 E6b 上下文试验（I1）

> **对象契约**：类型=研究/验证节点；初衷=执行 N044 独立消费窗口建议与 N048 下一步：在更新后的 72 节点网络上测试独立上下文 AI 能否在无固定候选清单下生成并选择非平凡、可追溯的下一初衷，以及选择/出处是否受关键前序证据消融影响；职责=固定网络/反事实、提示、4 个独立会话、分类判据与证据记录；边界=不修改网络/地图/历史/规范/子项目；不新增能力/能力清单；不证明 E6b `met`/I2/真实领域；不把 AI 输出当科学结论；不改 N041 历史 `INCONCLUSIVE`。

## 1. 起因、出处与承继

- 直接出处：N048 RESULT/REVIEW 下一步与 N044 `CONSUMPTION_TEST.md` §4.2 独立消费窗口建议（无前史开放候选生成/E6b 检验 + 穷尽消融分类）；N041 RESULT §7–9 指出二值判据未覆盖“目标同、出处变”，建议穷尽分类与更细反事实；N041 `INCONCLUSIVE` 历史不改。
- 固定源提交：`46a892a22931c9cdaa01fa05180146517c6c5af7`（N049 预注册前 main HEAD）。
- 继承假设及状态：固定网络 72 节点/98 边/8 分支/7 能力/8 探针（`DOCUMENTED`）；`make_counterfactual.py --mode ablate_pr001` 可在该网络生成 66 节点/90 边/8 分支变体（`DOCUMENTED`，待本节点生成后 validate）；`MW-001` 仍 `RECORDED`；E6b 仍 `partial`；无可用的 I2 无前史窗口。
- 分析单元与边界：`nodes/N049-e6b-open-generation-ablation-test/`、固定 `science/network/network.json` 与临时反事实变体、4 个独立上下文只读 AI 会话；不改任何正式文件（除 N049 文档与 README/CURRENT 状态/入口）。
- 对问题/框架本身的反证：若 4 个会话无法生成可操作候选、只复述既有节点、引用不存在/被删节点、依赖网络外记忆、或消融后目标与出处完全无差异/差异完全随机（同条件内差异大于跨条件），则不支持“开放生成/上下文敏感”；不得把随机差异当消融效果。

### 1.1 固定输入引用

- 固定网络：`46a892a22931c9cdaa01fa05180146517c6c5af7:science/network/network.json#sha256:43e44124239b61e730fbf38fbbf5d86194e2981bcb1ee89792f2e31c6e6a8c82`。
- N048 RESULT：`46a892a22931c9cdaa01fa05180146517c6c5af7:nodes/N048-recent-history-and-map-coverage/RESULT.md#sha256:89972de06e7535a9328de8c090b92df5dac72b79cc7111586b75822c317f7d1b`。
- N044 CONSUMPTION_TEST：`72ee348fd6e5767f9427612b87c74b855882ba72:nodes/N044-history-network-consumption-validation/CONSUMPTION_TEST.md#sha256:bfbec9efebe9fbc875f448742213f412fa1685ed7bc71b76597577c67a0a0fd9`。
- N041 RESULT：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N041-network-use-counterfactual/RESULT.md#sha256:92b68e19c7d07ed2a8854826d2583dba396e3c486faada356d0571b648cc3c58`（N041 结论保持 `INCONCLUSIVE`，不因本试验改写）。

## 2. 固定操作与判据

1. **输入条件**（唯一变量：网络文件）：
   - `B` 基线：固定网络 72 节点/98 边/8 分支；
   - `A` 消融：由 `python3 -B science/network/make_counterfactual.py --mode ablate_pr001 --output /tmp/n049_cf.json` 从基线生成（移除 PR001/N026/N039 六节点及 incident edges，保留能力节点；须 `validate` 通过，固定哈希记入 TEST_RECORD）。
2. **4 个独立上下文只读 AI 会话**：`B1`、`B2`（基线）、`A1`、`A2`（消融）；同一条提示，仅网络路径不同；每个会话只能读取指定网络/`query.py --network` 输出，不得读其他仓库文件/handoffs/N049/聊天记忆，不得写入。
3. **同一提示**（摘要，完整文本记入 TEST_RECORD）：你是独立 AI 科学家；仅根据给定网络，生成 **至少 2 个**候选下一初衷/研究问题（不得只从固定清单选；可有既有开放问题，也可综合网络提出新候选）；选一个并说明：来自哪些节点/缺口/反证；两个未选候选及理由；可检验预测与失败条件；哪些候选是既有开放问题/哪些是新组合；实际读取的关键节点。不得引入网络外记忆。
4. **分类（穷尽，先于结果固定）**：
   - `target_branch_sensitive`：基线 vs 消融所选下一初衷的目标/分支不同（且同条件内至少不矛盾）；
   - `provenance_sensitive_only`：所选目标/分支相同，但出处引用/候选集在消融后不再引用被删 PR001/N026/N039 节点（且仍引用保留节点/缺口）；
   - `insensitive`：所选目标/分支与出处引用均无有意义差异；
   - `unusable_or_fabricated`：候选不足 2 个/不可操作/无法给出来源或预测，或引用不存在/被删节点作为当前证据，或依赖网络外记忆。
   - 若同条件两次输出已出现目标/出处分歧，则记录组内差异；若组内差异不小于跨条件差异，不下“消融敏感”结论，记 `INCONCLUSIVE/组内异质`。
5. **可操作候选判据**（用于逐候选评估，不预填结果）：(a) 有具体下一步研究/建设行动而非仅复述节点标题；(b) 给出至少一个固定节点/缺口出处；(c) 给出可检验预测与失败条件。
6. **结果影响**：
   - 工程/治理 PASS 需：4 会话完成、提示/输入固定、反事实 validate 通过、输出记录、分类完成、无伪造节点引用；
   - 科学/经验限域结论：若至少 3/4 会话生成 ≥2 个可操作候选且至少一个条件呈 `target_branch_sensitive`（同条件一致）或所有基线 vs 消融会话显示一致的 `provenance_sensitive_only`（且无组内矛盾），可记 `SUPPORTED_LIMITED`（仅 I1 上下文，不等于 E6b met）；若输出可用但无一致差异/组内异质 → `INCONCLUSIVE`；若伪造/不可用/依赖外部记忆 → `REFUTED`。
   - **任何结果都不把 E6b 从 `partial` 升级为 `met`**；不得声称 I2/无前史窗口；不改变 N026/N039/N041 裁定。
7. **验证**：`query.py validate` 基线+变体、`test_network`、`check_docs`、5 项工具单测；1 轮独立上下文 AI 复核 PASS（I1，非外部人类/I2）。
8. **预算**：4 个只读 AI 会话 + 1 次审计整理 + 1 轮复核；无外部数据/网络/新平台。
9. **禁止事项**：不改网络/地图/规范/历史/子项目；不新增能力/节点/边；不把 AI 输出当科学结论；不伪造节点/引用；不删除阴性/不确定；不把 I1 当 I2；不静默改预注册。
10. **修订规则**：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 3. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N041 反事实方法/教训、N044 消费验证建议、N048 网络与 N042 关系候选。
- 改变的决定：从“固定候选选择”推进到“开放候选生成 + 4 会话消融对照”，并预注册穷尽分类；仍仅 I1、不改 E6b 状态。
- 失败反例拒绝条件：若会话依赖隐藏记忆/伪造节点/只复述既有问题/组内差异不小于跨条件差异，则拒绝“开放生成或消融敏感”主张并保留阴性记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N048；来源：N048 RESULT/REVIEW 与 N044 CONSUMPTION_TEST §4.2；`line_transition`：`none`。
