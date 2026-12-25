# N039 预注册：PR001 固定半真实数据上的候选方法选择与随机化留出评估

> **对象契约**：类型=研究/机制节点（B：半真实数据方法选择）；初衷=按 N038 审计 §7 选择 B（真实/半真实数据迁移）为唯一主问题，停止同构布尔玩具，在 PR001 固定数据上检验“由观测数据自身证据选择候选方法”是否比 crude/固定方法更接近随机化基准；职责=固定数据、候选方法语法、纯观测 CV 选择规则与留出评估判据；边界=仅 PR001 固定合成数据，不是真实领域科学、不检验 A/E6b 自主问题生成、不宣称系统已能自主持续演化，不改规范/基线/地图/历史/子项目。

## 1. 起因与出处

- 远端审计 `handoffs/AUDIT-20261225-8b06ae2.md` §7：停止同构布尔玩具；将 A（E6b 自主后继生成）与 B（真实/半真实数据迁移）拆开；预注册前明确选 A 或 B 主问题；优先沿用 PR001 固定阴性证据。
- 本节点明确选择 **B 为主问题**（A/E6b 未检验，保持 `partial`，不混入本节点判据）；使用 PR001 固定数据作为半真实固定观测基准（其生成机制是受控合成，非真实领域，明确标注）。
- 固定输入：`scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c`：
  - `observational.csv`：`scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c:evidence/PR001/observational.csv#sha256:77910e24d858e96f987ec379951f50738ff895bfc94baf3a40dbfe09964c041f`
  - `randomized.csv`：`scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c:evidence/PR001/randomized.csv#sha256:030488ae2f9dede1a4799313395f4ada4746c306dbbfcc3fc637ca80ffd6177e`
  - `result.json`：`scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c:evidence/PR001/result.json#sha256:5e7d49fc84dd274c4fd25f98c809fbe78229e00adcda20374e775f1025be2d34`
- 继承证据：N026 在 PR001 上 OLS 调整 `REFUTED`（`nodes/N026-pr001-successor-cycle/RESULT.md`）；N039 不重做 N026，而是检验观测 CV 能否从方法语法中选出一个优于 crude 的方法，并以随机化臂作为留出基准。

## 2. 候选方法空间（程序化生成，结果前固定）

所有方法只使用 `observational.csv`（200 行；列 `confounder(C), treatment(X), outcome(Y)`）拟合与选择；`randomized.csv` 仅用于最后评估，不参与选择。

候选方法由语法 `{crude, ols_add, ols_interact, stratified}` 生成：

1. `crude`：ATE = mean(Y|X=1) − mean(Y|X=0)；预测器用同 X 训练均值（无则全局均值）。
2. `ols_add`：OLS `Y ~ 1 + X + C`；ATE = `b_X`；预测器同一模型。
3. `ols_interact`：OLS `Y ~ 1 + X + C + X*C`；ATE = `b_X + b_XC * mean(C)`（观测样本 C 均值）；预测器同一模型。
4. `stratified`：对 C=0/1 各算 `mean(Y|X=1,C=c) − mean(Y|X=0,C=c)`，按观测样本 `P(C=c)` 加权平均；预测器用 `(X,C)` 单元均值，缺失单元退到同 X 均值，再退到全局均值。

方法顺序固定为 `crude, ols_add, ols_interact, stratified`；OLS 用最小二乘闭式实现（Python 标准库/独立矩阵计算，禁止使用随机化臂拟合）。

## 3. 选择规则（仅用观测数据）

- 固定 5 折交叉验证：按 `observational.csv` 原始行序，行索引 `i` 归入 `fold = i % 5`（0..4）。
- 对每个方法 m、每个 fold：在其余 4 折上拟合 m（包括预测器所需的系数/单元均值），在留出折上计算平方误差；汇总 200 个 out-of-fold 预测的均方误差 `cv_mse[m]`。
- 选择 `selected = argmin cv_mse[m]`（并列按固定方法顺序取前）。
- 选定后在全部 200 行观测上重新拟合 selected，计算 `selected_ate`。
- 随机化留出基准：`d_rand = mean(Y|X=1, randomized) − mean(Y|X=0, randomized)`（同时核对固定 `result.json` 的 `randomized.difference=0.075878`）；不使用 `ground_truth` 字段。

## 4. 指标与判据

- 记录：每方法 `cv_mse`、全观测拟合 `ate`、与 `d_rand` 的绝对差 `abs_err`；`selected`、`selected_cv_mse`、`selected_ate`、`selected_abs_err`、`crude_abs_err`；排序。
- **SUPPORTED** 需同时满足：
  1. `selected` 不是 `crude`（调整/函数形式方法被观测 CV 选出）；
  2. `selected_cv_mse < crude_cv_mse`；
  3. `selected_abs_err < crude_abs_err`（相对随机化留出基准误差小于 crude）。
- **REFUTED**：任一不满足；**INCONCLUSIVE**：脚本/数据/模型失败或固定输入哈希不符。
- 预期：观测 CV 可能选出调整模型，误差小于 crude；但 PR001 观测重叠稀疏（N026 已见），即使优于 crude 也未必接近随机化基准；无论结果如何保留全部数值，不事后改方法/折/判据。
- 辅助（不参与判据）：随机化臂结果仅作为评估基准；报告各方法误差、CV MSE 排名、selected 与最优固定方法的差异。

## 5. 边界、预算与复核

- 边界：PR001 为受控合成固定数据，不是真实领域发现；候选方法空间是预注册有限语法，不是开放方法发现；不检验 A/E6b 自主后继生成；不证明真实领域有效性、完整自主持续科学演化或 E6b `met`。
- 预算：本地确定性脚本（标准库、无网络），一次运行；1 轮独立上下文 AI 复核；不新建平台/目录/CI；不改规范/基线/地图/历史/子项目。
- 成功/失败：预注册先于脚本；固定数据/方法/折/判据不改；脚本可复算；1 轮复核 PASS；否则保留失败并停止。
- 复核独立性：独立上下文 AI，非外部人类/无前史窗口；超预算停止。
- 禁止事项：不预装隐藏权重/语义映射/目标关系表/完整因果图；不用随机化臂做方法选择；不使用 `ground_truth`；不事后改阈值/折；不把 PR001 结果外推真实领域。
- 修订规则：可修订并保留旧记录；旧预注册/结果不改写。

## 6. 预期与不预填结论

实施、结果与复核见 [RESULT.md](RESULT.md)；本预注册不预填结论。
