# N058 预注册：C 线后继研究——确定性规则对 D6/D8/D9 缺陷的检出与误报评估（给定条件下）

> **对象契约**：类型=经验研究节点（C 线：给定条件下后继研究）；初衷=执行 2026-12-26 N056–N057 远端审计 §8.2/§8.4：从固定历史反证/未解决问题（N015 的 D6–D9 漏检、误报率未测、GAP-04）选择可检验研究问题，另立预注册并实际推进一次受控经验研究；职责=固定问题/可区分预测/可执行干预/失败条件/结果与下一轮判断；边界=无外部领域数据、不制造真实领域结论、不证明 E6b/自主性/I2；不改 `tools/check_docs.py`/BASELINE/规范/历史节点；不执行 I2。

## 1. 起因与固定出处

- 直接出处（外部输入，远端审计归档）：`27f868b4b37f048898093d37e8e0c27e9cf4b5f3:handoffs/20261226-n056-n057-audit-and-next-step.md#sha256:8c064355d11bb5dd4370ffa781c87cbb61f0088c4785a6ca59cd9f33b74dcac6` §8.2：“C 线：不等待 B 线。应从已固定的历史反证、未解决问题或不确定结果中，选择一个有明确出处、可区分预测、可执行干预和失败条件的研究问题，另立预注册并实际推进一次‘给定条件下’的后继研究。没有外部领域数据时不得编造真实领域结论；研究结果无论阳性、阴性或不确定，都必须回流并产生下一轮研究判断。”；§8.4：后继修订补齐 N057 预注册对 `INPUT_RULING_20261226.md` 的完整 commit/path/SHA 引用（保留旧版与依据）。
- 固定源提交：`27f868b4b37f048898093d37e8e0c27e9cf4b5f3`（N058 预注册前 main HEAD）。
- 历史问题/反证固定引用（均在 `27f868b4b37f048898093d37e8e0c27e9cf4b5f3`）：
  - N015 实验：`27f868b4b37f048898093d37e8e0c27e9cf4b5f3:nodes/N015-first-empirical-cycle/EXPERIMENT.md#sha256:8bb8d8a5d24bed953bf1f27ae31b09ebeb68f43186de8b2f8f4fe7fd6a07ae0b`；RESULT `27f868b4b37f048898093d37e8e0c27e9cf4b5f3:nodes/N015-first-empirical-cycle/RESULT.md#sha256:7ca97dcd8409588119beb0f93ef600a0d7424be8f00f4a2c935f66f806ec181d`；REVIEW `27f868b4b37f048898093d37e8e0c27e9cf4b5f3:nodes/N015-first-empirical-cycle/REVIEW.md#sha256:82b49772697fe1fcb5c1170af88ed156ff2c1d95c7a8ba06f1c4006529949a00`；`results.json` `27f868b4b37f048898093d37e8e0c27e9cf4b5f3:nodes/N015-first-empirical-cycle/results.json#sha256:e44c522fb980a68d135479583eae29bfa673c959bdb25b92e6bca516eee493d3`；注入脚本 `27f868b4b37f048898093d37e8e0c27e9cf4b5f3:nodes/N015-first-empirical-cycle/run_fault_injection.py#sha256:f2cda692c5299f56d3723c1950dd4178566608a4804c6353c44a66c2674be21b`。
  - 原检查器与测试：`27f868b4b37f048898093d37e8e0c27e9cf4b5f3:tools/check_docs.py#sha256:8b49f157619109a090621bf26f48581571fbbae93e7e9e44a5b63e050e1952ed`；`27f868b4b37f048898093d37e8e0c27e9cf4b5f3:tools/test_check_docs.py#sha256:15ddd4b969fd7dbadf383f3244fbf2fbec6498cc388e8b37f1812c00ac1c273f`。
  - N013：RESULT `27f868b4b37f048898093d37e8e0c27e9cf4b5f3:nodes/N013-root-docs-check/RESULT.md#sha256:96e96b030724f1babce583d768f4cdfc90e10626819360a78da8135e1c0e360e`；REVIEW `27f868b4b37f048898093d37e8e0c27e9cf4b5f3:nodes/N013-root-docs-check/REVIEW.md#sha256:4ce17e6bcf97fb1cd6e266f130cc298420d6a615141d4a21d4fcd9001bdcfed7`。
  - 当前入口/缺口：`27f868b4b37f048898093d37e8e0c27e9cf4b5f3:CURRENT.md#sha256:2e2246ad2dbfe98a6680fb3d9382d5dd6ae11cf611645c08ed22bfdcf55cc064`（GAP-04）；`27f868b4b37f048898093d37e8e0c27e9cf4b5f3:PROJECT_MAP.md#sha256:2d5c2612dcf8321d33e459f1651c8fd91e9eb714233a83f2727577e277149da7`（GAP-04）。
