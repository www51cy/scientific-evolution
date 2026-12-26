# 科研推演网络最小核心（N040–N063）

> **对象契约**：类型=科研上下文/推演网络核心；初衷=从根初衷出发维护可查询、可核验的科研推演网络，回答“我们站在哪、怎么来的、哪条路被撞碎、机器手里还剩什么真家伙”；职责=保存节点/关系/分支/当前位置/能力清单并提供只读查询与验证；边界=不是自动选择科学问题的程序，不替代 AI 科学推演，不证明 E6b/真实领域能力，不替代固定节点证据。

## 文件

- `network.json`：种子网络数据（85 节点、115 边、8 分支、7 个能力节点/8 个探针命令）；每条 `source_refs` 为完整 `commit:path#sha256:`。N043 已迁入 N032/N033/N036–N042 活动节点与已证关系，N046 已迁入 N009，N047 已迁入 N001–N003/N010–N018/N023–N025/N029/N034–N035，N048 已迁入 N043–N047，N051 已迁入 N048–N050，N057 已迁入 N051–N056 活动节点/6 条边并更新地图，N059 迁入 N058 C 线研究节点与下一轮问题 Q_GAP04/2 条边，N061 迁入 N060 C 线第二轮研究节点与 Q_GAP04<->N060 关系，N063 迁入 N062 C 线第三轮研究节点与 Q_GAP04<->N062 关系（版本 1.2；N058 REFUTED/R9 局部支持、N060/N062 SUPPORTED_LIMITED 限域）；N052 仅修数据质量；仍非完整历史（工具清单/lifecycle/部分分支/能力跨问题继承证据见 `meta.known_gaps`）。
- `query.py`：只读查询/校验 CLI（全局 `--network <path>` 须置于子命令前，例如 `python3 -B science/network/query.py --network /tmp/cf.json validate`）：
  - `python3 -B science/network/query.py position`：根初衷、主线、开放问题、失败/停止路径、分支、能力概览；
  - `path --to <ID>`：从根到目标的证据/推导路径；
  - `branches`：主线/支线/分叉原因/状态/回流；
  - `refuted`：反例/失败/停止路径及原因；
  - `capabilities`：可执行能力清单；
  - `next`：当前开放问题与候选方向；
  - `node --id <ID>`：节点及入/出边；
  - `validate`：结构、可达性、分支引用与证据哈希校验；并校验节点 kind/title、边 type/reason/重复边、分支 status、current_position 引用存在性与 meta.version 格式（N069）；
  - `verify-capabilities`：实际运行各能力探针（检查器/单测/N026/N034/N035/N037/N038/N039 脚本）。
- `make_counterfactual.py`：生成反事实网络变体（如 `--mode ablate_pr001` 移除 PR001/N026/N039 相关节点/边），配合 `query.py --network <path>` 做上下文反事实测试；只生成到指定路径，不修改主网络。
- `test_network.py`：unittest 覆盖校验、位置、路径、反例、能力与查询 CLI。

## 数据模型

- **节点**：`intent`（初衷）、`question`、`experiment`、`result`、`conclusion`、`branch`、`capability`；含 `id/title/status/source_refs`（能力节点另含 `capability_scope/probe_commands`）。
- **状态语义（N045 最小实施；当前 meta.version=1.2）**：保留旧 `status` 兼容；有固定工程/科学裁定的节点另含可选字段 `engineering_status`（`PASS|PARTIAL|FAIL|PENDING|N/A`）、`scientific_status`（`SUPPORTED|SUPPORTED_LIMITED|REFUTED|INCONCLUSIVE|BLOCKED|N/A`）、`scope`（限域/适用范围）。`status=completed` 不再表示成功或科学裁定；`lifecycle` 字段未实施；未回填节点保持字段缺失。
- **状态**：`active`、`answered`、`completed`、`supported`、`supported_limited`、`refuted`、`stopped_partial`、`corrected`、`returned_limited`、`open_partial`、`open_not_started`、`verified_available`、`verified_prototype`。
- **边**：`expands`（问题展开）、`derives`（结果/缺口驱动）、`supports`（证据支持）、`corrects`（修正）、`leads_to`（失败后承接）、`returns_to`（成果回流）、`informs`（有限信息、不构成证明）。
- **分支**：`id/title/status/origin_refs/reason/node_refs`，用于记录主线、失败修正支线、原型支线与开放问题。

## 使用原则

- **AI 做科学推演和下一步选择**；网络只提供科学上下文、证据、失败路径、能力状态与查询，不自动选择问题。
- 新节点/边必须回链固定证据；无证据写 `UNKNOWN/GAP`，不补造关系。
- 失败/阴性/反例保留；能力必须区分 `verified_available`、`verified_prototype` 与失效/仅文档。
- 当前网络是种子，不是完整历史迁移；N001–N056 历史活动/过程与 N058/N060/N062 C 线研究节点已覆盖（N057 迁移/审计节点未入网；部分以结果/过程节点表示）；工具清单、lifecycle、部分分支归属与跨问题能力继承独立证据仍缺；未覆盖节点/关系保持缺失而非虚构。
- N045 未实施 `lifecycle`、未改变节点/边/能力拓扑、未升级任何科学裁定或 E6b；N046 仅迁入 N009 并新增 B_OPEN 分支/2 条回流边；N047 迁入 18 个剩余历史活动节点与最小连接边；N048 迁入 N043–N047，N051 迁入 N048–N050 并同步地图覆盖，N052 清理数据质量，N057 迁入 N051–N056 并记录能力继承审计（仅工具调用），N059 迁入 N058 与 Q_GAP04，N061 迁入 N060 与 Q_GAP04 关系，N063 迁入 N062 与 Q_GAP04 关系；均未改能力/旧节点/旧 status。

## 边界

本网络与查询工具通过不等于科学演化能力成立；E6b 仍 `partial`，MW-001 仍 `RECORDED`，GAP-01 未开始。它只验证“AI 所需的科研推演上下文可以机器可读、可查询、可核验、可继承”的第一步。
