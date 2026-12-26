# N065 预注册：`bots/` 角色职责卡（科研经理/独立复核/构造窗口）

> **对象契约**：类型=结构/协作工件节点；初衷=回应委方 2026-12-26 消息“是不是你能他做什么的要求没有写好。或者说我们是不是要有一个bots的目录，写下科研经理职责，类似chatgpt_asm”：当前 `HANDOFF.md`/`AGENTS.md` 只有角色一句话定义，没有科研经理/复核者的操作职责卡，导致远端核验主要做事后静态文档查错、产出大量格式 MINOR 循环而非科学审查/后继方向选择；新增 `bots/` 角色职责卡以固定可操作职责与输出要求；职责=创建 `bots/README.md`、`bots/research-manager.md`、`bots/reviewer.md`、`bots/constructor.md`，在 `STRUCTURE.md` 登记 `bots/` 职责，入口同步，独立复核；边界=不替代 `CHARTER/DEFINITION/GOVERNANCE/AGENTS/HANDOFF`，不改变既有裁定/预算/权限，不建立自动派发/状态机/平台，不预装权重或隐藏优先级；角色卡本身暂定可修订。

## 1. 起因与固定出处

- 外部输入：委方 2026-12-26 消息（原文）：“是不是你能他做什么的要求没有写好。或者说我们是不是要有一个bots的目录，写下科研经理职责，类似chatgpt_asm”。按外部输入记录；仅作为新增角色职责卡的触发，不自动视为规范变更；当前证据支持“角色操作职责未明确写清”（HANDOFF §2 仅一行角色定义；近期 N056–N064 远端审计多为事后格式 MINOR，缺少前置科学审查/候选方向要求）。
- 固定源提交：`5512caead2fdbd7d60a2296c23b7974db0532434`（N065 预注册前 main HEAD）。
- 固定引用（均在 `5512cae...`）：
  - 远端审计新档：`5512caead2fdbd7d60a2296c23b7974db0532434:handoffs/20261226-n064-audit-and-next-step.md#sha256:facbc1219fac104eb6fb7b88c1be4abf596a7017578573ea98ded3d67a9b5ac7`（§5.3-4 指出 AI 自选缺决策 trace；§7 后继）。
  - `HANDOFF.md`：`5512caead2fdbd7d60a2296c23b7974db0532434:HANDOFF.md#sha256:68fc159ae2bd4d69a69e8ce4deb50fccae6a2ae8459afd5d7664d7e1b553deef`（角色一行定义；§2 角色与独立性）；`AGENTS.md` `5512caead2fdbd7d60a2296c23b7974db0532434:AGENTS.md#sha256:6e77337d10683cf413219e94bd4dc884c5ec6a85a22b21f7f31d57805d3bf950`；`STRUCTURE.md` `5512caead2fdbd7d60a2296c23b7974db0532434:STRUCTURE.md#sha256:272b8ce95b8952965fc0ebe19a0f6b19130208ca5b28e852527dba36ef87acfd`；`GOVERNANCE.md` `5512caead2fdbd7d60a2296c23b7974db0532434:GOVERNANCE.md#sha256:fa4eb3aef1526f9e468c495dfa2d73a54a03f002900a7a4fe899fac71660bb01`；`CHARTER.md` `5512caead2fdbd7d60a2296c23b7974db0532434:CHARTER.md#sha256:737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0`。
- 继承事实：N064 `PARTIAL`/`SUPPORTED_LIMITED`（固定网络/21 类损坏/当前 validate；12 检出/9 漏检；方法迁移为 I1 给定条件证据；未证明 E6b/I2/MW-001 REUSED/自主闭环）；Q_GAP04 open_partial；GAP-04/GAP-07 未关闭；N062/N063 限域；I2 `NOT EXECUTED/NOT SATISFIED`。

## 2. 实施范围

