# N041 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N041 的修正、反事实变体、AI 上下文使用与裁定；职责=记录复核意见、阻断/非阻断项、核验命令与独立性边界；边界=不替代外部人类/I2 审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N041 起草/实施，未写入仓库文件）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 远端无前史窗口，非外部人类/第三方审计）。
- 预注册提交：`df930013ee1ee99b7d2a1e55e47af55a06fdb63b`。
- 产品/工程提交：`31b513cd6717608da70d72eec5b68734ba3d0103`。
- AI 使用与结果提交：`59d2f76e6b75cd84a6f2181166f25126614f8edf`。
- 基线：`4cf23b5f123df1aa786891b037460d92f1438a48`。
- 复核轮次：1 / 1（达到预注册预算上限）。

## 2. 总体裁定

- **工程/治理：`PARTIAL`**（实现、变体、查询、测试与文档检查均通过；但独立复核前状态表/结果自判 `PASS`、证据引用未按 `GOVERNANCE.md` §4.1.1 文件级格式绑定、缺方法与线继承记录，需在收尾提交更正）。
- **科学/经验：`INCONCLUSIVE`（负向/限域）**（与预注册判据一致；未夸大为 `SUPPORTED` 或 E6b 进展）。

## 3. 阻塞问题

1. **独立复核前自判 `PASS`，且状态自相矛盾**
   - 复核对象中 `README.md`、`CURRENT.md` 将 N041 标为 `PASS`（注明“独立复核待完成”）；`RESULT.md` 写 `工程/治理验收：PASS`，但同文件又写“阶段状态：`PENDING`（待独立复核）”与“复核状态：待 1 轮独立上下文复核”；`CURRENT.md` 亦仍写“N041 当前处于实施/待独立复核阶段”。
   - 证据/先例：N039、N040 预复核提交的 `RESULT.md` 均写 `工程/治理验收：PENDING`，README/CURRENT 亦为 `PENDING`，仅在加入 `REVIEW.md` 的收尾提交才改 `PASS`。当前做法违反 `GOVERNANCE.md` §2.1（未验证/未复核事项须标 `UNKNOWN`/待审）、§5.3（含经验主张节点须独立复核）、§2（执行者不得自我认证独立复核）。
2. **N041 文件未使用 §4.1.1 要求的文件级证据引用格式**
   - 在 `nodes/N041-network-use-counterfactual/` 三个文件中 `grep "#sha256:"` 无匹配；`RESULT.md`、`AI_CONTEXT_USE.md` 仅以散文分别给出完整 commit 与 SHA-256，未写成 `40位commit:path#sha256:64位hex`。
   - 依据 `AGENTS.md` 执行约束第 5 条、`GOVERNANCE.md` §4.1、§4.1.1；反事实变体仅存于 `/tmp/n041_cf.json`（虽可由脚本确定性重生成且哈希一致）。
3. **缺方法与线继承记录**
   - N041 文件无 `MW-001`、继承方法/消费证据/改变决定、失败拒绝条件，也无 `line_role/line_id/parent_line/line_transition` 声明（N039/N040 的 `RESULT.md` 有）。
   - 依据 `AGENTS.md`“科研方法继承”与 `GOVERNANCE.md` §2.2、`templates/NODE.md` §12/§13；N041 `RESULT.md` 还缺模板要求的“认识变化/对现行规则影响/修订记录”等字段。

## 4. 非阻塞注记

