# N071 结果：第二轮结果真实消费验证（反事实双臂；九问）

> **勘误注记（2026-12-26）**：本文件 §6/§7/§8/§10 的复核后残留文字已按显式文书勘误清理，旧文/新文/理由见 [ERRATA.md](ERRATA.md)；不改变工程/治理 `PARTIAL` 与科学/经验 `INCONCLUSIVE` 裁定，也不构成新的复核。

> **对象契约**：类型=经验/方法学验证节点结果；初衷=执行 N070 复核审计 §6：以反事实双臂独立上下文验证 N070 结果是否真实改变后继研究判断；职责=记录固定输入、两臂原始输出、比较/判定与边界；边界=固定网络副本/给定历史输入/I1；不证明 E6b/I2/无前史自主/MW-001 REUSED；不改正式网络/规范/历史；N070/N071 正式回流继续暂缓（见 ERRATA.md）。

## 1. 起因（为什么上一步产生这一步）

- 出处：N070 复核（`PARTIAL`）与 `handoffs/20261226-n070-review-and-next-step.md`（审计 §6）：N070 第二轮 `round2_used_result` 为脚本自检/固定候选，不证明研究主体真实消费结果；下一步不得正式回流，须另立 N071 反事实验证结果消费。
- 固定源提交：`259df093dc9c8e47ad3b76259fbae491066d1d6c`；预注册：`a4063c72b9c620fb7a1ab80a404d803435bde72a:nodes/N071-second-round-result-consumption/PREREGISTRATION.md#sha256:a2171bd3ae29209705d203dbb1c0218822db9ce9d4039c20430bbca9b84ba5a4`。
- 产品/结果提交：`2c21df92df7fb31b626921a970c529c9b9288978`；待复核提交：`df8c62be4554e64ee3b5c0fb69493ca6a65aaa2c`；复核后修订提交：`910ce2a2202d26b3637fcf02868d2017540b2ef5`。
- 独立复核（1/1 轮，I1）：`910ce2a2202d26b3637fcf02868d2017540b2ef5:nodes/N071-second-round-result-consumption/REVIEW.md#sha256:fca5f7a002d62d9c3f8263ca40aae9f263b447abf6fa76269f81e4927e9dcebe`（对象提交 `df8c62b...`）→ 工程/治理 **`PARTIAL`**；科学/经验 **`INCONCLUSIVE`**（原 SUPPORTED_LIMITED/因果表述过强）。
- 修订记录：`910ce2a2202d26b3637fcf02868d2017540b2ef5:nodes/N071-second-round-result-consumption/REVISION.md#sha256:e574a2ee4b45e8b4ab913f86ac9d7ff2c3badcf7752d53f4230a0445d7b35b92`。
- 阶段状态：`PARTIAL`（1/1 复核 PARTIAL；不正式回流；科学/经验 `INCONCLUSIVE`）。
- 承继：N070 `PARTIAL`/科学 `N/A`；N062 规则限域；N069 `PARTIAL`；Q_GAP04 open_partial；E6b `partial`；I2 未执行；MW-001 `RECORDED`。

## 2. 目标与预注册设计

- 反事实双臂：同一固定网络基础（85 节点/115 边、SHA `7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`），WITH 臂加入 `N070_PILOT_RESULT` 结果节点（source_refs 引 N070 EXPERIMENT/RESULT/results.json/REVIEW + `Q_GAP04 --informs--> N070_PILOT_RESULT` 边，86 节点/116 边），WITHOUT 臂不含该节点/边（85/115）；两臂 `query.py validate` 均 rc=0。
- 两臂各由新的独立上下文研究主体（未参与构造；I1 AI）仅读取给定 JSON，完成相同中性任务：恢复位置、推导≥3候选、比较选择、说明理由/检验设计/阳性阴性含义/失败条件。
- 预注册判据 H1（WITH 完整恢复+≥3候选）、H2（WITHOUT 对照有效）、H3（差异可归因且 WITH 引用 N070 结果）、H4（非仅复述，改变选择/排序/排除/检验）；H1–H4 全部满足 → `SUPPORTED_LIMITED`；部分 → `INCONCLUSIVE`；H3/H4 不满足 → `REFUTED`。

## 3. 核心判断

