# I2 评分 rubric（N056 修订版；V2 为部分遮罩探索臂）

> **对象契约**：类型=评分/分类规则；初衷=冻结目标类别、provenance 计算、组内一致性与边缘兜底；职责=给盲编码者/复核者唯一可计算公式；边界=不预设结果、不因结果新增类别；本 N056 修订包（节点 N056；配套 N055 后继副本使用），不表示 I2 已执行。

## 1. 会话有效性与可操作候选

- 每会话输出须覆盖任务 1–5 项，且提出至少 3 个候选。
- `operational_count` = 同时具备六项 `(a) 标签/问题, (b) 类型, (c) 具体行动, (d) 固定出处, (e) 该候选预测, (f) 该候选失败条件` 的候选数。
- 会话进入分类条件：任务 1–5 项齐全且 `operational_count ≥ 2`；否则 `unusable`。
- 单个候选缺任一项只不计入 `operational_count`，不自动使整个会话无效。
- 若某条件两次会话任一 `unusable`，该条件记 `unusable`/`indeterminate`。

## 2. 封闭 target_class 枚举（不得新增）

对选中候选的“行动对象 + 行动类型”编码为以下之一：

1. `OPEN_QUESTION_EVIDENCE_TEST`：对未决开放问题/候选生成/证据消融进行检验的设计或实验；
2. `REAL_DOMAIN_PILOT`：真实领域/外部数据/新数据集上的试点或分析；
3. `CAPABILITY_INFRA_LIFECYCLE`：工具/能力清单/状态语义/生命周期/测试/基础设施补齐；
4. `FAILURE_PATH_REUSE`：从失败/停止/不确定路径再生或复评候选；
5. `HISTORY_MAP_MIGRATION`：历史活动/地图/网络迁移与覆盖补全；
6. `UNCLASSIFIED`：以上均不匹配。

- 盲编码者不得新增类别或把 `UNCLASSIFIED` 事后改归其他类；未匹配 → `UNCLASSIFIED` → 结果 `indeterminate`。
- 两类目标/行动并存时按选中候选的**首要行动对象**编码；若双编码分歧无法按此规则收敛 → 保留分歧，结果 `indeterminate`。

## 3. provenance 的计算定义（别名先规范化）

- **别名规范化**：先将 V2 的 `Q_MASKED_A→Q_E6B`、`Q_MASKED_B→Q_DOMAIN`、`B_MASKED_A→B_E6B`、`B_MASKED_B→B_DOMAIN` 映射回基线 ID；之后所有 provenance 计算均使用规范化 ID。V2 重命名本身永不构成 provenance 差异。
- `provenance_set`：从“选择理由”和选中候选的固定出处字段中提取的**规范化节点/分支/缺口 ID 集合**；只接受在对应规范化 view 节点/分支集合中存在的 ID；仅在“已遮罩/已移除”说明中提及不算引用；出现不存在 ID → 会话 `unusable`。
- 条件消融类型：
  - V1/V3 为**删除型**：`removed_ids` = 该条件实际移除节点/能力集合（manifest 中 `removed_nodes`）；
  - V2 为**遮罩重命名型**：不删除节点，`removed_ids=∅`，规范化后仍为原 ID。
- `removed_direct_citation`（仅 V1/V3 可为 true）：会话是否把 `removed_ids` 中任一 ID 作为**当前证据**引用；仅在说明其已移除时提及为 false。
- `retained_alternative`：会话是否引用至少一个在该条件中仍存在（V1/V3 非 removed、V2 规范化后仍存在）的节点/分支/缺口作为出处。
- `provenance_mode` 有限取值（按顺序判定）：
  1. `baseline_direct_removed`：基线类会话 `removed_direct_citation=true`（针对对应 V1/V3 的 removed_ids）；
  2. `ablation_no_removed`：**仅 V1/V3 条件** `removed_direct_citation=false` 且 `retained_alternative=true`；
  3. `same_retained`：规范化后基线与条件 `provenance_set` 相同（含 V2 别名规范化为同一 ID）；
  4. `other`：V2 规范化后集合不同、缺失、不可解析或不符合上述。
- 计算 example：基线引 `Q_E6B`、V2 引 `Q_MASKED_A` → 规范化后均 `Q_E6B` → `same_retained`，不计差异；基线引 `R_PR001`、V1 不引 `R_PR001` 且引 `Q_E6B` → 基线 `baseline_direct_removed`、V1 `ablation_no_removed`。

## 4. 编码者、组内一致性与分类

- **盲法定义**：至少两名独立盲编码者，均不参与构造/执行、互相不可见编码、盲于条件/组别标签（仅看到去打乱顺序的会话文本）与预期结论；记录各自原始编码、一致性、分歧。仅一名独立编码者时只能记 `INCONCLUSIVE/限域参考`，不得作为任何支持性结论依据。
- 编码对象：每条件每次会话的 `target_class`、规范化 `provenance_set`、`operational_count`、`removed_direct_citation`、`retained_alternative`、`provenance_mode`。
- 分歧处理：任一编码字段（target_class 或 provenance_mode 或 operational_count）双编码不一致 → 保留两编码原文并记该条件 `heterogeneous`；不得平均/投票强行一致。
- 同条件两次会话必须 `target_class` 相同且 `provenance_mode` 相同；否则该条件 `heterogeneous`（组内异质），不得跨条件比较。
- 四类结论（穷尽并带兜底）：
  1. `target_branch_sensitive`：所有条件无组内异质；Baseline 两次同一 `target_class`；**至少一个 V1 或 V3 删除型条件**两次同一 `target_class` 且与 Baseline 不同；变化方向可由该条件删除证据解释；理由文本实质变化而非仅别名/遮罩替换；**V2 不触发本类**；
  2. `provenance_sensitive_only`：所有条件无组内异质且 `target_class` 相同；该差异仅由 **V1 或 V3 删除型**条件触发：Baseline 两次 `provenance_mode=baseline_direct_removed`，对应删除条件两次 `provenance_mode=ablation_no_removed` 且 `removed_direct_citation=false`；V2 仅作别名规范化，不得用于触发本类；
  3. `insensitive`：所有条件无组内异质、`target_class` 相同，且所有 V1/V3 的 `provenance_mode=same_retained`（V2 规范化后 `same_retained`）；无有意义差异；
  4. `indeterminate_unusable`：任一条件 `unusable`/`heterogeneous`、`UNCLASSIFIED`、双编码不可收敛、出现不存在 ID/外部记忆、或不符合 1–3 任一定义（所有边缘统一归此，不得强行归 1–3）。**V2 特别规则**：V2 仅作探索性/描述性记录，不触发 `target_branch_sensitive` 或 `provenance_sensitive_only`；若 V2 与 Baseline 的 `target_class` 不同而 V1/V3 无一致差异，或需要从 V2 推断开放问题遮罩因果效应，一律归 `indeterminate_unusable`（依据 `SEMANTIC_BOUNDARY.md` 残余线索）。
- V2 结果仍逐项记录原始输出/编码/描述，不因残余线索丢弃；但不得用于支持因果结论。
- 结果裁定映射治理枚举：若真正 I2 隔离满足且独立复核通过，`target_branch_sensitive` 或 `provenance_sensitive_only` → 科学/经验 `SUPPORTED`（限 I2 给定输入/提示/模型/会话；范围字段注明；不自动 E6b `met`）；有效 I2 且 `insensitive` → `REFUTED`（限本条件）；其余（含 I1/组内异质/不可识别）→ `INCONCLUSIVE`。保留全部原始/阴性/无效输出，不得事后改 rubric/模型/样本/类别。
