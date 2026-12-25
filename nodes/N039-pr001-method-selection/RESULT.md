# N039 结果：PR001 固定半真实数据上的候选方法选择与随机化留出评估

> **对象契约**：类型=研究/机制节点结果（B：半真实数据方法选择）；初衷=按 N038 审计选择 B 为唯一主问题，检验观测 CV 方法选择在 PR001 固定数据上是否选出优于 crude 的调整方法；职责=记录预注册、实际输出、限制与裁定；边界=仅 PR001 固定合成数据，不构成真实领域科学、不检验 A/E6b 自主问题生成或系统自主持续演化。

## 1. 预注册与固定版本

- 预注册：`nodes/N039-pr001-method-selection/PREREGISTRATION.md`。
- 预注册提交：`b4660038dd0cba9c7ab9570b83e787d662c4ba63`。
- 固定产物提交：`e7221769b9532b6464361517c0ee240948a9576e`。
- 独立复核记录：见 [REVIEW.md](REVIEW.md)。

## 2. 实施与固定证据

- `run_method_selection.py`：`e7221769b9532b6464361517c0ee240948a9576e:nodes/N039-pr001-method-selection/run_method_selection.py#sha256:71a20dc122d4c1a37ae79c6fb728c7b23e080ab1ec1b2a8aa44fd190bd0ea5c1`
- `results.json`：`e7221769b9532b6464361517c0ee240948a9576e:nodes/N039-pr001-method-selection/results.json#sha256:833159760d989df0ee02fd9b1bbd9c28dbbb2a382443fd7517fc28c3e7648909`
- `EXPERIMENT.md`：`e7221769b9532b6464361517c0ee240948a9576e:nodes/N039-pr001-method-selection/EXPERIMENT.md#sha256:c165bab3195405f34784feb111241bcf22799fc39ace2db4560d44a3924dce83`
- 预注册 SHA-256：`44a7d4fdc25eb2e80b4a6f13dede600af605a23f3f5e705067d283ed2d55ed5a`。

实际运行：

```text
python3 -B nodes/N039-pr001-method-selection/run_method_selection.py \
  --output nodes/N039-pr001-method-selection/results.json
```

实际结果：

| 方法 | CV MSE | 全观测 ATE | 与随机化差绝对误差 |
|---|---:|---:|---:|
| `crude` | 1.544314 | 1.086782 | 1.010904 |
| `ols_add` | 1.132852 | -0.554057 | 0.629935 |
| `ols_interact` | 1.174662 | -0.612401 | 0.688279 |
| `stratified` | 1.174662 | -0.612401 | 0.688279 |

- 仅观测 5 折 CV 选出 `ols_add`（最低 CV MSE）；`selected != crude`、CV MSE 低于 crude、对随机化留出基准绝对误差 `0.629935 < 1.010904`；3 项判据全部满足，阶段科学裁定 **`SUPPORTED`（仅限 PR001 固定数据与候选语法）**。
- 辅助：`ols_add` 误差仍约 0.63，远未接近随机化基准 `0.075878`（约 8 倍），与 N026 `REFUTED` 一致；不宣称简单调整可复现随机化基准。

## 3. 复核与验证

- 独立上下文 AI 复核：`PASS`（限定范围；1/1 轮；I1 级，非外部人类/无前史远端独立窗口），见 [REVIEW.md](REVIEW.md)。复核独立复跑输出字节一致、Fraction 独立复算全部数值一致、判据正确、保护文件/历史未改。
- 产物树检查：
  ```text
  python3 -B tools/check_docs.py
  OK: links, evidence hash refs, node files and status tables valid
  exit 0

  python3 -B -m unittest tools.test_check_docs -q
  Ran 5 tests ... OK
  exit 0
  ```
- 复核非阻断注记：二值 C 下 `ols_interact` 与 `stratified` 代数等价（有效 3 个不同方法）；失败路径以抛错/非零退出而非 JSON `INCONCLUSIVE`；`result.json` 含 `ground_truth` 但脚本未读取；阶段记录已收尾补全。

## 4. 结果裁定

- 工程/治理验收：`PASS`（限定范围：预注册先于产物、脚本确定性可复算、判据未改、独立复核 1/1 轮 PASS；非外部人类/无前史窗口）。
- 科学/经验裁定：`SUPPORTED`（仅限：PR001 固定合成数据、候选方法语法、5 折观测 CV 选择、随机化留出基准与预注册判据；不外推真实领域、开放方法发现或 E6b `met`）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核对输入哈希、方法实现/折/选择/留出、保护文件与数值。
- 内部一致与外部/经验有效性分开：脚本/文档/结果一致；真实外部有效性未建立。

## 5. 认识变化与规则影响

- 观测 CV 可在给定语法内选出比 crude 误差更小的调整方法（`ols_add`），但误差仍约 0.63，说明 PR001 稀疏重叠下线性调整未复现随机化基准；这是对 N026 阴性结果的补充，不是真实领域发现。
- 本节点只检验 B（半真实数据方法选择）；候选方法空间由预注册有限语法生成，不是系统自主生成开放问题；不检验 A/E6b。
- 对现行规则影响：`维持暂定`；不改规范/基线/地图。

## 6. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`，未 `REUSED`）；消费证据：N026 PR001 `REFUTED` 结果、N038 审计对 B（半真实数据迁移）的下一步；因该证据改变的决定：使用固定 PR001 数据+仅观测 CV 选方法+随机化留出评估，避免用随机化臂选择；失败拒绝条件：若方法选择用了随机化/ground_truth、或未优于 crude、或数据/模型失败，则本节点失败；本节点不构成跨问题复用。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N/A；来源：N038 审计 §7 B 选择 + PR001 固定数据；`line_transition`：`none`；本节点未改 `PROJECT_MAP.md`。

## 7. 能力增量、目标距离与下一步

- 能力增量：在 PR001 固定数据上完成一次仅用观测 CV 的方法选择与随机化留出评估，显示 selected 优于 crude 但远未接近随机化基准；未增加真实领域/机器能力，未检验 A/E6b。
- 目标距离：仍是 PR001 固定合成数据、有限方法语法；无真实领域数据、无开放问题/方法生成、无无前史窗口验证；E6b `partial`、MW-001 `RECORDED`、GAP-01 未开始；总目标仍有实质距离。
- 下一步：若继续 B，需真实/外部数据与更开放候选方法生成（不能仅换 PR001 方法库）；若转 A，应独立预注册 E6b 自主问题/候选生成与外部验证，不与 B 结果混算。按审计要求两者拆开验证。