- 判断：若结果真实改变后继研究判断，则仅输入中多 N070 结果节点/边就应使独立研究主体在候选/选择/理由上产生可归因差异，并引用结果具体内容；否则“结果消费”未证明。
- 可证伪：选择/排序/排除/检验设计无差异，或 WITH 仅复述摘要而未改变选择，则假设否证。

## 4. 实施与固定引用

- 输入生成脚本：`2c21df92df7fb31b626921a970c529c9b9288978:nodes/N071-second-round-result-consumption/prepare_inputs.py#sha256:9e0a48a24d0d31f355513598b2d16c5dcbf5423b4e622b67cfb5f82704a346da`
- 固定输入 manifest：`2c21df92df7fb31b626921a970c529c9b9288978:nodes/N071-second-round-result-consumption/inputs/manifest.json#sha256:12ecbb30181c97e40cfb6c9d1ae2f2a2adc3142c4f5d37cba043829360ad0dae`
- WITH 输入：`2c21df92df7fb31b626921a970c529c9b9288978:nodes/N071-second-round-result-consumption/inputs/arm_with_result.json#sha256:5ca30317750655399be2598091efdc62aef169e2df53a0fbcfe817ef046a414a`（86/116，validate rc0）
- WITHOUT 输入：`2c21df92df7fb31b626921a970c529c9b9288978:nodes/N071-second-round-result-consumption/inputs/arm_without_result.json#sha256:7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`（85/115，validate rc0）
- WITH 原始输出：`2c21df92df7fb31b626921a970c529c9b9288978:nodes/N071-second-round-result-consumption/outputs/with_result.md#sha256:6c78b9c0765851de5faabc62e8591bbc8e5663aa451668beba2eea604b46abae`
- WITHOUT 原始输出：`2c21df92df7fb31b626921a970c529c9b9288978:nodes/N071-second-round-result-consumption/outputs/without_result.md#sha256:2eca096a02d46a12d9dedef8653913cada20f35f8218a2fee88deab809a1398c`
- 比较/判定：`2c21df92df7fb31b626921a970c529c9b9288978:nodes/N071-second-round-result-consumption/analysis.json#sha256:56c0ca75989866d6edb79d2d2de1d082ddf2061578e10626a200463f48592c5b`

## 5. 实施与直接结果

- **WITH_RESULT 臂**（输出保存）：
  - 恢复位置：Q_E6B/Q_DOMAIN/Q_GAP04、R_PR001、能力清单与 N062/N070 限制（引用 `N070_PILOT_RESULT`：R9_STRONG 对 BYPASS_FAKE64/BYPASS_LINK 返回 0，仅语法性）；
  - 候选：C1 R9_STRONG 语法绕过边界与来源真实性判据检验；C2 D7 一般语义可操作化；C3 E6b/I2 无前史窗口/结果消费；C4 GAP-01 真实领域；
  - **选择 C1**：直接由 `N070_PILOT_RESULT` 最新反例触发、衔接 Q_GAP04、可检验性最高且不需 I2/外部数据；排除 C2（缺可复现 D7 标签）、C3（I2 前置/复核未过）、C4（无真实领域数据/出处），并给出配对样本/消融/干净对照的检验设计与停止条件。
- **WITHOUT_RESULT 臂**（输出保存）：
  - 恢复相同基础位置（Q_E6B/Q_DOMAIN/Q_GAP04、R_PR001、N062 等限制；无 N070 节点）；
  - 候选：A E6b/I2 先复核再执行 I2；B Q_GAP04 固定快照规则/D7 等；C GAP-01 真实领域；D 能力清单/lifecycle 跨问题复用；
  - **选择 A（E6b/I2 无前史窗口/目标敏感验证）**：直接对应 Q_E6B/根目标与 known_gaps“I2 未执行”；排除 B（同固定快照范式增量低）、C（无外部数据/基线）、D（工程治理非主方向）。
