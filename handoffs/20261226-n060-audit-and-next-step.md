# N060 远端核验审计与下一步裁决

> 审计类型：构造窗口远端静态核验；不是 N060 预注册要求的独立 I1 复核，不替代独立复核者签核。
> 审计日期：2026-12-26

## 1. 审计对象与 Git 状态

- 仓库：`www51cy/scientific-evolution`，分支：`main`。
- 上轮审计归档 HEAD：`4c45b3488823b377af15c5dd7883af854f50666d`。
- 本轮审计源 HEAD：`e70229c86fc6460955a7f7312ddf01fdf2846a69`。
- 比较结果：ahead 3 / behind 0；merge-base 等于上轮归档 HEAD；无分叉、无落后。
- 新提交链：
  1. `6efe6d75fc7daa6ac8fdefa4fd3e767182987be1` — Pre-register N060 Q_GAP04 checker rules study；
  2. `0566060aad81d367646da2d64920f32169ac5644` — Run N060 Q_GAP04 checker rules study and flow back GAP-04；
  3. `e70229c86fc6460955a7f7312ddf01fdf2846a69` — Record N060 result pending independent review。
- 变更文件共 8 个：N060 的 PREREGISTRATION、EXPERIMENT、RESULT、results.json、run script，以及 CURRENT、PROJECT_MAP、README。
- 源 HEAD 工作区状态无法由远端 API 直接等同于本地工作树状态；本次可确认的是分支提交链与文件内容。GitHub combined status 无状态记录，push workflow runs 为空。

## 2. 固定阅读与核验范围

按项目阅读顺序核对 README、CHARTER、DEFINITION、GOVERNANCE、STRUCTURE、AGENTS、templates/NODE、PROJECT_MAP、science/README、CURRENT、HANDOFF、BASELINE、handoffs/README，再核对 N060 节点文件与 machine-readable network。

本轮读取的是固定源 HEAD `e70229c86fc6460955a7f7312ddf01fdf2846a69`。核验包含：
- N060 预注册、实验报告、结果、执行脚本与机器结果；
- 6 个固定快照 ID、11 个注入案例及 5 条候选规则的逐项输出；
- CURRENT、PROJECT_MAP、README 的状态回流；
- network.json 与 science/network/README 的覆盖状态；
- 提交父链、CI 状态与 Actions push runs。

本轮没有本地克隆并执行 N060 脚本，也没有重新运行历史 worktree、文档检查器或单元测试。机器结果的逐项核对属于读取并解析已提交的 results.json，不是本窗口复跑。GitHub 文件 API 返回的 Git blob SHA-1 仅作文件定位，不冒充 SHA-256；预注册/实验报告中声称的 SHA-256 本轮未独立重算。

## 3. 预注册与实验结果核验

N060 的出处链成立：N059 审计 §下一步 2 明确要求从 Q_GAP04 另立研究，检验 R9 标题/内容、D8 独立固定 commit 行与 hash-ref 两形态、R6 版本感知及 D7 语义，并扩大快照/注入/干净对照。N060 在执行提交前建立预注册，固定源为上轮归档 HEAD。

预注册定义了 6 个固定快照 S0–S5、5 条候选规则和 11 个单变量注入案例。提交的 results.json 与 EXPERIMENT/RESULT 摘要一致：

| 检验 | 干净快照 | 注入结果 | 本轮判断 |
|---|---:|---|---|
| R6_VERSION / D6 | 6/6 零命中 | S0、S4 各命中 1 次 | 在本次固定样本内支持 |
| R8_LINE / D8_LINE | 6/6 零命中 | S0、S4 各命中 1 次 | 在本次固定样本内支持 |
| R8_REF / D8_REF | 6/6 零命中 | S0、S4 各命中 1 次 | 在本次固定样本内支持 |
| R9_HEAD / D9_HEAD | 6/6 零命中 | S0、S4 各命中 1 次 | 标题缺失可检出 |
| R9_CONTENT / D9_CONTENT | 6/6 零命中 | S0、S4 各命中 1 次；R9_HEAD 均为 0 | 内容占位失效可检出，标题存在性不足 |
| D7 语义变异 | S0 干净为 0 | 五条规则均 0 | 阴性：D7 仍未解决 |
| 基线检查器 | S0–S5 均 exit 0 | — | 固定快照基线对照通过 |

