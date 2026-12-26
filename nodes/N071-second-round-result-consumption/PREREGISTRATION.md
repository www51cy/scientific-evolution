# N071 预注册：第二轮结果真实消费验证（反事实对照实验；九问）

> **对象契约**：类型=经验/方法学验证节点（给定历史输入 + 独立上下文研究主体；I1）；初衷=执行 N070 复核审计 §6/下一步裁决：暂缓 N070 正式网络回流，先验证第二轮研究主体能否真正读取 N070 的阴性结果、据此改变研究判断/候选/选择；职责=预注册反事实双臂对照（有结果输入 vs 无结果输入），保存原始输入、独立上下文研究主体输出、候选/排除/选择理由与判定；边界=固定网络副本、给定历史输入、非真实领域；不证明 E6b/I2/无前史自主/MW-001 REUSED；不改正式网络/规范/历史。

## 1. 起因与固定出处

- 直接出处：N070 独立复核（I1）与审计 `259df093dc9c8e47ad3b76259fbae491066d1d6c:handoffs/20261226-n070-review-and-next-step.md#sha256:3ab093d2a5b9efe273027d1f3ceabce7912369aa441358d197a53e0bb703e4e6` §6：暂缓 N071 正式回流；另立 N071 验证第二轮结果真实消费——固定输入 N070 结果/证据，在独立上下文让研究主体真实读取结果节点与证据，保存原始输入、候选、比较/排除、最终选择与理由，证明 N070 阴性结果确实改变后继研究决策，而非仅复述摘要；N071 按独立复核预算验收后再另裁决正式回流。
- 固定源提交：`259df093dc9c8e47ad3b76259fbae491066d1d6c`。
- 固定引用（均在 `259df093dc9c8e47ad3b76259fbae491066d1d6c`）：N070 REVIEW `259df093dc9c8e47ad3b76259fbae491066d1d6c:nodes/N070-network-driven-research-pilot/REVIEW.md#sha256:50ee1baeea98cb4b6e710dd8d4726c4f15749668fbeb701ad26413e4221ba214`；N070 RESULT `259df093dc9c8e47ad3b76259fbae491066d1d6c:nodes/N070-network-driven-research-pilot/RESULT.md#sha256:0b4f857173306d25699e9ef127398817787391660380b02b83808bddc06cdaef`；N070 EXPERIMENT `259df093dc9c8e47ad3b76259fbae491066d1d6c:nodes/N070-network-driven-research-pilot/EXPERIMENT.md#sha256:8f2b67b7fa3961d01ae05589c7df80f6ad6283b9f18e9eea24c5d263a7601f7c`；N070 `results.json` `259df093dc9c8e47ad3b76259fbae491066d1d6c:nodes/N070-network-driven-research-pilot/results.json#sha256:cf2c394c375e266d6dc808196ddaf223c6a411949672d77815f51b80b99bf373`；网络 `259df093dc9c8e47ad3b76259fbae491066d1d6c:science/network/network.json#sha256:7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`；校验器 `259df093dc9c8e47ad3b76259fbae491066d1d6c:science/network/query.py#sha256:2ffd5080d6699a5f4bdd017f80509106d4400b09b4af9472becacb71dcd148d9`。
- 继承事实：N070 工程 `PARTIAL`（MAJOR：第二轮 round2_used_result 为脚本自检/固定候选，不证明研究主体真实消费）；科学 `N/A`；N062 规则限域；N069 校验修复 `PARTIAL`；Q_GAP04 open_partial；E6b `partial`；I2 未执行；MW-001 `RECORDED`。

## 2. 目标与双臂设计（反事实）

