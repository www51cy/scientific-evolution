# N070 结果：科研网络驱动研究闭环试点（九问；I1 给定条件下）

> **对象契约**：类型=经验/方法学试点结果；初衷=执行委方 2026-12-26 科研经理裁决：完成一次“网络→位置→候选→选择→执行→结果→回流→下一轮读取”的试点，并区分机器与人/AI贡献；职责=记录九问、机器输出、研究结果、受控回流与边界；边界=固定快照/受控网络副本、非真实领域；不改正式网络/规范/历史；不证明 E6b/I2/自主连续闭环；正式网络回流另立后继节点。

## 1. 起因（为什么上一步产生这一步）

- 出处：委方 2026-12-26 粘贴的科研经理裁决（要求从流程/规范建设转向完整科研网络驱动研究实验；8 点闭环；I2 须单独验证）；N062 限制记录（R9_STRONG 仍启发式、未测伪造绕过）；固定源提交 `5bb871bc090e86ddba5e5b444fff374c8992898f`；预注册 `909e8cf2af77ad15bedb3d699dd0bdfaf2acf129:nodes/N070-network-driven-research-pilot/PREREGISTRATION.md#sha256:e89191ff2bf635552fe8f03d86158468f89da1cac9a33f2558469afd4e3fd068`。
- 继承：N062 `PARTIAL/SUPPORTED_LIMITED`；N069 `PARTIAL`（query.py 修复）；Q_GAP04 open_partial；Q_E6B open_partial；Q_DOMAIN open_not_started；E6b `partial`；I2 未执行；MW-001 `RECORDED`。

## 2. 目标

- 以固定网络履行 8 步链：输入历史快照→机器 query 位置→从开放/已知/限制推导候选→记录选择/排除理由→调用既有 N062 `rule_r9_strong` 执行研究→得到阳性/阴性/不确定结果→在受控网络副本回流结果节点/边→第二轮读取并使用结果。
- 明确不解决：正式网络迁移、无前史 I2、E6b met、真实领域数据、规则采纳。

## 3. 核心判断与预注册

- 判断：网络当前开放问题与 N062 限制可推导出可检验子问题 **C1（R9_STRONG 是否被伪造 64hex/无关链接绕过）**；若绕过成立，R9_STRONG 仅语法启发式，不能验证来源真实性；若网络位置/候选/回流不可读或第二轮未使用结果，则闭环试点失败。
- 预注册固定：源快照/哈希、候选集合与排除规则（C3 Q_E6B 无 I2 环境排除；C4 Q_DOMAIN 无外部数据排除；C2 影响较小排除；选 C1）、4 个 README 上游段变体（CLEAN/D9_FAKE/BYPASS_FAKE64/BYPASS_LINK）、成功/失败标准、复核预算 1 轮（I1）、禁止事项。
- 预注册先于实施；产品提交：`1df00418784210217d9dd5c6c0e836e4454d7f2b`。

## 4. 实施与固定引用

- 脚本：`1df00418784210217d9dd5c6c0e836e4454d7f2b:nodes/N070-network-driven-research-pilot/run_pilot.py#sha256:6bbd3a85202c07dae57e12b544c8ab58ad9db1402d45be9c785e580a79bcd72c`
- 机器结果：`1df00418784210217d9dd5c6c0e836e4454d7f2b:nodes/N070-network-driven-research-pilot/results.json#sha256:cf2c394c375e266d6dc808196ddaf223c6a411949672d77815f51b80b99bf373`
- 报告：`1df00418784210217d9dd5c6c0e836e4454d7f2b:nodes/N070-network-driven-research-pilot/EXPERIMENT.md#sha256:8f2b67b7fa3961d01ae05589c7df80f6ad6283b9f18e9eea24c5d263a7601f7c`
- 固定工具/证据：`5bb871bc090e86ddba5e5b444fff374c8992898f:science/network/query.py#sha256:2ffd5080d6699a5f4bdd017f80509106d4400b09b4af9472becacb71dcd148d9`；`5bb871bc090e86ddba5e5b444fff374c8992898f:science/network/network.json#sha256:7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`；N062 规则脚本 `5bb871bc090e86ddba5e5b444fff374c8992898f:nodes/N062-q-gap04-boundaries-study/run_boundaries_study.py#sha256:60700e2bb564c02ea91ce9c80704243b03a42aab01a8480f9fc315f08078ef25`。

## 5. 实际结果与直接证据

- 步骤 1–2：`results.json.round1_position` 保存机器 `query.py --network <固定快照> position/next/refuted/capabilities` 输出；机器恢复 Q_E6B/Q_DOMAIN/Q_GAP04、R_PR001、能力清单与 N062 限制。
- 步骤 3–4：`results.json.candidate_selection` 记录 4 候选 C1–C4 的来源/排除理由、选中 C1 规则、机器/AI/用户贡献分离（AI 设计映射和选择理由；用户仅给方向；I1 给定条件，非无前史自主）。
- 步骤 5–6（`results.json.research_c1`，调用 N062 `rule_r9_strong`，固定 S4 `b2c851e...` README 上游段）：
  - CLEAN：0 命中（预测 0，符合）；
  - D9_FAKE：1 命中（预测 1，符合）；
  - **BYPASS_FAKE64：0 命中（预测 0，绕过成立）**；
  - **BYPASS_LINK：0 命中（预测 0，绕过成立）**。
  - 结论：R9_STRONG 可被任意 64hex 或无关链接绕过，仅语法检查，不能验证来源真实性；阳性/阴性结果均保留。
