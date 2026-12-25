# N017：修复 N016 入口文档一致性并完成自主+出处修订

> **对象契约**：类型=治理/修订节点；初衷=N016 独立复核 `PARTIAL` 指出 README 顶部元目标引用未更新、README/CURRENT 状态与 N017/N016 不一致、CURRENT 基线行过期；核心 CHARTER/DEFINITION 与 X1–X4 盲评已通过；职责=仅修复入口/状态一致性并保留 N016 的核心修订，使双维度目标可生效；边界=不改 `CHARTER.md`/`DEFINITION.md`/N016 CASES/EXPECTED 内容，不改历史节点/子项目/受保护正文，不超预算，复核 PASS 后按规则建 baseline v2。

## 1. 起因与出处

- 直接出处：[N016 REVIEW](../N016-autonomy-e6/REVIEW.md)、[N016 RESULT](../N016-autonomy-e6/RESULT.md)（提交 `e8a6dcc`）。
- N016 已通过：CHARTER 双维度、DEFINITION E6a/E6b 与合成、X1–X4 盲评全部与 EXPECTED 一致、受保护文件未改、检查器与单测通过。
- 未通过项：README 顶部仍引用旧“持续”目标；README/CURRENT 在 N016 PENDING 时仍写“当前没有进行中的节点”；CURRENT 基线行仍为 N015。
- 本节点新开始由上述复核项引出；不改核心定义，只完成入口一致性与状态同步。

## 2. 目标

1. `README.md` 顶部元目标引用更新为恢复后的双维度表述（“自主、持续” + 每个新开始有可核验出处 + 自主生成/选择至少部分后继；允许外部初始/部分输入但不得全部外部指定）；
2. `README.md`/`CURRENT.md` 状态表述不再在存在 PENDING 节点时声称“当前没有进行中的节点”；加入 N017 PENDING 状态；
3. `CURRENT.md` 基线/更新时间行改为不以旧节点收尾时点为现状（以 `git rev-parse HEAD` 与 nodes 为准；N016/N017 修订见节点记录）；
4. 保留 N016 分支上的 `CHARTER.md`、`DEFINITION.md`、`nodes/N016-autonomy-e6/CASES.md`、`EXPECTED.md` 原样不动；
5. 复核 PASS 后按 `BASELINE.md` 升级规则建立 baseline v2（列出新规范文件 commit+路径+SHA-256、旧 v1 保留、升级记录含旧/新差异、依据、验证、复核、提交），v1 不改写。

## 3. 核心判断

N016 核心修订与盲评已经成立；剩余问题仅为入口/状态同步，最小修复即可满足生效条件。基线 v2 是复核后的程序性升级，不是改判核心定义；若入口仍有旧目标或状态矛盾，则修订仍不能被当作生效。

## 4. 预注册与验收标准

- **分析单元与系统边界**：`README.md`、`CURRENT.md`、N017 记录；复核后 `BASELINE.md` 升级记录；`CHARTER.md`/`DEFINITION.md`/N016 CASES/EXPECTED 保持不变（来自提交 `c8bce8f`），不改历史节点/子项目/`GOVERNANCE`/`STRUCTURE`/`AGENTS`/`templates`。
- **预期结果**：入口文档与双维度目标/当前状态一致；N017 复核 PASS；随后 baseline v2。
- **成功标准**：
  1. `README.md` 顶部元目标引用完整反映新版 `CHARTER.md` 双维度（自主+持续、出处、自主生成/选择、外部输入边界），不再出现旧“仅持续/已去掉自主”表述；
  2. `README.md`/`CURRENT.md` 不存在“当前没有进行中的节点”与 N017 PENDING 矛盾；N017 状态均为 `PENDING`（复核前），N016 为 `PARTIAL` 停止记录；
  3. `CURRENT.md` 时间/基线行不再绑定 N015 收尾，说明以 `git rev-parse HEAD` 与 nodes 最新结果为准，并保留基线 v1 引用；
  4. `CHARTER.md`、`DEFINITION.md`、N016 `CASES.md`/`EXPECTED.md` 与 `c8bce8f` 完全相同（哈希不变）；
  5. 复核 PASS 后 closure 提交更新 `BASELINE.md` 为 v2：列出当前规范文件（至少 CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/AGENTS/HANDOFF/templates/NODE）的完整 commit+路径+SHA-256，v1 保留，升级记录填旧/新、差异、事实/反事实依据、验证（X1–X4 盲评+本次复核）、独立复核/裁定/提交；v1 原记录不改；
  6. `python3 -B tools/check_docs.py` 与单测通过；历史 N001–N016 与子项目、受保护正文未改；
  7. 预注册先于产物；产物与复核绑定固定提交；独立上下文复核 1 轮内 `PASS`；非 PASS 停止记录不追加轮次。
- **失败或停止标准**：README/CURRENT 仍含旧目标或状态矛盾；CURRENT 仍绑定旧节点现状；修改 CHARTER/DEFINITION/N016 案例；未按规则建 v2 或覆盖 v1；检查器失败；1 轮未通过。
- **验证方法**：独立上下文 AI 复核者核对 README/CURRENT 文本与新版 CHARTER/DEFINITION 一致、无旧表述/状态矛盾，核对 CHARTER/DEFINITION/CASES/EXPECTED 哈希与 c8bce8f 相同，运行检查器/单测，检查 diff；确认基线 v2 升级计划符合 BASELINE 规则（closure 提交核对）。
- **证据要求**：预注册先提交；产物后提交；复核/结果与 baseline v2 绑定固定提交；引用按完整 commit+路径+SHA-256。
- **预算**：1 份最小入口修复、1 轮独立复核、无网络、无实验运行；超出停止记录。
- **禁止事项**：不预装权重/语义映射/目标关系表/隐藏优先级/完整因果图；不改核心定义/历史/受保护文件/子项目；不伪造历史；不把 PASS 当自主能力已证明；不超预算追加复核。
- **修订规则**：本预注册与产物可修订，记录旧/新/可比状态、依据、显式裁定；不得静默覆盖。

## 5–9. 实施、证据、裁定与下一步

记录于 [RESULT.md](RESULT.md)；本预注册不预填结论。
