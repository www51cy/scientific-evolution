# N037 结果：多候选表示/方法选择与问题选择原型

> **对象契约**：类型=机制原型/受控实验节点结果；初衷=把预注册固定路径的表示修订推进为系统在多个候选表示/方法间依据自身证据选择，并自主选择下一问题；职责=记录预注册、轨迹、实际输出、限制与裁定；边界=仅受控布尔环境，不构成真实领域科学或 E6b `met`。

## 1. 预注册与固定版本

- 预注册：`nodes/N037-method-question-selection/PREREGISTRATION.md`。
- 预注册提交：`b0cda7860bf9113096db9bbd8a3616bf90f58ed6`。
- 固定产物提交：`44ac5b231c7ec8e9b137ae455663cc6eb2a49872`。
- 独立复核记录：见 [REVIEW.md](REVIEW.md)。

## 2. 实施与固定证据

- `method_question_prototype.py`：`44ac5b231c7ec8e9b137ae455663cc6eb2a49872:nodes/N037-method-question-selection/method_question_prototype.py#sha256:fa7296a05bdb301779994d9ac750f86805212aa45609b5fadf69871669f0e3fb`
- `results.json`：`44ac5b231c7ec8e9b137ae455663cc6eb2a49872:nodes/N037-method-question-selection/results.json#sha256:6d20c306fb734c21ed2a86e6272b5c18a18958d12d2ee8d026b3dd43b411bc45`
- `trace.md`：`44ac5b231c7ec8e9b137ae455663cc6eb2a49872:nodes/N037-method-question-selection/trace.md#sha256:8e751939fd9cf0e088479d95f172ce7902afe427009af222da4ff232a3cbaebe`
- `EXPERIMENT.md`：`44ac5b231c7ec8e9b137ae455663cc6eb2a49872:nodes/N037-method-question-selection/EXPERIMENT.md#sha256:e9571c1c08bef0cbf639dcdedfb19dee2aac98fe7de0726055d8d4a33ae727b9`
- 预注册 SHA-256：`ffdca580547802de9416b45f17e578a71d5f4b82405159bb6d6bf7276aa54d18`。

实际运行：

```text
python3 -B nodes/N037-method-question-selection/method_question_prototype.py \
  --output nodes/N037-method-question-selection/results.json \
  --trace nodes/N037-method-question-selection/trace.md
```

实际结果：

- **Full / 变化世界**：方法序列前 5 次 `static`，第 5 次观察反例后第 6 次起 `one_switch`（`method_changes=1`）；最终唯一合法切分 c=5，`pre_rule=XOR`、`post_rule=XNOR`；历史解释率 1.0；12 次查询；
- **Full / 稳定世界**：始终 `static`（`method_changes=0`），最终 XOR，历史解释率 1.0；12 次查询；
- **Static-only / 变化世界**：第 5 次后静态一致性被推翻，停止，无方法变化，无一致静态模型（解释率 0.0）；
- **反事实**：前 4 次历史相同；第 5 次观测为 0（XOR）时下一步方法 `static`，为 1（XNOR）时为 `one_switch`；
- 14 项操作判据全部满足，阶段科学裁定 **`SUPPORTED`（仅限受控原型）**。
- 自动轨迹见 [trace.md](trace.md)，明确标为程序生成、不是外部科学证据。

## 3. 复核与验证

- 独立上下文 AI 复核：`PASS`（限定范围；1/1 轮；I1 级，非外部人类/无前史远端独立窗口），见 [REVIEW.md](REVIEW.md)。复核独立复跑输出字节一致、数值/判据正确、保护文件/历史未改。
- 产物树检查：
  ```text
  python3 -B tools/check_docs.py
  OK: links, evidence hash refs, node files and status tables valid
  exit 0

  python3 -B -m unittest tools.test_check_docs -q
  Ran 5 tests ... OK
  exit 0
  ```
- 复核非阻断注记：预注册 5 条编号条件 vs 脚本 14 项操作分解；“第 5 次反例后切换”由方法序列/trace 显示；指标名与预注册略异（`explained` vs `history_explained_fraction`、`method_after_step5` vs `counterfactual_method_after_step5`）；Static-only trace 未记录候选数；`explained=0.0` 表示停止时无一致模型而非前缀比例；`one_switch` 最终模型并列 tie-break 未预注册（本结果唯一切分无影响）；`valid_splits` 允许空前段 c=1（本环境无影响）；CURRENT 地图范围描述未含 N019（既有问题，后续整理）。

## 4. 结果裁定

- 工程/治理验收：`PASS`（限定范围：预注册先于产物、脚本确定性可复算、判据未改、独立复核 1/1 轮 PASS；非外部人类/无前史窗口）。
- 科学/经验裁定：`SUPPORTED`（仅限：受控布尔函数环境、两候选表示、至多一次切换、固定最简单一致/EIG 规则与预注册判据；不外推真实领域、开放表示发现或 E6b `met`）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核对预注册、环境、脚本、轨迹、判据、保护文件与数值。
- 内部一致与外部/经验有效性分开：脚本/轨迹/文档一致；真实外部有效性未建立。

## 5. 认识变化与规则影响

- 与 N035 相比，`static→one_switch` 的切换由“最简单一致表示”在证据基础上选择，而不是在反例分支按预注册脚本直接指定；系统同时自主选择下一步问题；稳定世界不增加表示复杂度；反事实观测翻转改变下一步方法选择；Static-only 无法解释变化历史。
- 限制：只有两种表示（且最简单一致规则在两种表示下行为等价于首次静态不一致即切换）；表示库/查询策略/切换规则均为预注册固定；不是开放表示发现或真实科学。
- 对现行规则影响：`维持暂定`；不改规范/基线/地图。

## 6. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`，未 `REUSED`）；消费证据：N033 的 E1–E6/反事实核验矩阵、N034 对照经验、N035 思维/自修订原型；因该证据改变的决定：从固定修订路径推进到多候选表示/方法按证据选择 + 问题选择 + 反事实；失败拒绝条件：若方法选择不随观测改变、稳定世界增加复杂度、或 Static-only 也能解释完整历史，则本原型失败；本节点不构成跨问题复用。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N/A；来源：委方“科学演化是思维”与 N036 下一步；`line_transition`：`none`；本节点未改 `PROJECT_MAP.md`。

## 7. 能力增量、目标距离与下一步

- 能力增量：得到多候选表示/方法按证据选择、主动问题选择与反事实方法敏感的可执行原型；未增加真实领域/机器能力，未证明开放科学或 E6b。
- 目标距离：仍是玩具环境、两方法/一次切换/固定规则；无真实领域数据、无开放问题/表示生成、无无前史窗口验证；E6b `partial`、MW-001 `RECORDED`、GAP-01 未开始；总目标仍有实质距离。
- 下一步：把“多候选问题/表示/方法按证据选择”放入真实/半真实未知问题（PR001 后继或 GAP-01），让候选问题/表示不再全由预注册固定，检验结果是否改变后续问题/方法选择，并由无前史窗口复核。