因此，作者提出的有限结论与机器结果表一致：H1–H4/H6 在本次 6 快照、11 注入及干净对照范围内按预测；H5 保留阴性。不能外推为普遍零误报、真实来源有效性验证或真实领域科学发现。

## 4. 脚本与方法边界

静态检查脚本实现与预注册描述基本一致：固定快照 worktree、每例独立注入、5 条规则分别计数，结果写入节点目录；没有修改 `tools/check_docs.py`、BASELINE 或旧节点。规则限制也已在报告中披露：
- R9_CONTENT 仅检查正文非空白长度阈值和若干来源标记，不验证来源真实性、准确性或可核验性；
- R6_VERSION 对可选 token 采用“出现则排序”的策略，不检测可选项应有而缺失；
- D7 语义变异仍无规则命中；
- 未测大样本误报率、运行成本、其他仓库及其他类型变异。

这些是当前原型的适用边界，不应被写成已解决的检查器缺陷。

## 5. 发现与未闭合事项

### MINOR-1：RESULT 保留过时标题

RESULT §2 标题仍为“实验与结果（产品提交待固定）”，但同一 RESULT §1 已明确产品/工程提交 `0566060aad81d367646da2d64920f32169ac5644`。这是结果文档内部口径不一致；不影响机器结果，但应在后续勘误中修正并保留修订记录。

### MAJOR-1：科学推演网络未消费 N060

N060 已在 CURRENT 和 PROJECT_MAP 的 GAP-04 描述中出现，但：
- `science/network/network.json` 仍为 83 nodes / 111 edges / 8 branches；
- network.json 不含 N060；
- PROJECT_MAP 的 L001 节点清单仍止于 N058，未将 N060 纳入节点清单及相应来源/关系；
- science/network/README 仍说明网络覆盖 N001–N056 与 N058，没有 N060。

因此，N060 的结果目前只回流到文本入口/缺口描述，没有进入机器可查询的科研推演网络。不能称为 N060 已完成网络回流，也不能让后续窗口只读 CURRENT 而误以为机器网络已消费该结果。N060 预注册本身将网络/历史排除在实施范围之外；这不是擅自扩大 N060 的任务，而是独立的后继网络迁移工作。

### MINOR-2：CURRENT 重复登记 N060 状态

CURRENT 的科学节点状态段重复出现“N060 实施中（待独立复核，Q_GAP04 第二轮 C 线受控研究）”。README 的 N060 行与 RESULT 均保持 PENDING，主状态没有被错误升级，但 CURRENT 应去重以避免误读。

### 待独立复核

N060 预注册要求 1 轮 I1 独立上下文 AI 复核 PASS；RESULT 记录复核轮次 0/1、工程/治理 PENDING。当前没有 REVIEW，故不得将作者的 `SUPPORTED_LIMITED` 作为独立确认的最终裁定。N060 结果提交的提交信息也明确标为 pending independent review。

## 6. 本轮裁定

| 对象 | 当前裁定 |
|---|---|
| N060 研究执行记录 | 已形成固定预注册、脚本、机器结果与报告；本轮静态核对一致 |
| N060 工程/治理 | PENDING，等待 1 轮独立复核；本审计不代签 |
| N060 科学/经验 | 作者报告的 `SUPPORTED_LIMITED` 仅适用于 6 个固定快照/11 个固定注入/候选规则；D7 阴性必须保留，等待独立复核 |
| GAP-04 | 仍开放；规则未采纳，未改 checker/BASELINE |
| Q_GAP04 | 第二轮已执行并形成结果，但仍有 D7、启发式规则有效性与更大样本问题 |
| E6b / I2 / MW-001 / GAP-01 | 不变：E6b partial；I2 未执行/未满足；MW-001 RECORDED、未 REUSED；GAP-01 未开始 |

**总体审计裁定：PARTIAL。** N060 的预注册—实施—结果链条和已报告数据在静态层面相互吻合；但独立复核尚未发生，且 N060 未进入机器科研推演网络，入口去重与结果文档标题仍有收尾问题。

