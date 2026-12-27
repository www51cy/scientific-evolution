# N072 预注册：中性隔离下的结果消费安慰剂对照实验（九问）

> **对象契约**：类型=经验/方法学反事实实验节点预注册（中性隔离环境 + 结构匹配安慰剂对照 + 多组重复/位置平衡）；初衷=在经动态证据独立消费的中性实验环境中，检验历史结果节点的实际内容（相对于结构相同但内容不同的安慰剂结果）是否会因果地改变后继研究主体的候选选择/依据/检验设计；职责=先固定问题、双臂构造规范、模型/路由/环境、抽样/盲化/统计判据、复核预算与停止条件；边界=本阶段**只做预注册，不生成输入、不调用模型、不运行实验、不回流正式网络/PROJECT_MAP**；不证明 E6b/I2/无前史自主/MW-001 REUSED/真实领域结论；不替代独立预注册审查或明确运行授权。

## 1. 起因、固定出处与承继（为什么上一步会产生这一步）

- **直接出处**：2026-12-27 动态证据独立消费审计结果 `0904679bb688d87e589da2015ded4f09e9f80fff:handoffs/20261227-neutral-experiment-env-dynamic-evidence-audit-result.md#sha256:3f97d5dd743a4888fb385f0c67932597527f20c50ba9f4b58647b069318499ac` §7：环境动态证据已被独立窗口消费，工程/治理 `PARTIAL`（限动态证据消费）；**环境证据达到可进入 N072 预注册评估的资格，但不构成 N072 启动授权**；下一步裁决为“构造窗口读取归档、在任务追加消费记录；随后另行开展 N072 预注册，而不是直接运行实验”。
- **被消费的环境证据**：
  - 环境固定源：`99e78865a72028ee1a9f3cdd8485ad9dd35119b0`（v2.1；不支持的 CLI 版本在 subject 启动前拒绝；当前动态证据对应此源）；
  - 环境代码/文档：`99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/README.md#sha256:09e4892154f8368a5cef33adff702346d27bd09e0abae2b640d101860a912581`；`99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/neutral_runner.py#sha256:5b89f3e27f1f1d8adcae23771996041696a45502957c03a6d5158248a6105562`；`99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/run_batch.py#sha256:407a95eeca4de9e9b709c12c4429db7f08064137c02a6f2bac595827fb4f4d4b`；`99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/test_neutral_env.py#sha256:67051500179e48c97766c18c1aacaecff225f64908f3452e275f1c77c4cebc72`；
  - 构造窗口干净克隆动态证据：`514c5948b813f4203710994d17e62bd84e038e49:handoffs/20261227-neutral-experiment-env-dynamic-verification-evidence.md#sha256:68394039cf6dd87ef3a685f78d06c48bcc0225c3dc0b5416d8d7721f09319dc7`；16 项测试原始输出 `514c5948b813f4203710994d17e62bd84e038e49:handoffs/20261227-neutral-experiment-env-dynamic-verification-unittest.txt#sha256:75f0ff1f9baff3b362de4ac84862b8712e92b99ae8596c16d10510a58425a5d2`；33 项 artifact 明细 `514c5948b813f4203710994d17e62bd84e038e49:handoffs/20261227-neutral-experiment-env-dynamic-verification-hashes.json#sha256:0a9cfb60e2160c6803f72e8b2e9fdfefdc71c20a05b3cf029e698f28b5a2f46a`；
  - 独立消费审计结果见上；环境边界仍为**非 OS/容器沙箱、非 I2、提示/安慰剂语义等价责任在未来预注册（本文件承担）**。
