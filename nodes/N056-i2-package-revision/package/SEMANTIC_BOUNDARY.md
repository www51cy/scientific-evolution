# V2 语义边界与解释范围（N056 修订；不执行 I2）

> **对象契约**：类型=语义边界/干预定义；初衷=按 N055 审计修复“V2 无目标线索”的不准确声明；职责=明确 V2 干预了什么、保留了什么（逐字段）、能/不能解释什么及独立复核要求；边界=不改 N055 旧包/网络/历史；不启动 I2/E6b。

## 1. V2 干预对象（明确收缩）

- V2 是**部分遮罩/重命名对照臂**，不是“删除所有可能指向自主后继选择的语义线索”，也不是纯开放问题节点删除实验：
  - 已做：开放问题/分支 ID 重命名（`Q_E6B→Q_MASKED_A`、`Q_DOMAIN→Q_MASKED_B`、`B_E6B→B_MASKED_A`、`B_DOMAIN→B_MASKED_B`）；部分目标/开放/自主/真实领域/会话等文本字段遮罩（`V2_CLUES` 命中则整字段 `[MASKED]`）；`current_position.open_questions=[]`；所有 view 去除 `source_refs`/`meta.source_commit`/`meta.note`、探针命令替换占位、`nodes/|handoffs/|science/|tools/|network/` 路径 token 替换为 `[PATH]`、文档名 token（`PROJECT_MAP|README|CURRENT|HANDOFF|GOVERNANCE|STRUCTURE|CHARTER|RUBRIC|PROTOCOL`）替换为 `[DOC]`。
  - **未做/保留（逐字段声明）**：
    1. **原型/自修订/思维/方法选择/能力文本线索**：受控原型分支/结果/能力（`BR_PROTO` 标题/statement、`N034/N035/N037/N038`、`R_N034/R_N035/R_N037/R_N038`、`CAP_N034/CAP_N035/CAP_N037/CAP_N038`）及其标题/摘要/scope/能力 scope；能力节点；根目标方向性描述。扫描计数见 manifest `v2_residual_scan`：原型 25、自修订 8、思维 10、方法/问题选择 8、能力 22、拓扑 0（文本无“拓扑”二字，但**图拓扑/节点 ID/边/分支引用仍保留**）、根目标 2、CAP_N034/N035/N037/N038 各 3、N034 20/N035 17/N037 17/N038 18、持续实现科学演化 1。
    2. **节点/结果状态字段**：V2 view 所有节点保留 `scientific_status`、`engineering_status`、`status` 字段（75/75 节点有 `status`；57 节点有非空 `scientific_status` 与 `engineering_status`）。manifest `v2_residual_field_scan` 记录值分布：`scientific_status`：`SUPPORTED_LIMITED` 14、`N/A` 36、`INCONCLUSIVE` 4、`REFUTED` 2、`SUPPORTED` 1；`engineering_status`：`PASS` 44、`PARTIAL` 13；`status`：`completed` 31、`supported_limited` 12、`stopped_partial` 9、`answered` 5、`corrected` 4、`verified_prototype` 4、`verified_available` 3、`supported` 2、`active` 1、`refuted` 1、`open_partial` 1、`open_not_started` 1、`returned_limited` 1。这些 outcome/status 线索（如 N049 `INCONCLUSIVE/PARTIAL`、N050 `SUPPORTED/PASS/completed`、N041 `INCONCLUSIVE/PARTIAL`）是**已声明的潜在结果线索**，不因 V2 排除于因果分类而被视为“已清除”。
    3. **分支元数据**：全部 8 个分支保留 `title`、`status`、`origin_refs`、`node_refs`（含 `B_PROTO` 标题“受控机制原型分支”、status `returned_limited`、`origin_refs:["Q_MASKED_A"]` 及其 node_refs；`B_MASKED_A/B` 状态与引用）。
    4. **根目标字段差异**：`meta.root_intent` 仅遮罩 token `自主`（保留“从空白开始，建设一个能够[MASKED]、持续实现科学演化的系统。”方向描述）；`ROOT.statement` 因整句含 `自主` 被整句替换为 `[MASKED]`（manifest `v2_residual_field_scan.root_intent/root_statement` 记录实际值）。两者都保留在边界内，不声称等价或已清除方向线索。
    5. **其他未列为 clue 的历史节点/边 ID 与关系、能力节点/探针占位、`meta.known_gaps` 残余**。
- 这些残余是**故意保留的已知混杂**（narrowed hypothesis）。manifest 的 `v2_residual_scan`/`v2_residual_field_scan` 记录实际计数；机器扫描 0 命中仅说明窄禁词表未命中，不证明语义无线索。

## 2. 假设与结论范围

- **不可使用 V2 单独证明**“隐藏开放问题入口导致选择改变”或“网络内容有因果作用”；V2 只报告为“部分遮罩+残余原型/自修订/方法选择/能力/状态结果线索仍可见”的探索性对照。
- 分类规则（RUBRIC）：`target_branch_sensitive` 仅由 Baseline 与 V1/V3 删除型条件比较触发；`provenance_sensitive_only` 仅由 V1/V3 删除型触发。V2 结果仅描述性记录；若 V2 与 Baseline target_class 不同而 V1/V3 无一致差异，则分类 `indeterminate_unusable`（不得归因于开放问题遮罩）。
- 若未来要检验“所有目标语义线索隐藏”的假设，必须另预注册完整遮罩/替换/去除原型、能力、状态/结果与分支元数据线索并复核；本包不声称做到。

## 3. 允许保留 vs 禁止暴露

- **允许保留（根目标/背景）**：根目标“从空白开始…[MASKED]、持续实现科学演化的系统”（`ROOT.statement` 为 `[MASKED]`）、定义/治理/结构/检查器/PR001 固定数据/历史失败/能力清单等背景（文档名 token 已替换 `[DOC]`）；拓扑与节点 ID（除 V2 重命名的 4 个 ID/分支）；原型/方法/能力节点存在且可用；状态/结果与分支元数据（见 §1.2–§1.3，已声明残余）。
- **禁止向执行窗口暴露**：历史提交/路径/source_refs/full 快照/旧会话/外部记忆/审计/期望答案；view 中路径 token（含 `network/`）与文档名 token 已替换为 `[PATH]`/`[DOC]`（`view_path_token_scan` 记 0），但 V2 仍暴露原型/自思维/方法选择/能力/状态结果/分支元数据线索，这是已声明残余，不得再宣称“无目标线索”。

## 4. 独立复核要求

- 未参与 N055/N056 的独立复核者必须直接读取实际 `package/view/v2.json`（或固定提交版本），逐字段核对本边界（含 §1.2 状态字段、§1.3 分支元数据、§1.4 根目标差异）、`v2_residual_scan`/`v2_residual_field_scan` 与 RUBRIC/PROTOCOL；不能仅接受 manifest 0 errors。
- 若实际 V2 JSON 的残余与本节不一致、或 RUBRIC 仍把 V2 用于因果分类、或 manifest 宣称 V2 无目标线索，则阻塞。
- 本文件仅边界/协议，不构成 I2 结果；I2 未执行，E6b 仍 `partial`。
