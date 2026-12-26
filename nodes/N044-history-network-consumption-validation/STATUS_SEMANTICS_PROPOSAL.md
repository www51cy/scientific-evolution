# N044 机器状态语义修正提案（不实施）

> **对象契约**：类型=提案；初衷=处理 N043 REVIEW 注记 1：`N032`/`N041` 的 `status=completed` 掩盖工程 PARTIAL / 科学 INCONCLUSIVE；职责=提出可追溯字段与迁移方案；边界=本提案不修改 `network.json`/查询/历史；实施须另预注册并复核。

## 1. 问题与证据

- N043 迁入节点 `N032`（工程 PARTIAL，无独立复核）与 `N041`（工程 PARTIAL；科学 `INCONCLUSIVE`）在 `network.json` 中 `status` 均为 `completed`；标题/摘要/`source_refs`/边理由保留原裁定，但仅按 `status` 过滤会丢失重要语义（N043 REVIEW 注记 1）。
- 现状 `status` 混合生命周期（active/completed/stopped）与科学/工程裁定（supported_limited/refuted/open_partial 等），无法表达“工程 PARTIAL + 科学 N/A/INCONCLUSIVE”或“限域”。
- 固定证据：`8232dd602f909080fdc1d786d5cd3f8e2226c88f:science/network/network.json#sha256:7b683528f66b4a165e8fe5ff6a267500d1c1907d79e5b6d36fdff3138a6e60e8`；N043 REVIEW `9c004604076d8122af6b15f67f3adc3cf1ac5800:nodes/N043-history-network-map-migration/REVIEW.md#sha256:1f75c6a6f78283a49efd103915dde436bc7f97ab287230b9219f5dedaf83f710`；N032/N041 固定 RESULT 见 `network.json` 对应 `source_refs`。

## 2. 提案（方案 C，推荐）

保留现有 `status` 字段语义不变（避免破坏全部旧查询/测试/反事实变体），新增可选字段：

| 字段 | 取值 | 含义 | 示例 |
|---|---|---|---|
| `lifecycle`（可选，新） | `active | completed | stopped | open` | 仅生命周期/是否已收尾 | N041=`completed`；N030=`stopped` |
| `engineering_status`（可选，新） | `PASS | PARTIAL | FAIL | PENDING | N/A` | 工程/治理验收（须与固定 RESULT 一致） | N041=`PARTIAL`；N042=`PASS` |
| `scientific_status`（可选，新） | `SUPPORTED | SUPPORTED_LIMITED | REFUTED | INCONCLUSIVE | BLOCKED | N/A` | 科学/经验裁定；限域放 scope 明示 | N026=`REFUTED`；N041=`INCONCLUSIVE`；N042=`N/A` |
| `scope`（可选，新） | 字符串 | 限域/适用范围，不得把限域写成一般性结论 | N039=`PR001 固定合成数据/有限方法语法` |
| `status`（旧） | 保留原值 | 向后兼容；新节点/修改节点应同时填新字段或注明 `status` 仅兼容别名 | 旧查询无需立即改 |

- **不建议**：直接把 `status` 改成 `inconclusive`/`partial` 等新枚举并全局替换；这会破坏现有 `query.py`/测试/反事实变体的既有语义，难以审计旧版本，且 `status` 词表本身未定义这些词。
- **迁移原则**：只对已有固定 RESULT 的节点回填新字段；字段值必须逐项匹配固定 RESULT/REVIEW；不改变标题、引用、边、能力；不覆盖旧 `status` 的历史含义；每个回填项在预注册中列旧/新与依据；版本升级需记录（`meta.version`）。
- **校验建议**：未来 `query.py validate` 可检查 `engineering_status`/`scientific_status` 与节点 source_refs 所在固定 RESULT 的文本一致（无法自动时至少人工复核并列为校验缺口）；`current_position` 可按 `scientific_status`/`engineering_status` 过滤，不把 `completed` 等同成功。
- **N032/N041 回填示例**（仅示例，未写入）：
  - N032：`lifecycle=completed`，`engineering_status=PARTIAL`，`scientific_status=N/A`。
  - N041：`lifecycle=completed`，`engineering_status=PARTIAL`，`scientific_status=INCONCLUSIVE`，`scope=两 AI 会话/PR001 消融，目标未变仅出处变化`。
  - `R_PR001`（N026 结果节点；网络无独立 `N026` 活动节点）：`lifecycle=completed`，`engineering_status=PASS`，`scientific_status=REFUTED`，`scope=PR001 固定合成数据`。
  - N039：`lifecycle=completed`，`engineering_status=PASS`，`scientific_status=SUPPORTED_LIMITED`，`scope=PR001 固定合成数据/有限方法语法`。

## 3. 风险与反证

- 增加字段可能使网络 schema 复杂化；若未来独立消费测试显示字段过多导致误读/维护负担，应回退到最小字段（先只补 `engineering_status`/`scientific_status`，`lifecycle` 可暂缓）。
- 若实现时把 `SUPPORTED_LIMITED` 简化为 `SUPPORTED` 或把 N041 `INCONCLUSIVE` 改写成 `FAIL`/`N/A`，则违反固定裁定，必须拒绝。
- 若校验只查字段存在而不核对固定 RESULT，仍可能产生假一致；需要人工/独立复核。
- 复评触发：下一次网络 schema 修订、任何状态字段回填、或消费测试发现状态误读时。

## 4. 实施前要求（若采纳）

1. 新节点预注册：字段定义、回填清单（每项旧/新/固定依据）、校验规则、测试、旧版本保留、边界；
2. 不修改 N032/N041/N026/N039 等固定 RESULT/REVIEW；
3. 更新 `science/network/README.md` 的数据模型与测试；
4. 1 轮独立上下文复核；通过前不切换查询默认行为。
