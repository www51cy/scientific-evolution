# Governance

> **对象契约**：类型=推演治理规范；初衷=保证每一步从驱动因素到状态变更都合法、可核验、可反证；职责=定义状态、事件、判据、约束、许可、禁令、纪律和检查；边界=不保存研究结论、实验流水或未发生的历史；维护/验收见本文件。

## 1. 权威来源

- `CHARTER.md`：唯一根问题的状态与边界。
- `ledger/events.jsonl`：不可变追加事件账本，回答“发生了什么合法状态变化”。
- `state/current.json`：当前机器可读状态，回答“现在是什么状态”。
- `CURRENT.md`、`PROJECT_MAP.md`：只读派生视图，不是权威来源。
- `qlib/`、`nautilus_trader/`：独立 submodule，保存实现、实验和原始证据。

同一事实只能有一个权威来源。叙述、摘要和图表不能覆盖账本或当前状态。

## 2. 状态与事件

当前状态至少包含：

```text
ROOT          # UNRESOLVED 或 DEFINED，含 question 和 boundary
MAINLINE      # 当前唯一主线；ROOT 未定义时必须为空
ACTIVE_STEP   # 当前等待裁定的步骤；同一时刻最多一个
STEPS         # 步骤、裁定、证据引用、消费去向与约束增量
GAPS          # 尚未解决的未知或阻塞
CONSTRAINTS   # 已生效约束
CAPABILITIES  # 已合法写入并可复用的机器能力
BRANCHES      # 支线及其状态
LICENSES      # 已签发许可
NEGATIVES     # 不可变阴性结果
ARCHIVED_MAINLINES # 被替换后归档的旧主线
LAST_EVENT_ID # 当前状态对应的最后事件
```

每个账本事件使用统一信封：

```json
{
  "id": "E000001",
  "type": "EVENT_TYPE",
  "at": "2026-12-24T09:19:24Z",
  "parents": [],
  "payload": {}
}
```

事件 ID 必须唯一，采用 `E` 加六位序号；`parents` 只能引用更早的事件。事件一旦追加不得原地改写。

## 3. 五类控制

### 3.1 判据

每个 `STEP_PROPOSED` 必须预先给出：

- `pressure`：驱动本步的 GAP、约束或反证；
- `intervention`：实际改变或操作什么；
- `counterfactual`：假设不成立时应当看到什么；
- `predicted_outcomes`：支持与反驳的可观察结果；
- `decision_rule`：何种证据判定为 `SUPPORTED`、`REFUTED`、`INCONCLUSIVE` 或 `BLOCKED`；
- `budget`：时间、算力、数据或资金上限；
- `prohibitions_checked=true`：确认未预装被禁结构。

没有干预与反事实设计的步骤可以记录观察，但不能裁定因果，也不能写入机器能力。

### 3.2 约束

`STEP_ADJUDICATED` 中的 `constraint_delta` 每项必须记录：

```text
constraint_id, predicate, scope, feasible_before, feasible_after
```

默认只允许收窄路径，即 `feasible_after ⊆ feasible_before`。若要扩大可行路径，必须先追加 `LICENSE_GRANTED`（类型 `RELAX_CONSTRAINT`），再追加 `CONSTRAINT_RELAXED`。下一步只能从收窄后的可行路径和当前预算允许的动作中选择。

### 3.3 许可

合法状态变更由事件类型规定；跨越主线边界的变更必须持有显式许可：

- `PROMOTE`：许可目标为 `<branch_id>-><mainline_id>`，且证据不得为空。
- `WRITE_CAPABILITY`：许可目标等于 `capability_id`，且证据不得为空。
- `RELAX_CONSTRAINT`：许可目标等于 `constraint_id`，且证据不得为空。

支线变成主线必须同时满足：该支线解决当前主线阻塞；通过预先注册的因果或反事实判据；在相同约束和预算下优于当前主线；未违反禁令；旧主线被显式归档。无许可的 `PROMOTE` 是非法状态变更。

支线结束时必须执行 `RETURN` 或 `PROMOTE`。`RETURN` 必须返回可追踪的增量（约束、能力、反证或 GAP），或者明确记录无增量。支线不得悬空，也不得静默取代主线。