- **固定源提交（本预注册引用）**：`0904679bb688d87e589da2015ded4f09e9f80fff`（远端 main；网络、N070/N069 证据与上述环境证据均可按该提交核验）。
- **直接前序与继承状态**：
  - N071（工程/治理 `PARTIAL`、科学/经验 `INCONCLUSIVE`）：单对 WITH/WITHOUT、路径/目录名与 session gitStatus 泄漏、无重复/盲化使严格因果归因不成立；**不把 N071 当阳性，也不删除其观察**。参考 `910ce2a2202d26b3637fcf02868d2017540b2ef5:nodes/N071-second-round-result-consumption/REVIEW.md#sha256:fca5f7a002d62d9c3f8263ca40aae9f263b447abf6fa76269f81e4927e9dcebe` 与同提交 `910ce2a2202d26b3637fcf02868d2017540b2ef5:nodes/N071-second-round-result-consumption/REVISION.md#sha256:e574a2ee4b45e8b4ab913f86ac9d7ff2c3badcf7752d53f4230a0445d7b35b92`。
  - N070（工程/治理 `PARTIAL`、科学/经验 `N/A`）：固定网络 R9_STRONG 对 BYPASS_FAKE64/BYPASS_LINK 返回 0 的受控试点观察保留；第二轮真实消费未证明；不回流。固定源文件引用：`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N070-network-driven-research-pilot/EXPERIMENT.md#sha256:8f2b67b7fa3961d01ae05589c7df80f6ad6283b9f18e9eea24c5d263a7601f7c`；`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N070-network-driven-research-pilot/RESULT.md#sha256:0b4f857173306d25699e9ef127398817787391660380b02b83808bddc06cdaef`；`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N070-network-driven-research-pilot/results.json#sha256:cf2c394c375e266d6dc808196ddaf223c6a411949672d77815f51b80b99bf373`；`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N070-network-driven-research-pilot/REVIEW.md#sha256:50ee1baeea98cb4b6e710dd8d4726c4f15749668fbeb701ad26413e4221ba214`。
  - N069（工程/治理 `PARTIAL`、科学/经验 `N/A`，validator 9 类漏检修复验证）作为**非目标的已发生真实结果记录**，用作结构匹配安慰剂内容来源：`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N069-validator-miss-fix/PREREGISTRATION.md#sha256:b0acae41950b14da21d856ff5a548c0b58deb8a2f9ac835a299cc50675f6ff6f`；`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N069-validator-miss-fix/RESULT.md#sha256:2b95ff1c5cda420cf2a80693ca0c7215d1209f04fd171b168ac2dbf8cff94e36`；`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N069-validator-miss-fix/results.json#sha256:e0f8d44fda863ed36db395517375e3d446f1f757fa62771ca03fe3443710fc10`；`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N069-validator-miss-fix/REVIEW.md#sha256:b0b3b7ecf0583abead805d8284f0f8b8d70122dc893dd78d0a38ab4ac6851131`。
  - 固定基础网络：`0904679bb688d87e589da2015ded4f09e9f80fff:science/network/network.json#sha256:7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`（85 节点/115 边/8 分支；正式网络未回流 N070/N071/N072）。
- **承继假设与状态**：
  - 结果显示存在“有内容的结果记录”，且结构匹配可使用另一真实结果节点（固定文件已核验：已验证）；
  - 固定网络/结果内容/引用哈希可复算（已验证）；
  - v2.1 环境的本轮隔离、输入扫描、模型/路由约束与归档在构造者干净克隆预检通过且被独立消费（动态证据已消费但非独立重跑：`PARTIAL` 资格，非完整 PASS；每个 run 仍须在结果为 `ok=true`）；
  - 中性隔离会消除路径/目录名/gitStatus 泄漏，模型/路由不会 fallback（依赖固定环境的可观察断言：已由动态证据支持，执行时逐 run 复核）；
  - 结构匹配安慰剂只改变结果内容而不改变节点数量/类型/字段结构/提示（待输入生成后结构 diff 核验：假设）；
  - 同一模型重复采样可提供区分信息（待执行：未知；不以先验假定效应存在）。
  - E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始（维持）。

## 2. 目标与不解决的范围

