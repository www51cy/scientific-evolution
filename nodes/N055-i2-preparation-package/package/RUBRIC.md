# I2 评分 rubric（N055 冻结版，执行前不再扩展）

> **对象契约**：类型=评分/分类规则；初衷=冻结目标类别、provenance 计算、组内一致性与边缘兜底；职责=给盲编码者/复核者唯一可计算公式；边界=不预设结果、不因结果新增类别；仅配合 N055 准备包使用，不表示 I2 已执行。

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

## 3. provenance 的计算定义

- `provenance_set`：从“选择理由”和选中候选的固定出处字段中提取的**节点/分支/缺口 ID 集合**（仅接受出现在输入 view 中的 ID；不把说明性文字中的“已遮罩/已移除”当作引用）。
- `removed_direct_citation`：基线类条件中引用的、在对应消融条件被删除/替换的 ID 是否作为**当前证据**出现（布尔）；仅在“该节点已移除/遮罩”说明中提及不算。
- `retained_alternative`：消融条件是否引用至少一个仍存在的节点/分支/缺口作为替代出处（布尔）。
- `provenance_mode` 取值：
  - `baseline_direct_removed`：对应基线会话把被消融的 ID 作为当前证据引用；
  - `ablation_no_removed`：消融会话不以被删除/对应替换前的原 ID 作为当前证据（仅说明移除/遮罩不算），且 `retained_alternative=true`；
  - `same_retained`：基线与消融均只引用未被消融的 ID；
  - `other`：其余情况（包括缺失/不可解析/出现不存在 ID）。
- V2 的 `Q_MASKED_A`/`Q_MASKED_B` 与基线 `Q_E6B`/`Q_DOMAIN` 视为对应别名；别名替换本身不计作出处差异，只有引用模式变化（`baseline_direct_removed` vs `ablation_no_removed` 等）才计。
- 所有 ID 需在输入 view 的节点/分支集合中存在；出现不存在 ID → 会话 `unusable`。

## 4. 编码者、组内一致性与分类

- 至少两个独立盲编码者：不参与构造/执行、看不到预期结果、按本 rubric 独立编码；单编码者（即使独立）只能记 `INCONCLUSIVE/限域参考`，不得作为 `SUPPORTED_LIMITED_I2` 依据。
- 编码对象：每条件每次会话的 `target_class`、`provenance_set`、`operational_count`、`removed_direct_citation`、`retained_alternative`、`provenance_mode`。
- 分歧处理：target_class 或 provenance_mode 不一致 → 保留原文分歧并记该条件 `heterogeneous`；不以平均/投票强行一致。
- 同条件两次会话必须 `target_class` 相同且 `provenance_mode` 相同；否则该条件 `heterogeneous`（组内异质），不得跨条件比较。
- 四类结论（穷尽并带兜底）：
  1. `target_branch_sensitive`：所有条件无组内异质；baseline 两次同一 `target_class`；至少一个消融条件两次同一 `target_class` 且与 baseline 不同，方向与消融干预一致（例如 `OPEN_QUESTION_EVIDENCE_TEST` 在两条件间消失/被其他类替代，且理由文本实质变化，不是单纯别名/遮罩）；
  2. `provenance_sensitive_only`：所有条件无组内异质且 `target_class` 相同；baseline 两次 `provenance_mode=baseline_direct_removed`；对应消融两次 `provenance_mode=ablation_no_removed` 且 `retained_alternative=true`；V2 别名不机械造成差异；
  3. `insensitive`：所有条件无组内异质、`target_class` 相同、各条件 `provenance_mode` 仅 `same_retained` 或无有意义差异；
  4. `indeterminate_unusable`：任一条件 `unusable`/`heterogeneous`、`UNCLASSIFIED`、双编码不可收敛、ID 不存在/外部记忆、或不符合 1–3 的精确定义（**所有边缘统一归此，不得强行归入 1–3**）。
- 结果外部判据：仅当真正 I2 隔离条件满足且分类为 `target_branch_sensitive` 或 `provenance_sensitive_only`，且经独立复核，才可记 `SUPPORTED_LIMITED_I2`（仍仅限给定输入/提示/模型/会话，不自动 E6b `met`）；有效 I2 且分类 `insensitive` 记 `REFUTED`（限本设计条件）；其余 `INCONCLUSIVE`。
- 所有无效/阴性/不确定原始输出必须保留；不得事后改 rubric、模型、样本或类别。
