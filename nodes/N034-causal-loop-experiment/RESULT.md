# N034 结果：最小因果闭环与结果驱动后继的对照实验

> **对象契约**：类型=受控机制实验节点结果；初衷=用因果干预/反事实检验最小结果→后验→后继实验选择闭环；职责=记录预注册、实际输出、判据、限制与裁定；边界=仅限合成因果任务，不构成真实领域科学、E6b `met` 或完整系统能力。

## 1. 预注册与固定版本

- 预注册：`nodes/N034-causal-loop-experiment/PREREGISTRATION.md`。
- 预注册提交：`5ecc7d6218cd75255e1b8b24a4a27985ed18723c`。
- 固定产物提交：`3357178b684788c3e5bd6f34216a63aa9712c1cd`。
- 独立复核记录：见 [REVIEW.md](REVIEW.md)。

## 2. 实施与固定证据

- `run_causal_loop.py`：`3357178b684788c3e5bd6f34216a63aa9712c1cd:nodes/N034-causal-loop-experiment/run_causal_loop.py#sha256:804b7f688859c06cf79bda152ae1a6ad8c01f61d676c4b0b895b93b3fd857ceb`
- `results.json`：`3357178b684788c3e5bd6f34216a63aa9712c1cd:nodes/N034-causal-loop-experiment/results.json#sha256:4832db7e31da217b60eb98edc4a872e8add4014047fbb640c90189cf46a6e12a`
- `EXPERIMENT.md`：`3357178b684788c3e5bd6f34216a63aa9712c1cd:nodes/N034-causal-loop-experiment/EXPERIMENT.md#sha256:ac4aed520f42c4a02010cebd0bec7682b2b8665a35ac7940604f061db9610c1d`
- 预注册固定 SHA-256：`47dc927ea1c4aca4a960ae9c8b1cc3f20363f3a6ffdb914c80981ea8a96351f8`。
- 实际运行命令：
  ```text
  python3 -B nodes/N034-causal-loop-experiment/run_causal_loop.py \
    --output nodes/N034-causal-loop-experiment/results.json
  ```
- 实际汇总（80 tasks，T=20）：
  - A 闭环自适应：entropy `0.891572`，true_post `0.508354`，MAP `0.5875`，steps_to_0.9 `20.1125`；
  - B 随机动作：entropy `1.195756`，true_post `0.348498`，MAP `0.4500`，steps_to_0.9 `21.0`；
  - C 固定周期：entropy `1.134044`，true_post `0.374455`，MAP `0.5125`，steps_to_0.9 `21.0`；
  - 反事实策略敏感度：`156/1600 = 0.0975`；辅助 L1 差 `0.117256`。
- 预注册判据全部满足，按规则裁定 **`SUPPORTED`（仅限固定合成任务/种子/预算/判据）**。

## 3. 复核与验证

- 独立上下文 AI 复核：`PASS`（限定范围；1/1 轮预算；I1 级，非外部人类/无前史远端独立窗口），见 [REVIEW.md](REVIEW.md)。复核独立复跑两次输出字节一致、独立重实现复算全部聚合/分组数值一致、判据/裁定正确、保护文件/历史/子项目未改。
- 固定产物工作树检查：
  ```text
  python3 -B tools/check_docs.py
  OK: links, evidence hash refs, node files and status tables valid
  exit 0

  python3 -B -m unittest tools.test_check_docs -q
  Ran 5 tests ... OK
  exit 0
  ```
- 复核非阻断注记：动作 1/2 期望熵数学并列需 `1e-15` 容差实现预注册最小索引（复核 4,800 决策状态零不一致）；MAP argmax 并列规则未在预注册写明（A 有 5 个并列，最小索引下 0.5875，最大索引下 0.5625 仍 ≥ C+0.05 但触发脚本严格 `>` 边界）；“四项”实际五项比较；敏感度含最后一步（排除后 0.0901 仍 ≥0.05）；results 只存聚合/分组、可由种子复算。

## 4. 结果裁定

- 工程/治理验收：`PASS`（限定范围：预注册先于产物、脚本确定性可复算、判据未改、独立复核 1/1 轮 PASS；非外部人类/无前史窗口）。
- 科学/经验裁定：`SUPPORTED`（仅限：本受控合成因果假设选择任务、80 个固定种子、T=20、预注册动作/概率与判据；不外推真实领域/一般科学能力）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核对环境/脚本/指标/判据/保护文件与数值复算。
- 内部一致与外部/经验有效性分开：脚本/输出/文档一致；仅合成机制证据，外部有效性未建立。

## 5. 认识变化与规则影响

- 在受控合成任务中，A 的结果→后验→期望信息选择闭环比随机/固定动作对照取得更低最终熵与更高 MAP，且翻转观测会改变下一动作（policy sensitivity 0.0975）；这支持“结果驱动后继”机制在本环境中的因果作用，但不证明真实科学发现或 E6b `met`。
- 分组显示 H0/H3 的 MAP 仍低（A 0.50/0.45），20 步预算/信息结构下未完全识别；不事后改判据。
- 对现行规则影响：`维持暂定`；不改规范/基线/地图；不把合成结果外推。

## 6. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`，未 `REUSED`）；消费证据：N033 设计中的 E1–E6 核验矩阵与因果干预/反事实要求；因该证据改变的决定：采用固定合成环境、四臂干预/反事实和确定性复算，而非继续治理文档；失败/反例拒绝条件：若动作选择不依赖结果或对照不劣于闭环，则本机制在对应环境不成立；本实验不构成跨问题方法复用。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N/A；来源：委方“唯一检验是因果干预和反事实”指令 + N033 设计；`line_transition`：`none`；本节点未改 `PROJECT_MAP.md`。

## 7. 能力增量、目标距离与下一步

- 能力增量：获得一个可复算的最小闭环对照实验，显示结果驱动选择在合成因果任务中有正向因果效应；未增加真实领域/机器能力，未证明 E6b `met`。
- 目标距离：仍无真实领域数据/科学发现；E6b 仅 `partial`；MW-001 `RECORDED`；无前史独立窗口复核未完成；总目标仍有实质距离。
- 下一步：把该最小闭环扩展到更真实的任务（N026 引出的 PR001 重叠/替代估计器后继，或具备数据/授权的 GAP-01 领域问题），预注册真实可区分预测；由无前史窗口复核；重点检验 H0/H3 型难区分情形下预算/选择策略与失败保留，而不是继续增加治理节点。
