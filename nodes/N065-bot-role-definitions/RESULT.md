# N065 结果：`bots/` 角色职责卡（科研经理/独立复核/构造窗口）

> **对象契约**：类型=结构/协作工件节点结果；初衷=回应委方 2026-12-26 消息：补写科研经理等角色“做什么/输出什么/禁止什么”的操作职责卡，避免远端核验退化为格式文档检查循环；职责=记录新增 `bots/` 职责卡、STRUCTURE 登记、验证与裁定；边界=不替代 CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF；不改变既有裁定/预算/权限，不建平台/状态机/隐藏优先级；不证明科学能力/E6b/I2/自主闭环。

## 1. 预注册与固定版本

- 预注册提交：`f4f60ee7fbcee7c07d23c4b39c02399dc3825e06`；预注册：`f4f60ee7fbcee7c07d23c4b39c02399dc3825e06:nodes/N065-bot-role-definitions/PREREGISTRATION.md#sha256:6dec30c9cfdac324f1ad88ffc07bbb247e474c9fd5306349cf628e7511a63823`。
- 固定源提交：`5512caead2fdbd7d60a2296c23b7974db0532434`。
- 产品/工程提交：`e5d6ff23eae08884b6f5002c7b2efc8931cf3f2d`；待复核结果提交：`105d63a49d88ff4def66da47d20b23092d5d516b`；复核后修订提交：`9835fd2890d4b8305d3e60754ba0f2afa941abc1`。
- 独立复核（1/1 轮，I1）：`9835fd2890d4b8305d3e60754ba0f2afa941abc1:nodes/N065-bot-role-definitions/REVIEW.md#sha256:827097ec2400f0299becaf5e404a56f286cb041c025d8bea48ae27e0ac8a7aeb`（对象提交 `105d63a49d88ff4def66da47d20b23092d5d516b`）→ **`PARTIAL`**（无 BLOCKER/MAJOR；3 MINOR、1 NOTE；核心内容/证据/保护文件/测试通过）。
- 修订记录：`9835fd2890d4b8305d3e60754ba0f2afa941abc1:nodes/N065-bot-role-definitions/REVISION.md#sha256:ae6fac41846c476a452e86d819898d5467daaf81dad469fa0c798c9af22f6c37`。
- 阶段状态：`PARTIAL`（1/1 复核 PARTIAL；3 MINOR 文档/入口发现已修订但未再复核，不签发 PASS）。

## 2. 实施摘要与固定引用

新增 `bots/` 角色操作职责卡（非权威、可修订；角色由委方/科研经理指派）：
- 目录说明：`e5d6ff23eae08884b6f5002c7b2efc8931cf3f2d:bots/README.md#sha256:cf2491f4091fee59f60d194aa168929469c78edd7785d64aad6e401dcec361e8`
- 科研经理：`e5d6ff23eae08884b6f5002c7b2efc8931cf3f2d:bots/research-manager.md#sha256:c5885da44c13c3b3b6cf51f40813180a7a4b61703f7c25693df5e53e6216481f`（位置诊断；审计分级——科学有效性/证据完整性为 BLOCKER/MAJOR，纯文档格式 MINOR/NOTE 不单独阻断 PASS/不自动派生节点；每次裁决须≥3 候选后继比较 + 选择/排除理由 + 决策 trace；I2 门槛与独立性；拒绝对照与复评；禁止代签/伪造/扩权/隐藏优先级）
- 独立复核者：`e5d6ff23eae08884b6f5002c7b2efc8931cf3f2d:bots/reviewer.md#sha256:4cba52f73e4683cf3ad8e66b9f2b53467580e21df963fa4d31a10edcb71c95d8`（只读固定提交；声明 I1/I2；运行/复现；检查预注册忠实度、对照/误报/阴性、过度宣称、保护文件；严重度分级——纯格式 MINOR/NOTE 不单独阻断；预算 1/1 内）
- 构造窗口：`e5d6ff23eae08884b6f5002c7b2efc8931cf3f2d:bots/constructor.md#sha256:f32c5aa1b6d23f0601ce026842dbff8e1bf19a3f7e8dfb53cac31499b722834f`（预注册先于实施；位置自选研究保存 position/next/refuted 原始输出+候选≥3+选择 trace；提交前自查（标题/全提交号/状态表/GAP/范围/scope 逐字/测试）；不自我复核；预算内修订；不静默改历史）
- 结构登记：`e5d6ff23eae08884b6f5002c7b2efc8931cf3f2d:STRUCTURE.md#sha256:1f1afc06743d47e713a489163004398675c98cfab3ab9a0696cd290fef467865`（§2.1 增 `bots/` 条目、新增 §2.5 职责与非权威边界）。

