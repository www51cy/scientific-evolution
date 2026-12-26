# N071 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N071 独立复核（1/1 轮 I1，`PARTIAL`）后的状态/结论/文档修订；职责=保留旧/新状态、原始输入/输出/analysis 与依据；边界=不改原始 inputs/outputs/analysis 旧版、不改正式网络/规范/历史；复核预算 1/1 已用尽，不追加第二轮；N071 工程/治理维持 `PARTIAL`，科学/经验降为 `INCONCLUSIVE`。

## 1. 复核对象与依据

- 复核记录：`nodes/N071-second-round-result-consumption/REVIEW.md#sha256:fca5f7a002d62d9c3f8263ca40aae9f263b447abf6fa76269f81e4927e9dcebe`（对象提交 `df8c62be4554e64ee3b5c0fb69493ca6a65aaa2c`）。
- 复核裁定：工程/治理 `PARTIAL`；科学/经验 `INCONCLUSIVE`（原 RESULT/`analysis.json` 的 `SUPPORTED_LIMITED` 及“结果改变后继判断”过强）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 发现与处置

1. **MAJOR-1 条件/期望泄露**：输入路径 `arm_with_result.json`/`arm_without_result.json` 与目录名 `N071-second-round-result-consumption`、以及两路 `session_context.gitStatus` 暴露 N071 反事实身份/期望；WITH thinking 明确据此推断预期答案；预注册将提示泄露期望列为 `PARTIAL/FAIL`。→ 本节点不把该对输出作为严格因果归因证据；保留原始输入/输出/transcript 边界；重做须用中性文件名/目录、清理 gitStatus/历史，另立新预注册。
2. **MAJOR-2 单对/无重复/无随机化**：无法区分结果内容 vs 节点存在性/新颖性/采样波动；RESULT/analysis 的 H3/因果结论过强。→ RESULT 科学/经验结论改为 `INCONCLUSIVE`；`analysis.json` 保留为被复核旧判断，不静默改写；明确仅记录“WITH 读取并引用 N070 具体值（BYPASS_FAKE64/BYPASS_LINK/D9_FAKE/CLEAN 0/0/1/0），两臂选择/检验不同，但严格因果归因不成立”。
3. **MINOR-3 N070_PILOT_RESULT 状态**：输入节点 `scientific_status=INCONCLUSIVE` 与 N070 最终“科学 N/A”不一致（N070 EXPERIMENT 副本曾写 INCONCLUSIVE）。→ 保留固定输入原样（复核对象）；后续重做输入应改为与 N070 最终裁定一致或注明副本语义。
4. **MINOR-4 RESULT 证据引用不完整**：`.../inputs/...` 省略式引用与短哈希在 RESULT 被修正为完整 commit+路径+SHA-256；原始引用保留于旧 commit。
5. **MINOR-5 入口过时**：README/CURRENT/HANDOFF 更新 N071 最终 `PARTIAL`/科学 `INCONCLUSIVE`、暂缓正式网络回流。
6. **MINOR-6 提示/模型/transcript 证据**：原 `analysis.json.shared_prompt` 非逐字提示，模型/agent/transcript 哈希未固定入提交；记录为限制；后续重做须固定逐字 prompt/模型/环境哈希/原始输出。
7. **NOTE-7/8**：输出保存与 transcript 仅差结尾 LF；历史占位符已在 `df8c62b` 修复。

## 3. 保留与复评

- 原始 `inputs/`、`outputs/`、`analysis.json`、`prepare_inputs.py` 与旧 RESULT 保留于 git 历史；本修订只更新状态/结论/证据引用/入口/HANDOFF；不改正式网络/规范/历史/子项目。
- N071 工程/治理 `PARTIAL`，科学/经验 `INCONCLUSIVE`；**N070/N071 正式网络/PROJECT_MAP 回流继续暂缓**；不把结果当 E6b/I2/无前史自主或自主连续闭环证据；N070 `PARTIAL`、E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始保持。
- 复评/重做触发：新预注册节点（新预算+新复核）使用中性文件名/目录、无 N071/N070 语义环境提示、多组重复与随机化/顺序平衡、逐字 prompt/模型/原始输出入固定提交，验证 N070 结果是否真实改变后继选择；通过自身复核后才另裁决正式回流。
