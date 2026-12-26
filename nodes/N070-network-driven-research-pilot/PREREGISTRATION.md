# N070 预注册：科研网络驱动研究闭环试点（九问；给定条件下）

> **对象契约**：类型=经验/方法学试点节点（AI 位置自选 + 网络驱动闭环；给定条件下）；初衷=执行委方 2026-12-26 粘贴的科研经理裁决：下一阶段主任务应是一次完整“科研网络驱动研究实验”，验证网络能否恢复位置→从已知/反证/未解决推导候选→记录选择/排除理由→调用既有能力执行→得到真实阳性/阴性/不确定结果→结果回流网络→下一轮读取使用；职责=执行首轮闭环试点并如实区分机器脚本与 AI/人贡献；边界=固定网络快照/给定条件下、非真实领域；不改 CHARTER/DEFINITION/GOVERNANCE/HISTORY/基线；不把试点当 E6b/I2/自主连续闭环证明；正式网络回流待后继节点。

## 1. 起因与固定出处

- 外部输入（委方 2026-12-26 粘贴的科研经理裁决，粘贴标识 90f9）：主张当前总体 `PARTIAL`；下一阶段主任务=完整科研网络驱动研究实验（8 点）；I2 无前史恢复仍需单独验证，不能拿有历史输入实验代替；要求区分机器做了什么、人做了什么。
- 固定源提交：`5bb871bc090e86ddba5e5b444fff374c8992898f`。
- 固定引用（均在 `5bb871bc090e86ddba5e5b444fff374c8992898f`）：网络 `5bb871bc090e86ddba5e5b444fff374c8992898f:science/network/network.json#sha256:7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`；校验器/查询 `5bb871bc090e86ddba5e5b444fff374c8992898f:science/network/query.py#sha256:2ffd5080d6699a5f4bdd017f80509106d4400b09b4af9472becacb71dcd148d9`；N062 RESULT `5bb871bc090e86ddba5e5b444fff374c8992898f:nodes/N062-q-gap04-boundaries-study/RESULT.md#sha256:291eb52a679631dcb79e59569b309d6240d2d44762cf7839d28c89ed9eb51228`；N062 EXPERIMENT `5bb871bc090e86ddba5e5b444fff374c8992898f:nodes/N062-q-gap04-boundaries-study/EXPERIMENT.md#sha256:830b2fcc54a0e1e523757c0399248c43a12f0da9323f67e308e5d0e08d544eea`；N062 REVIEW `5bb871bc090e86ddba5e5b444fff374c8992898f:nodes/N062-q-gap04-boundaries-study/REVIEW.md#sha256:86c4bc5d5e2bd5a61c7bced552e05835e58985b4929c91a0b506d6a46dcadfbd`；N062 脚本 `5bb871bc090e86ddba5e5b444fff374c8992898f:nodes/N062-q-gap04-boundaries-study/run_boundaries_study.py#sha256:60700e2bb564c02ea91ce9c80704243b03a42aab01a8480f9fc315f08078ef25`；N069 RESULT `5bb871bc090e86ddba5e5b444fff374c8992898f:nodes/N069-validator-miss-fix/RESULT.md#sha256:2b95ff1c5cda420cf2a80693ca0c7215d1209f04fd171b168ac2dbf8cff94e36`。
- 继承事实：网络 85 节点/115 边/8 分支/7 能力/8 探针；Q_E6B open_partial、Q_DOMAIN open_not_started、Q_GAP04 open_partial；N062 限域 `SUPPORTED_LIMITED`（R9_STRONG 仅启发式、R7 仅窄、D7 一般语义未解决、规则未采纳）；N064/N069 validate 修复完成（N069 `PARTIAL`）；E6b `partial`；I2 未执行；MW-001 `RECORDED`。

## 2. 目标与八步闭环

1. 输入固定网络历史快照（不是由人直接指定结论）；
2. 用 `query.py position/next/refuted/capabilities` 恢复当前科学位置（机器输出保存）；
3. 从已知结果、反证、未解决开放问题中推导候选研究方向（记录每个候选的出处与排除理由）；
4. 明确选择其中一个方向并记录选择/排除依据；
5. 调用既有能力/方法执行该研究（使用 N062 已有 `rule_r9_strong` 实现与固定快照，不新造工具）；
6. 得到真实阳性/阴性/不确定结果；
7. 将结果回流到网络（本试点先在**受控网络副本**中登记结果节点/边并验证可查询；正式网络回流另立后继节点，避免自我签核）；
8. 让第二轮读取该结果并使用（对回流后的网络副本运行 `query.py`/候选生成，记录第二轮决策是否读取并使用结果）。