关键点：不修改 `CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF/BASELINE`、历史节点、网络、handoffs、子项目；未建立自动 bot/派发/平台/状态机。

## 3. 验证

- `python3 -B tools/check_docs.py` → OK。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (85 nodes, 115 edges, 8 branches)`。
- `python3 -B -m unittest science.network.test_network -q` → 20 tests OK。
- 说明：`bots/` 为文档角色卡，无代码/自动化脚本；未执行角色卡中的审计/候选流程（角色卡是操作职责，不是执行结果）。

## 4. 边界与未证明事项

- 角色卡为暂定可修订操作工件；不替代规范/治理；与规范冲突以规范及固定记录为准；不改变任何既有裁定、预算、权限或既有节点 PARTIAL/REFUTED 状态。
- 角色卡本身不证明科学能力、自主性、E6b、I2、MW-001 REUSED 或自主连续闭环；远端核验能否因此改善需后续实际使用检验，当前无新科学结果。
- 未运行 I2；E6b 仍 `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；GAP-01 未开始；GAP-04/GAP-07 未关闭；MW-001 `RECORDED`。
- 独立复核尚未进行。

## 5. 结果裁定（待独立复核）

- 工程/治理验收：`PARTIAL`（1/1 轮独立复核 `PARTIAL`：角色卡/STRUCTURE/证据/保护文件/测试通过；3 MINOR 文档/入口发现已修订、1 NOTE 处理，按预算未再复核，不签发 PASS；后继新工作包须新预注册+新复核预算）。
- 科学/经验裁定：`N/A`（结构/协作工件节点，不产生新经验主张；不改变任何既有科学裁定）。
- 复核轮次与预算核对：1 / 1（已用尽）。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验提交链/哈希/保护文件/角色卡内容/测试；修订后版本未再覆盖。
- 内部一致与外部/经验有效性分开：文档/结构/检查一致为工程证据；角色卡实际效果未验证。

## 6. 认识变化与对现行规则影响

- 认识变化：明确补上科研经理/复核/构造三个角色的操作职责卡；把“科学优先审计、纯格式 MINOR 不循环阻断、候选≥3+决策 trace、位置自选需保存原始输出与选择记录”固定为可修订操作工件。
- 对现行规则影响：`维持暂定`；不修改正式规范/治理/预算/权限；角色卡本身可被后续证据修订。
- 修订记录：无内容/结构修订；复核后文档/入口修订见 `9835fd2890d4b8305d3e60754ba0f2afa941abc1:nodes/N065-bot-role-definitions/REVISION.md#sha256:ae6fac41846c476a452e86d819898d5467daaf81dad469fa0c798c9af22f6c37`。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N056–N064 审计/复核循环观察、N064 审计 §5.3-4/§7、HANDOFF §2 角色定义。
- 改变的决定：新增 `bots/` 角色卡并登记 STRUCTURE，补操作职责缺口；不建自动平台。
- 失败拒绝条件：若角色卡扩权/绕过治理、把格式 MINOR 继续当唯一阻断、不给候选比较/决策 trace、或把角色卡当 E6b/自主证明，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N064；来源：委方 2026-12-26 消息 + N056–N064 协作循环观察 + N064 审计 §5.3-4；`line_transition`：`none`。

## 8. 能力增量、目标距离与下一步

- 能力增量：4 个角色职责卡 + STRUCTURE §2.5 + 入口登记；未新增科学能力/网络节点/基线/自动平台。
- 目标距离：E6b 仍 `partial`；I2 未执行；GAP-01 未开始；MW-001 `RECORDED`；未证明自主持续闭环。
- 下一步出处：若复核 PASS，后续窗口按 `bots/research-manager.md` 与 `bots/constructor.md` 使用角色卡；下一实质研究按 N064 结果执行修复/限定 `query.py validate` 9 类漏检（另立预注册）或 C 线下一轮；角色卡实际效果待新审计检验。不自动执行。
