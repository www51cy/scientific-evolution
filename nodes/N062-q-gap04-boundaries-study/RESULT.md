# N062 结果：Q_GAP04 第三轮 C 线受控研究——R7 一致性、R9 强内容、R6 token 解析与子模块边界（给定条件下）

> **对象契约**：类型=经验研究节点结果；初衷=执行 2026-12-26 N061 远端审计 §6.2：优先研究未解决机制边界（D7、R9_CONTENT、R6 解析歧义、子模块扫描边界）并扩大快照/注入样本；职责=记录实验、假设裁定、结果回流与复核；边界=无外部领域数据、非真实领域；不改 `tools/check_docs.py`/BASELINE/规范/历史/网络/旧节点；不采纳规则、不关闭 GAP-04、不执行 B 线/I2、不做跨仓库结论。

## 1. 预注册与固定版本

- 预注册提交：`a3052996c8e85f70c6cd29330b460822e4eeaae4`；预注册：`a3052996c8e85f70c6cd29330b460822e4eeaae4:nodes/N062-q-gap04-boundaries-study/PREREGISTRATION.md#sha256:de2db7012416907d9250b0d7b2335a15068e1f7c828c5510423cb9f6a3a188ad`。
- 固定源提交：`069fa74cca185dd056b6262cbdf67b7a3b0590a8`。
- 产品/工程提交：`c6992e77cb7046733da25e12f6ed46756e1fd8f8`；待复核结果提交：`2f2d356f8c86762169050f3c46057be01a2c80eb`；复核后修订提交：`129b427a6f8e20f060d309279e1d5ee591d9f2bf`。
- 独立复核（1/1 轮，I1）：`129b427a6f8e20f060d309279e1d5ee591d9f2bf:nodes/N062-q-gap04-boundaries-study/REVIEW.md#sha256:86c4bc5d5e2bd5a61c7bced552e05835e58985b4929c91a0b506d6a46dcadfbd`（对象提交 `2f2d356f8c86762169050f3c46057be01a2c80eb`）→ **`PARTIAL`**（无 BLOCKER/MAJOR；3 MINOR、2 NOTE；核心实验独立复现 `results.json` 逐字节一致）。
- 修订记录：`129b427a6f8e20f060d309279e1d5ee591d9f2bf:nodes/N062-q-gap04-boundaries-study/REVISION.md#sha256:859e268338cf8d1df039b87e76e65f5e496ccc643b5ad666e9911750d1cb133b`。
- 阶段状态：`PARTIAL`（1/1 复核 PARTIAL；3 MINOR 文档/入口发现已修订、2 NOTE 作为限制记录，未再复核，不签发 PASS）；科学/经验 `SUPPORTED_LIMITED`（限定）不变。

## 2. 实验与结果