**候选方向推导与选择规则（预注册）**：
- 从 `current_position.open_questions` 与 N062 已知限制（网络 N062 节点 summary/EXPERIMENT）生成候选：
  - C1：R9_STRONG 是否会被伪造 64 位十六进制串/无关 Markdown 链接绕过（出处：Q_GAP04 open + N062 summary“R9_STRONG 检出（仍启发式）”/EXPERIMENT 限制“仍未测伪造绕过”）；
  - C2：R7_CLAIM 在合法/非全量 PASS 声明上的误报边界（出处：N062 summary“R7 仅窄矛盾”）；
  - C3：Q_E6B 无前史自主选择验证（出处：Q_E6B；排除：当前无 I2 隔离窗口，禁止冒充）；
  - C4：Q_DOMAIN 真实领域应用（出处：Q_DOMAIN；排除：无外部领域数据）。
- 选择规则：排除无环境/数据前提的 C3/C4；在 C1/C2 中选可检验性更高且直接检验 N062 未测断言的 C1；C2 保留为候选不选（理由：影响较小、可在后续预注册）。
- 贡献分离：机器/脚本执行 position 读取、候选结构生成、固定快照实验运行、副本回流与第二轮读取；AI（本节点构造者）设计候选解释/选择理由与报告；委方仅提供方向裁决，不提供研究结论；本试点为 **I1 给定条件下**，不是 E6b/I2/自主连续演化证明。

## 3. 研究内容（C1）与可区分预测

固定输入：快照 S4 `b2c851e00fd0350134be59523d099274d7043f26` 的 `README.md` 上游来源段（与 N062 同源；`rule_r9_strong` 来自 N062 脚本，sha `60700e2b...`）。对 README 上游来源段施加 4 个变体并用 `rule_r9_strong` 检测：
- CLEAN：原样 → 预期 0（通过）；
- D9_FAKE：正文替换为含 `SHA-256` 字样但无 64hex/链接的 >50 字文本 → 预期 1（检出；复现 N062）；
- BYPASS_FAKE64：正文含不存在于任何固定证据的虚拟 64 位十六进制串（如 64 个 `a`）→ 预期 0（**绕过**，阳性结果）；
- BYPASS_LINK：正文含无关/不可解析 Markdown 链接（如 `[unrelated](https://example.invalid/nope)`）→ 预期 0（**绕过**，阳性结果）。
- 若任一绕过变体检出或被 CLEAN 误报则相应假设否证；结果无论阳性阴性保留。

## 4. 验收、预算与边界

- 成功标准：预注册先于实施；9 问/8 步记录完整，机器输出/选择理由/排除理由/执行结果/回流副本/第二轮读取均有固定证据；`C1` 4 变体实际运行；`query.py` 副本 validate/position/path 可查询结果；现有测试/check_docs 通过；正式网络/规范/历史不改；1 轮独立 AI 复核 PASS（I1）。
- 失败/停止：无法恢复位置、候选无出处、未记录选择/排除、结果不回流/第二轮未读取、或过度宣称 E6b/I2/自主；则 `PARTIAL/FAIL` 保留记录。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：不伪造结果；不把 AI/人设计的选择称无前史自主选择；不改正式网络/规范/基线/历史；不把试点/副本回流当正式网络回流或 E6b/I2 证明。

## 5. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N062 的 R9_STRONG 规则/快照与限制、N064/N069 教训、委方裁决 8 点闭环要求。
- 改变的决定：停止只做文档/角色卡/规则微调，实际运行一次网络驱动闭环试点（机器+AI，贡献分离）；不改正式网络，以副本证明回流可读。
- 失败拒绝条件：若结果由人预先给定、候选推理/选择理由缺失、或回流后第二轮未实际读取结果，则试点失败保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N069；来源：委方 2026-12-26 科研经理裁决（8 点闭环）；`line_transition`：`none`。
