# N071 链接/状态文书勘误（显式，非新复核）

> **对象契约**：类型=显式文书勘误；初衷=按 2026-12-26 远端审计 FINDING-3 清理 N071 `RESULT.md` 中与最终 `INCONCLUSIVE` 裁定冲突的残留旧结论与旧状态文字；职责=逐项保留旧文、记录新文、事实依据与边界；边界=不修改 N071 固定预注册/原始 inputs/outputs/analysis/REVIEW，不改变工程/治理 `PARTIAL` 与科学/经验 `INCONCLUSIVE` 裁定，不构成第二轮复核（复核预算 1/1 已用尽）。

## 1. 依据

- 远端审计：`76918177c3a36286294592c9fd1fb3041b96425e:handoffs/20261226-n071-remote-state-audit-and-next-step.md#sha256:eb0bf6c1d6157851ba36c1b8423011a0fb0094aaed9b1bcd7907ba6c7947999d`，§5 FINDING-3（N071 RESULT 存在未完全消解的内部表述冲突）与 §7（不启动 N072、不做 N070/N071 正式回流、先建并独立审计中性执行环境；若清理应显式勘误保留旧/新文本与理由，不改变科学裁定、不声称新复核）。
- N071 既有固定记录：`910ce2a2202d26b3637fcf02868d2017540b2ef5:nodes/N071-second-round-result-consumption/REVIEW.md#sha256:fca5f7a002d62d9c3f8263ca40aae9f263b447abf6fa76269f81e4927e9dcebe`；`910ce2a2202d26b3637fcf02868d2017540b2ef5:nodes/N071-second-round-result-consumption/REVISION.md#sha256:e574a2ee4b45e8b4ab913f86ac9d7ff2c3badcf7752d53f4230a0445d7b35b92`。

## 2. 勘误项

### E1 §7 残留旧结论

- 旧文（保留于 git 历史与本记录）：`在受控对照中，仅加入 N070 结果节点/边的独立研究主体将选择从 E6b/I2 改为 R9_STRONG 语法/来源边界验证，并引用 BYPASS_FAKE64/BYPASS_LINK 反例；支持 N070 结果能改变后继研究判断（限 I1、固定输入、单对）。`
- 新文：`单对输出观察：WITH 输出引用 N070 结果节点中的 BYPASS_FAKE64/BYPASS_LINK/D9_FAKE/CLEAN 数值并选择 R9_STRONG 语法/来源边界验证，WITHOUT 输出选择 E6b/I2 复核路径；两臂选择/检验设计不同。但条件/路径名与 session gitStatus 泄露实验身份/期望，且仅一对、无重复/盲化/随机化，严格因果归因不成立。科学/经验裁定为 INCONCLUSIVE；不能称“N070 结果因果改变了后继研究判断”。尚未知：多模型/多对稳定性、严格无泄漏环境下的结果消费效应、I2 无前史表现与正式网络回流后的长期效果。`
- 理由：与同文件 §6 最终裁定 `INCONCLUSIVE`、REVIEW 与 REVISION 一致；只保留可核验的单对观察与限制，不把受污染单对写成因果支持。

### E2 §6 “复核是否覆盖……”旧状态

- 旧文（保留）：`复核是否覆盖前提、继承假设与出处链：待复核。`
- 新文：`复核是否覆盖前提、继承假设与出处链：已由 1/1 独立上下文 AI 复核（REVIEW.md）覆盖；复核指出路径/目录名与 session gitStatus 泄露、单对无重复使 H3 严格归因不足，并裁定工程/治理 PARTIAL、科学/经验 INCONCLUSIVE。`
- 理由：1/1 复核已发生并完成（见 REVIEW.md §3、§5、§8）；`待复核` 与 1/1 预算已用尽、复核已完成冲突。此处只做文书状态纠正，不新增复核轮次。

### E3 对象契约、§8 下一步与 §10 的复核后状态同步

- 旧文（保留）：对象契约边界写 `正式回流待 N071 复核后另裁决`；§8 写 `下一步出处：若复核 PASS/限域裁定，另立节点裁决 N070/N071 正式网络回流……不自动执行`；§10 写 `修订记录：无（预注册/旧记录未改）`。
- 新文：对象契约边界写 `N070/N071 正式回流继续暂缓（见 ERRATA）`；§8 写 `下一步出处：按 2026-12-26 远端审计 §7，不启动 N072 结果消费重做、不做 N070/N071 正式网络/PROJECT_MAP 回流；先建立并独立审计中性、隔离、可审计的实验执行环境，通过后另立新节点、新预注册与新复核预算；当前不自动执行。`；§10 写 `2026-12-26 显式文书勘误见 ERRATA.md（不改变裁定、不构成新复核；预注册/原始证据/旧记录不改）`。
- 理由：按已完成复核（PARTIAL/INCONCLUSIVE）与远端审计 §7 消除过时状态/下一步歧义；不改变任何原始证据、裁定或预算。

## 3. 保留与边界

- 本勘误只更新 `RESULT.md` 的上述残留文字并新增本 `ERRATA.md`；未改 `PREREGISTRATION.md`、`inputs/`、`outputs/`、`analysis.json`、`prepare_inputs.py`、`REVIEW.md`、`REVISION.md` 与 git 历史中的旧文本；原始旧 `RESULT.md` 保留于 git 历史。
- 维持：N071 工程/治理 `PARTIAL`；科学/经验 `INCONCLUSIVE`；复核轮次 1/1 已用尽；不追加复核；**N070/N071 正式网络/PROJECT_MAP 回流继续暂缓**；E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始。
- 复评触发：只有另立新节点、新预注册、新复核预算并按审计要求完成中性隔离/placebo/多组重复随机化验证后，才另行裁决 N070/N071 正式回流或结果消费因果主张。
