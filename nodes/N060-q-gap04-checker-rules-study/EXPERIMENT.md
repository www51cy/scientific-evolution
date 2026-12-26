# N060 实验：Q_GAP04 下一轮——版本感知 R6、R8 双形态、R9 标题/内容扩展评估（给定条件下）

> **对象契约**：类型=受控经验研究报告；初衷=按 2026-12-26 N059 复核审计 §下一步 2 与 Q_GAP04，从 N058 阴性/局部结果推进第二轮研究；职责=固定问题/规则/预测/干预/结果/局限/下一轮判断；边界=无外部领域数据、非真实领域；候选规则为原型，不改 `tools/check_docs.py`/BASELINE/规范/历史/网络；不关闭 GAP-04、不采纳规则、不证明 E6b/I2/自主闭环。

## 1. 问题与出处

- 出处：Q_GAP04（`network.json` 中 `N058 --informs--> Q_GAP04`）与 N059 复核审计 §下一步 2：检验 R9 标题存在 vs 来源内容有效性、D8 独立固定 commit 行 vs hash-ref 形态、R6 版本感知、D7 语义；扩展快照/注入/干净对照。
- 研究问题：在 6 个固定快照（S0–S5）与 11 个固定注入上，R6_VERSION、R8_LINE、R8_REF、R9_HEAD、R9_CONTENT 能否检出对应注入且干净快照零误报？D7 是否仍不可检出？
- 规则定义与预测见 `PREREGISTRATION.md` §2；脚本 `run_q_gap04_study.py`；机器结果 `results.json`（SHA-256 `0dc6dd6cd6d4315041652e8d45a858aa25162d55cadc05e303a5e7adecacb366`）。

## 2. 方法

- 6 固定快照：`S0 9fa5214f9853cc477bcca5b4b726339bc42b168e`、`S1 6cc060cd0ec0fb8da8c6558c6b772610971d3273`、`S2 76096c1b08003c6023470e047267de593b94e7ef`、`S3 27f868b4b37f048898093d37e8e0c27e9cf4b5f3`、`S4 b2c851e00fd0350134be59523d099274d7043f26`、`S5 4c45b3488823b377af15c5dd7883af854f50666d`。
- 干净对照：6 快照运行快照自身 `tools/check_docs.py`（S0–S5 均 rc=0）与 5 条候选规则（全部 0 命中）。
- 注入：S0、S4 各做 D6（删阅读顺序段 ` → \`CURRENT.md\` → \`HANDOFF.md\``）、D8_LINE（首个 `- 固定提交：\`<40hex>\`` 截为 7 位）、D8_REF（BASELINE 首个完整 `commit:path#sha256` 引用的 commit 截为 7 位）、D9_HEAD（删 `## 上游来源` 段）、D9_CONTENT（保留标题、正文替换为 `（无来源内容）`）；S0 另做 D7（N015 同语义）。共 11 注入，每例独立临时 worktree；最终 `results.json` 写回本节点目录（临时 worktree 在 `/tmp`）。

## 3. 预注册预测与实测

| 假设 | 预测 | 实测（`results.json`） | 裁定 |
|---|---|---|---|
| H1（R6_VERSION） | 干净 S0–S5 0 报错；S0/S4 D6 后报错 | 干净合计 R6_VERSION=0；`S0:D6`=1、`S4:D6`=1（core token 缺失/顺序断裂） | **支持（限定）** |
| H2（R8_LINE） | 干净 0；S0/S4 D8_LINE 后报错 | 干净 R8_LINE=0；`S0:D8_LINE`=1、`S4:D8_LINE`=1 | **支持（限定）** |
| H3（R8_REF） | 干净 0；S0/S4 D8_REF 后报错 | 干净 R8_REF=0；`S0:D8_REF`=1、`S4:D8_REF`=1 | **支持（限定）** |
| H4（R9_HEAD vs R9_CONTENT） | 干净两者 0；D9_HEAD 两者均报错；D9_CONTENT 仅 R9_CONTENT 报错（R9_HEAD 通过） | 干净 R9_HEAD=0/R9_CONTENT=0；`S0:D9_HEAD`/`S4:D9_HEAD` 两者=1；`S0:D9_CONTENT`/`S4:D9_CONTENT` 仅 R9_CONTENT=1、R9_HEAD=0 | **支持（限定；表明 R9_HEAD 不足以覆盖内容失效，限定于构造注入）** |
| H5（D7） | S0 D7 后 5 条规则均无特异命中 | `S0:D7` 全部规则=0（未检出） | **支持（负面：D7 未解决）** |
| H6（基线对照） | S0–S5 快照自身检查器均 exit 0 | 6 快照 baseline rc 全 0 | **支持** |

## 4. 解释与下一轮判断

- 复合结果支持候选规则在**本次固定 6 快照/11 注入/干净对照**范围内的判别力：R6_VERSION 通过核心链+可选 token 顺序兼容 S0 旧链与 S1–S5 新链；R8_LINE 与 R8_REF 分别覆盖 N015 的独立 commit 行与哈希引用两种形态；R9_CONTENT 补足 R9_HEAD 无法发现“标题在但来源内容缺失/无效”的缺陷（D9_CONTENT）。
- 限制：R9_CONTENT 的“≥50 非空白字符 + 标记（SHA-256/链接/http//root/）”是最小启发式，不验证来源内容真实性/准确性/可核验性；R6_VERSION 允许省略可选 token，不能检测“应出现却缺失”的可选链漂移；D7 语义措辞仍未解决；未测大样本误报/运行成本/其他仓库。
- 结果回流与下一轮判断：候选规则**未采纳**、未改 `tools/check_docs.py`/BASELINE、GAP-04 仍开放；若后续决定纳入检查器，须另立预注册+独立复核+更广快照/负例评估（尤其 R9_CONTENT 标记启发式的误报）；Q_GAP04 仍有下一轮（D7 语义、规则采纳决策、更大语料）。
- 边界：内部固定快照受控研究（给定条件下）；非真实领域科学发现；不证明 E6b、无前史自主选题、科学能力继承或持续科学演化闭环。