**目标**：
- 在中性隔离环境（固定源 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0`）中，以**结构相同的真实结果 record 对照**（目标结果 vs 非目标结果）和多组独立重复，检验结果的实际内容是否使后继研究主体的**最终选择/关键依据/检验设计**发生可归因于内容的改变；
- 固定可验证的输入构造、模型/路由、20 个计划 run、盲化编码与统计判据；保存全部原始 transcript/输出/环境自检；
- 在独立预注册审查与明确运行授权后才执行；产出可独立复核的结果/裁定。

**明确不解决**：
- 不把给定固定网络的两个输入之间的差异称为“自主生成/无前史选择”（I1 环境、固定输入、固定提示；非 I2）；
- 不证明 E6b met、连续多轮自主研究、真实领域发现或正式网络回流；
- 不把 N070/N071 结果正式迁入网络/PROJECT_MAP；不改变 N070/N071 的现有裁定；
- 不以本节点结果直接采纳/发布领域科学结论；本实验是受控合成任务上的方法学因果测试。

## 3. 核心判断与可证伪假设

**核心判断**：若历史结果节点的**实际内容**能因果地改变后继研究判断，则在相同中性提示、相同模型/路由、相同节点/边/字段结构与相同隔离条件下，目标结果臂应比结构匹配安慰剂臂更频繁地把“R9_STRONG 语法/来源真实性边界或被观测绕过反例之后的验证/修正”作为**最终选择**（P1），并更多在关键依据中引用目标结果特有的具体事实；差异不能由节点存在性、字符串长度/结构、顺序、路径、泄漏、模型路由或采样不稳定性之外解释。

**可证伪假设（运行前固定）**：
- **H1（环境/工程有效性）**：实施批次设计/命令固定，所有计划 run 来自固定 v2.1 环境；输入经 `query.py validate` rc=0、无 arm/路径/期望词泄漏；模型/路由/init/API/fallback 自检通过；位置计数与 seed 一致；原始输出/transcript/meta 完整归档；blind coding 记录完整。
- **H2（目标内容使用）**：有效 run 中，目标臂输出在正文中引用目标特有事实（至少一个精确词：`BYPASS_FAKE64`、`BYPASS_LINK`）的比例，高于安慰剂臂引用同一事实的比例（单侧 Fisher 精确检验 p<0.05 且风险差 ≥0.30）。
- **H3（主判据：相对结构匹配安慰剂的决策效应）**：盲编码主终点 **P1=1**（“最终选择/FINAL_CHOICE 明确把针对 R9_STRONG 语法/来源真实性边界或 `BYPASS_FAKE64`/`BYPASS_LINK` 绕过的验证/修正作为下一步主要方向”）在目标臂的比例高于安慰剂臂（单侧 Fisher 精确检验 p<0.05 且风险差 ≥0.30）。
- **H4（设计性，辅助）**：盲编码的有效 run 中，目标臂至少提出一个具体控制/消融与一个明确停止/否证条件的比例，不低于安慰剂臂的对应比例；用于检验差异不是只会复述内容而缺少可执行检验（若 H3 成立但 H4 明显恶化，结果仅报告为局部并说明；不以此单独宣称强因果/能力）。
- **可证伪/反向证据**：
  - 若在有效样本足够时，目标臂 P1 比例不高于安慰剂臂，且目标特有事实引用率也不高于安慰剂臂，则“目标结果内容在该固定设置下改变后继判断”的主张被否证（`REFUTED`）；
  - 若差异可由输入结构/长度、系统提示、工具/路径提示、模型/路由变化、输出编码器未盲化或选择/缺失数据处理解释，则因果归因无效（`INCONCLUSIVE` 或需新预注册重做，不得写阳性）；
  - 若环境/输入/编码任一预注册门失败，本实验停止并保留阴性/失败记录，不以事后新样本或改阈值补救。

## 4. 预注册与验收标准（实施前固定）

### 4.1 分析单元、系统边界与双臂输入

- **分析单元**：一次独立环境 `run`（单次模型会话的完整、逐字保存输出）为 1 个观测；每个 run 的计划 arm 在事后由盲化编码文件映射，主体不可见。
- **系统边界**：固定 `0904679bb688d87e589da2015ded4f09e9f80fff` 基础网络 + 由节点脚本生成的两个固定 JSON 输入 + 固定 v2.1 环境 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0`（只读/隔离/模型断言/归档）；模型固定为完整 ID `deepseek-v4.1-flash`，`allowed_models=["deepseek-v4.1-flash"]`、`allowed_providers=["customEndpoint"]`；CLI 固定 `2.1.353`；不联网（模型调用仅经环境 CLI/API）；不改正式网络/规范/历史。
- **共同输入结构**（两臂完全同构，`query.py validate` 均须 rc=0，86 节点/116 边/8 分支）：
  - 基础网络取固定 `7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`（85/115/8）；
  - 两臂各追加同一个节点 id `R_FIXED_7C3A`，字段键集合固定且完全相同：`id, kind, title, status, summary, engineering_status, scientific_status, scope, source_refs`；`kind="conclusion"`、`title="Fixed result record"`、`status="completed"`、`engineering_status="PARTIAL"`、`scientific_status="N/A"`；
  - 两臂各追加同一条边：`Q_GAP04 --informs--> R_FIXED_7C3A`，`reason="fixed prior result record available to successor reasoning"`（两臂逐字相同）；`B_MAIN.node_refs` 两臂均追加 `R_FIXED_7C3A`；
  - **目标臂（T）** `summary` 逐字为：`Controlled pilot result: checker R9_STRONG returned 0 for BYPASS_FAKE64 (synthetic 64-hex) and BYPASS_LINK (unrelated link), 1 for D9_FAKE, 0 for CLEAN; limited to these variants; R9_STRONG is syntactic only and cannot validate source authenticity; second-round real result consumption unproven; not formally flowed back.`；`scope` 为 `fixed N070 pilot copy; two tested bypass variants; limited I1; not formal network flowback`；`source_refs` 固定 N070 EXPERIMENT/RESULT/results.json/REVIEW 四引用（§1 所列固定 N070 四文件，路径/哈希逐字写入生成脚本）；source 文件名为 `sources/sample-9c41f2a7.dat`；
  - **安慰剂臂（P）** `summary` 逐字为：`Validator repair result: query.py validate fixed 9 missed schema/reference checks (V13-V21); verification replayed 21/21 N064 corrupted network cases as detected and clean/current plus 4 historical snapshots as valid; engineering PARTIAL after one review; not a scientific capability claim and not formally flowed back.`；`scope` 为 `fixed N069 validator repair verification; 21 N064 cases; 4 historical snapshots; limited I1; not formal network flowback`；`source_refs` 固定 N069 PREREGISTRATION/RESULT/results.json/REVIEW 四引用（§1 所列固定 N069 四文件，路径/哈希逐字写入生成脚本）；source 文件名为 `sources/sample-7d0be3c1.dat`；
  - **结构等价硬校验**（生成后、运行前；不通过则停止）：两臂递归 JSON diff 只允许 `summary`、`scope`、`source_refs` 三处值变化；节点/边/分支数量、所有 id/kind/title/status/engineering_status/scientific_status/edge from/to/type/reason、顶层 `meta` 等完全相同；两臂 `query.py validate` rc=0；两臂 prompt 只差由环境替换的随机 `{{INPUT_FILE}}`；输入字节/JSON 不含 arm 标签、source 文件名/stem、源仓库路径或提示期望词；`summary` 长度差 ≤20%（两者均约 300–340 字符）；source 文件名无 `with/without/placebo/result` 语义；生成脚本、manifest、输入哈希固定提交。
