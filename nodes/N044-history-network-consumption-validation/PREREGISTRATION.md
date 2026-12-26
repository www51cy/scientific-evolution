# N044 预注册：历史网络的无前史上下文消费验证与剩余缺口审计

> **对象契约**：类型=验证/审计节点；初衷=执行远端 N043 审计与 N044 后继裁决：验证更新后的科研推演网络能否被独立上下文窗口实际消费，恢复科学上下文与有出处的下一初衷，并核定剩余历史缺口/状态语义/数据质量；职责=固定输入、独立消费提示、判据、缺口与提案输出；边界=不改 CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/AGENTS/BASELINE/PROJECT_MAP/network.json/历史节点/子项目；不补造节点/边/能力；不把 I1 消费验证冒充 I2/外部人类审计；不自动选择下一步。

## 1. 起因、出处与承继

- 直接出处：远端 handoff `8232dd602f909080fdc1d786d5cd3f8e2226c88f:handoffs/20261226-n043-audit-and-n044-next-step.md#sha256:f19e532f3185c128896a95dc6310b07b1622a051172765a21162767f36fb936d` §6：下一步不以增加查询功能或节点/边数量为目标；优先验证更新后的网络能否被未参与 N043 的窗口实际消费，并支持准确恢复科学上下文与有出处后继推演；列 7 项 N044 候选任务。
- 固定源提交：`8232dd602f909080fdc1d786d5cd3f8e2226c88f`（N043 closure + 远端审计/N044 handoff 归档；N044 预注册前 main HEAD）。
- 参考固定输入：`PROJECT_MAP.md`、`science/network/network.json`、`CURRENT.md` 均取自固定源提交（完整文件级引用见 §1.1）。
- 继承假设及状态：N043 工程/治理限域 PASS 及 I1 复核结果为固定记录（非本节点复跑）；N042 审计草案的五份产物为历史输入；`MW-001` 仅 `RECORDED`；未证明 I2 无前史窗口。
- 分析单元与系统边界：固定源提交 `8232dd6` 的 CHARTER、CURRENT、PROJECT_MAP、network.json、network README、固定 nodes（只读）；独立消费窗口只能读取这些固定内容，不得读取本会话/构造窗口记忆或 N044 预注册/结果/提案。
- 对问题/框架本身的反证：若独立窗口无法仅凭固定输入恢复根初衷/主线支线/分叉/反证/能力/当前位置，或必须依赖隐藏记忆/外部叙述，或用时间顺序补因果，则“更新后的网络可被真实消费”未成立；若发现 N043 迁移新增错误边/状态误导，则记失败并保留证据，不静默修正。

### 1.1 固定输入引用

- 源提交：`8232dd602f909080fdc1d786d5cd3f8e2226c88f`。
- N043 审计/N044 handoff：`8232dd602f909080fdc1d786d5cd3f8e2226c88f:handoffs/20261226-n043-audit-and-n044-next-step.md#sha256:f19e532f3185c128896a95dc6310b07b1622a051172765a21162767f36fb936d`。
- handoffs 导航：`8232dd602f909080fdc1d786d5cd3f8e2226c88f:handoffs/README.md#sha256:124e1219e88f00c0b4c7fbd8c58e74143e0b2c009748b62f1b364e1562cd72af`。
- CURRENT：`8232dd602f909080fdc1d786d5cd3f8e2226c88f:CURRENT.md#sha256:879e93fbe32e8d62e4935d39f47609c408d5b77859cdea1ba1988c62dc470872`。
- PROJECT_MAP：`8232dd602f909080fdc1d786d5cd3f8e2226c88f:PROJECT_MAP.md#sha256:160ec6dbc02efe7d49f5078397132f44664393a05a5f78de1f1b88ac9db10f5e`。
- network.json：`8232dd602f909080fdc1d786d5cd3f8e2226c88f:science/network/network.json#sha256:7b683528f66b4a165e8fe5ff6a267500d1c1907d79e5b6d36fdff3138a6e60e8`。

## 2. 目标与操作范围

