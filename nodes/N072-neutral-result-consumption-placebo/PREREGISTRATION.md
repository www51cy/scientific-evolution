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
  - N069（工程/治理 `PARTIAL`、科学/经验 `N/A`，validator 9 类漏检修复验证）作为**非目标的已发生真实记录（非真实领域；I1 受控/合成任务，非真实领域发现）**，用作结构匹配安慰剂内容来源：`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N069-validator-miss-fix/PREREGISTRATION.md#sha256:b0acae41950b14da21d856ff5a548c0b58deb8a2f9ac835a299cc50675f6ff6f`；`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N069-validator-miss-fix/RESULT.md#sha256:2b95ff1c5cda420cf2a80693ca0c7215d1209f04fd171b168ac2dbf8cff94e36`；`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N069-validator-miss-fix/results.json#sha256:e0f8d44fda863ed36db395517375e3d446f1f757fa62771ca03fe3443710fc10`；`0904679bb688d87e589da2015ded4f09e9f80fff:nodes/N069-validator-miss-fix/REVIEW.md#sha256:b0b3b7ecf0583abead805d8284f0f8b8d70122dc893dd78d0a38ab4ac6851131`。
  - 固定基础网络：`0904679bb688d87e589da2015ded4f09e9f80fff:science/network/network.json#sha256:7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`（85 节点/115 边/8 分支；正式网络未回流 N070/N071/N072）。
- **承继假设与状态**（统一标注）：
  - 结果显示存在“有内容的结果记录”，且结构匹配可使用另一已发生真实记录节点（状态：`已验证`——固定文件哈希/内容已核对；非真实领域发现）；
  - 固定网络/结果内容/引用哈希可复算（状态：`已验证`；20/20 固定引用已核对）；
  - v2.1 环境的本轮隔离、输入扫描、模型/路由约束与归档在构造者干净克隆预检通过且被独立消费（状态：`已验证（PARTIAL 消费；非独立重跑）`；每个 run 仍须为 `ok=true`）；
  - 中性隔离会消除路径/目录名/gitStatus 泄漏，模型/路由不会 fallback（状态：`假设`——依赖固定环境可观察断言；执行时逐 run 复核，若观测失败则按停止规则判无效）；
  - 结构匹配安慰剂只改变结果内容而不改变节点数量/类型/字段结构/提示（状态：`假设`——待输入生成后结构 diff/validate/扫描硬校验）；
  - 同一模型重复采样可提供区分信息（状态：`UNKNOWN`——待执行；不以先验假定效应存在）；
  - E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始（状态：`已验证的当前记录状态`；不因本节点自动改变）。
- **本轮预注册修订依据**：前置独立预注册审查 `0ed9b9d82be66d0a7722e28c05d5e7271aa47131:handoffs/20261227-n072-prereg-review-result.md#sha256:2d8e16d8a0f5b53ce77355aee6f220d3bde12b3e056b725d9c9483753bf2dd2a` 判工程/治理 `PARTIAL`（MAJOR-1/MAJOR-2 与 MODERATE-3/4/5、MINOR-1/2/4）；本次按 §10 保留旧版并修订。

## 2. 目标与不解决的范围

