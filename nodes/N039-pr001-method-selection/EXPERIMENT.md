# N039 实验记录：PR001 固定半真实数据上的候选方法选择与随机化留出评估

> **对象契约**：类型=研究/机制实验记录（B：半真实数据迁移）；初衷=在 PR001 固定数据上检验观测 CV 方法选择能否选出优于 crude 的调整方法，并用随机化臂留出评估；职责=记录固定数据、方法空间、选择与结果；边界=仅 PR001 固定合成数据，不构成真实领域发现，不检验 A/E6b 自主问题生成，不证明系统自主持续科学演化。

## 1. 固定数据与方法

严格按 [PREREGISTRATION.md](PREREGISTRATION.md)：

- 输入固定子项目 `scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c`：`observational.csv`（200 行）、`randomized.csv`（400 行）、`result.json`；哈希在运行中核对一致。
- 候选方法由语法生成：`crude`、`ols_add`（Y~1+X+C）、`ols_interact`（Y~1+X+C+X*C）、`stratified`（按 C 加权层内差）；方法顺序固定。
- 选择只用观测数据：5 折 CV（行序 `i%5`），计算 out-of-fold 预测 MSE，选 `cv_mse` 最小方法（并列按方法顺序）；选定后在全部观测数据重拟合求 ATE。
- 随机化臂仅作留出基准：`d_rand=mean(Y|X=1)-mean(Y|X=0)`，核对固定 `result.json` 的 `randomized.difference=0.075878`；不使用 `ground_truth`。
- 判据：`selected != crude`；`selected cv_mse < crude cv_mse`；`selected abs_err < crude abs_err`。

## 2. 实际运行与结果

```text
python3 -B nodes/N039-pr001-method-selection/run_method_selection.py \
  --output nodes/N039-pr001-method-selection/results.json
```

实际结果（`results.json`）：

| 方法 | CV MSE | 全观测 ATE | 与随机化差绝对误差 |
|---|---:|---:|---:|
| `crude` | 1.544314 | 1.086782 | 1.010904 |
| `ols_add` | 1.132852 | -0.554057 | 0.629935 |
| `ols_interact` | 1.174662 | -0.612401 | 0.688279 |
| `stratified` | 1.174662 | -0.612401 | 0.688279 |

- 观测 CV 选出 `ols_add`（最低 CV MSE 1.132852）；
- `selected=ols_add`，非 crude；CV MSE 低于 crude；对随机化基准绝对误差 0.629935 低于 crude 的 1.010904；
- 3 项预注册判据全部满足，裁定 **`SUPPORTED`（仅限 PR001 固定半真实数据与候选语法）**。
- 辅助：即使选中 `ols_add`，误差仍约 0.63，明显未接近随机化基准 0.075878；与 N026 `REFUTED` 一致，简单调整不能在该稀疏重叠观测数据上复现随机化基准。

## 3. 解释与限制

- 本节点检验 B（半真实数据上的方法选择）：选择只基于观测数据内部 CV，不使用随机化臂/ground truth；结果说明观测 CV 能从有限语法中选出比 crude 误差更小的调整方法，但不能把该结果当作真实领域科学发现。
- 仍为 PR001 固定合成数据（生成机制已知、样本量小、重叠稀疏）；候选方法空间有限且预注册固定；`ols_add` 与 `ols_interact`/`stratified` 数值关系反映数据本身。
- 本节点未检验 A（E6b 自主后继生成）：候选方法由语法/实验者预注册，不是系统自主生成开放问题；E6b 仍 `partial`；MW-001 仍 `RECORDED`；GAP-01 真实领域未开始。
- 下一步：若继续 B，应使用真实/外部数据与更开放的方法候选生成；若转向 A，应独立设计问题/候选生成与外部验证，不能把本节点结果混算 E6b 成功。
