# N060 结果：Q_GAP04 下一轮 C 线受控研究——版本感知 R6、R8 双形态、R9 标题/内容（给定条件下）

> **对象契约**：类型=经验研究节点结果；初衷=执行 2026-12-26 N059 复核审计 §下一步 2 与 Q_GAP04：扩展固定快照/注入/干净对照检验规则；职责=记录实验、假设裁定、结果回流与复核；边界=无外部领域数据、非真实领域；不改 `tools/check_docs.py`/BASELINE/规范/历史/网络/旧节点；不关闭 GAP-04、不采纳规则、不执行 B 线/I2。

## 1. 预注册与固定版本

- 预注册提交：`6efe6d75fc7daa6ac8fdefa4fd3e767182987be1`；预注册：`6efe6d75fc7daa6ac8fdefa4fd3e767182987be1:nodes/N060-q-gap04-checker-rules-study/PREREGISTRATION.md#sha256:9241f7a15a65d110701445ab7b3acc2e9d0d8aa7d20a3e61ea1b2561900fcaf7`。
- 固定源提交：`4c45b3488823b377af15c5dd7883af854f50666d`。
- 产品/工程提交：`0566060aad81d367646da2d64920f32169ac5644`。
- 阶段状态：`PENDING`（待 1 轮独立复核）。

## 2. 实验与结果（产品提交待固定）

- 实验脚本：`0566060aad81d367646da2d64920f32169ac5644:nodes/N060-q-gap04-checker-rules-study/run_q_gap04_study.py#sha256:e6b8f46de7cfd8fb7a5e0d1ee96f98609da1bb10f930f6ac71e89ed9479473a6`
- 机器结果：`0566060aad81d367646da2d64920f32169ac5644:nodes/N060-q-gap04-checker-rules-study/results.json#sha256:0dc6dd6cd6d4315041652e8d45a858aa25162d55cadc05e303a5e7adecacb366`
- 研究报告：`0566060aad81d367646da2d64920f32169ac5644:nodes/N060-q-gap04-checker-rules-study/EXPERIMENT.md#sha256:86bd35c2a0affaf7f09895ffb09577f8ad900639e334935541a5d8e916856cf0`
- 固定快照：S0 `9fa5214f9853cc477bcca5b4b726339bc42b168e`、S1 `6cc060cd0ec0fb8da8c6558c6b772610971d3273`、S2 `76096c1b08003c6023470e047267de593b94e7ef`、S3 `27f868b4b37f048898093d37e8e0c27e9cf4b5f3`、S4 `b2c851e00fd0350134be59523d099274d7043f26`、S5 `4c45b3488823b377af15c5dd7883af854f50666d`。
- 结果摘要：
  - 干净对照：S0–S5 快照自身 `tools/check_docs.py` 均 exit 0（H6 支持）；5 条候选规则（R6_VERSION/R8_LINE/R8_REF/R9_HEAD/R9_CONTENT）在 6 快照均 0 报错。
  - H1（R6_VERSION）：S0/S4 注入 D6 后各 1 命中（core token 缺失/断裂）→ 支持（限定）。
  - H2（R8_LINE）：S0/S4 注入 D8_LINE（独立 `- 固定提交` 行截为 7 位）后各 1 命中 → 支持（限定）。
  - H3（R8_REF）：S0/S4 注入 D8_REF（哈希引用 commit 截为 7 位）后各 1 命中 → 支持（限定）。
  - H4（R9_HEAD vs R9_CONTENT）：S0/S4 注入 D9_HEAD 后两者各 1 命中；注入 D9_CONTENT（标题保留、正文替换占位）后仅 R9_CONTENT=1、R9_HEAD=0 → 支持（限定；证明标题存在性不足以检出内容失效）。
  - H5（D7）：S0 注入 D7 后 5 条规则均 0 命中 → D7 语义仍未解决（阴性保留）。
  - 复合结果：候选规则在固定 6 快照/11 注入/干净对照范围内按预注册预测成立；限制：R9_CONTENT 为最小启发式（不验证来源内容真实性/准确性）、R6_VERSION 不检测可选 token 缺失、未测大样本误报/其他仓库；候选规则未采纳、不改 checker/基线、GAP-04 未关闭。
- 结果回流：`CURRENT.md` GAP-04 与“已确立科研事实”表新增 N060 行；`PROJECT_MAP.md` GAP-04 更新 N060 结果与未关闭/未采纳边界。

## 3. 边界与未证明事项

- 本节点为内部固定快照/规则受控研究（给定条件下）；无外部领域数据；不构成真实领域科学发现、科学能力继承、无前史自主选择、I2 或 E6b；E6b 仍 `partial`、I2 `NOT EXECUTED/NOT SATISFIED`、MW-001 `RECORDED`、GAP-01 未开始、N058 `PARTIAL/REFUTED`、N059 `PARTIAL` 不变。
- 仅 6 快照/11 注入/原型规则；D7 未解决；Q_GAP04 仍有下一轮（规则采纳决策、更大语料、D7 语义）；GAP-04 未关闭。
- 独立复核尚未进行。

## 4. 结果裁定（待独立复核）

- 工程/治理验收：`PENDING`（待 1 轮独立上下文 AI 复核）。
- 科学/经验裁定（预注册判据）：H1–H4/H6 按预测成立、H5 阴性保留 → `SUPPORTED_LIMITED`（仅限固定 6 快照/固定注入/候选原型规则；非真实领域、不证明 E6b/I2/科学能力/自主闭环）；候选规则未采纳。
- 复核轮次与预算核对：0 / 1（待复核）。
- 内部一致与外部/经验有效性分开：脚本/结果/报告一致为工程证据；结果仅限固定快照/候选规则。

## 5. 认识变化与对现行规则影响

- 认识变化：在扩展快照与两形态注入下，R6_VERSION/R8_LINE/R8_REF/R9_CONTENT 均干净 0 且检出对应注入；R9_HEAD 不能检出 D9_CONTENT；D7 仍未解决；候选规则仍未采纳。
- 对现行规则影响：`维持暂定`；不改规范/基线/检查器/网络/历史；候选规则不自动采纳。
- 修订记录：无（预注册/旧记录未改）。

## 6. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N058 EXPERIMENT/RESULT/REVIEW、N059 复核审计 §下一步 2、N015 注入语义、Q_GAP04；不宣称 `REUSED`。
- 改变的决定：按 Q_GAP04 推进第二轮扩展评估；不重复 N058、不改 checker/基线。
- 失败拒绝条件：若规则无固定定义/无干净对照/无失败条件、结果不回流、或把原型/局部支持写成采纳/科学能力/E6b，则拒绝；后续修订按 §6.2。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N059；来源：2026-12-26 N059 复核审计 §下一步 2 + Q_GAP04/N058；`line_transition`：`none`。

## 7. 能力增量、目标距离与下一步

- 能力增量：扩展评估脚本 + results.json + 研究报告 + 6 快照/11 注入干净对照结果 + GAP-04 回流；未新增网络节点/能力/基线。
- 目标距离：E6b 仍 `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；C 线第二轮研究完成但候选规则未采纳、D7 未解决、持续闭环未证明。
- 下一步出处：按审计 §7 另立节点：N060 结果网络回流（如适用）；C 线下一轮（规则采纳决策/更大语料/D7）；B 线 N056 修订版独立复核；A 线工具清单/lifecycle/分支归属/跨问题复用。不自动执行。