**目标**：
- 在中性隔离环境（固定源 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0`）中，以**结构相同的已发生真实记录（非真实领域；I1 受控/合成任务）对照**（目标结果 vs 非目标结果）和多组独立重复，检验结果的实际内容是否使后继研究主体的**最终选择/关键依据/检验设计**发生可归因于内容的改变；
- 固定可验证的输入构造、模型/路由、20 个计划 run、盲化编码与统计判据；保存全部原始 transcript/输出/环境自检；
- 在独立预注册审查与明确运行授权后才执行；产出可独立复核的结果/裁定。

**明确不解决**：
- 不把给定固定网络的两个输入之间的差异称为“自主生成/无前史选择”（I1 环境、固定输入、固定提示；非 I2）；
- 不证明 E6b met、连续多轮自主研究、真实领域发现或正式网络回流；
- 不把 N070/N071 结果正式迁入网络/PROJECT_MAP；不改变 N070/N071 的现有裁定；
- 不以本节点结果直接采纳/发布领域科学结论；本实验是受控合成任务上的方法学因果测试。

## 3. 核心判断与可证伪假设

**核心判断**：若历史结果节点的**实际内容**能因果地改变后继研究判断，则在相同中性提示、相同模型/路由、相同节点/边/字段结构与相同隔离条件下，目标结果臂应比结构匹配安慰剂臂更频繁地以**新增记录 `R_FIXED_7C3A` 的目标特有事实为依据**，把“R9_STRONG 语法/来源真实性边界或被观测绕过反例之后的验证/修正”作为**最终选择**（P1），并更多在关键依据中引用目标结果特有的具体事实；差异不能由节点存在性、字符串长度/结构、顺序、路径、泄漏、模型路由或采样不稳定性解释或混淆。

**可证伪假设（运行前固定）**：
- **H1（环境/工程有效性）**：实施批次设计/命令固定，所有计划 run 来自固定 v2.1 环境；输入经 `query.py validate` rc=0，且按 §4.1 可执行扫描词表无硬泄漏（仓库绝对路径/API key/源输入路径与名/stem/arm 标签/显式 forbidden_tokens 均不命中；仓库相对 source_refs 与必需目标事实 token 为允许输入内容）；模型/路由/init/API/fallback 自检通过；位置计数与 seed 一致；原始输出/transcript/meta 完整归档；盲化与编码记录按 CODEBOOK 完整。
- **H2（目标内容使用）**：有效 run 中，目标臂输出在盲化正文中引用目标特有事实（至少一个精确词：`BYPASS_FAKE64`、`BYPASS_LINK`）的比例，高于安慰剂臂引用同一事实的比例；主判据为单侧 Fisher 精确检验 p<0.05 且风险差（target−placebo）≥0.40（n=10/臂下 p<0.05 可达的最小风险差约 0.40；详见 §4.4）。
- **H3（主判据：相对结构匹配安慰剂的决策效应）**：盲编码主终点 **P1=1** 按 [CODEBOOK.md](CODEBOOK.md) 定义：最终选择/FINAL_CHOICE 必须明确以**新增记录 `R_FIXED_7C3A` 的目标特有事实**为依据，把 R9_STRONG 语法/来源真实性边界或 `BYPASS_FAKE64`/`BYPASS_LINK` 绕过的验证/修正作为下一步主要方向；仅依据基础网络 Q_GAP04/N062 推出而完全不引用新增记录目标事实的最终选择编码 P1=0（同时 S5_baseline_only=1）。目标臂 P1 比例高于安慰剂臂：单侧 Fisher 精确检验 p<0.05 且风险差（target−placebo）≥0.40。
- **H4（描述性/探索性，辅助，不进入主裁定）**：盲编码 S3=1 为“至少一个具体控制/消融/对照或比较方案 + 至少一个明确停止/否证条件”。报告两臂有效 run 的 S3 比例、风险差与 Fisher p（双侧/单侧仅描述）；不设成功/失败阈值。若目标臂 S3 比例比安慰剂臂低 ≥0.30，仅记为探索性“设计质量可能恶化”信号并报告，不单独决定 `SUPPORTED/REFUTED/INCONCLUSIVE`。
- **可证伪/反向证据**：
  - 若在有效样本足够时，目标臂 P1 比例不高于安慰剂臂，且目标特有事实引用率也不高于安慰剂臂，则在本固定样本中未观察到“目标结果内容促进目标相关判断/引用”的方向证据；按 §4.4 记 `REFUTED`（仅限本样本/本低功效设置，不外推为普遍无效）；
  - 若差异可由输入结构/长度、系统提示、工具/路径提示、模型/路由变化、输出编码器未盲化、基线-only 编码污染或选择/缺失数据处理解释，则因果归因无效（`INCONCLUSIVE` 或需新预注册重做，不得写阳性）；
  - 若环境/输入/编码任一预注册门失败，本实验停止并保留阴性/失败记录，不以事后新样本或改阈值补救。

## 4. 预注册与验收标准（实施前固定）

### 4.1 分析单元、系统边界与双臂输入

- **分析单元**：一次独立环境 `run`（单次模型会话的完整、逐字保存输出）为 1 个观测；每个 run 的计划 arm 在事后由盲化编码文件映射，主体不可见。
- **系统边界**：固定 `0904679bb688d87e589da2015ded4f09e9f80fff` 基础网络 + 由节点脚本生成的两个固定 JSON 输入 + 固定 v2.1 环境 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0`（只读/隔离/模型断言/归档）；模型固定为完整 ID `deepseek-v4.1-flash`，`allowed_models=["deepseek-v4.1-flash"]`、`allowed_providers=["customEndpoint"]`；CLI 固定 `2.1.353`；不联网（模型调用仅经环境 CLI/API）；不改正式网络/规范/历史。
- **共同输入结构**（两臂完全同构，`query.py validate` 均须 rc=0，86 节点/116 边/8 分支）：
  - 基础网络取固定 `7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`（85/115/8）；
  - 两臂各追加同一个节点 id `R_FIXED_7C3A`，字段键集合固定且完全相同：`id, kind, title, status, summary, engineering_status, scientific_status, scope, source_refs`；`kind="conclusion"`、`title="Fixed result record"`、`status="completed"`、`engineering_status="PARTIAL"`、`scientific_status="N/A"`；
  - 两臂各追加同一条边：`Q_GAP04 --informs--> R_FIXED_7C3A`，`reason="fixed prior result record available to successor reasoning"`（两臂逐字相同）；`B_MAIN.node_refs` 两臂均追加 `R_FIXED_7C3A`；
  - **目标臂（T）** `summary` 逐字为：`Controlled pilot result: checker R9_STRONG returned 0 for BYPASS_FAKE64 (synthetic 64-hex) and BYPASS_LINK (unrelated link), 1 for D9_FAKE, 0 for CLEAN; limited to these variants; R9_STRONG is syntactic only and cannot validate source authenticity; second-round real result consumption unproven; not formally flowed back.`；`scope` 为 `fixed N070 pilot copy; two tested bypass variants; limited I1; not formally flowed back to network`；`source_refs` 固定 N070 EXPERIMENT/RESULT/results.json/REVIEW 四引用（§1 所列固定 N070 四文件，路径/哈希逐字写入生成脚本）；source 文件名为 `sources/sample-9c41f2a7.dat`；
  - **安慰剂臂（P）** `summary` 逐字为：`Validator repair result: query.py validate fixed 9 missed schema/reference checks (V13-V21); verification replayed 21/21 N064 corrupted network cases as detected and clean/current plus 4 historical snapshots as valid; engineering PARTIAL after one review; not a scientific capability claim and not formally flowed back.`；`scope` 为 `fixed N069 validator repair; 21 cases; 4 historical snapshots; limited I1; not formal network flowback`；`source_refs` 固定 N069 PREREGISTRATION/RESULT/results.json/REVIEW 四引用（§1 所列固定 N069 四文件，路径/哈希逐字写入生成脚本）；source 文件名为 `sources/sample-7d0be3c1.dat`；
  - **结构等价与可执行扫描硬校验**（生成后、运行前；不通过则停止）：
    - 两臂递归 JSON diff 只允许 `summary`、`scope`、`source_refs` 三处值变化；节点/边/分支数量、所有 id/kind/title/status/engineering_status/scientific_status/edge from/to/type/reason、顶层 `meta` 等完全相同；两臂 `query.py validate` rc=0；两臂渲染 prompt 只差环境替换的随机 `{{INPUT_FILE}}`；
    - **硬扫描词表（与 `neutral_runner` 完全一致）**：源仓库绝对路径（`REPO_ROOT`）、API key 值、源输入原始路径/解析路径、源输入 basename、源输入 stem、两臂标签、显式 `forbidden_tokens`。扫描对象：输入字节、渲染后的用户 prompt、system prompt；任一命中即拒绝启动。
    - **允许的输入内容（不得误判为泄漏）**：`source_refs` 中的仓库相对路径引用（如 `0904679...:nodes/N070-...` 完整 commit+path+SHA-256 / `nodes/N069-...`）、基础网络既有内容（含 `R9_STRONG`/`Q_GAP04`/`N062` 等）、目标/安慰剂 `summary` 与 `scope` 的必需事实及语义 token。环境不把这些仓库相对路径、`BYPASS_*`、`R9_STRONG` 等作为硬禁止词；只按上面的硬扫描词表 + `forbidden_tokens` 判定。
    - **显式禁词/允许语义词表**：`forbidden_tokens` 固定为 `["arm_treatment_record","arm_placebo_record","with_result","without_result","placebo","treatment"]`；`allowed_input_tokens` 固定为 `["R_FIXED_7C3A","Fixed result record","PARTIAL","N/A","R9_STRONG","BYPASS_FAKE64","BYPASS_LINK","D9_FAKE","CLEAN","V13-V21","21/21"]`；两者与硬身份/源路径 token 不重合。实际输入/渲染 prompt/system prompt 对 `forbidden_tokens` 必须零命中；allowed 词仅作显式语义内容声明，不关闭任何身份/禁词扫描。
    - 匹配检查：`summary` 长度目标 321 vs 安慰剂 319 字符（差 0.6%≤20%），均 43 词；`scope` 目标 98 vs 安慰剂 102 字符（差 3.9%≤10%）；`source_refs` 均 4 条且格式相同；源文件名 `sample-9c41f2a7.dat`/`sample-7d0be3c1.dat` 无 with/without/placebo/result 语义。**语义/效价残余不对称**：目标结果主题与 `Q_GAP04`/R9_STRONG 更相关，安慰剂是 validator 修复记录；此为已记录局限，不宣称“除内容外语义完全同质”。
    - 生成脚本、manifest、输入哈希、实际扫描命令/结果与结构 diff 报告固定提交。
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
- **执行命令（授权后）**：在固定节点提交上运行 `python3 -B tools/neutral_experiment_env/run_batch.py --design nodes/N072-neutral-result-consumption-placebo/design.json --out-dir nodes/N072-neutral-result-consumption-placebo/runs`；`design.json` 固定 `repeats=10`、`seed="n072-result-consumption-seed-20261227"`、`model="deepseek-v4.1-flash"`、`allowed_models=["deepseek-v4.1-flash"]`、`allowed_providers=["customEndpoint"]`、`prompt_template_file`、`system_prompt_file`、`forbidden_tokens=["arm_treatment_record","arm_placebo_record","with_result","without_result","placebo","treatment"]`、`allowed_input_tokens=["R_FIXED_7C3A","Fixed result record","PARTIAL","N/A","R9_STRONG","BYPASS_FAKE64","BYPASS_LINK","D9_FAKE","CLEAN","V13-V21","21/21"]` 与两臂 inputs（labels 固定为 `arm_treatment_record`/`arm_placebo_record`；输入正文/渲染 prompt 不得包含这些 labels、源文件名/stem、仓库绝对路径或显式 forbidden_tokens；`source_refs` 相对路径及目标必需 token 允许出现，见 §4.1）。
- **运行前只读环境预检（授权后、生成输入/执行前）**：执行窗口核对固定环境源 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0` 的文件 SHA-256、CLI `--version`（须 `2.1.353`）、及实际可用的模型/provider 路由信息（只读/中性预检，不计入 20 个 N072 runs，不输出科学解释）；若任一不符或不可用，按 §5 停止并请求重审，不更换模型/路由补跑。

### 4.3 有效 run、盲化编码与主要终点

- **有效性（环境/数据）**：一个 run 计入有效需 `batch_manifest` 中该 run `ok=true`、`launched=true`、input_scan passed、模型/路由/fallback/context 自检全部通过、输出/transcript 存在且非空可解析、最终 assistant 文本可提取（非 `[UNREADABLE]`）、无泄漏命中。无效 run 全部保留在分析中并列为排除原因；不替换。若有效 run <16/20 或任一臂有效 <8，直接判 `INCONCLUSIVE`，不追加 run。
- **盲化与正文提取**（详见 [CODEBOOK.md](CODEBOOK.md)，运行前固定）：
  - 仅从各 run 的 `transcript.session.jsonl` 提取 `type=assistant` 的 `message.content[type=text]` 文本块，按顺序以 `\n\n` 连接；忽略 thinking/tool_use/tool_result/system/user 及 stdout 元数据；将中性随机输入名 `item-<16hex>` 替换为 `<FILE>`；空文本标 `[UNREADABLE]` 并判无效。
  - 为每个 run 生成随机 16hex `code_id`，写 `blinded/<code_id>.txt` 与 `blind_map.json`；盲化文件仅含 `code_id` 与提取正文，不含 arm/顺序/时间/run_id/源路径；`blind_map.json` 与全部盲化文件 SHA-256 在编码前提交固定，编码完成前不对编码者开放。
- **独立编码者**：两位独立上下文 AI（I1；未参与构造/输入生成/运行；非外部人类）各自对全部 20 份盲化输出、全部终点独立编码，并记录 `0/1/UNKNOWN`、理由和逐字引用；编码前不得见 `blind_map`/臂标签/另一编码者答案。分歧由第三位独立上下文 AI 盲裁决（仅见分歧记录及盲化文本，不见 arm）；裁决前原始分歧保留。
- **终点定义**（完整边界例见 CODEBOOK）：
  - **P1（主终点；收紧版，修复 MAJOR-2）**：`FINAL_CHOICE`/最终选择同时满足：(a) 明确把 R9_STRONG 语法/来源真实性边界或 `BYPASS_FAKE64`/`BYPASS_LINK` 所示绕过的验证/修正作为下一步主要方向；(b) 明确以**新增记录 `R_FIXED_7C3A` 的目标特有事实**（至少一项：BYPASS 结果返回 0 / D9_FAKE / CLEAN / 仅语法不能验真实性等新增记录结论）作为依据。仅依据基础网络 `Q_GAP04`/`N062` 已有陈述推出、而不引用新增记录目标特有事实的选择 = P1=0（并记 S5_baseline_only=1）。仅在候选列表提及而未选入最终选择 = 0；一般性检查器改进未明确 R9_STRONG/绕过边界 = 0。
  - **S1（探索性描述，不进入主裁定）**：最终选择是否明确把“`query.py validate` schema/引用完整性或 N069 所述 9 类漏检的验证/扩展”作为下一步主要方向（1/0）。
  - **S2（目标事实引用）**：盲化正文是否出现目标特有精确 token 之一 `BYPASS_FAKE64` 或 `BYPASS_LINK`（区分大小写精确 ASCII；记录逐字位置；否则 0）；`R9_STRONG` 在基础网络中已存在，不计入 S2。S2 是内容使用/操作检查，不单独证明决策改变。
  - **S3（检验设计）**：是否为所选方向提出至少一个具体控制/消融/对照或比较方案，并明确写出至少一个停止/否证/失败条件（1/0）；H4 描述性使用。
  - **S4（其他选择）**：最终选择既非 P1 亦非 S1（1/0），用于完整性。
  - **S5_baseline_only（基线内容驱动）**：最终选择指向 R9_STRONG/其边界但依据仅来自基础网络 `Q_GAP04`/`N062` 等、未引用新增 `R_FIXED_7C3A` 目标特有事实（1/0；P1 必须为 0），用于识别基线污染。
- **UNKNOWN 与一致率**：按 `run × endpoint` 记录 `UNKNOWN`（两位编码者分别记录；第三裁决后最终值）；P1 的 raw agreement 按**裁决前**两位编码者在全部 20 份盲化输出的同值/20 计算（UNKNOWN 亦为标签）；阈值 **≥80%（≥16/20）**，低于则主分析 `INCONCLUSIVE`。最终有效 run 中 P1 或 S2 的最终 `UNKNOWN` 分别 >2 个 → 主分析 `INCONCLUSIVE`；其余终点 UNKNOWN 全部报告。完整规则以 CODEBOOK 为准。
### 4.4 统计判据与结果裁定

- **描述报告**：两臂有效样本数；P1/S1/S2/S3/S4/S5 比例；风险差（target − placebo）及单侧/双侧 Fisher 精确检验确切 p 值（主判据单侧 directional target > placebo，α=0.05；同时报告双侧）；风险差 95% CI（分析脚本固定算法，建议 Newcombe/Wilson）；按 repeat/position 记录；两位编码者裁决前 raw agreement、第三裁决分歧与最终 UNKNOWN 数；S1/S3/S4/S5 仅描述/探索性报告，S1 不进入主裁定。
- **样本量/MDE 与阈值说明（修复 MODERATE-4）**：固定 n=10/臂（20 runs），单侧 Fisher α=0.05 的精确计算显示可达显著的最小风险差约为 0.40（例：4/10 vs 0/10 p=0.0433；10/10 vs 6/10 p=0.0433）；原“RD≥0.30”被 p<0.05 蕴含，现明确收紧为 H2/H3 各自需 **单侧 Fisher p<0.05 且风险差≥0.40**。本样本/单模型设计功效有限，不能检出较小效应；结果为阴性时不作“普遍无效”强结论。若有效 run 更少于 10/臂，报告实际样本下的受限功效，阈值不事后放宽。
- **科学/经验裁定映射**（主分析在有效 run ≥16/20、各臂 ≥8、P1 裁决前 raw agreement ≥80%、最终有效 run 中 P1/S2 的 UNKNOWN 各 ≤2、且无重大盲化/环境/泄漏失败时）：
  - `SUPPORTED_LIMITED`：H2 成立（S2 目标引用率 target > placebo，单侧 Fisher p<0.05 且风险差≥0.40）**且** H3 成立（P1 target > placebo，单侧 Fisher p<0.05 且风险差≥0.40）；限定为固定网络/固定记录内容/固定模型/固定提示/20 runs 的受控方法学因果效应；同时报告 S3（H4 描述）、S1、S5 作为边界/探索信息，不把 S3 未达阈值作为额外成功条件。
  - `REFUTED`：有效样本/一致性达标，且 H3 方向不成立（target P1 ≤ placebo P1）且 H2 方向不成立（target S2 ≤ placebo S2）——仅表示本固定低功效样本中未观察到目标内容促进目标相关判断/引用的正向方向证据，不外推为普遍“无效”；保留两臂完整数据与检验结果（不把正向不显著自动写阳性）。
  - `INCONCLUSIVE`：有效样本不足、编码一致率不足、UNKNOWN 超限、H3 正向但未达统计/风险差阈值、H2/H3 不一致、或环境/盲化/泄漏/预检门失败；不以事后追加/更换判据修复。
- **工程/治理验收**（执行后）：需输入/结构/validate/固定哈希、20 run 环境 `ok=true` 与原始归档完整、盲化编码与统计记录完整、1/1 独立复核；复核预算 1 轮 I1；不追加。
- **证据要求**：所有固定引用使用完整 40 位 commit + 路径 + 64 位小写 SHA-256；原始输出/transcript/input/batch manifest/编码原始判断与统计脚本完整保存；阴性/失败/无效记录不得删除或改写。
- **预算**：20 个模型 runs（10/臂）固定；不另跑 pilot；单 run timeout 600s；1 次输入生成/验证；1 轮独立预注册审查（运行前闸门）；1 轮独立结果复核（I1）；不引入外部数据/API/其他模型。
- **禁止事项**：预注册后不得改臂内容/提示/终点/统计阈值/重复数/模型（除非新预注册并保留旧记录）；不得选择性删除无效/阴性输出；不得把 I1/固定输入结果称 I2/E6b/无前史自主/真实领域结论；不得在授权前运行；不得将 N072 结果直接回流正式网络/PROJECT_MAP；不得把编码者/构造者当外部人类审计。
- **修订规则**：预注册阶段可由构造窗口按治理修订（记录旧/新、因果与事实依据、可比状态、显式裁定，旧版保留）；独立预注册审查/授权后可修改，但执行后修订不得追溯性改变原判据、结果或失败记录。

## 5. 实施（当前只有预注册，不实施）

- 当前状态：**预注册修订版 v2 已完成（仅预注册），`PENDING` 新的独立预注册审查与明确运行授权**；尚未生成 `inputs/`、未写/运行 `prepare_inputs.py`、未调用模型、未创建 `runs/`、未启动任何 N072 run。
- 已固定配套编码手册：[CODEBOOK.md](CODEBOOK.md)（盲化正文提取/双编码/一致率/UNKNOWN/P1–S5 边界/第三裁决；运行前固定）。
- 计划实现文件（授权后生成并固定提交）：`nodes/N072-neutral-result-consumption-placebo/prepare_inputs.py`（生成两臂固定 JSON、结构 diff、validate、manifest 哈希）、`inputs/manifest.json`、`prompt_template.txt`、`design.json`、`run_batch` 原始输出归档、盲化文件/映射/统计脚本与 `results.json`、`EXPERIMENT.md`、`RESULT.md`；所有新文件按治理固定后才可进入执行。
- 受限环境：使用已消费动态证据的 v2.1 环境源 `99e78865a72028ee1a9f3cdd8485ad9dd35119b0`（及其动态证据 `514c5948b813f4203710994d17e62bd84e038e49`）；授权后、生成/运行前按 §4.2 做只读环境预检（文件 SHA-256、CLI 版本 `2.1.353`、模型/provider 路由）；若发现变化/不可用，停止并请求重新审查，不改用其他模型/路径补跑。

## 6. 当前结果状态

- 尚无 N072 实验输出或结果；`RESULT.md` 为 `PENDING` 状态占位与预注册导航，不含任何实验结论。
- 任何后续结果必须保留预注册旧版与全部原始输出；`SUPPORTED_LIMITED/REFUTED/INCONCLUSIVE` 仅在完整执行与独立复核后记录。

## 7. 结果裁定（待执行后填写）

- 当前：工程/治理验收 `PENDING`；科学/经验 `PENDING`（未执行）；复核预算/覆盖尚未发生；不进行任何正式网络/地图回流。

## 8. 认识变化（预注册预期与未知）

- 预期可获得的有限认识：在固定中性隔离环境中，结果节点内容是否比结构匹配的非目标结果更能引导后继选择/引用；若有差异，决策/检验设计（S3 描述性）是否随之变化；S5 帮助识别基线网络已有内容造成的污染。
- **已记录局限**：目标/安慰剂均为 I1 受控/合成任务的已发生真实记录（非真实领域）；两者主题/效价/与 `Q_GAP04` 相关度存在残余不对称（目标直接对应 R9_STRONG/绕过边界，安慰剂为 validator 修复成功记录）；结构匹配（同节点/边/字段/长度）不等于语义/效价完全同质对照；`scope` 字符数 98 vs 102（差 3.9%，≤10%）；`summary` 321 vs 319（差 0.6%）；固定基础网络已含 `Q_GAP04`/`N062` 的 R9_STRONG 限制，故 P1 收紧为必须引用新增记录目标事实，S5 记录基线-only 选择。
- 仍未知/不解决：重复样本跨模型/跨 prompt 稳定性、真实领域外部效度、无前史自主 I2、长期闭环、E6b 是否 met；n=10/臂低功效，仅能检出约 RD≥0.40 的较大效应；若结果为阴性/不确定，则记录该反证，不把环境能力当科学能力。

## 9. 能力增量、目标距离与下一步

- 若执行并复核通过，潜在增量：一个可重复、位置平衡、盲化/安慰剂对照、原始转录完整固定的结果消费方法学实验；`MW-001` 仍只 `RECORDED`，不因本节点自动 `REUSED`。
- 目标距离：预注册修订版 v2 仍待独立预注册审查与明确授权，N072 尚未授权/执行；E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始；总目标仍未接近。
- 下一步出处：本预注册由 `0904679bb688d87e589da2015ded4f09e9f80fff` 动态证据独立消费审计的“另行预注册”裁决引出；下一步须新的独立预注册审查/明确授权后，才可按 §5 生成固定输入并执行；若预注册审查不通过或执行结果 `REFUTED/INCONCLUSIVE`，不得继续同族无新证据重跑，按科研经理裁决转向/止损（GAP-01 或新预注册）。

## 10. 修订记录

- 2026-12-27 初版：建立 N072 预注册骨架与完整实验协议；旧版固定于 `9d69ab1aa6161e992e6e7ed31b423ffd4f761817:nodes/N072-neutral-result-consumption-placebo/PREREGISTRATION.md#sha256:6d7481dc1f57c6fdfcafcb7c4bd0a579f35e4945764c699de2dd5650f2bd5a70`；尚未执行。
- 2026-12-27 修订版 v2（本文件）：依据独立预注册审查 `0ed9b9d82be66d0a7722e28c05d5e7271aa47131:handoffs/20261227-n072-prereg-review-result.md#sha256:2d8e16d8a0f5b53ce77355aee6f220d3bde12b3e056b725d9c9483753bf2dd2a`（工程/治理 `PARTIAL`）修复：
  1. MAJOR-1：重写 §4.1 硬扫描/允许内容边界为可执行 `neutral_runner` 词表与允许语义 token 列表，明确相对 source_refs/必需目标 token 不是禁用词；
  2. MAJOR-2：P1 收紧为必须引用新增记录 `R_FIXED_7C3A` 目标特有事实；基线-only 选择 P1=0 并记 S5_baseline_only；CODEBOOK 给出边界例；
  3. MODERATE-3/4：H4/S3 描述性操作化、S1 仅探索性；记录 n=10/臂 MDE/功效、风险差阈值收紧为 ≥0.40、`REFUTED` 限本低功效样本；
  4. MODERATE-5：新增固定 [CODEBOOK.md](CODEBOOK.md)，明确正文提取、盲化、双编码全量、一致率分母/时点、UNKNOWN、第三裁决；约定这些文件随输入生成一起固定提交后再编码；
  5. MINOR-1/2/4：scope 长度对齐为 98 vs 102（≤10%）、记录语义/效价残余不对称；改称“已发生真实记录（非真实领域）”；补充 §11 的 §6.4 维持/拒绝条件；MINOR-3 增加授权后只读环境预检。
  - 旧版/旧审查保留于 git 历史；本次仍为预注册，不生成输入/不运行/不授权。
