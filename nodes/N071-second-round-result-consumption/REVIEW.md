# N071 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N071（第二轮结果真实消费反事实双臂）；职责=记录五项审计、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入历史，不改写构造者原始输入/输出。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N071 预注册/输入生成/两臂运行；只读检查、哈希重算、解析两路本机 transcript、JSON 递归 diff、运行只读校验；未修改仓库文件）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`df8c62be4554e64ee3b5c0fb69493ca6a65aaa2c`。
- 预注册提交：`a4063c72b9c620fb7a1ab80a404d803435bde72a`；输入/状态提交：`2a2e4a9ac581fefb2436894289c7cf79ec788825`；产品/结果提交：`2c21df92df7fb31b626921a970c529c9b9288978`；固定源提交：`259df093dc9c8e47ad3b76259fbae491066d1d6c`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定

- **工程/治理：`PARTIAL`**（输入构造/哈希/验证、原始输出保存、模型/提示/工具一致性、大部分预注册检查可复核通过；但存在 2 MAJOR 归因/盲化缺陷与 4 MINOR/NOTE）。
- **科学/经验：`INCONCLUSIVE`**（原 `analysis.json`/`RESULT.md` 的 `SUPPORTED_LIMITED`/“结果改变后继判断”过强；条件路径名+环境 gitStatus 泄露实验身份，单对无重复/盲化/随机化无法排除节点存在性/新颖性/采样波动等替代解释；只能记为“单对输出中 WITH 读取并引用了 N070 具体结果，差异与输入增加一致，严格因果归因不成立”）。

## 3. 五项审计

1. **输入差异审计：通过（状态标注瑕疵）** — 递归 diff 两臂 JSON 仅 3 项逻辑差异：新增 `N070_PILOT_RESULT` 节点、`Q_GAP04 --informs--> N070_PILOT_RESULT` 边、`B_MAIN.node_refs` 追加；对应 6 处字段/列表差异；两臂 `query.py validate` rc=0（86/116/8 与 85/115/8）；`arm_without_result.json` 哈希等于固定源网络 `7183b73a...`；结果节点 source_refs 四哈希与 N070 文件在 `259df09` 匹配。瑕疵：副本节点 `scientific_status=INCONCLUSIVE` 与 N070 最终“科学 N/A”不一致（内部 EXPERIMENT 副本曾写 INCONCLUSIVE，N070 最终裁定为 N/A）。
2. **原始输出审计：通过** — 保存输出 SHA 匹配（`with_result.md` `6c78b9c0...`、`without_result.md` `2eca096a...`）；两路 transcript（sha `588afbc5...`、`80047e58...`）各仅 1 个最终 assistant 文本块，保存文件 = 文本 + 单个 LF，无后编辑；输出中节点令牌均可在各自输入找到。
3. **主体独立性审计：形式上通过，但存在上下文泄漏** — 两路为独立 subagent（`a0f901d0575e978eb`/`a7750c31477cabf5b`，`isSidechain=true`、`parentUuid=null`，并行启动无共享对话）；同模型（`claude-sonnet-4-6`）、systemPrompt/工具列表/shapeHash 一致，首条 user prompt 除输入路径外完全一致；两路仅 `Read` 各自输入（各 4 次）无其他工具/网络。**但**输入路径含 `arm_with_result.json`/`arm_without_result.json` 与目录名 `N071-second-round-result-consumption`，且两路 `session_context.gitStatus` 注入 N071 相关提交；WITH 第36条 thinking 明确写“input title 'arm_with_result' suggests ... expected answer should emphasize consuming N070 result”，WITHOUT 第32条亦查看并考虑忽略 gitStatus；预注册将“提示泄露期望”列为 `PARTIAL/FAIL` 条件。
4. **因果归因审计：内容被读取使用，但严格因果归因不成立** — WITH 引用只存在于结果节点的具体值：`BYPASS_FAKE64`/`BYPASS_LINK`/`D9_FAKE`/`CLEAN` 返回 0/0/1/0，以及“syntactic only / cannot validate source authenticity / second-round real consumption unproven”，并据此选择 R9_STRONG 边界验证；WITHOUT 不含 `N070`/`BYPASS_*`，选择 E6b/I2 复核路径；两臂选择/候选排序/排除理由确实不同。但差异不能严格归因于 N070 结果内容：路径/目录名/环境 gitStatus 泄露实验身份与期望，单对无重复/随机化/盲化，节点存在性/新颖性/采样波动无法排除。
5. **预注册判据审计** — H1 通过（WITH 恢复位置/≥3候选/≥4候选引用节点）；H2 通过（WITHOUT 有效对照）；H4 文本满足（改变选择/排序/检验设计而非仅复述）；**H3 严格性不足**（“可归因”受路径/环境泄漏与单对设计污染，不能确认）；按预注册部分满足应为 `INCONCLUSIVE` 且泄露期望属 `PARTIAL/FAIL`，故 `SUPPORTED_LIMITED` 过强。

