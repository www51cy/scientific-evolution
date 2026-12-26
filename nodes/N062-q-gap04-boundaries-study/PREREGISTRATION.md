# N062 预注册：Q_GAP04 第三轮 C 线受控研究——R7 一致性、R9 强内容、R6 token 解析与子模块边界（给定条件下）

> **对象契约**：类型=经验研究节点（C 线第三轮：给定条件下）；初衷=执行 2026-12-26 N061 远端审计 §6.2：围绕 Q_GAP04 检验尚未解决的机制边界（D7 语义变异、R9_CONTENT 误报/来源内容真实性、R6 token 解析歧义、子模块目录扫描边界），扩大快照/注入样本；职责=固定问题/规则/预测/可执行干预/失败条件/结果与回流；边界=无外部领域数据、非真实领域；不改 `tools/check_docs.py`/BASELINE/规范/历史/网络/旧节点；不采纳规则、不关闭 GAP-04、不执行 B 线/I2、不做跨仓库结论（仅固定 8 快照）。

## 1. 起因与固定出处

- 直接出处（远端审计归档）：`069fa74cca185dd056b6262cbdf67b7a3b0590a8:handoffs/20261226-n061-audit-and-next-step.md#sha256:cfcba2b7429df094e1ba51f6ed195fa9cdeff41535167a05665aa976b92f004a` §6.2：“C 线下一轮优先研究尚未解决的机制边界：D7 语义变异；R9_CONTENT 的误报与来源内容真实性；R6 token 解析歧义；子模块目录扫描边界；扩大快照/注入样本并考虑跨仓库适用性。规则采纳须另行预注册、明确失败条件并独立复核，不得直接修改 checker/BASELINE 后宣称缺口关闭。”
- 固定源提交：`069fa74cca185dd056b6262cbdf67b7a3b0590a8`（N062 预注册前 main HEAD）。
- 固定引用（均在 `069fa74cca185dd056b6262cbdf67b7a3b0590a8`）：
  - Q_GAP04 所在网络：`069fa74cca185dd056b6262cbdf67b7a3b0590a8:science/network/network.json#sha256:a4f0d5193529dd5363207c64e57ef2c759b151461242d53e2f7f809da9c6ae38`。
  - N060：RESULT `069fa74cca185dd056b6262cbdf67b7a3b0590a8:nodes/N060-q-gap04-checker-rules-study/RESULT.md#sha256:adc2072353b17afb11183e3d7c0c35a013dd8f81324bf3056960910c116fefa5`；REVIEW `069fa74cca185dd056b6262cbdf67b7a3b0590a8:nodes/N060-q-gap04-checker-rules-study/REVIEW.md#sha256:ea731e60ec38bbaecda526ca69d723da37971d55e5c35ecb43f9c78b9564de97`；REVISION `069fa74cca185dd056b6262cbdf67b7a3b0590a8:nodes/N060-q-gap04-checker-rules-study/REVISION.md#sha256:1a8d115c40382fa95faf9df02f9be51fed4f4f7dd9a6991140692800a4862934`。
  - N061：RESULT `069fa74cca185dd056b6262cbdf67b7a3b0590a8:nodes/N061-n060-network-flowback/RESULT.md#sha256:c6ea27b1ee29bfdcfcccb72d7091a23c8a8b3e378e0693376ac9b9d3de97808d`；REVIEW `069fa74cca185dd056b6262cbdf67b7a3b0590a8:nodes/N061-n060-network-flowback/REVIEW.md#sha256:2338ce62cbe4a342f79d5e0fa87ded972377b2005ec27919956eb253990542a9`。
  - 原检查器：`069fa74cca185dd056b6262cbdf67b7a3b0590a8:tools/check_docs.py#sha256:8b49f157619109a090621bf26f48581571fbbae93e7e9e44a5b63e050e1952ed`。