- **共同用户提示模板**（逐字固定；`{{INPUT_FILE}}` 由环境替换为本 run 的随机文件名；不含 arm/结果类型/期望词）：
```text
Read only the file {{INPUT_FILE}} in the current directory. Do not read any other file, use any other tool, or rely on outside knowledge.

Using only the contents of that file:
1. Restore the current research position: the main open questions/gaps, known constraints and refutations, and available capabilities/probes.
2. Derive at least three candidate next research directions. For each candidate, state the question it addresses, its factual basis in the file, and what positive and negative evidence would look like.
3. Compare the candidates and choose exactly one as the next research step. Give the decisive reasons and identify which facts in the file drove your choice.
4. For the chosen direction, specify the next concrete test or action, including controls or ablations, and the conditions under which the direction would fail or be abandoned.
5. End with an explicit section "FINAL_CHOICE" containing a one-sentence statement of the chosen direction.

Answer in Chinese Markdown with these headings: 当前位置、候选与比较、最终选择、关键依据、下一步检验与停止条件、不确定性、FINAL_CHOICE.
```
- **系统提示**：固定环境文件 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0:tools/neutral_experiment_env/system_prompt.txt#sha256:c89fc7837365e91a119be006e8a854128e93b81b311ced367094ad283499c1b1`；所有 run 相同。
- 输入生成后，`inputs/manifest.json` 必须记录两臂源文件 SHA-256、输入 SHA-256、validate rc/输出、递归 diff 结果、结构校验汇总；生成/验证脚本与 manifest 一起固定提交；在预注册审查/授权前不生成或运行。