1. **剩余历史缺口审计**（`GAP_AUDIT.md`）：对照 N001–N043 固定节点、PROJECT_MAP、network.json，核定剩余未入图/未入网活动（N001–N003、N010–N018、N023–N025、N029、N034–N035 等），逐项列现有可用固定证据与缺失/UNKNOWN；不得补造活动节点/边。
2. **机器状态语义修正提案**（`STATUS_SEMANTICS_PROPOSAL.md`）：针对 N032/N041 `status=completed` 与固定 RESULT `PARTIAL/INCONCLUSIVE` 的差异，提出可追溯的字段/状态设计选项（如 `engineering_status`/`scientific_status`/`scope` 等），列修改范围、迁移风险、旧证据保留与预注册要求；本节点仅提案，不改 network.json。
3. **N042/N043 数据质量修订提案**（`DATA_QUALITY_PROPOSAL.md`）：逐项列 N043 REVIEW 7 条非阻塞注记与 N042 表格/叙述缺陷，给出“改什么/不改什么/旧证据如何保留/谁批准”的建议；本节点不静默改写已固定产物。
4. **handoff 导航核验**：核对 `handoffs/README.md` 是否已登记 `20261226-network-history-reconstruction.md` 与 `20261226-n043-audit-and-n044-next-step.md`；记录已满足/缺口，不重复改导航除非预注册。
5. **独立上下文消费验证**（`CONSUMPTION_TEST.md`）：启动 1 个独立上下文只读 AI 会话（I1，非本构造窗口；不是 I2），仅读固定源提交 `8232dd6` 的 CHARTER、CURRENT、PROJECT_MAP、network.json、network README 与固定 nodes；同一提示要求恢复：
   - 根初衷与元目标双维度；
   - 主线/支线/分叉原因/回流；
   - 反证/失败/阴性路径；
   - 机器能力形成/验证/范围/继承/当前剩余；
   - 当前科学位置与仍未知/缺口；
   - 下一初衷候选、网络出处、两个未选候选与可检验预测/失败条件。
   要求每项给固定引用（commit+path+sha256 或明确节点/字段）；不得依赖外部记忆/构造窗口。记录输出原文/摘要、与构造窗口历史对照，统计正确/遗漏/错误/无出处。
6. **后继推演对照**（`CONSUMPTION_TEST.md` §对照）：将独立窗口提出的下一初衷与 N042 `CURRENT_POSITION.md` 候选 A–D、N043 迁移结果对照；判断是否有出处、是否遗漏关键反证、是否产生无出处因果；若恢复错误/遗漏关键反证/无出处因果，则消费验证失败/部分失败，不签发 PASS。
7. **构造窗口消费**：结果/复核固定后，本节点记录对固定提交的消费；不冒充第二独立窗口验收（I1 独立性限制在 REVIEW 声明）。

## 3. 预期、判据与验证

- 预期交付物：`GAP_AUDIT.md`、`STATUS_SEMANTICS_PROPOSAL.md`、`DATA_QUALITY_PROPOSAL.md`、`CONSUMPTION_TEST.md`、`RESULT.md`、`REVIEW.md`；必要时小型只读覆盖核对脚本（不改地图/网络）。
- 成功标准：
  1. 预注册先于实施；保护文件/历史/子项目/网络/地图未改；
  2. 缺口审计逐项列固定证据/缺失，不补造；状态语义与数据质量提案有明确旧/新、风险、保留方式与审批路径；
  3. 独立消费窗口仅用固定输入（可核验其读取路径/输出引用），恢复结果与固定历史对照有量化/逐项判定；
  4. 至少正确恢复根初衷、主线/分支、N026 阴性/N041 INCONCLUSIVE、E6b partial、GAP-01 未开始、机器能力边界与当前缺口；不得依赖隐藏记忆；
  5. 下一初衷候选有固定出处，且区分原型/固定数据/真实领域；不得声称 E6b met/I2 验证；
  6. 1 轮独立上下文 AI 复核 PASS（I1；非外部人类/I2）；check_docs/5 工具单测/网络测试通过（若未改网络则确认未回归）。
- 失败/停止：消费窗口依赖外部/构造者记忆、遗漏关键反证/能力边界、产生无出处因果、或无法在固定输入中恢复主线/失败/能力；提案越界改写正式文件；保护文件/历史被改；复核未通过且预算内不能修正 → `PARTIAL/FAIL` 停止，保留证据。
- 复核预算 1 轮；独立上下文只读 AI（I1）；超预算停止，不签发 PASS。
- 预算：1 次缺口/提案审计 + 1 次独立上下文消费会话 + 1 轮复核；无新数据/平台/网络扩展。
- 禁止事项：不改保护文件/历史/地图/网络/子项目；不补造边/能力；不静默改 N042/N043 固定产物；不把 I1 消费当 I2/外部人类；不把恢复成功/E6b 当已 met；不自动选下一步。
- 修订规则：可修订但须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001` 读取（仍 `RECORDED`，不宣称 `REUSED`）；消费 N043 审计/N044 handoff、N042 审计、N043 REVIEW 7 条注记、固定节点/GAP、网络状态与能力边界。
- 改变的决定：暂停继续增加查询/节点/边，先做独立消费验证与剩余缺口/状态语义审计；仅提案，不改正式地图/网络。
- 失败反例拒绝条件：若独立消费无法只凭固定输入恢复关键上下文或依赖隐藏记忆，则拒绝“网络已可真实消费”主张；若提案把旧证据覆盖或用 completed 掩盖 PARTIAL/INCONCLUSIVE，则拒绝该提案。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N043（及 N043 审计/N044 handoff）；来源：handoff §6 与委方“执行下一步裁决”；`line_transition`：`none`。