## 7. 下一步裁决

1. **先安排 N060 的 1 轮独立 I1 复核**：复核者不得参与起草/实施，固定复核对象为产品提交 `0566060aad81d367646da2d64920f32169ac5644` 及其预注册；明确预算 1/1，不因修订自动追加轮次。复核须审查脚本、结果 JSON、预注册符合性、规则边界与阴性结果。
2. **另立独立网络迁移/结果回流节点**：把 N060 作为固定研究节点登记到 PROJECT_MAP 和 machine-readable network，建立有证据支持的来源/结果/Q_GAP04 关系，并同步网络 README、CURRENT、入口。该工作不得把 N060 结果升级为 PASS 或把 GAP-04 关闭；不应在 N060 原预注册范围之外静默补写。
3. **收尾文档小问题**：修正 RESULT §2 过时标题、CURRENT 重复状态；保留旧提交并记录修订原因。不得借文档修订改变实验结论。
4. **C 线下一轮**：独立复核后再裁定是否另立更大样本/跨仓库研究，优先处理 D7 语义和 R9_CONTENT 启发式的误报/内容真实性问题；规则采纳须另行预注册和复核。

## 8. 距总目标

N060 将 N058/N059 暴露的检查器边界推进到第二轮可区分研究：R6 版本兼容、R8 两种证据形态、R9 标题与内容失效已在固定样本中得到分辨，并保留 D7 阴性。这是由前序结果驱动的给定条件研究，不是系统自主产生/选择后继的证明。

当前仍未证明：系统能从完整科研推演网络自主恢复科学位置、跨问题实际继承能力、独立生成并选择后继研究、依据结果持续执行多轮研究。E6b 仍 partial，I2 未执行，MW-001 未跨问题复用，GAP-01 未开始；机器网络还未消费 N060。

**当前科学位置：C 线第二轮 N060 已执行并形成受控结果，作者报告为限域支持但待 I1 独立复核；D7 未解决，GAP-04 未关闭，N060 尚未进入机器网络。总体审计 PARTIAL；自主、持续科学演化仍未证明。**


## 9. 构造窗口消费记录（N061）

- 消费方：构造窗口（本地仓库 `/root/scientific-evolution`，main）。
- 消费时间：2026-12-26。
- 消费内容：
  - §7.1 已先安排 N060 独立 I1 复核并记录 `REVIEW.md`/`REVISION.md`：复核对象 `e70229c86fc6460955a7f7312ddf01fdf2846a69`，结果 `PARTIAL`（无 BLOCKER/MAJOR；1 MAJOR 预注册 baseline 记录缺失以 post-review `baseline_supplement.json` 补记；2 MINOR/2 NOTE 修订/记录），复核预算 1/1 用尽，N060 维持 `PARTIAL`/科学 `SUPPORTED_LIMITED`（限固定 6 快照/11 注入/候选规则；D7 未解决；规则未采纳；GAP-04 未关闭）。
  - §7.2 已另立并实施 N061 网络/地图回流：`N060` 节点、`Q_GAP04 --derives--> N060` 与 `N060 --informs--> Q_GAP04` 边、`B_MAIN` 追加、`meta.version 1.1`、`PROJECT_MAP`/README/CURRENT/测试同步（84 节点/113 边/8 分支/7 能力/8 探针；19 网络测试）；固定提交见 N061 预注册 `679386c95c23bd7520ed62062e56730d029c2af3`、产品 `dbb8ed166ad57ef9ffe27f03b4fd4b9820fb492f`、复核/修订 `9a2f7594f0bb441ce8d6f2a27c131012c5362d4f` 及收尾提交。
  - §7.3 已修正 N060 RESULT 标题与 CURRENT 重复状态（见 N060 `REVISION.md`）；§7.4 C 线下一轮（D7/R9_CONTENT 误报/更大语料/跨仓库、规则采纳）与 B 线 N056 修订复核未在本记录中执行，另立节点。
  - 状态：未升级 N060 为 PASS、未采纳规则、未关闭 GAP-04、未证明 E6b/I2/自主连续闭环。