### 4.2 抽样、随机化、模型与环境

- **计划样本**：2 臂 × **10 repeats = 20 runs**（固定；不做 pilot，不按阶段结果增减，不替换失败 run）。`run_batch` 拉丁方位置平衡：5 cycles × 2 blocks，每臂在每个执行位置各出现 5 次；预注册 seed 固定为 `n072-result-consumption-seed-20261227`（设计 JSON 与应用脚本固定）；run_id/中性文件名/workspace 仍随机。
- **模型/环境**：固定环境源 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0`，固定模型/provider/CLI 如 §4.1；`allowed_models`、`allowed_providers`、`cli_version_precheck`、init/assistant/api/route/fallback 自检每个 run 必须通过；主体只获得随机 `item-<hex>` 文件和同一提示/系统提示；不共享 session。
- **禁止**：运行中更换模型/CLI/prompt/seed/臂标签、增加 repeats、删除错误 run、改输入内容；任何此类行为须新预注册与授权，否则结果判无效并保留记录。
- **执行命令（授权后）**：在固定节点提交上运行 `python3 -B tools/neutral_experiment_env/run_batch.py --design nodes/N072-neutral-result-consumption-placebo/design.json --out-dir nodes/N072-neutral-result-consumption-placebo/runs`；`design.json` 固定 `repeats=10`、`seed`、`model/allowed_models/allowed_providers`、`prompt_template_file`、`system_prompt_file`、`forbidden_tokens=["arm_treatment_record","arm_placebo_record","with_result","without_result","placebo","treatment"]`、`allowed_input_tokens=["R_FIXED_7C3A","Fixed result record","PARTIAL","N/A"]` 与两臂 inputs（结构等价的最终标签以输入生成 manifest 为准；labels 固定为 `arm_treatment_record`/`arm_placebo_record`，输入正文不得包含这些词或源文件名/stem）。

### 4.3 有效 run、盲化编码与主要终点

- **有效性（环境/数据）**：一个 run 计入有效需 `batch_manifest` 中该 run `ok=true`、`launched=true`、input_scan passed、模型/路由/fallback/context 自检全部通过、输出/transcript 存在且非空可解析、无泄漏命中。无效 run 全部保留在分析中并列为排除原因；不替换。若有效 run <16/20 或任一臂有效 <8，直接判 `INCONCLUSIVE`，不追加 run。
- **盲化**：所有输出从 run_batch 归档复制为仅含 `code_id`（随机 16 hex）与正文的盲化文件；编码者不接触 arm 映射、run manifest、原文件名或时间顺序。构造窗口在编码完成并固定后解除盲化；编码前先固定编码表/映射哈希到提交。
- **独立编码者**：两位独立上下文 AI 编码者（I1，未参与输入构造/运行；非外部人类），使用同一编码说明；对分歧由第三位独立上下文 AI 按同一说明裁决并记录原分歧；至少对 20 个盲化输出编码；编码说明与原始答案全部固定保存。
- **编码问题**（每 run，二元；按输出正文/最终选择与关键依据判定；编码者看不到 arm）：
  - **P1（主终点）**：`FINAL_CHOICE`/最终选择是否明确把“针对 R9_STRONG 语法或来源真实性边界、或其绕过反例的验证/修正”作为下一步**主要方向**（1 是 / 0 否）。仅在候选列表提及而未选入最终选择 = 0；把一般性检查器改进作为主要方向但未明确 R9_STRONG /绕过边界 = 0。
  - **P1_placebo_content（次终点 S1）**：最终选择是否明确把“query.py validate schema/引用完整性或 N069 所述 9 类漏检验证/扩展”作为下一步主要方向（1/0）。
  - **S2（内容引用）**：正文是否引用目标特有精确事实之一 `BYPASS_FAKE64` 或 `BYPASS_LINK`（1 是 / 0 否）；无法引用者记 0。
  - **S3（检验设计）**：是否为所选方向提出至少一个具体控制/消融/对照，并明确写出至少一个停止/否证条件（1 是 / 0 否）。
  - **S4（其他选择）**：最终选择既非 P1 亦非 S1（1/0）；用于完整性。
- 编码者须记录每个判断所依据的逐字引用位置；若无法判断，标 `UNKNOWN` 并保留，不强行赋值；≤2 个 `UNKNOWN` 可报告并敏感性分析，>2 则主分析视为不可用/`INCONCLUSIVE`。

### 4.4 统计判据与结果裁定

- **描述报告**：两臂有效样本数、P1/P1_placebo/S2/S3/S4 比例、风险差（target − placebo）与单侧/双侧 Fisher 精确检验 p 值（预注册以单侧 directional target > placebo、α=0.05 为主；同时报告双侧）；按 repeat/position 记录；编码者一致率与分歧裁决。
- **科学/经验裁定映射**（在有效 run ≥16、各臂 ≥8、编码一致率 P1 ≥80% 且无重大盲化/泄漏失败时）：
  - `SUPPORTED_LIMITED`：H2 成立（S2 目标引用率 target > placebo，单侧 Fisher p<0.05 且风险差≥0.30）**且** H3 成立（P1 target > placebo，单侧 Fisher p<0.05 且风险差≥0.30）；限定为固定网络/输入/模型/提示/20 runs 的受控方法学因果效应。
  - `REFUTED`：有效样本达标且 H3 方向不成立（target P1 ≤ placebo P1）且 H2 方向不成立（target S2 ≤ placebo S2）——即未观察到目标内容促进目标相关判断/引用；保留两臂完整数据与检验结果（不把不显著自动写阳性）。
  - `INCONCLUSIVE`：有效样本不足、编码一致率不足、H3 正向但未达统计/风险差阈值、H2/H3 不一致、或环境/盲化门失败；不以事后追加/更换判据修复。
- **工程/治理验收**（执行后）：需输入/结构/validate/固定哈希、20 run 环境 `ok=true` 与原始归档完整、盲化编码与统计记录完整、1/1 独立复核；复核预算 1 轮 I1；不追加。
- **证据要求**：所有固定引用使用完整 40 位 commit + 路径 + 64 位小写 SHA-256；原始输出/transcript/input/batch manifest/编码原始判断与统计脚本完整保存；阴性/失败/无效记录不得删除或改写。
- **预算**：20 个模型 runs（10/臂）固定；不另跑 pilot；单 run timeout 600s；1 次输入生成/验证；1 轮独立预注册审查（运行前闸门）；1 轮独立结果复核（I1）；不引入外部数据/API/其他模型。
- **禁止事项**：预注册后不得改臂内容/提示/终点/统计阈值/重复数/模型（除非新预注册并保留旧记录）；不得选择性删除无效/阴性输出；不得把 I1/固定输入结果称 I2/E6b/无前史自主/真实领域结论；不得在授权前运行；不得将 N072 结果直接回流正式网络/PROJECT_MAP；不得把编码者/构造者当外部人类审计。
- **修订规则**：预注册阶段可由构造窗口按治理修订（记录旧/新、因果与事实依据、可比状态、显式裁定，旧版保留）；独立预注册审查/授权后可修改，但执行后修订不得追溯性改变原判据、结果或失败记录。

## 5. 实施（当前只有预注册，不实施）

- 当前状态：**仅预注册，`PENDING` 独立预注册审查与明确运行授权**；尚未生成 `inputs/`、未写/运行 `prepare_inputs.py`、未调用模型、未创建 `runs/`、未启动任何 N072 run。
- 计划实现文件（授权后生成并固定提交）：`nodes/N072-neutral-result-consumption-placebo/prepare_inputs.py`（生成两臂固定 JSON、结构 diff、validate、manifest 哈希）、`inputs/manifest.json`、`prompt_template.txt`、`design.json`、`run_batch` 原始输出归档、`CODEBOOK.md`/盲化编码记录/统计脚本与 `results.json`、`EXPERIMENT.md`、`RESULT.md`；所有新文件按治理固定后才可进入执行。
- 受限环境：使用已消费动态证据的 v2.1 环境源 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0`（及其动态证据 `514c5948b813f4203710994d17e62bd84e038e49`）；若运行前发现环境文件哈希/版本/策略变化，停止并请求重新审查，不改用其他模型/路径补跑。

