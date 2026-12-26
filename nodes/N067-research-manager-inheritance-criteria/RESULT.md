# N067 结果：科研经理角色级科研继承/增量准入判据（参考 chatgpt_asm/AGENTS.md 适配）

> **对象契约**：类型=执行规范/角色定义修订节点结果；初衷=回应委方 2026-12-26 反馈：chatgpt_asm 对科研经理的定位好在有主线/支线/分叉判据与思考（AGENTS.md「科研继承的强制入口与结束条件」+§58 五问）；职责=记录 AGENTS.md 新节、角色卡回链、验证与裁定；边界=不改 CHARTER/DEFINITION/GOVERNANCE/HANDOFF/BASELINE/网络/历史/既有裁定；不把外部参考当本仓库权威；不建表格/平台/管理流程。

## 1. 预注册与固定版本

- 预注册（复核后修订版）：`4ba789a598121954a93ef6b54827d2513539d7c5:nodes/N067-research-manager-inheritance-criteria/PREREGISTRATION.md#sha256:48d19a5a3b6d78fa7171dd49b9faae3add83a5f2e472c6352cdbfcc4915223e5`（原版 `267e645...` sha `cc2d1bff...` 保留于 git 历史）。
- 固定源提交：`30594f7371e80eaa3e0fdf15c27410ee776f83b8`。
- 产品/工程提交：`a1c9ae2a1b38f06530b1f21545c83ddad7db547f`；待复核结果提交：`4604eacae3011347cc837f0f022b0ec9340717cc`；复核后修订提交：`4ba789a598121954a93ef6b54827d2513539d7c5`。
- 独立复核（1/1 轮，I1）：`4ba789a598121954a93ef6b54827d2513539d7c5:nodes/N067-research-manager-inheritance-criteria/REVIEW.md#sha256:56f89c1654eb55f0b261f15cbf0852b79bb900d6989190467c4cb4b6da274506`（对象提交 `4604eac...`）→ **`PARTIAL`**（4 MINOR、2 NOTE；实质内容/角色卡回链/保护文件/四项检查通过）。
- 修订记录：`4ba789a598121954a93ef6b54827d2513539d7c5:nodes/N067-research-manager-inheritance-criteria/REVISION.md#sha256:433bfed12a0e89eef399a36a1704ac96bc510461f4cbe8dd23088c6078668965`。
- 阶段状态：`PARTIAL`（1/1 复核 PARTIAL；4 MINOR 已修订、2 NOTE 记录，未再复核，不签发 PASS）。

## 2. 实施摘要与固定引用

- `AGENTS.md` 新增小节「科研经理角色与科研继承/增量准入（暂定、可按治理修订）」：`4ba789a598121954a93ef6b54827d2513539d7c5:AGENTS.md#sha256:852c07c2804c0b997306c373d1f8c04b1528f9e8ae6deb93732dcb29cd79f4f1`
  - 角色定位：科研经理是整体科研方向的责任研究者；以目标/事实/反证为基础主动发现问题、综合知识、提出方向与构造、组织研究与独立复核；不以任务完成/流程闭合/节点文档检查器通过代替科研进步；事实可修正判断；决策随事实发展。
  - 主线/支线/分叉与关系判据：对主线/支线/分叉/逻辑断点负责；重大路线变化同步 PROJECT_MAP/CURRENT；每个节点关系说明为何存在、继承/改变了什么、为何产生后继；区分关系类型；无证据关系保持未知、不补造因果；停止/反证路线保留为有界反证；路线转换检查仅凭仓库能否恢复目标、证据边界、问题/反证、下一步与停止路线。
  - 增量准入五问（方向/构造决策前在裁决/预注册记录，不另建表格/流程）：为什么上一步产生这一步；继承了什么；解决什么新科学问题/增量；成功后增加什么真实能力/认识（验收/停止/阳性改变决定）；失败/反证如何修正认识/构造/方向。
  - 方法资产跨轮继承：读取适用方法/反证，记录方法编号、消费证据/代码与因此改变的决定；不同问题实际复用有结果才 REUSED，否则 RECORDED；失败转拒绝条件。
  - 边界：项目特有术语/门禁/预算/裁定阈值仍以 CHARTER/DEFINITION/GOVERNANCE 与固定为准；不改变既有状态/权限/预算；不建平台/表格/自动流程；本节可依治理修订；来源为 chatgpt_asm/AGENTS.md 外部参考适配，外部文本非本仓库权威。