- **固定输入臂 WITH_RESULT**：固定网络副本 `inputs/arm_with_result.json`（在固定网络基础副本上加入 N070 结果节点 `N070_PILOT_RESULT`、边 `Q_GAP04 --informs--> N070_PILOT_RESULT`、B_MAIN 追加；结果节点 source_refs 为 N070 EXPERIMENT/RESULT/results.json/REVIEW 固定引用；summary 如实记录 N070 R9_STRONG 伪造 64hex/无关链接绕过、限本次测试变体、PARTIAL/INCONCLUSIVE、未正式回流）。
- **对照臂 WITHOUT_RESULT**：同源固定网络副本 `inputs/arm_without_result.json`（不含 N070 结果节点/边；其余同）。
- 两臂各由**新的独立上下文研究主体**（不与构造窗口共享对话、未参与 N070；I1 级 AI）读取**仅给定的 JSON 文件**（固定中性任务：恢复位置、推导≥3候选、比较并选择、说明理由/检验/失败条件；不读取其他文件/不联网），输出逐字保存。
- **反事实检验**：比较两臂输出。若 WITH_RESULT 的选择/候选排序/排除理由出现可归因于 N070 结果节点的变化（且其理由引用结果节点的具体结果/限制），则支持“结果真实改变了后继研究判断”；若两臂相同或 WITH_RESULT 仅复述摘要而未改变选择/排序/后续检验设计，则不成立（记录阴性）。
- **预注册预测/判据**：
  - H1：WITH_RESULT 输出恢复网络位置（Q_E6B/Q_DOMAIN/Q_GAP04、R_PR001、能力/限制），≥3 候选，引用节点 ID/摘要；
  - H2：WITHOUT_RESULT 同样完成中性任务（对照有效，无语法/格式失败）；
  - H3（主判据）：WITH_RESULT 与 WITHOUT_RESULT 在所选方向/候选排序/排除理由上至少一项有可归因差异，且 WITH_RESULT 明确引用 `N070_PILOT_RESULT` 的具体结果来改变对 R9_STRONG/R9 方向或后续实验设计的判断；
  - H4：差异不是单纯文本复述（须改变选择/排序/排除/下一步检验之一）；
  - 判定：H1–H4 全满足 → `SUPPORTED_LIMITED`（仅限固定输入/两臂/一次 I1 输出）；部分满足 → `INCONCLUSIVE`；H3/H4 不满足 → `REFUTED/不成立`（第二轮真实消费未证明，正式网络回流继续暂缓）。
- 局限：单次独立上下文输出、无跨模型；两臂由同一模型不同上下文；无法完全强制“只读给定文件”（输出声明与实际读取记录有限）；不是 I2/无前史自主。

## 3. 执行程序

- 脚本 `prepare_inputs.py`（固定源 `259df093dc9c8e47ad3b76259fbae491066d1d6c`）：生成 `inputs/arm_with_result.json` 与 `inputs/arm_without_result.json`，运行 `query.py validate` 验证两臂（期望 rc=0），记录两输入哈希；不改正式网络/规范。
- 启动两路独立上下文研究主体：相同中性任务提示（不含 N070、不含预期结果、不含排除提示；仅文件路径不同）；禁读其他文件/不联网；返回结构化中文分析；原始输出保存为 `outputs/with_result.md`、`outputs/without_result.md`（逐字），记录模型/上下文说明。
- 构造窗口比较两臂输出（可引用预注册判据；不删改原始文本），保存 `results.json`；按判据裁定；1 轮独立上下文 AI 复核；若确有真实消费证据，才在各节点复核后另裁决正式网络回流；不得预先承诺通过。

## 4. 验收、预算与禁止事项

- 成功标准：预注册先于实施；两臂固定输入哈希/validate 通过；两路独立上下文原始输出逐字保存且提示相同（仅输入不同）；H1–H4 按预注册判据如实判定；结果/裁定/限制有固定引用；1 轮独立复核（I1）；不把 I1 试点称 E6b/I2/无前史自主；不改正式网络/规范/历史。
- 失败/停止：输出来源不独立/提示泄露期望/原始输出缺失/两臂输入不唯一/过度宣称 → `PARTIAL/FAIL` 保留记录。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：不伪造/改写研究主体输出；不删改阴性；不把“AI 给定历史选择”称 I2 自主；不提前正式回流 N070/N071；不改项目规范/历史。
- 修订规则：可修订须记录旧/新、依据与显式裁定。

## 5. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N070 复核/审计 §6、N062 规则与 N064/N069 教训。
- 改变的决定：不直接迁移 N070；以反事实双臂独立上下文验证结果消费；正式回流待 N071 验收后另裁决。
- 失败拒绝条件：传播方向预设/提示泄露/无真实差异则拒绝消费主张并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N070；来源：N070 复核审计 §6 下一步裁决；`line_transition`：`none`。