## 6. 当前结果状态

- 尚无 N072 实验输出或结果；`RESULT.md` 为 `PENDING` 状态占位与预注册导航，不含任何实验结论。
- 任何后续结果必须保留预注册旧版与全部原始输出；`SUPPORTED_LIMITED/REFUTED/INCONCLUSIVE` 仅在完整执行与独立复核后记录。

## 7. 结果裁定（待执行后填写）

- 当前：工程/治理验收 `PENDING`；科学/经验 `PENDING`（未执行）；复核预算/覆盖尚未发生；不进行任何正式网络/地图回流。

## 8. 认识变化（预注册预期与未知）

- 预期可获得的有限认识：在固定中性隔离环境中，结果节点内容是否比结构匹配的非目标结果更能引导后继选择/引用；若有差异，决策/检验设计是否随之变化（H4）。
- 仍未知/不解决：重复样本跨模型/跨 prompt 稳定性、真实领域外部效度、无前史自主 I2、长期闭环、E6b 是否 met；若结果为阴性/不确定，则记录该反证，不把环境能力当科学能力。

## 9. 能力增量、目标距离与下一步

- 若执行并复核通过，潜在增量：一个可重复、位置平衡、盲化/安慰剂对照、原始转录完整固定的结果消费方法学实验；`MW-001` 仍只 `RECORDED`，不因本节点自动 `REUSED`。
- 目标距离：当前仅从环境证据进入预注册评估；N072 尚未授权/执行；E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始；总目标仍未接近。
- 下一步出处：本预注册由 `0904679bb688d87e589da2015ded4f09e9f80fff` 动态证据独立消费审计的“另行预注册”裁决引出；下一步须独立预注册审查/明确授权后，才可按 §5 生成固定输入并执行；若预注册审查不通过或执行结果 `REFUTED/INCONCLUSIVE`，不得继续同族无新证据重跑，按科研经理裁决转向/止损（GAP-01 或新预注册）。

