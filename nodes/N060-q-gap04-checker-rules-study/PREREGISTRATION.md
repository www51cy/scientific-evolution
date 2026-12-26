# N060 预注册：Q_GAP04 下一轮 C 线受控研究——版本感知/规则形态/内容有效性扩展评估（给定条件下）

> **对象契约**：类型=经验研究节点（C 线第二轮：给定条件下）；初衷=执行 2026-12-26 N059 复核审计 §下一步 2 与 N058 结果引出的 Q_GAP04：在扩展固定快照/注入/干净对照上检验 R9 标题存在 vs 来源内容有效性、D8 独立固定 commit 行 vs hash-ref 形态、R6 版本感知规则与 D7 语义状态；职责=固定问题/规则/预测/可执行干预/失败条件/结果与回流；边界=无外部领域数据、非真实领域；不改 `tools/check_docs.py`/BASELINE/规范/历史/网络/旧节点；不关闭 GAP-04、不采纳规则、不执行 B 线/I2。

## 1. 起因与固定出处

- 直接出处（远端审计归档）：`4c45b3488823b377af15c5dd7883af854f50666d:handoffs/20261226-n059-review-audit-and-next-step.md#sha256:9ec67799a641d942000504bc501f11d8081ab53067f124dad070cbd83776f201` §下一步 2：“C 线下一步应从 Q_GAP04 另立新研究节点和预注册，检验 R9 标题存在与来源内容有效性、D8 独立固定 commit 行与 hash-ref 形态、R6 版本感知、D7 语义，并扩展快照/注入/干净对照；不得事后修改规则或直接关闭 GAP-04。”
- 固定源提交：`4c45b3488823b377af15c5dd7883af854f50666d`（N060 预注册前 main HEAD）。
- 固定引用（均在 `4c45b3488823b377af15c5dd7883af854f50666d`）：
  - Q_GAP04 所在网络：`4c45b3488823b377af15c5dd7883af854f50666d:science/network/network.json#sha256:d745687bed3c295e9a3557e8a9a5cdfebb36b1a3f4ca1653b0a9da0c1bcd50a6`（N058/Q_GAP04 节点与 `N015 --informs--> N058 --informs--> Q_GAP04`）。
  - N058 结果/报告/复核：RESULT `4c45b3488823b377af15c5dd7883af854f50666d:nodes/N058-c-line-checker-detection-study/RESULT.md#sha256:1982deb793a43e37cb8c9cb05152cd20d8cd70634c8b52f03dfa98b03b0063f8`；EXPERIMENT `4c45b3488823b377af15c5dd7883af854f50666d:nodes/N058-c-line-checker-detection-study/EXPERIMENT.md#sha256:d8f211c780edadd3b5d1ad4f003e8051e1d063e7be7ae05d58b1b714996239b5`；REVIEW `4c45b3488823b377af15c5dd7883af854f50666d:nodes/N058-c-line-checker-detection-study/REVIEW.md#sha256:2667304141ea5f6c8c4850261f745336a526d578ee866bf2e251d45f6ebf8aa1`。
  - N059 复核/结果：REVIEW `4c45b3488823b377af15c5dd7883af854f50666d:nodes/N059-n058-network-flowback-and-errata/REVIEW.md#sha256:43700ab1641704f138aebae0a7c9272bb90b823623697ab91a9906bdf8efc774`；RESULT `4c45b3488823b377af15c5dd7883af854f50666d:nodes/N059-n058-network-flowback-and-errata/RESULT.md#sha256:725126ea1db42478f12b142ad9b58fbf84cbbce381e3240a4b88fe6ae45d681e`。
  - N015 实验/注入脚本：EXPERIMENT `4c45b3488823b377af15c5dd7883af854f50666d:nodes/N015-first-empirical-cycle/EXPERIMENT.md#sha256:8bb8d8a5d24bed953bf1f27ae31b09ebeb68f43186de8b2f8f4fe7fd6a07ae0b`；`run_fault_injection.py` `4c45b3488823b377af15c5dd7883af854f50666d:nodes/N015-first-empirical-cycle/run_fault_injection.py#sha256:f2cda692c5299f56d3723c1950dd4178566608a4804c6353c44a66c2674be21b`。
  - 原检查器/入口：`4c45b3488823b377af15c5dd7883af854f50666d:tools/check_docs.py#sha256:8b49f157619109a090621bf26f48581571fbbae93e7e9e44a5b63e050e1952ed`；CURRENT `4c45b3488823b377af15c5dd7883af854f50666d:CURRENT.md#sha256:b2e27402ffb1270422f00c4202745b1ebeb02b24d7372459b320cd03dec7243b`；PROJECT_MAP `4c45b3488823b377af15c5dd7883af854f50666d:PROJECT_MAP.md#sha256:da8379bd94e81bf56f1d1cff6927de22f617772ac368cef8ce2bb3aed139cdad`。
