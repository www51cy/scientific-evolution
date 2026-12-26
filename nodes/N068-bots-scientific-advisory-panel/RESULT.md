# N068 结果：`bots/` 长期独立科学顾问组合角色卡（G 组合）

> **对象契约**：类型=角色组合/结构工件节点结果；初衷=回应委方 2026-12-26 消息：把“G. 长期独立科学顾问组合”放到 `bots/`（复合角色卡）；职责=记录新增组合卡、入口登记、验证与裁定；边界=不改 CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF/BASELINE/历史/网络/既有裁定；不建平台/自动派发；不把组合卡当项目规范/E6b/自主证明。

## 1. 预注册与固定版本

- 预注册提交：`056b751ac37e6f98966d2e3b50de43828e451a77`；预注册：`056b751ac37e6f98966d2e3b50de43828e451a77:nodes/N068-bots-scientific-advisory-panel/PREREGISTRATION.md#sha256:605ff42708c9c1054b9a0bcdf1cddb44927e1e3cbce82d8fa89840917af463d6`。
- 固定源提交：`c066de03ee2b442d78af73af0f0016281f170ec5`。
- 产品/工程提交：`0088aa3212396315416cb91a8df5d12c6bc93482`；待复核结果提交：`4def297d2167f2609d90ff00bdc1c5de2967617e`；复核后修订提交：`3992ea79084287a304454a2bf215cdce6af55d77`。
- 独立复核（1/1 轮，I1）：`3992ea79084287a304454a2bf215cdce6af55d77:nodes/N068-bots-scientific-advisory-panel/REVIEW.md#sha256:b609671bf64c2bd21ca45277171f7bfcc591b7adb0a8512bb06de0f959f2adaf`（对象提交 `4def297...`）→ **`PARTIAL`**（6 MINOR、3 NOTE；核心目标/证据/保护文件/四项检查通过）。
- 修订记录：`3992ea79084287a304454a2bf215cdce6af55d77:nodes/N068-bots-scientific-advisory-panel/REVISION.md#sha256:730237150c32a8e876d678bdbb4525eacddc3e06c3c7cc364120f013c719d18a`。
- 阶段状态：`PARTIAL`（1/1 复核 PARTIAL；6 MINOR 已修订、3 NOTE 记录，未再复核，不签发 PASS）。

## 2. 实施摘要与固定引用

- 新增 `bots/scientific-advisory-panel.md`：`3992ea79084287a304454a2bf215cdce6af55d77:bots/scientific-advisory-panel.md#sha256:e3d299679d43447224c30478cd3d1756111bad3132112b44a4a6257babd38372`
  - 五角色：科学顾问（统筹科学判断/评价价值与方向）、独立科学审查员（发现实验设计/证据/推理漏洞）、红队审查员（反例/竞争性解释/隐藏人工依赖）、因果推断分析师（真变量/中介/因果链）、机制分析工程师（追踪程序/指针/寄存器/READ/WRITE/SEAL/BIRTH 等执行路径与机制；本仓库适配为脚本/网络/检查器/状态/证据链）。
  - 工作顺序 1–6：科学顾问明确科学问题 → 独立审查证据充分性 → 红队推翻/反例 → 因果分析师找区分性实验 → 机制工程师落实到实现/执行路径 → 按项目角色指派/授权代替科研经理作正式裁决；未获授权时仅提供建议供科研经理/委方裁决。
  - 权限边界：不擅自授权实验或修改冻结/规范/历史/旧证据；不把用户 PASS 当作独立核验；不为肯定进展弱化阴性结果；区分事实/推断/疑点/建议；与权威文档冲突以权威为准。
- `bots/README.md` 使用方式新增组合卡入口：`3992ea79084287a304454a2bf215cdce6af55d77:bots/README.md#sha256:2f8c586bbdbc12fa88f16663c4b3e1cc5c4f195dec9f1f77b0b42320c978198d`

## 3. 验证

- `python3 -B tools/check_docs.py` → OK。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (85 nodes, 115 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 20 tests OK。
- 未改 CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF/BASELINE/STRUCTURE/网络/历史/handoffs/子项目；未建自动平台/调度；既有单角色卡未改。

## 4. 边界与未证明事项

- 组合角色卡只定义角色组合/顺序/权限边界，不定义项目特有规范、预算或裁定阈值；不替代 `GOVERNANCE/AGENTS`；不证明科学能力、自主性、E6b 或 I2。
- 第 6 步“代替科研经理作正式裁决”已加“按项目角色指派/授权；未获授权时仅建议供科研经理/委方裁决”限定，不自动扩权。
- 角色组合实际效果（是否更能发现反例/区分性实验/机制证据、减少空转）待后续真实窗口/审计检验。
- 独立复核尚未进行。

## 5. 结果裁定（待独立复核）

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 `PARTIAL`：6 MINOR 已修订、3 NOTE 记录，按预算未再复核，不签发 PASS；后继新工作包须新预注册+新复核预算）。
- 科学/经验裁定：`N/A`（角色组合/结构节点）。
- 复核轮次与预算核对：1 / 1（已用尽）。
- 内部一致与外部/经验有效性分开：文档/结构/检查一致为工程证据；组合角色效果未验证。

## 6. 认识变化与对现行规则影响

- 认识变化：按委方要求把长期独立科学顾问组合作为复合角色卡放入 `bots/`（不放入 AGENTS）；与 N066/N067 角色/规范分层一致：`bots/` 放单角色与组合角色卡，`AGENTS.md` 放科研经理继承/增量准入判据与执行顺序，规范仍在治理文档。
- 对现行规则影响：`维持暂定`；不改正式规范/治理/预算/权限；角色卡本身可修订。
- 修订记录：无（预注册/旧记录未改）。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费委方 G 组合输入、N066/N067 角色卡分层原则、项目规范。
- 改变的决定：把长期独立科学顾问组合作为复合角色卡放入 `bots/`；保留项目规范回链与权限边界。
- 失败拒绝条件：若重复项目规范、扩权或把组合名当证明，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N067；来源：委方 2026-12-26 消息（G 组合）；`line_transition`：`none`。

## 8. 能力增量、目标距离与下一步

- 能力增量：`bots/scientific-advisory-panel.md` 组合卡 + README 入口；未新增科学能力/网络/平台。
- 目标距离：E6b `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；未证明自主持续闭环。
- 下一步出处：若复核 PASS，后续窗口/审计可按该组合模式工作并检验效果；下一实质研究仍按 N064 结果做 `query.py validate` 漏检修复/限定（另立预注册）。不自动执行。