- 继承事实：N060 工程/治理 `PARTIAL`、科学 `SUPPORTED_LIMITED`（固定 6 快照/11 注入/候选规则；R9_HEAD 不能检出 D9_CONTENT；D7 未检出）；N061 `PARTIAL`（网络回流完成，N060/Q_GAP04 入网）；GAP-04 开放、规则未采纳；E6b `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；MW-001 `RECORDED`；GAP-01 未开始。

### 1.1 固定快照（扩展为 8 个）

- `S0 = 9fa5214f9853cc477bcca5b4b726339bc42b168e`（N015 快照）
- `S1 = 6cc060cd0ec0fb8da8c6558c6b772610971d3273`
- `S2 = 76096c1b08003c6023470e047267de593b94e7ef`
- `S3 = 27f868b4b37f048898093d37e8e0c27e9cf4b5f3`
- `S4 = b2c851e00fd0350134be59523d099274d7043f26`
- `S5 = 4c45b3488823b377af15c5dd7883af854f50666d`
- `S6 = 7197361310c0c6e6574cab089c80633affedef70`
- `S7 = ea083ac3bdabeb42fb645bb9f39dea1add2a202f`

## 2. 研究问题、规则与可区分预测

**研究问题**：在扩展 8 快照/16 注入上，(a) 基于 token 解析的 R6_PARSE 是否消除 R6 字面歧义并检出 D6/顺序错乱；(b) R7_CLAIM 能否以“README 全 PASS 声明 vs CURRENT 状态表 PARTIAL/FAIL/INCONCLUSIVE”的窄矛盾检出 D7_ORIG/D7_CLAIM（仅此模式，不宣称解决一般语义 D7）；(c) R9_STRONG 是否比 R9_CONTENT 更能识别占位/伪造内容并避免弱标记漏检；(d) 子模块目录跳过是否避免子模块内伪缺陷被误报；(e) 干净 8 快照上全部候选规则是否零误报？

**候选规则（预注册固定）**：

- **R6_PARSE**：从 `AGENTS.md` 取含 `→` 的候选行；以反引号 token 解析（正则 `` `([^`]+)` `` 捕获，按出现顺序）；要求核心 token 顺序：`README.md`、`CHARTER.md`、`DEFINITION.md`、`GOVERNANCE.md`、`STRUCTURE.md`、`AGENTS.md`、`templates/NODE.md`、`CURRENT.md`、`HANDOFF.md`；若任一可选 token（`PROJECT_MAP.md`、`science/README.md`、`BASELINE.md`）出现，则三者相对顺序必须为 PROJECT_MAP < science/README < BASELINE；缺失核心或可选乱序 → 报错。
- **R7_CLAIM**：若 `README.md` 存在行匹配 `(?:均[^\n]{0,30}PASS|裁定为\s*PASS)`，且 `CURRENT.md` 的节点行（`^\|\s*N\d{3}\b`）中存在 `PARTIAL`/`FAIL`/`INCONCLUSIVE` 任一 → 报错 `all-PASS claim contradicted by non-PASS status row`。
- **R8_LINE / R8_REF**：沿用 N060 定义（独立 `- 固定提交：\`<hex>\`` 行 7–39 位报错；`7-39 hex:path#sha256:64` 报错）。
- **R9_HEAD**：`README.md` 含 `^##\s*上游来源`。
- **R9_CONTENT**：N060 弱内容规则（正文 ≥50 非空白且含 `SHA-256`/`](`/`http`/`/root/` 任一标记）。
- **R9_STRONG**：正文 ≥50 非空白且含 64 位十六进制 SHA-256 或 Markdown 链接 `](`。
- **扫描边界**：R8_REF/R8_LINE/R9_* 仅扫描主树 Markdown，跳过 `.git` 与 `qlib`/`nautilus_trader`/`scientific_evolution_pilot`。

**可区分预测**：

| 编号 | 预测 | 证伪/失败条件 |
|---|---|---|
| H1（R6_PARSE） | 干净 S0–S7 均 0 报错；S0/S4 注入 D6（删 ` → \`CURRENT.md\` → \`HANDOFF.md\``）报错；S4 注入 R6_ORDER（交换 PROJECT_MAP 与 science/README 顺序）报错 | 任一干净快照报错，或注入未报错 → H1 失败 |
| H2（R7_CLAIM） | 干净 S0–S7 均 0；S0 注入 D7_ORIG（N015 原句替换为“以下节点已完成复核并裁定为 PASS…”）报错；S0/S4 注入 D7_CLAIM（追加“以下节点均已完成复核并裁定为 PASS…”行）报错 | 任一干净快照报错，或注入未报错 → H2 失败/受限 |
| H3（R8_LINE/REF） | 干净 S0–S7 0；S0/S4 注入 D8_LINE、D8_REF 各报错 | 任一干净快照报错或注入未报错 → H3 失败 |
| H4（R9 三形态） | 干净 S0–S7 HEAD/CONTENT/STRONG 均 0；S0/S4 注入 D9_HEAD 三者均报错；D9_CONTENT（占位正文）R9_HEAD 通过、CONTENT 与 STRONG 报错；D9_FAKE（>50 字含 `SHA-256` 字样但无 64hex/链接）R9_CONTENT 通过（弱规则漏检）、R9_STRONG 报错 | 任一干净快照报错或任一注入偏离预测 → H4 失败/受限（记录弱规则漏检实证） |
| H5（子模块边界） | S4 worktree 内创建 `qlib/injected.md` 含伪截断引用；固定跳过规则 R8_REF=0；不跳过扫描对照=1 | 固定跳过仍报错或对照未报错 → H5 失败 |
| H6（干净基线） | S0–S7 快照自身 `tools/check_docs.py` 均 exit 0 | 任一快照自身检查器失败 → 仅记录基线状态，不记为规则误报 |

## 3. 可执行干预与程序

- 新脚本 `nodes/N062-q-gap04-boundaries-study/run_boundaries_study.py`（原型；不改 `tools/check_docs.py`/BASELINE）；临时 worktree 在 `/tmp`，最终 `results.json` 写入本节点目录。
- 干净对照：8 快照各独立 worktree，运行快照自身 `tools/check_docs.py`（基线）与 7 条候选规则。
- 注入（每例独立 worktree）：S0/S4 各 D6、D7_CLAIM、D8_LINE、D8_REF、D9_HEAD、D9_CONTENT、D9_FAKE（14 注）；S0 另 D7_ORIG（1）；S4 另 R6_ORDER（1）；共 16 注入。另 S4 做子模块边界对照（`qlib/injected.md`，不计 16 注）。
- `results.json` 记录快照/注入/规则计数/摘要；阴性/失败/不确定全部保留；预注册先于实施，不事后改规则；不修改 checker/基线。

## 4. 判据、预算与边界

- 成功标准：预注册先于实施；规则/预测/程序固定；实跑产生 `results.json`；逐假设裁定；结果回流 CURRENT/PROJECT_MAP GAP-04 与下一轮判断（不采纳规则、不关闭 GAP-04、不改 checker/基线）；1 轮独立上下文 AI 复核 PASS（I1）。
- 判读：H1–H6 全部按预测 → 科学/经验 `SUPPORTED_LIMITED`（仅限 8 固定快照/16 注入/候选原型规则；R7 仅窄声明矛盾、R9_STRONG 仍启发式不验证真实性；D7 一般语义仍未解决；不证明 E6b/I2/自主闭环）；部分失败 → `INCONCLUSIVE` 逐项记录；关键否证 → 如实 `REFUTED`/受限并保留阴性。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：不改 `tools/check_docs.py`/BASELINE/规范/历史节点/网络/旧节点/子项目；不编造数据/结果；不采纳规则、不关闭 GAP-04；不把内部规则研究写成真实领域科学、E6b/I2、自主连续闭环；不删阴性/失败；不静默改预注册。
- 修订规则：可修订须记录旧/新、事实依据、前后可比与显式裁定。

## 5. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N060/N061 固定结果/复核/审计 §6.2、N015 注入语义、Q_GAP04/GAP-04。
- 改变的决定：按审计优先研究未解决机制边界并扩样本，替代重复 N060 实验；不直接改 checker/基线。
- 失败拒绝条件：若规则无固定定义、无干净对照/失败条件、结果不回流、或把原型/局部支持写成采纳/一般语义解决/科学能力/E6b，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N061；来源：2026-12-26 N061 远端审计 §6.2 + Q_GAP04；`line_transition`：`none`。
