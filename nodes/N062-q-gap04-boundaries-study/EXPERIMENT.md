# N062 实验：Q_GAP04 第三轮——R7 一致性、R9 强内容、R6 token 解析与子模块边界（给定条件下）

> **对象契约**：类型=受控经验研究报告；初衷=按 2026-12-26 N061 远端审计 §6.2 优先研究未解决机制边界并扩大快照/注入样本；职责=固定问题/规则/预测/干预/结果/局限/下一轮判断；边界=无外部领域数据、非真实领域；候选规则为原型，不改 `tools/check_docs.py`/BASELINE/规范/历史/网络；不采纳规则、不关闭 GAP-04、不证明 E6b/I2/自主闭环。

## 1. 问题与出处

- 出处：N061 审计 §6.2、Q_GAP04、N060 结果/复核（`scan` 边界、R6 字面歧义、R9_CONTENT 弱标记、D7 未检出）。
- 研究问题：在扩展 8 固定快照（S0–S7）与 16 固定注入上，R6_PARSE（反引号 token 解析）、R7_CLAIM（README 全 PASS 声明 vs CURRENT 非 PASS 状态行的窄矛盾）、R8_LINE/R8_REF、R9_HEAD/R9_CONTENT/R9_STRONG 能否按预注册检出对应注入且干净快照零误报？子模块目录跳过是否避免子模块伪缺陷误报？
- 脚本：`run_boundaries_study.py`；机器结果：`results.json`（SHA-256 `600acea6d6b308a94b291840cabee6e0199847793c5553253e73fd1ce18f4a08`）。

## 2. 方法

- 固定快照 8 个：`S0 9fa5214f9853cc477bcca5b4b726339bc42b168e`、`S1 6cc060cd0ec0fb8da8c6558c6b772610971d3273`、`S2 76096c1b08003c6023470e047267de593b94e7ef`、`S3 27f868b4b37f048898093d37e8e0c27e9cf4b5f3`、`S4 b2c851e00fd0350134be59523d099274d7043f26`、`S5 4c45b3488823b377af15c5dd7883af854f50666d`、`S6 7197361310c0c6e6574cab089c80633affedef70`、`S7 ea083ac3bdabeb42fb645bb9f39dea1add2a202f`。
- 干净对照：8 快照运行快照自身 `tools/check_docs.py` 与 7 条候选规则。
- 注入（每例独立临时 worktree）：S0/S4 各做 D6、D7_CLAIM、D8_LINE、D8_REF、D9_HEAD、D9_CONTENT、D9_FAKE（14 注）；S0 另 D7_ORIG（N015 原句替换）；S4 另 R6_ORDER（交换 PROJECT_MAP 与 science/README）；共 16 注。另 S4 做 `qlib/injected.md` 子模块边界对照。
- 规则定义与预测见 `PREREGISTRATION.md` §2；临时 worktree 在 `/tmp`，最终 `results.json` 写回节点目录。

## 3. 预注册预测与实测

| 假设 | 预测 | 实测（`results.json`） | 裁定 |
|---|---|---|---|
| H1（R6_PARSE） | 干净 S0–S7 0；S0/S4 D6 检出；S4 R6_ORDER 检出 | 干净 8 快照 R6_PARSE=0；`S0:D6`=1、`S4:D6`=1、`S4:R6_ORDER`=1 | **支持（限定）** |
| H2（R7_CLAIM） | 干净 8 快照 0；S0 D7_ORIG 检出；S0/S4 D7_CLAIM 检出 | 干净 R7_CLAIM=0；`S0:D7_ORIG`=1、`S0:D7_CLAIM`=1、`S4:D7_CLAIM`=1 | **支持（限定：仅窄全 PASS 声明 vs 非 PASS 状态行矛盾；一般语义 D7 未解决）** |
| H3（R8_LINE/R8_REF） | 干净 0；S0/S4 D8_LINE/D8_REF 检出 | 干净均 0；`S0/S4:D8_LINE` 各=1、`S0/S4:D8_REF` 各=1 | **支持（限定）** |
| H4（R9 三形态） | 干净三者 0；D9_HEAD 三者检出；D9_CONTENT HEAD 通过、CONTENT/STRONG 检出；D9_FAKE CONTENT 通过（弱规则漏检）、STRONG 检出 | 干净 R9_HEAD/R9_CONTENT/R9_STRONG 均 0；`S0/S4:D9_HEAD` 三者=1；`S0/S4:D9_CONTENT` 仅 CONTENT/STRONG=1、HEAD=0；`S0/S4:D9_FAKE` 仅 STRONG=1（CONTENT=0） | **支持（限定；实证弱标记规则漏检伪内容，强规则亦仅查 64hex/链接，不验证内容真实性）** |
| H5（子模块边界） | 固定跳过 R8_REF=0；不跳过对照=1 | `submodule_boundary`：fixed_skip_count=0、without_skip_count=1 | **支持（限定）** |
| H6（干净基线） | S0–S7 快照自身检查器均 exit 0 | 8 快照 baseline rc 全 0 | **支持** |

## 4. 解释与下一轮判断

- 在固定 8 快照/16 注入/干净对照范围内，预注册预测全部成立：R6_PARSE 用反引号 token 解析避免子串歧义并检出核心缺失与可选乱序；R7_CLAIM 能检出“全 PASS 声明 vs 非 PASS 状态行”的窄矛盾（D7_ORIG/D7_CLAIM），但不覆盖一般语义措辞审查；R9_STRONG 拒绝无 64hex/链接的伪内容（D9_FAKE），优于 R9_CONTENT 弱标记；固定子模块跳过避免 `qlib/` 内伪缺陷误报。
- 限制：R7_CLAIM 仅针对特定声明模式，一般 D7 语义仍未解决；R9_STRONG 仍不验证来源内容真实性/准确性/可核验性（可为伪造 64hex/链接绕过）；R6_PARSE 允许可选 token 缺失；仅固定 8 快照/16 注入；未跨仓库；未测大样本误报/运行成本；候选规则未采纳、不改 checker/基线、GAP-04 未关闭。
- 结果回流与下一轮判断：若后续考虑纳入检查器，须另立预注册+独立复核+更大语料/负例评估（尤其 R9_STRONG 绕过、R7_CLAIM 误报/覆盖、跨仓库）；规则采纳决定需独立节点，不得直接改 checker/BASELINE 后宣称 GAP-04 关闭。
- 边界：内部固定快照受控研究（给定条件下）；非真实领域科学发现；不证明 E6b、无前史自主选题、科学能力继承或自主持续闭环。

## 5. 复核后补充限制（N062 独立复核 NOTE，不改原结果）

- R7_CLAIM 仅针对窄“全 PASS 声明 vs CURRENT 非 PASS 状态行”矛盾；正则未强制“均/全”集合语义、状态行用子串匹配，扩大语料时需评估误报（如 PASS 行说明文字误命中）；不得外推为一般 D7 语义解决方案。
- R6_PARSE 实现含 README/CHARTER token 过滤（固定快照结果不受影响），属实现细化；后续可补齐明确语法。
- 独立复现依赖 `scientific_evolution_pilot` 子模块 git 历史；`results.json` 未记录子模块提交号，后续可补充复现环境固定引用。
- 以上为限制记录；原 `run_boundaries_study.py`/`results.json`/预注册未改。