- `bots/research-manager.md`：`4ba789a598121954a93ef6b54827d2513539d7c5:bots/research-manager.md#sha256:1ebaa3189ef8f57289983c7e77e320663a30924e3a82a26e8ecba19f01608dfe`
  - 角色定位补“整体科研方向责任研究者”；对主线/支线/分叉/逻辑断点/路线转换判断按 `AGENTS.md` 该节执行（含五问），角色卡不复述规范细节；状态理解含主线/支线依据与停止/反证路线；保留不复制项目特定规范、冲突以规范为准的边界。

## 3. 验证

- `python3 -B tools/check_docs.py` → OK。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (85 nodes, 115 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 20 tests OK。
- 未改 CHARTER/DEFINITION/GOVERNANCE/HANDOFF/BASELINE/STRUCTURE/网络/历史/handoffs/子项目；未建表格/平台；外部 chatgpt_asm 未作为权威或入库证据。

## 4. 边界与未证明事项

- 本节点只增角色级科研继承/增量准入判据与角色卡回链；不产生新经验结果、不改变 E6b/I2/MW-001/GAP 状态；未验证角色卡/五问实际行为效果（须后续窗口/审计检验）。
- 五问/线判据为暂定可修订执行规范；实际科研选择是否按五问执行需在后续节点记录中检验，不因写入即宣称已落实。
- 独立复核尚未进行。

## 5. 结果裁定（待独立复核）

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 `PARTIAL`：4 MINOR 已修订、2 NOTE 记录，按预算未再复核，不签发 PASS；后继新工作包须新预注册+新复核预算）。
- 科学/经验裁定：`N/A`（规范/角色定义节点）。
- 复核轮次与预算核对：1 / 1（已用尽）。
- 内部一致与外部/经验有效性分开：文档/结构/检查一致为工程证据；角色/五问执行效果未验证。

## 6. 认识变化与对现行规则影响

- 认识变化：采纳 chatgpt_asm/AGENTS.md“科研经理方向责任 + 主线/支线/分叉判据 + 继承/增量准入五问 + 方法资产继承”作为外部参考适配写入本仓库 AGENTS.md；角色卡只回链、不复制；与 N066“角色卡不承载项目规范”并行：五问/继承判据属于执行规范（AGENTS），角色卡只定义角色并指向规范。
- 对现行规则影响：`维持暂定`；新增 AGENTS 小节可依治理修订；不改 CHARTER/DEFINITION/GOVERNANCE/预算/历史/裁定。
- 修订记录：无（预注册/旧记录未改）。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N066 角色卡分离原则、委方反馈、外部参考 chatgpt_asm/AGENTS.md（外部输入，非权威）。
- 改变的决定：补入科研经理角色级科研方向责任/继承/五问判据到 AGENTS.md，角色卡回链；不把项目特定 E6b/I2/A-B-C/GAP 阈值写回角色卡。
- 失败拒绝条件：若把外部参考当权威、角色卡再次混入项目特定规范、或新增形式化表格/管理平台，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N066；来源：委方 2026-12-26 消息 + chatgpt_asm/AGENTS.md 外部参考；`line_transition`：`none`。

## 8. 能力增量、目标距离与下一步

- 能力增量：AGENTS.md 科研经理/科研继承/五问节 + 角色卡回链；未新增科学能力/网络/平台。
- 目标距离：E6b `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；未证明自主持续闭环。
- 下一步出处：若复核 PASS，后续窗口按新 AGENTS 节执行方向裁决五问与线继承；下一实质研究仍按 N064 结果做 query.py validate 漏检修复/限定（另立预注册）。不自动执行。