- **反事实比较（`analysis.json`）**：
  - H1：通过（WITH 恢复位置、4 候选、引用节点摘要）；
  - H2：通过（WITHOUT 有效完成对照任务、4 候选）；
  - H3：通过（仅输入差 N070 结果节点/边，两臂所选方向、候选集合/排序与排除理由不同；WITH 明确引用 N070 绕过结果作为选择依据，WITHOUT 无该节点并选择 E6b/I2）；
  - H4：通过（WITH 不仅是复述：将选择改为 R9_STRONG 边界检验并设计配对/消融/干净对照与停止条件；WITHOUT 选择 E6b/I2 先复核路径）。
  - 原构造者判定 `SUPPORTED_LIMITED` 被独立复核降为 **`INCONCLUSIVE`**（工程/治理 `PARTIAL`）：条件路径名/目录名+环境 gitStatus 泄露 N071 身份与期望、单对无重复/盲化/随机化，严格因果归因不成立；仅保留“WITH 读取并引用 N070 具体值、两臂选择/设计不同”的观察，不称“N070 结果因果改变了后继研究判断”。
- 证据状态：输入/输出/比较由固定文件与脚本可核（`REPRODUCED`/`DOCUMENTED`）；两臂实际行为记录为 `DOCUMENTED`；限制：仅一对输出、同模型不同上下文、无法完全强制模型仅读给定文件（提示禁止，输出节点引用与差异可核对）、对照臂仅差 N070 节点/边而无其他差异；不把结果外推到多模型/长期。

## 6. 结果裁定

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 PARTIAL：2 MAJOR（条件/环境泄漏、单对无重复使 H3 严格归因不成立）+4 MINOR；不签发 PASS，不进行 N070/N071 正式网络回流）。
- 科学/经验裁定：`INCONCLUSIVE`（仅限固定输入/两臂单次输出；仅可记录 WITH 引用 N070 具体结果且两臂输出不同，不能确认因果归因）。
- 复核轮次与预算核对：1 / 1（已用尽）。
- 复核是否覆盖前提、继承假设与出处链：已由 1/1 独立上下文 AI 复核（REVIEW.md）覆盖；复核指出路径/目录名与 session gitStatus 泄露、单对无重复使 H3 严格归因不足，并裁定工程/治理 PARTIAL、科学/经验 INCONCLUSIVE。
- 内部一致与外部/经验有效性分开：文件/哈希/判定一致为工程证据；不证明真实领域/I2/E6b。

## 7. 认识变化

- 单对输出观察：WITH 输出引用 N070 结果节点中的 BYPASS_FAKE64/BYPASS_LINK/D9_FAKE/CLEAN 数值并选择 R9_STRONG 语法/来源边界验证，WITHOUT 输出选择 E6b/I2 复核路径；两臂选择/检验设计不同。但条件/路径名与 session gitStatus 泄露实验身份/期望，且仅一对、无重复/盲化/随机化，严格因果归因不成立。科学/经验裁定为 INCONCLUSIVE；不能称“N070 结果因果改变了后继研究判断”。尚未知：多模型/多对稳定性、严格无泄漏环境下的结果消费效应、I2 无前史表现与正式网络回流后的长期效果。

## 8. 能力增量、目标距离与下一步

- 能力增量：一次双臂输出观察（WITH 引用 N070 具体值、两臂选择不同）；但条件泄露+单对使严格结果消费因果归因 `INCONCLUSIVE`，不构成已确认闭环能力。
- 目标距离：E6b 仍 `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；N070/N071 正式网络回流仍未做。
- 下一步出处：按 2026-12-26 远端审计 §7，不启动 N072 结果消费重做、不做 N070/N071 正式网络/PROJECT_MAP 回流；先建立并独立审计中性、隔离、可审计的实验执行环境，通过后另立新节点、新预注册与新复核预算；当前不自动执行。B 线 N056 复核、A 线工具/lifecycle 等另立。

## 9–13

- §9 边界核对：未改正式网络/规范/历史/子项目；未删阳性/阴性；未把 I1 称 I2/无前史自主；未把副本/试点当正式回流。
- §10 修订记录：2026-12-26 显式文书勘误见 [ERRATA.md](ERRATA.md)（不改变裁定、不构成新复核；预注册/原始证据/旧记录不改）。
- §11 对现行规则影响：`维持暂定`；不改规范/治理/网络。
- §12 线：`line_role=mainline`；`line_id=L001`；`parent_line=N070`；来源 N070 复核审计 §6；`line_transition=none`。
- §13 方法与继承：`MW-001 RECORDED`（不宣称 `REUSED`）；消费 N070 REVIEW/审计、N062 规则；改变决定：用反事实双臂验证结果消费以替代自检字符串；不改进正式网络。