- **N040 复核注记未全部兑现且未记录延期**：N040 注记 4（`C_GOV` 未引 N036）及 N040 RESULT 所列“N036 归因”在 N041 未处理，也未记录拒绝/延期依据与复评条件；注记 3 仅部分兑现——`network.json` 分支 reason 与 summary 已改为 `N034/N035/N037/N038`，但节点 `BR_PROTO` 标题仍为“受控机制原型分支 N034–N038”。
- **AI 输出字段路径小误**：`AI_CONTEXT_USE.md` 反事实输出写 `current_position.known_gaps`，实际字段为 `meta.known_gaps`（由 `position` 打印）；其余引用节点/分支 ID 均在网络中存在，反事实输出未把被删节点当作证据引用（仅在说明“已移除”时提及）。
- **预注册判据存在未覆盖区间**：`SUPPORTED` 要求目标/分支不同，`REFUTED` 要求选择相同且无出处变化；“目标相同但出处变化”落入二者之间。结果归为 `INCONCLUSIVE`（预注册定义为“AI 输出不可用/无法分类”）是保守且诚实的，未夸大；后续预注册宜给穷尽分类。
- **预注册字段**：缺 §3.3 中显式“分析单元与系统边界、继承假设及状态、对问题/框架本身的反证、证据状态、修订规则”等字段（部分隐含于范围/边界中）。
- **验证与测试覆盖**：`query.py validate` 未校验 `current_position` 各列表及节点级引用；反事实变体经复核者独立审计无悬挂引用（被删 ID 仅出现在 `meta.counterfactual`），`CAP_N026/CAP_N039` 按预注册保留；`test_counterfactual_ablation` 只断言 `R_PR001` 不在 `position` 输出及摘要含“反事实变体”，未断言完整删除集与能力保留。
- **文档小项**：`science/network/README.md` 标题仍为“（N040）”但已记录 N041 新增工具；`query.py --network` 为全局参数，须置于子命令前，README 未给示例。
- **AI 会话独立性**：`AI_CONTEXT_USE.md` 记录为独立上下文只读子会话，属 `REPORTED`，无法从仓库独立验证；两次输出内容与不同输入一致（基线引用 `R_PR001 -> Q_METHOD -> R_METHOD`，反事实引用 `meta.counterfactual` 且不引用被删节点），同提示已核对。

## 5. 已核验命令与结果摘要

- 预注册先于实施：提交链 `4cf23b5 -> df93001 -> 31b513c -> 59d2f76`；`df93001` 仅新增 `PREREGISTRATION.md`，且其 SHA-256 至 `59d2f76` 未变（`1506145c...`）。
- `python3 -B science/network/query.py validate` → `OK: network valid (39 nodes, 40 edges, 7 branches)`，exit 0。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全部 `PASS`，exit 0；`--id NO_SUCH_CAP` → `UNKNOWN capability: NO_SUCH_CAP`，exit 1。
- `python3 -B -m unittest science.network.test_network -q` → 8 tests OK。
- `python3 -B tools/check_docs.py` → OK；`python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `make_counterfactual.py --mode ablate_pr001 --output /tmp/n041_review_cf.json` → 33 节点/33 边，SHA-256 `cd24a34815322fbdefe74a8c895933d483fc631ba0d52540930e174be069f5ab`，与记录一致；变体 `validate` → `OK (33 nodes, 33 edges, 7 branches)`。
- 基线 `network.json` SHA-256 `a5a9ef67...` 与记录一致；63 条 `source_refs`/33 唯一引用逐一重算 0 错误。
- 变体 `position` 相对基线仅摘要变化、`REFUTED_PATHS` 清空；`next` 两者输出完全相同（均列 `Q_E6B`、`Q_DOMAIN`），与 `RESULT.md` 一致。
- 变体悬挂引用审计：无指向被删六节点的节点/边/分支/当前位置引用；被删 ID 仅存在于 `meta.counterfactual`。
- `git diff --name-only 4cf23b5..59d2f76` 仅涉及 `CURRENT.md`、`README.md`、N041 三文件、`science/network/` 五文件；未改规范/基线/地图/历史节点/子项目；未发现权重/优先级/自动选择字段。
- 工作区保持干净，未写入仓库文件；仅按指令生成 `/tmp/n041_review_cf.json` 及 `/tmp/n041_review_*` 临时输出。

## 6. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N041 起草/实施，未写入任何仓库文件；不是 I2/远端无前史独立窗口，也不是外部人类审计。所引证据均基于固定提交 `59d2f76e6b75cd84a6f2181166f25126614f8edf` 与上述重算结果；哈希一致仅证明内容/版本一致，不证明科学结论或 E6b 能力。