- 步骤 7–8（`results.json.round2_feedback`）：在**受控网络副本**新增结果节点 `N070_PILOT_RESULT`（summary 含 BYPASS_FAKE64/BYPASS_LINK）与边 `Q_GAP04 --informs--> N070_PILOT_RESULT`，B_MAIN 追加；副本 `query.py validate` rc=0；`node --id Q_GAP04` 显示该边、`path --to N070_PILOT_RESULT` 可达；第二轮读取结果节点并生成后续候选（`round2_used_result=true`）。
- 证据状态：机器输出/变体执行/副本校验为 `REPRODUCED`（脚本在固定源上可重跑）；选择/贡献分离为 `DOCUMENTED`；无伪造结果。正式网络/规范/历史未改。

## 6. 结果裁定

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 `PARTIAL`：固定历史/位置输出/四变体代码逻辑与记录/副本查询烟测保留；第二轮真实消费与候选运行时生成未证明，MAJOR-01 及 MINOR/NOTE 记录；不签发 PASS，不据此做正式网络回流）。
- 科学/经验裁定：`N/A`（I1 方法学试点；不产生真实领域经验主张；不改变 E6b/I2/MW-001 等）。
- 复核轮次与预算核对：1 / 1（已用尽；复核对象 `048ac73499f3b0e62dd158f02387e798f04f8388`，复核记录 `e2b0c5679d59a6debd16e133213de9a486a32c47:nodes/N070-network-driven-research-pilot/REVIEW.md#sha256:50ee1baeea98cb4b6e710dd8d4726c4f15749668fbeb701ad26413e4221ba214`）。
- 内部一致与外部/经验有效性分开：机器脚本/固定快照/副本回流可复核为工程证据；不证明无前史自主/真实领域。

## 6.1 复核发现与处置（构造窗口消费）

- 复核记录（远端提交 `e2b0c5679d59a6debd16e133213de9a486a32c47`）：`nodes/N070-network-driven-research-pilot/REVIEW.md#sha256:50ee1baeea98cb4b6e710dd8d4726c4f15749668fbeb701ad26413e4221ba214`，裁定 `PARTIAL`。审计/下一步：`handoffs/20261226-n070-review-and-next-step.md`（`3ab093d2a5b9efe273027d1f3ceabce7912369aa441358d197a53e0bb703e4e6`）。
- MAJOR-01：`round2_used_result=true` 是脚本检查刚写入摘要固定字符串 + 查询/路径返回码，后续候选固定文本；不证明第二轮研究主体真实消费结果并重新推演。
- MINOR：C1–C4/选择/排除硬编码（应表述为 AI 构造者设计候选、脚本记录执行）；副本结果节点 source_refs 仅 N062 EXPERIMENT 未引 N070 自身证据；仅测一个伪造 64hex 与一个无关链接，不能写“任意”。
- NOTE：运行时未 fail-closed 固定 query/N062 工具；复核环境无法克隆未独立重跑（运行结果仅静态核对/机器记录）。
- 处置：不把 N070 当作已通过节点做正式网络/PROJECT_MAP 回流；按审计下一步另立 N071（新预注册、独立复核预算）验证第二轮结果真实消费与后继选择；保留 N070 正向有限证据与 PARTIAL 裁定。

## 7. 认识变化

- 确认 R9_STRONG 可被伪造 64hex/无关链接绕过（从“已知启发式”变为可复现反例）；确认网络固定快照可机器恢复位置、生成候选并执行既有规则；受控副本上结果回流可被 `query.py` 查询并用于第二轮候选生成。仍未知：正式网络回流后独立窗口/模型是否实际读取使用；组合损坏/更大样本未测；仍无 I2 无前史验证。

## 8. 能力增量、目标距离与下一步

- 能力增量：一次可复查的 8 步闭环试点（固定历史→机器位置→候选/选择→N062 规则执行→阳性绕过结果→副本回流→第二轮读取）；R9_STRONG 语法绕过反例。
- 目标距离：E6b 仍 `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；正式网络尚未回流 N070 结果节点/边；规则未采纳；自主持续闭环未证明。
- 下一步出处：若复核通过，另立后继节点做正式网络/地图回流（把 N070/N070_PILOT_RESULT 结果与边写入正式 network/PROJECT_MAP 并保留边界），以及独立无前史 I2 另行预注册；B 线 N056 复核/A 线缺口另立。不自动执行。

## 9. 边界与禁止事项核对

- 未改正式网络/规范/基线/历史/子项目；未把副本回流当正式网络回流；未把 AI/脚本试点称无前史自主/E6b/I2；未删阴性/阳性结果；未伪造运行/证据。

## 10–13

- §10 修订记录：无（预注册/旧记录未改；复核后如有按 `REVISION.md` 保留旧版）。
- §11 对现行规则影响：`维持暂定`；不改规范/定义/治理/网络；试点结果与限制保留。
- §12 线：`line_role=mainline`；`line_id=L001`；`parent_line=N069`；来源委方 2026-12-26 裁决 8 点闭环；`line_transition=none`。
- §13 方法与继承：`MW-001 RECORDED`（不宣称 `REUSED`）；消费 N062 的 `rule_r9_strong` 与固定快照、N064/N069 方法学教训；改变的决定：用 N062 既有规则实际执行 C1 并在受控副本回流；不扩张能力清单。