- 继承事实：N015 在固定快照 `9fa5214f9853cc477bcca5b4b726339bc42b168e` 上检出 D1–D5、未检出 D6–D9；未评估误报率；GAP-04 未关闭；E6b `partial`、I2 `NOT EXECUTED/NOT SATISFIED`、MW-001 `RECORDED`、GAP-01 未开始。
- 研究定位（给定条件下）：内部固定快照/规则经验研究；无外部领域数据；不宣称真实领域科学、科学能力继承或科学演化闭环成立。

### 1.1 固定快照（研究语料）

- `S0 = 9fa5214f9853cc477bcca5b4b726339bc42b168e`（N015 固定快照；N015 注入基准）。
- `S1 = 6cc060cd0ec0fb8da8c6558c6b772610971d3273`（N055 审计归档提交）。
- `S2 = 76096c1b08003c6023470e047267de593b94e7ef`（N056 收尾提交）。
- `S3 = 27f868b4b37f048898093d37e8e0c27e9cf4b5f3`（固定源提交/当前 HEAD）。

## 2. 研究问题、规则与可区分预测

**研究问题**：在固定的历史文档快照上，能否为 `tools/check_docs.py` 已知的三类漏检缺陷（D6 阅读顺序漂移、D8 截断 commit 哈希证据引用、D9 缺失“上游来源”段）设计确定性候选规则，使其检出对应注入缺陷且在干净历史快照上零误报？D7 语义措辞是否仍无法用本研究的确定性规则检出？

**候选规则（固定，先于实施）**：

- **R8（截断哈希证据引用）**：对全仓 Markdown（排除 `.git` 与子项目目录）匹配 `(?<![0-9a-fA-F])([0-9a-f]{7,39}):([^\s#`()\[\]]+)#sha256:([0-9a-f]{64})`，每处报错 `truncated commit hash in evidence ref`。
- **R9（上游来源段存在性）**：要求 `README.md` 含一行匹配 `^##\s*上游来源`（标题）；缺失报错 `missing upstream source section`。
- **R6（阅读顺序链）**：读取 `AGENTS.md` 的阅读顺序行（含 `README.md` 且含 `→` 的段落/行），要求按顺序包含规范链 token：`README.md`、`CHARTER.md`、`DEFINITION.md`、`GOVERNANCE.md`、`STRUCTURE.md`、`AGENTS.md`、`templates/NODE.md`、`PROJECT_MAP.md`、`science/README.md`、`CURRENT.md`、`HANDOFF.md`、`BASELINE.md`；任一缺失或顺序错乱报错 `reading order chain broken`。
- D7 语义措辞：**不实现**候选规则；只记录基线/扩展均未检出，作为未解决问题（不宣称解决）。

**可区分预测（预注册；逐项可被证伪）**：

| 编号 | 预测 | 证伪/失败条件 |
|---|---|---|
| H1 | R8 在 `D8` 注入的 `S0` worktree 中至少报 1 处 `truncated commit hash`；在干净 `S0/S1/S2/S3` 均 0 处 R8 报错 | `D8` 未检出，或任一干净快照出现 R8 误报 → H1 失败/受限 |
| H2 | R9 在 `D9` 注入的 `S0` worktree 中报缺失；在干净 `S0/S1/S2/S3` 均通过 | `D9` 未检出，或任一干净快照缺该段落 → H2 失败/受限（记录历史范围内规则适用范围） |
| H3 | R6 在 `D6` 注入的 `S0` worktree 中报链断裂；在干净 `S0/S1/S2/S3` 均通过 | `D6` 未检出，或任一干净快照链不匹配 → H3 失败/受限 |
| H4 | baseline 检查器（快照 `S0` 自身 `tools/check_docs.py`）复现 N015：CLEAN 0、D1–D5 检出、D6/D7/D8/D9 未检出；扩展规则对 `D7` 仍不检出 | 复现不一致或 D7 被规则意外检出 → 记录偏差/重评 |
| H5 | 在 `S0/S1/S2/S3` 干净快照上，快照自身 `tools/check_docs.py` 均 exit 0（若历史快照自身检查器失败则如实记录，不视为规则误报） | 任一快照自身检查器失败 → 仅记录基线状态，不据此判 R6–R9 误报 |

