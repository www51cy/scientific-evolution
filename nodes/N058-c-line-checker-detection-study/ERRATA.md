# N058 勘误（按 2026-12-26 N058 远端审计 §3.3；由 N059 记录）

> **对象契约**：类型=勘误/口径说明；初衷=记录 N058 远端审计 §3.3 指出的预注册/输出路径与指标口径问题，避免误读；职责=逐项记录事实、解释与保留原产物；边界=不改 N058 固定预注册/脚本/`results.json`/EXPERIMENT/RESULT/REVIEW/REVISION 旧版本；不改变 N058 工程/治理 `PARTIAL`、科学/经验 `REFUTED` 裁定；不启动下一轮研究。

## 1. 输出路径与预注册描述不一致（审计 §3.3-5）

- 事实：N058 预注册 §3 称“只读写 `/tmp` 下的临时 git worktree 与结果文件”；实际脚本 `run_detection_study.py` 将临时 worktree 建在 `/tmp`（`tempfile.mkdtemp(prefix="n058-")`），而机器结果 `OUT = Path(__file__).resolve().parent / "results.json"` 写入 `nodes/N058-c-line-checker-detection-study/results.json`（并作为节点产物提交）。
- 澄清：临时 worktree 与注入变异只在 `/tmp`，结束后移除；最终结果文件按项目惯例写入节点目录并固定 SHA-256（`b2c851e00fd0350134be59523d099274d7043f26:nodes/N058-c-line-checker-detection-study/results.json#sha256:ed9337bf80eac668b38ba7d108d77a412ed221f89c45bd0c84424cb37a390483`）；预注册 §3 的“只读写 /tmp”措辞应理解为“临时工作数据仅在 `/tmp`，最终结果写回节点目录”。旧预注册文本保留不改（git 历史与 `PREREGISTRATION_REVISION.md` 保留）。
- 依据：远端审计 `b2c851e00fd0350134be59523d099274d7043f26:handoffs/20261226-n058-audit-and-next-step.md#sha256:af08372fe7263172580ac9f041a0f0e190fdcb2e8ce35f8acbfdb191bb9e9cea` §3.3/§7.1。

## 2. `extended_detected` 指标口径（审计 §3.3-2）

- 事实：`results.json` 的 `summary.extended_detected` = `baseline.detected OR 任一候选规则 count>0`；S0 上 R6 对 CLEAN/D1–D9 恒报 1，故该列表含 CLEAN/D7/D8 等。
- 澄清：它只表示“至少一个检查器/候选规则产生报错”，**不是**“对应缺陷被特异检出”或整体检测成功；逐规则/逐缺陷判断以 `cases[].baseline` 与 `cases[].rules` 及预注册假设为准（`EXPERIMENT.md` §5 已说明；`results.json` 保留原样未覆写；后续版本可改名为 `any_rule_signal`）。N058 的结论（H1/H3 否证、H2 局部支持、复合假设 REFUTED）不依赖该字段名。

## 3. 规则范围与复现边界（审计 §3.3-1/3/4/6）

- R6 候选行筛选额外要求单行含 `BASELINE.md`，S0 旧链报 `chain line not found` 而非缺 token；S0 干净与 D6 注入均报错，不可区分；S1–S3 干净通过但未在 S1–S3 注入 D6。
- R8 仅匹配 `7–39 hex:path#sha256:64hex`；N015 D8 变异截断的是 `BASELINE.md`（S0 第8行）独立固定 commit 行，不匹配；该失败是规则覆盖不足，不外推“所有短哈希不可检出”。
- R9 仅检查 README `## 上游来源` 标题存在性，不验证来源内容完整/准确/可核验；结论限标题存在性、固定 4 快照。
- 仅 S0 做 D1–D9 单一注入；未测大样本误报率/运行成本/其他仓库；不外推其他历史版本或项目。

## 4. 保留

- N058 固定文件（`PREREGISTRATION.md`、`PREREGISTRATION_REVISION.md`、`EXPERIMENT.md`、`RESULT.md`、`REVIEW.md`、`REVISION.md`、`run_detection_study.py`、`results.json`）未在本勘误中修改；旧版本/复核保留。N058 工程/治理 `PARTIAL`、科学/经验 `REFUTED`（H2 局部支持保留）、GAP-04 未关闭、候选规则未采纳、未改 `tools/check_docs.py`/BASELINE。
