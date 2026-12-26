# N070 实验：科研网络驱动研究闭环试点（I1，给定条件下）

> **对象契约**：类型=经验/方法学试点报告；初衷=按委方 2026-12-26 科研经理裁决执行一次完整“科研网络驱动研究实验”（8 点闭环）；职责=记录位置恢复、候选推导/选择、执行、结果、受控回流与第二轮读取，以及机器与 AI/人贡献分离；边界=固定网络快照/给定条件下，非真实领域；不改正式网络/规范/历史；不证明 E6b/I2/自主连续闭环；正式网络回流另立后继节点。

## 1. 输入与位置恢复（步骤 1–2）

- 固定输入：源提交 `5bb871bc090e86ddba5e5b444fff374c8992898f` 的 `network.json`（SHA `7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`，85 节点/115 边/8 分支/7 能力/8 探针）；由 `run_pilot.py` 以副本调用 `query.py --network ... position/next/refuted/capabilities`，机器输出原样保存于 `results.json.round1_position`。
- 机器恢复出：根初衷/主线 L001；开放问题 Q_E6B（open_partial）、Q_DOMAIN（open_not_started）、Q_GAP04（open_partial）；反证 R_PR001；停止/失败路径；已验证/原型能力清单；N062 节点摘要明示 R9_STRONG 仍启发式等限制。

## 2. 候选推导与选择（步骤 3–4）

- 由网络字段（open_questions、N062 node summary、N062 EXPERIMENT 限制）生成候选：
  - **C1（选中）**：R9_STRONG 是否会被伪造 64hex/无关链接绕过（来自 Q_GAP04 + N062 “R9_STRONG 仍启发式”/未测绕过）；
  - C2（排除）：R7_CLAIM 对合法/非全量 PASS 声明的误报边界（理由：可检验但影响较小，保留后续）；
  - C3（排除）：Q_E6B 无前史自主选择验证（理由：无 I2 隔离无前史窗口，不可冒充/执行）；
  - C4（排除）：Q_DOMAIN 真实领域应用（理由：无外部领域数据）。
- 选择 C1 的规则与排除理由、机器/AI/用户贡献分离记录于 `results.json.candidate_selection`。

## 3. 执行研究（步骤 5–6）

- 调用既有能力/方法：N062 脚本中的 `rule_r9_strong`（修复后的 `query.py` 也确保了固定网络副本 validate 可用）；输入为固定 S4 快照 `b2c851e00fd0350134be59523d099274d7043f26` 的 `README.md` 上游来源段。
- 实测（`results.json.research_c1`）：
  | 变体 | 预测检出数 | 实测检出数 | 符合 |
  |---|---|---|---|
  | CLEAN | 0 | 0 | 是 |
  | D9_FAKE（原 N062 注入） | 1 | 1 | 是 |
  | BYPASS_FAKE64（含伪造 64 个 `a` 的 64hex 串） | 0（绕过） | 0 | 是 |
  | BYPASS_LINK（含无关/不可解析链接） | 0（绕过） | 0 | 是 |
- 结果：**R9_STRONG 可被任意 64hex 或无关链接绕过**（阳性结果，证明它只是语法启发式，不能验证来源真实性）；CLEAN 与 D9_FAKE 复现 N062 结果。阴性/阳性均保留。

## 4. 受控回流与第二轮读取（步骤 7–8）

- 在 **网络副本**（非正式网络）中新增结果节点 `N070_PILOT_RESULT`（conclusion，工程 PARTIAL/科学 INCONCLUSIVE，summary 记 BYPASS_FAKE64/BYPASS_LINK 结果）与边 `Q_GAP04 --informs--> N070_PILOT_RESULT`，B_MAIN 追加；对副本运行 `query.py validate` → `OK: network valid (85? nodes...)`（见 `results.json.round2_feedback.simulated_network_validate`），`node --id Q_GAP04` 显示指向结果节点的边，`path --to N070_PILOT_RESULT` 可达；第二轮脚本读取该结果节点并按结果生成下一步候选（`round2_used_result=true`，候选：R9_STRONG 只能作语法检查/不采纳为真实性验证；后续可测试 R7 误报或更强验证规则）。
- 本节点不改正式 `science/network/network.json`；正式节点/边回流与复核由后继节点按治理实施（避免在自身结果未复核前自证）。

## 5. 贡献分离与边界

- 机器/脚本：位置查询与输出保存、候选结构生成、固定快照实验运行、副本回流、validate/查询、第二轮读取判定。
- AI（构造窗口）：把网络字段/缺口映射为候选子问题、选择规则与报告撰写；**AI 不是无前史独立窗口**，本试点 I1 给定条件。
- 委方：仅提供 8 点闭环方向裁决，未给定研究结果。
- 本试点证明闭环链条在**固定历史输入/受控副本**中可运行，并明确区分机器与 AI/人贡献；不证明 E6b、I2、无前史自主选择、跨问题稳定能力继承或真实领域科学；正式网络回流与独立复核是下一步。