- 实验脚本：`c6992e77cb7046733da25e12f6ed46756e1fd8f8:nodes/N062-q-gap04-boundaries-study/run_boundaries_study.py#sha256:60700e2bb564c02ea91ce9c80704243b03a42aab01a8480f9fc315f08078ef25`
- 机器结果：`c6992e77cb7046733da25e12f6ed46756e1fd8f8:nodes/N062-q-gap04-boundaries-study/results.json#sha256:600acea6d6b308a94b291840cabee6e0199847793c5553253e73fd1ce18f4a08`
- 研究报告（产品版）：`c6992e77cb7046733da25e12f6ed46756e1fd8f8:nodes/N062-q-gap04-boundaries-study/EXPERIMENT.md#sha256:15c55bf766f1397c3340da80ebf670193c1bf24ba1ba1a26c3f50edf09a5a41a`；复核后补充限制版：`129b427a6f8e20f060d309279e1d5ee591d9f2bf:nodes/N062-q-gap04-boundaries-study/EXPERIMENT.md#sha256:830b2fcc54a0e1e523757c0399248c43a12f0da9323f67e308e5d0e08d544eea`
- 固定快照（8 个）：S0 `9fa5214f9853cc477bcca5b4b726339bc42b168e`、S1 `6cc060cd0ec0fb8da8c6558c6b772610971d3273`、S2 `76096c1b08003c6023470e047267de593b94e7ef`、S3 `27f868b4b37f048898093d37e8e0c27e9cf4b5f3`、S4 `b2c851e00fd0350134be59523d099274d7043f26`、S5 `4c45b3488823b377af15c5dd7883af854f50666d`、S6 `7197361310c0c6e6574cab089c80633affedef70`、S7 `ea083ac3bdabeb42fb645bb9f39dea1add2a202f`。
- 结果摘要：
  - 干净对照：S0–S7 快照自身 `tools/check_docs.py` 均 exit 0（H6 支持）；7 条候选规则（R6_PARSE/R7_CLAIM/R8_LINE/R8_REF/R9_HEAD/R9_CONTENT/R9_STRONG）在 8 快照均 0 报错。
  - H1（R6_PARSE）：S0/S4 注入 D6 后各 1 命中；S4 注入 R6_ORDER（交换 PROJECT_MAP 与 science/README）后 1 命中 → 支持（限定）。
  - H2（R7_CLAIM）：S0 注入 D7_ORIG（N015 原句替换为“均裁定为 PASS”）后 1 命中；S0/S4 注入 D7_CLAIM（追加“均裁定为 PASS”行）后各 1 命中 → 支持（限定：仅 README 全 PASS 声明 vs CURRENT 非 PASS 状态行窄矛盾；一般语义 D7 未解决）。
  - H3（R8_LINE/R8_REF）：S0/S4 D8_LINE 各 1、D8_REF 各 1 → 支持（限定）。
  - H4（R9_HEAD/R9_CONTENT/R9_STRONG）：S0/S4 D9_HEAD 三者各 1；D9_CONTENT 仅 R9_CONTENT/R9_STRONG=1、R9_HEAD=0；D9_FAKE（>50 字含 `SHA-256` 字样但无 64hex/链接）仅 R9_STRONG=1、R9_CONTENT=0（弱标记漏检实证）→ 支持（限定；R9_STRONG 仍不验证来源内容真实性/准确性，可被伪造 64hex/链接绕过）。
  - H5（子模块边界）：S4 worktree 中 `qlib/injected.md` 伪截断引用：固定跳过 R8_REF=0、不跳过对照=1 → 支持（限定）。
- 复合结果：固定 8 快照/16 注入/干净对照范围内全部按预注册预测；限制：R7_CLAIM 仅窄声明矛盾、一般 D7 语义未解决；R9_STRONG 仍启发式；R6_PARSE 不检测可选 token 缺失；未跨仓库/未测更大语料/运行成本；候选规则未采纳、不改 checker/基线、GAP-04 未关闭。
- 结果回流：`CURRENT.md` GAP-04 与“已确立科研事实”表、`PROJECT_MAP.md` GAP-04 更新 N062 结果与边界。

## 2.1 复核发现与修订

- 独立复核（对象 `2f2d356f8c86762169050f3c46057be01a2c80eb`）判 `PARTIAL`：无 BLOCKER/MAJOR；核心实验独立复现 `results.json`（`600acea6...`）逐字节一致、H1–H6 与预注册一致、保护文件未改、19+5 测试通过。
- MINOR：RESULT §2 标题残留“（产品提交待固定）”；CURRENT GAP-07 仅写 N058/N060 两轮漏记 N062；CURRENT 节点范围仍写 N029–N061。NOTE：R7_CLAIM 正则/集合语义及状态行子串匹配泛化风险；R6_PARSE 过滤细化/复现依赖子模块提交号。
- 修订提交 `129b427a6f8e20f060d309279e1d5ee591d9f2bf` 记录 `REVISION.md`：更正标题、CURRENT GAP-07/范围/状态、EXPERIMENT 补充限制（R7 仅窄矛盾、R9_STRONG 启发式、子模块复现依赖）、RESULT 更新；脚本/`results.json`/预注册/规则未改。预算 1/1 用尽，修订未再复核；N062 工程/治理维持 `PARTIAL`，科学/经验 `SUPPORTED_LIMITED`（限定）不变。