### 3.4 禁令

以下字段和做法不允许出现在状态、事件或推演关系中：

- 注意力权重、关系权重或隐藏重要性分数；
- 预装语义映射；
- 目标关系表或预填关系图；
- 事后修改成功判据；
- 以记录完整、图结构漂亮或检查器通过代替科学推演。

任何关系必须来自事件中的显式来源。证据不足时只能保留为 `GAP`，不得补造节点、边或权重。

### 3.5 纪律

`REFUTED` 和 `INCONCLUSIVE` 裁定必须携带 `negative` 对象，记录唯一 ID、范围、条件和结果。阴性结果不可删除、不可改为阳性。

禁止仅通过增加模块、修改指标或更换判据来消除阴性结果。后续工作只能作为新步骤重新预注册；新结果不能追溯修改旧裁定，只能界定旧结果的适用边界。

## 4. 消费与机器能力

裁定必须区分三种去向：

- `consumed_by`：被指定的后续步骤或判断临时消费；范围明确、可追溯。
- `capability_candidates`：拟写入机器能力的候选项，此时尚未生效。
- `NEGATIVES`：只作为边界和反证保留，不进入下一步前提。

真正写入机器能力必须再追加 `CAPABILITY_WRITTEN`，并且需要 `WRITE_CAPABILITY` 许可、已支持的裁定、实现引用、证据引用和适用范围。机器能力是固定版本、可复用、可撤销的；不得以口头结论或未验证结果代替。

## 5. 合法转换

| 转换 | 条件 |
|---|---|
| `INITIALIZE_MAINLINE` | `ROOT` 已定义且尚无主线；`from=ROOT`。 |
| `OPEN_BRANCH` | 存在明确 GAP、约束或反证，支线有边界。 |
| `CONTINUE` | 当前主线仍有可行步骤，且新步骤有可反驳判据。 |
| `RETURN` | 支线已有裁定，目标为当前主线（或 ROOT），并带回 `return_delta` 或明确 `no_delta=true`。 |
| `PROMOTE` | 支线至少有一个 `SUPPORTED` 裁定；持有目标为 `<branch>-><new_mainline>` 的 `PROMOTE` 许可；旧主线归档。 |
| `BLOCK` | 缺少数据、证据、预算、授权，或所有路径已被约束排除。 |

`state/current.json` 必须与从 `ledger/events.jsonl` 完整回放得到的状态一致。检查器会重放账本，发现状态漂移、非法主线替换、未许可写入或约束扩张时失败。

## 6. 事件类型

| 类型 | 必需载荷 |
|---|---|
| `GENESIS` | `initial_root_status=UNRESOLVED`；必须为首条且唯一。 |
| `ROOT_DEFINED` | `question`、`boundary`；只能定义一次。 |
| `GAP_OPENED` | `gap_id`、`statement`、`scope`。 |
| `STEP_PROPOSED` | `step_id`、`parent`、`pressure`、`question`、`intervention`、`counterfactual`、`predicted_outcomes`、`decision_rule`、`budget`、`prohibitions_checked=true`。 |
| `STEP_ADJUDICATED` | `step_id`、`verdict`、`evidence_refs`、`consumed_by`、`capability_candidates`、`constraint_delta`、`negative`。 |
| `LICENSE_GRANTED` | `license_id`、`license_type`、`target`、`criteria`、`evidence_refs`。 |
| `CONSTRAINT_RELAXED` | `constraint_id`、`license_id`、`feasible_before`、`feasible_after`。 |
| `TRANSITION_APPLIED` | `transition_id`、`transition_type`、`from`、`to`、`reason`；`PROMOTE` 需 `license_id`。 |
| `CAPABILITY_WRITTEN` | `capability_id`、`source_step`、`implementation_ref`、`evidence_ref`、`scope`、`license_id`。 |

## 7. 检查

运行：

```bash
python3 -B tools/check_state.py
python3 -B -m unittest tools.test_check_state -v
```

检查器验证结构、引用、唯一性、许可、阴性记录、约束收窄、禁令和不可变账本边界。结构通过不等于科学结论成立；因果和反事实的语义核验仍需独立审查。