## 4. 其余发现

- **[MINOR] N070_PILOT_RESULT 状态不一致**：`arm_with_result.json` 第1221–1223行 `PARTIAL/INCONCLUSIVE`/`scientific_status: INCONCLUSIVE` 与 N070 最终 `RESULT.md`/`REVIEW.md` 科学 `N/A` 不一致；重做新输入时应修正或注明副本语义。
- **[MINOR] RESULT 证据引用不完整**：`RESULT.md` 第26–30行 `.../inputs/...` 省略 commit/路径，第13行短哈希；`check_docs` 不匹配省略写法，未被检出。
- **[MINOR] README N071 行过时**：`README.md` 第93行仍写“两臂独立输出待收集”，CURRENT 仅“进行中”。
- **[MINOR] 提示词/环境证据未入固定提交**：`analysis.json` 的 `shared_prompt` 是语义缩写而非实际提示逐字文本；模型 ID/agent ID/transcript 哈希仅存本机 transcript，固定仓库不可独立复核。
- **[NOTE] 历史占位符已修复**：`2c21df9` 的 RESULT 曾含 `PRODUCT_COMMIT_PLACEHOLDER`，固定 HEAD 已替换。
- **[NOTE] 输出逐字保存**：保存输出与 transcript 最终文本仅差一个结尾 LF，不算改写。

## 5. 已核验命令与结果摘要

- `HEAD=df8c62b...`，工作树 clean；预注册自 `a4063c7` 后未改（sha `a2171bd3...`）。
- 输入 validate：WITH `OK: network valid (86 nodes, 116 edges, 8 branches)` rc0；WITHOUT `OK: network valid (85 nodes, 115 edges, 8 branches)` rc0；从固定源重建 SHA 一致。
- 两输出哈希/两输入哈希/analysis/README/CURRENT/N070 引用哈希全部核对匹配（除 RESULT 省略式引用格式）。
- 两路 transcript 解析：提示除路径相同、模型/system/tools/shapeHash 一致、仅 Read 各自输入、输出逐字一致；同时确认路径名/gitStatus 泄漏。
- `python3 -B tools/check_docs.py` OK；`tools.test_check_docs` 5 OK；`git diff --name-only 259df09..df8c62b` 仅 README/CURRENT 与 N071 文件，`science/network/network.json` 未改。

## 6. 残余风险与后续

- 若坚持“N070 阴性结果真实改变后继判断”，须重做（新预注册/新预算）：使用无语义中性文件名/目录（不暴露 with/without_result/result-consumption）、清理 session gitStatus/commit 历史、多组独立重复、双臂随机化/顺序平衡，最好跨模型。
- 在现有证据下：N071 结论降为 `INCONCLUSIVE`，最多表述“单对输出中 WITH 读取并引用了 N070 具体值，差异与输入增加一致，严格因果归因不成立”；不得作为 E6b/I2/无前史自主或正式网络回流依据；N070/N071 正式回流继续暂缓。
- 修正状态/引用格式/README/CURRENT/HANDOFF 记录；原始输入/输出/analysis 保留旧版。

## 7. 复核后处置（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）：新增本 REVIEW；更新 RESULT 为工程 `PARTIAL`/科学 `INCONCLUSIVE`，更正证据引用与宣称范围；保留原始 inputs/outputs/analysis.json（旧结论过强已记录）；README/CURRENT/HANDOFF 更新为最终 `PARTIAL` 与暂缓回流；不重跑/不给第二轮独立复核（预算 1/1 用尽）。重做需另立新预注册/新复核预算。

## 8. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N071 预注册/输入生成/两臂执行；仅只读检查/解析本机 transcript/运行 validate 与 check_docs；未修改文件；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `df8c62be4554e64ee3b5c0fb69493ca6a65aaa2c`；科学/经验结论仅在固定输入/两臂输出范围内为 INCONCLUSIVE。