## 3. 可执行干预与程序

- 新增实验脚本 `nodes/N058-c-line-checker-detection-study/run_detection_study.py`（原型，**不修改** `tools/check_docs.py` 或基线）；只读写 `/tmp` 下的临时 git worktree 与结果文件。
- 对 `S0` 的 10 个案例（CLEAN、D1–D9）按 N015 `run_fault_injection.py` 的注入语义在独立临时 worktree 中施加单一变异；运行（a）快照自身 `tools/check_docs.py`，（b）快照自身检查器 + 候选规则 R6/R8/R9 的合并结果（扩展原型）。
- 对干净 `S0/S1/S2/S3` 各建临时 worktree，运行候选规则 R6/R8/R9，统计各规则报错数；同时运行快照自身 `tools/check_docs.py` 记录 exit 码/摘要。
- 结果保存为 `nodes/N058-c-line-checker-detection-study/results.json`（固定输入 commit、每案例 exit 码、baseline 是否检出、各规则命中数、stderr/stdout 摘要、汇总）。
- 不修改主工作树/历史/规范；实验失败/报错/阴性全部保留。

## 4. 判据、预算与边界

- 成功标准：预注册先于实施；预测/规则/程序固定；实际运行产生 `results.json`，阳性/阴性/不确定均如实记录；逐假设裁定（supported/refuted/limited）；结果回流至 GAP-04/CURRENT/PROJECT_MAP 并给出下一轮判断（推荐采用/继续研究/拒绝并说明依据）；不修改检查器/基线/规范；1 轮独立上下文 AI 复核 PASS（I1）。
- 结果判读：若 H1–H3 全部成立且 H4 复现 → 科学/经验裁定 `SUPPORTED_LIMITED`（仅限固定快照与候选规则；未采纳入基线/非真实领域/不证明科学能力）；若部分成立 → `INCONCLUSIVE/PARTIAL` 并记录失败假设；若全部或关键规则失败（误报/漏检）→ 如实报告阴性/受限并给出否证与复评条件。不得事后调参使预测成立（修订须新预注册/记录）。
- 附带范围（审计 §8.4）：修正 N057 预注册中 `INPUT_RULING_20261226.md` 引用为完整 `c693c43d8f4bb02e65cd2b6eab8667a690c4f98e:nodes/N057-n051-n056-network-capability-migration/INPUT_RULING_20261226.md#sha256:35e3b65acc059f68ec50cb918620b76de833fe6bb9f4bc368094587d18b16999`；保留旧版于 git 历史并在修订记录说明。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：不改 `tools/check_docs.py`/BASELINE/规范/历史节点/子项目；不编造数据/结果；不把内部检查器研究写成真实领域科学、E6b/I2 或科学能力继承；不删阴性/失败；不静默改预注册。
- 修订规则：可修订须记录旧/新、事实依据、前后可比与显式裁定。

## 5. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N015 实验/结果/复核与注入脚本、N013 检查器边界、GAP-04、远端 N056–N057 审计 §8.2/§8.4。
- 改变的决定：按 C 线要求从历史缺口启动一次真实受控经验研究，而非继续只补准备包/迁移；研究范围限内部固定快照，不虚构领域数据。
- 失败拒绝条件：若规则无固定定义、无干净对照、无失败条件、结果不回流、或把候选规则写成已采纳/科学能力/E6b，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N057；来源：2026-12-26 N056–N057 远端审计 §8.2（C 线）+ N015/GAP-04 固定缺口；`line_transition`：`none`。