- 继承事实：N058 工程/治理 `PARTIAL`、科学 `REFUTED`（H2 R9 标题存在性局部支持；H1/H3 否证；D7 未解决）；N059 `PARTIAL`（1/1 复核 PARTIAL，修订未再复核）；GAP-04 开放；E6b `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；MW-001 `RECORDED`；GAP-01 未开始；工具清单/lifecycle/分支归属仍缺。

### 1.1 固定快照（扩展为 6 个）

- `S0 = 9fa5214f9853cc477bcca5b4b726339bc42b168e`（N015 快照；旧阅读顺序链不含 PROJECT_MAP/science/README/BASELINE）；
- `S1 = 6cc060cd0ec0fb8da8c6558c6b772610971d3273`（N055 审计归档）；
- `S2 = 76096c1b08003c6023470e047267de593b94e7ef`（N056 收尾）；
- `S3 = 27f868b4b37f048898093d37e8e0c27e9cf4b5f3`（N058 固定源）；
- `S4 = b2c851e00fd0350134be59523d099274d7043f26`（N058 收尾）；
- `S5 = 4c45b3488823b377af15c5dd7883af854f50666d`（N060 固定源/当前 HEAD）。

## 2. 研究问题、规则与可区分预测

**研究问题**：在 6 个扩展固定快照与固定注入下，NU（版本感知 R6）、独立固定 commit 行/哈希引用两形态 R8、标题存在/内容有效性两形态 R9 能否检出对应注入且在干净快照零误报？D7 语义措辞是否仍无法由这些规则检出？

**候选规则（预注册固定；不事后调参）**：

- **R6_VERSION（核心链+可选 token 版本感知）**：读取 `AGENTS.md` 含 `→` 且含 `README.md` 的阅读顺序行；要求核心 token 按顺序出现：`README.md`、`CHARTER.md`、`DEFINITION.md`、`GOVERNANCE.md`、`STRUCTURE.md`、`AGENTS.md`、`templates/NODE.md`、`CURRENT.md`、`HANDOFF.md`；若行中含 `PROJECT_MAP.md`/`science/README.md`/`BASELINE.md` 任一，则三者按该顺序出现（可选，不要求存在）。缺核心或可选出现但顺序错 → 报错。
- **R8_LINE（独立固定 commit 行）**：对所有 Markdown 行匹配 `^\s*-\s*固定提交[：:]\s*\`?([0-9a-f]{7,64})\`?\s*$`；若捕获长度为 7–39 报错 `truncated standalone fixed commit`（长度 40 通过；其他不匹配不判）。
- **R8_REF（哈希引用形态）**：匹配 `(?<![0-9a-fA-F])([0-9a-f]{7,39}):([^\s#\`()\[\]]+)#sha256:([0-9a-f]{64})`；命中报错 `truncated commit in evidence ref`。
- **R9_HEAD（标题存在）**：`README.md` 含 `^##\s*上游来源`；否则报错。
- **R9_CONTENT（来源内容有效性最小规则）**：取 `## 上游来源` 到下一 `## ` 之间正文；要求去空白后长度 ≥ 50 且正文包含至少一个来源标记（`SHA-256`、Markdown 链接 `](`、`http`、或 `/root/` 路径）；否则报错 `upstream source content missing/insufficient`。
- **D7**：不实现新规则；只检验 R6_VERSION/R8_LINE/R8_REF/R9_HEAD/R9_CONTENT 对 D7 注入（S0）是否特异命中（预测不命中）。

**可区分预测**：