1. 新增 `bots/README.md`：说明 `bots/` 是**角色操作职责卡目录**（非权威、不替代治理/交接/规范；角色由委方/科研经理指派；每张卡只固定“职责、输入、输出、禁止事项、质量门槛”；可修订，须记录旧/新）。
2. 新增 `bots/research-manager.md`（科研经理职责卡）：
   - 使命：围绕根初衷推进真实科研演化（A 科学网络/B 自主性验证/C 真实演化闭环），防止验证/文档/节点计数取代科学；
   - 输入：固定提交、`query.py position/next/refuted/branches/capabilities`、最近节点 RESULT/REVIEW/REVISION、CURRENT/PROJECT_MAP 缺口、handoffs；
   - 职责与输出：
     - 位置诊断（先读网络/CURRENT 缺口，不只看文件清单）；
     - 审计分层：科学有效性（可证伪性、对照/反事实、误报/阴性保留、外推边界、过度宣称）和证据完整性优先列为 BLOCKER/MAJOR；纯文档格式/标题/缩写/摘要同步列 MINOR/NOTE，**不单独作为否定 PASS 或自动派生新节点的唯一理由**（除非预注册将其列为成败判据或影响事实/可核验性）；
     - 候选后继：每次裁决须给出至少 3 个候选后续研究问题并比较（出处、区分性预测、可执行干预、失败条件、资源/可行性、可产生的新认识增量），记录实际选择、排除理由与决策 trace；不得只给一个“下一步”清单或把选择推回委方；
     - 角色/独立性/I2 门槛：不把 I1 当 I2，不在无隔离环境/I2 执行预注册/复核前启动 I2，不把准备包/节点/网络当科学能力/E6b；
     - 拒绝性结论须给否证/反例条件、复评触发；
     - 审计输出固定格式（裁定表、发现严重度、检查/复算范围、候选比较与选择、剩余风险）；
   - 禁止：伪造数据/证据/复现；用文档格式 MINOR 循环拖延实质裁决；替构造窗口/复核者代签；预装权重/隐藏优先级；无限扩张管理轮次。
3. 新增 `bots/reviewer.md`（独立复核者职责卡）：只读固定 commit；声明 I1/I2 独立性；运行预注册要求的测试/复现/反例；检查预注册忠实度、对照/误报/阴性保留、过度宣称、保护文件、证据引用；输出 `PASS/PARTIAL/FAIL` 与 BLOCKER/MAJOR/MINOR/NOTE；纯格式瑕疵记 MINOR/NOTE 且不单独阻断，除非影响事实/可核验性或预注册判据；不改写起草者证据；预算 1/1 内完成。
4. 新增 `bots/constructor.md`（构造窗口职责卡）：先预注册后实施；位置自选研究需保存 position/next/refuted 原始输出、候选集合、比较与排除理由、选择 trace；提交前自查（标题无“待固定”、提交号全 40 位、CURRENT/GAP/范围/状态表同步、scope 逐字、测试实跑）；不自我独立复核；保留旧记录；复核后按预算修订/收口；不静默改历史。
5. 更新 `STRUCTURE.md` §2 增加 `bots/` 职责小节（角色操作职责卡，非权威、可修订，不替代 HANDOFF/AGENTS/GOVERNANCE）；更新 `README.md`/`CURRENT.md` 节点状态。
6. **不做**：不改 `CHARTER.md`/`DEFINITION.md`/`GOVERNANCE.md`/`AGENTS.md`/`HANDOFF.md`/`BASELINE.md`/历史节点/网络/handoffs/子项目；不建立自动 bot/派发/平台/状态机；不删除旧记录；不启动 I2/B 线/C 线下一轮；不宣称角色卡本身证明自主或 E6b。

## 3. 判据、预算与边界

- 成功标准：预注册先于实施；4 个 `bots/` 文件与 STRUCTURE/入口更新；职责含“候选≥3及选择 trace、审计科学优先/格式不单独阻断、I2 门槛、拒绝性否证与复评、禁止事项”；保护文件未改（除 STRUCTURE/README/CURRENT 允许）；`check_docs`、`tools.test_check_docs`、网络 validate、网络测试通过；1 轮独立上下文 AI 复核 PASS（I1）。
- 失败/停止：越界改规范/历史/网络、未写清候选比较/严重度/独立性边界、复核未 PASS → `PARTIAL/FAIL` 保留记录。
- 复核预算：1 轮（I1）；超预算停止，不追加。
- 禁止事项：角色卡不得成为不可修订规则；不得预装隐藏优先级/权重/自动选择；不得以角色卡扩权/绕过预注册/复核；不伪造测试/结果；不静默改预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费近期 N056–N064 审计/复核循环的观察、N064 审计 §5.3-4/§7、HANDOFF §2 角色定义。
- 改变的决定：补角色操作职责卡（科研经理/复核/构造），把“科学审查优先、候选比较与选择 trace、格式 MINOR 不循环阻断”写入职责；不新建平台或自动 bot。
- 失败拒绝条件：若角色卡把格式/文档瑕疵继续当唯一阻断、不给候选比较与决策 trace、扩权或绕过治理、或把角色卡当 E6b/自主证明，则拒绝并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N064；来源：委方 2026-12-26 消息 + N056–N064 协作循环观察 + N064 审计 §5.3-4；`line_transition`：`none`。