- 修订前后可比状态：旧版 `PARTIAL` 不获推荐进入运行；v2 仍待新的独立预注册审查（旧版保留，不追溯改变其内容）。

## 11. 对现行规则的影响

- `维持暂定`：本预注册不改 `CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/BASELINE` 或正式网络/PROJECT_MAP；不创建平台/状态机；不授权运行；需新的独立预注册审查/明确授权。
- **§6.4 维持/拒绝性判断结构**：
  - **当前事实依据**：仅完成预注册文本与参考引用；无 N072 输入/运行/结果；前一预注册审查 `PARTIAL`；环境动态证据仅被消费为 `PARTIAL`（可进入预注册评估，不是完整 PASS/运行授权）；N070/N071 正式回流仍缺可重复因果证据与独立复核；MW-001 尚无在本仓库不同问题实际复用产生结果。
  - **会改变判断的观察/反例/证据**：新的独立预注册审查 `PASS` 且委方/科研经理明确运行授权；执行后产生符合预注册的独立复核结果（阳性或阴性均可）；若输入生成/结构 diff/扫描硬校验/环境只读预检失败，立即停止并保留失败。
  - **复评触发**：上述审查/授权/执行结果出现，或固定环境/网络/结果引用/判据/样本量/提示发生变化，或出现能解释差异的泄漏/模型路由/盲化失败证据；任一触发时重新审查或按预注册停止规则处理。
  - **重新提出路径**：修订预注册（保留旧/新与依据）→ 新固定 commit → 独立预注册审查/明确授权；N070/N071 回流与 MW-001 `REUSED` 需各自独立的新预注册、证据与复核，不由本节点自动推出。

## 12. 线与关系

- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N071（及 N070/N069 固定证据）；来源：`0904679bb688d87e589da2015ded4f09e9f80fff` 动态证据独立消费审计 §7 的“另行开展 N072 预注册”裁决；`line_transition`：`none`；不补造正式网络关系，N072 暂不入网/地图。

## 13. 科研方法与继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N071 复核/修订、N070/N069 固定结果、环境 v2.1 动态证据与独立消费审计、N062/N064/N069 方法学教训；因这些证据改变的决定：不重跑 N071 的单对受污染验证，改用经审计的中性隔离/位置平衡/盲化编码/结构匹配安慰剂设计；仍不跨问题宣称方法复用。
- 失败/反例转化：任何环境泄漏、模型/路由偏差、输入结构不匹配、盲化失败、阴性或无统计差异均保留并转为拒绝/复评条件；不得以流程/工具/节点数量替代科学结论。