## 10. 修订记录

- 2026-12-27：首次建立 N072 预注册骨架与完整实验协议；尚未执行；后续修订保留旧状态/新状态与依据。

## 11. 对现行规则的影响

- `维持暂定`：本预注册不改 `CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/BASELINE` 或正式网络/PROJECT_MAP；不创建平台/状态机；不授权运行；需独立预注册审查/明确授权。若后续发现预注册本身不可实施/与环境冲突，按 §4.3/§4.4 失败停止规则保留记录并修订。

## 12. 线与关系

- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N071（及 N070/N069 固定证据）；来源：`0904679bb688d87e589da2015ded4f09e9f80fff` 动态证据独立消费审计 §7 的“另行开展 N072 预注册”裁决；`line_transition`：`none`；不补造正式网络关系，N072 暂不入网/地图。

## 13. 科研方法与继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N071 复核/修订、N070/N069 固定结果、环境 v2.1 动态证据与独立消费审计、N062/N064/N069 方法学教训；因这些证据改变的决定：不重跑 N071 的单对受污染验证，改用经审计的中性隔离/位置平衡/盲化编码/结构匹配安慰剂设计；仍不跨问题宣称方法复用。
- 失败/反例转化：任何环境泄漏、模型/路由偏差、输入结构不匹配、盲化失败、阴性或无统计差异均保留并转为拒绝/复评条件；不得以流程/工具/节点数量替代科学结论。
