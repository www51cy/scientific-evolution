# N064 结果：网络校验器损坏检出边界——N015 故障注入方法的跨问题复用（给定条件下）

> **对象契约**：类型=经验研究节点结果；初衷=AI 从网络当前位置/缺口自选问题：复用 N015 单一故障注入方法检验 `query.py validate` 对网络数据损坏的检出边界；职责=记录方法迁移、21 例结果、结论、回流与裁定；边界=固定快照/给定条件下、非真实领域；不改 `query.py`/正式网络/规范/历史；不宣称 `MW-001 REUSED`/能力清单扩展/E6b/I2/自主闭环。

## 1. 预注册与固定版本

- 预注册提交：`e92718081acb9d211d0383eae368ab75808e5326`；预注册：`e92718081acb9d211d0383eae368ab75808e5326:nodes/N064-network-validator-fault-injection/PREREGISTRATION.md#sha256:324968280669f1b1f7b9dff3fab5b3bc004e58d4fcd9f9456a7865afd682aebd`。
- 固定源提交：`504fefa42da4cf475f697a85061a17b52761998e`。
- 产品/工程提交：`b5ade6179ff7743355752c5a06761d3105907510`。
- 阶段状态：`PENDING`（待 1 轮独立复核）。

## 2. 实验与结果（产品提交待固定）

- 实验脚本：`b5ade6179ff7743355752c5a06761d3105907510:nodes/N064-network-validator-fault-injection/run_network_fault_injection.py#sha256:e278d39c9c9f58d2d334dd46ba1e8d943f25c5ff624704aedd63cff29364c3d3`
- 机器结果：`b5ade6179ff7743355752c5a06761d3105907510:nodes/N064-network-validator-fault-injection/results.json#sha256:0c5e9a7f5038f90c451fae25f50078c617cf27c394b80609d8409673d804d449`
- 研究报告：`b5ade6179ff7743355752c5a06761d3105907510:nodes/N064-network-validator-fault-injection/EXPERIMENT.md#sha256:9e7d85c8ab5181b3a78dd0ca1f78937eef82208ae473266b0cb8252e3dc1c89f`
- 被检输入：固定源 `504fefa42da4cf475f697a85061a17b52761998e` 的 `science/network/network.json`（85 节点/115 边/8 分支/7 能力/8 探针，meta 1.2；sha `7183b73a...`）与 `science/network/query.py`（sha `bca1a33e...`）。
- 结果摘要（`results.json` 21 例）：
  - H1 干净基线：rc=0，`OK: network valid (85 nodes, 115 edges, 8 branches)` → 支持。
  - H2 检出（V1–V12）：12/12 rc≠0 检出（重复节点 id、删 ROOT、悬空边、分支未知引用、孤立非能力节点、坏 source_ref 格式、SHA 不匹配、非法 engineering_status/scientific_status、scope 非字符串、root_intent 不匹配、source_refs 为空）→ 支持。
  - H3 漏检（V13–V21）：9/9 rc=0 漏检（`current_position.open_questions` 未知引用、`refuted_paths` 未知引用、非法 edge type、缺 edge reason、非法 branch status、非法 node kind、缺 node title、重复边、meta.version 类型错误 999）→ 支持（实证校验器边界）。
  - H4 方法迁移：21/21 单变量注入在 `/tmp` 副本执行并产生可判定 rc/stderr；正式网络/工作区未改 → 支持。
  - 核心发现：`query.py validate` 的保证范围是结构/引用/状态/哈希子集；不检查 `current_position` 各引用是否存在、edge type/reason、branch status、node kind/title、重复边、meta.version。含这些损坏的网络仍返回 `OK: network valid`；网络“可核验”声明需限定到该子集，或修复 validate。
  - 方法复用：N015 单一故障注入/逐例隔离/预注册预测方法迁移到新对象（网络 JSON+校验器），为 I1 给定条件下方法复用证据；不宣称 `MW-001 REUSED`、能力清单扩展、`CAP_N015` 自动登记或科学能力。
- 结果回流：`CURRENT.md` GAP-07/事实表与 `PROJECT_MAP.md` GAP-07 更新 N064 结果与未关闭/待修复说明。

## 3. 边界与未证明事项

- 固定网络快照/21 类单一损坏/当前 validate 实现；未测组合损坏、误报、其他网络版本/仓库；非真实领域科学发现；不证明一般验证器安全性、科学能力、E6b、I2 或自主连续闭环。
- 本节点未改 `query.py`/正式网络/规范/历史/能力；是否修复 `validate`、登记 N015 工具进能力清单/更新 GAP-07 由后继有据预注册节点决定。
- 独立复核尚未进行。

## 4. 结果裁定（待独立复核）

- 工程/治理验收：`PENDING`（待 1 轮独立上下文 AI 复核）。
- 科学/经验裁定（预注册判据）：H1–H4 全部按预测 → `SUPPORTED_LIMITED`（仅限固定网络快照/21 类损坏/当前 validate；方法迁移为 I1 给定条件复用证据；非真实领域；不证明 E6b/I2/MW-001 REUSED/自主闭环）。
- 复核轮次与预算核对：0 / 1（待复核）。
- 内部一致与外部/经验有效性分开：脚本/结果/报告一致为工程证据；结果仅限固定快照/21 类损坏。

## 5. 认识变化与对现行规则影响

- 认识变化：首次以受控方法测出 `query.py validate` 的检出/漏检边界（检出 12 类、漏检 9 类），并完成 N015 方法向新对象的一次实际迁移；网络“可核验”仅覆盖结构子集，待修复或限定。
- 对现行规则影响：`维持暂定`；不改规范/基线/检查器/网络/历史；建议后继预注册修复 `validate` 或限定保证范围。
- 修订记录：无（预注册/旧记录未改）。

## 6. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N015 故障注入方法、N042 能力审计、GAP-07/网络位置。
- 改变的决定：AI 从当前位置自行选择“网络校验器损坏检出边界”研究并复用 N015 方法，而非重复检查器正则规则或等待外部指定。
- 失败拒绝条件：若方法无固定输入/无单变量隔离/无预注册预测、结果不回流、或把方法复用写成 `MW-001 REUSED`/能力继承/科学能力，则拒绝；后续修订按 §6.2。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N063；来源：AI 从网络当前位置/缺口自行选择（N015 方法 + GAP-07/网络校验器未测）；`line_transition`：`none`。

## 7. 能力增量、目标距离与下一步

- 能力增量：网络校验器故障注入脚本 + `results.json` + 实验报告 + 21 例边界结果 + GAP-07 回流；未新增网络节点/能力清单/基线。
- 目标距离：E6b 仍 `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；本次为 I1 给定条件下方法学研究，未形成自主连续闭环。
- 下一步出处：若复核 PASS，按结果另立预注册节点：修复 `query.py validate` 漏检项并补测试，或明确限定 validate 保证范围（不直接改 query.py）；后续可评估 N015 工具入能力清单/GAP-07 更新。不自动执行。