| 编号 | 预测 | 证伪/失败条件 |
|---|---|---|
| H1（R6_VERSION） | 干净 S0–S5 六快照均 0 报错；在 S0 与 S4 分别注入 D6（删除 ` → \`CURRENT.md\` → \`HANDOFF.md\``）后报错 | 任一干净快照报错，或 S0/S4 注入未报错 → H1 失败 |
| H2（R8_LINE） | 干净 S0–S5 0 报错；在 S0 与 S4 注入 D8_LINE（把首个 `- 固定提交：\`<40hex>\`` 截为 7 位）后报错 | 任一干净快照报错，或 S0/S4 未报错 → H2 失败 |
| H3（R8_REF） | 干净 S0–S5 0 报错；在 S0 与 S4 注入 D8_REF（把 BASELINE 中首个完整 `commit:path#sha256:` 引用的 commit 截为 7 位）后报错 | 任一干净快照报错，或 S0/S4 未报错 → H3 失败 |
| H4（R9_HEAD vs R9_CONTENT） | 干净 S0–S5 R9_HEAD 与 R9_CONTENT 均 0 报错；S0/S4 注入 D9_HEAD（删 `## 上游来源` 段）后两者均报错；S0/S4 注入 D9_CONTENT（保留标题、正文替换为占位 `（无来源内容）`）后 R9_CONTENT 报错而 R9_HEAD 通过 | 任一干净快照报错，或注入未按预测（尤其 D9_CONTENT 下 R9_HEAD 失败/两者均通过）→ H4 失败/受限 |
| H5（D7） | S0 上 D7 注入后 5 条候选规则均无特异命中（R6_VERSION 干净 S0 为 0，故若 D7 注入仍 0 → 未检出；若命中需与干净对照区分） | 若某规则在 D7 注入产生干净对照不存在的报错 → 记录为意外检出并评估特异性 |
| H6（基线对照） | S0–S5 快照自身 `tools/check_docs.py` 均 exit 0（若历史快照自身检查器失败则如实记录，不记为规则误报） | 任一快照自身检查器失败仅记录基线状态 |

## 3. 可执行干预与程序

- 新脚本 `nodes/N060-q-gap04-checker-rules-study/run_q_gap04_study.py`（原型；不改 `tools/check_docs.py`/BASELINE）；只在 `/tmp` 建临时 git worktree，最终 `results.json` 写入本节点目录。
- 干净对照：对 S0–S5 各建独立 worktree，运行快照自身 `tools/check_docs.py` 与 5 条候选规则。
- 注入（每个独立 worktree，单一变异）：S0 与 S4 各做 D6、D8_LINE、D8_REF、D9_HEAD、D9_CONTENT（10 例）；S0 另做 D7（N015 同语义；1 例）；记录每例 baseline 检出与各规则命中数/错误摘要。
- 结果保存 `results.json`（固定快照/注入/退出码/各规则计数/摘要）；失败/阴性/不确定全部保留。
- 预注册先于实施；不事后修改规则；若发现规则设计缺陷，只能作为下一轮预注册或记录为否证/受限，不在本节点调参。

## 4. 判据、预算与边界

- 成功标准：预注册先于实施；预测/规则/程序固定；实际运行产生 `results.json`；逐假设裁定；结果回流 CURRENT/PROJECT_MAP GAP-04 与下一轮判断（推荐/否证/受限，不直接关闭 GAP-04、不采纳规则、不改 checker）；1 轮独立上下文 AI 复核 PASS（I1）。
- 判读：H1–H4 全部按预测且 H5/H6 记录 → 科学/经验 `SUPPORTED_LIMITED`（仅限 6 快照/固定注入/候选原型规则；非真实领域/不证明 E6b/I2/科学能力）；部分失败 → `INCONCLUSIVE`并逐项记录；关键预测被否证 → 如实 `REFUTED`/受限并保留阴性。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：不改 `tools/check_docs.py`/BASELINE/规范/历史节点/网络/旧节点/子项目；不编造数据/结果；不关闭 GAP-04、不采纳规则；不把内部规则研究写成真实领域科学、E6b/I2、自主连续闭环；不删阴性/失败；不静默改预注册。
- 修订规则：可修订须记录旧/新、事实依据、前后可比与显式裁定。

## 5. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N058 EXPERIMENT/RESULT/REVIEW、N059 复核审计 §下一步 2、N015 注入语义、GAP-04/Q_GAP04。
- 改变的决定：按 Q_GAP04 从 N058 阴性/局部结果推进第二轮受控研究（扩展快照/形态/内容有效性），不重复原实验，不直接改 checker/基线。
- 失败拒绝条件：若规则无固定定义、无干净对照/失败条件、结果不回流、或把原型/局部支持写成采纳/科学能力/E6b，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N059；来源：2026-12-26 N059 复核审计 §下一步 2 + Q_GAP04/N058；`line_transition`：`none`。