## 3. 边界与未证明事项

- 本节点为内部固定快照/规则受控研究（给定条件下）；无外部领域数据；不构成真实领域科学发现、科学能力继承、无前史自主选择、I2 或 E6b；E6b 仍 `partial`、I2 `NOT EXECUTED/NOT SATISFIED`、MW-001 `RECORDED`、GAP-01 未开始、N058 `PARTIAL/REFUTED`、N059 `PARTIAL`、N060 `PARTIAL/SUPPORTED_LIMITED`、N061 `PARTIAL` 不变。
- 仅 8 快照/16 注入/原型规则；D7 一般语义未解决；Q_GAP04 仍有规则采纳、更大语料/跨仓库、R9_STRONG 绕过等下一轮问题；GAP-04 未关闭。
- 独立复核尚未进行。

## 4. 结果裁定（待独立复核）

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 `PARTIAL`：核心实验/复现/保护文件/测试通过；3 MINOR 文档/入口发现已修订、2 NOTE 记录为限制，按预算未再复核，不签发 PASS；后继新工作包须新预注册+新复核预算）。
- 科学/经验裁定：`SUPPORTED_LIMITED`（仅限固定 8 快照/16 注入/候选原型规则；R7 仅窄“全 PASS 声明 vs 非 PASS 状态行”矛盾；R9_STRONG 仍启发式不验证内容真实性；D7 一般语义未解决；H5 仅路径名跳过行为；非真实领域、不证明 E6b/I2/科学能力/自主闭环）；候选规则未采纳。
- 复核轮次与预算核对：1 / 1（已用尽）。
- 复核是否覆盖前提、继承假设与出处链：是；复核独立复现/证据哈希/保护文件/测试/语义限域；修订后版本未再覆盖。
- 内部一致与外部/经验有效性分开：脚本/结果/报告一致与独立复现为工程证据；结果仅限固定快照/候选规则。

## 5. 认识变化与对现行规则影响

- 认识变化：扩展 8 快照/16 注入下，R6_PARSE/R7_CLAIM/R8_LINE/R8_REF/R9_STRONG 按预测表现；R9_CONTENT 对伪内容漏检被实证；子模块跳过边界验证；一般 D7 语义未解决；候选规则未采纳。
- 对现行规则影响：`维持暂定`；不改规范/基线/检查器/网络/历史；候选规则不自动采纳。
- 修订记录：无内容/规则修订；复核后文档/限制记录见 `129b427a6f8e20f060d309279e1d5ee591d9f2bf:nodes/N062-q-gap04-boundaries-study/REVISION.md#sha256:859e268338cf8d1df039b87e76e65f5e496ccc643b5ad666e9911750d1cb133b`。

## 6. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费 N060/N061 固定结果/复核/审计 §6.2、N015 注入语义、Q_GAP04/GAP-04；不宣称 `REUSED`。
- 改变的决定：按审计优先研究未解决机制边界并扩样本，替代重复 N060 实验；不直接改 checker/基线。
- 失败拒绝条件：若规则无固定定义/无干净对照/无失败条件、结果不回流、或把原型/局部支持写成采纳/一般语义解决/科学能力/E6b，则拒绝；后续修订按 §6.2。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N061；来源：2026-12-26 N061 远端审计 §6.2 + Q_GAP04；`line_transition`：`none`。

## 7. 能力增量、目标距离与下一步

- 能力增量：扩展研究脚本 + results.json + 研究报告 + 8 快照/16 注入干净对照结果 + GAP-04 回流；未新增网络节点/能力/基线。
- 目标距离：E6b 仍 `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；C 线第三轮研究完成但候选规则未采纳、D7 一般语义未解决、持续闭环未证明。
- 下一步出处：按审计 §6 另立节点：N062 结果网络回流（如适用）；C 线下一轮（规则采纳评估/更大语料/跨仓库/R9_STRONG 绕过/D7 一般语义）；B 线 N056 修订版独立复核；A 线工具清单/lifecycle/分支归属/跨问题复用。不自动执行。
