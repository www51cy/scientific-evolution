# N042 关系候选表：N001–N041（及 N042 入口）

> **对象契约**：类型=关系候选审计草案；初衷=在改写正式地图/网络前，逐条区分“由结果/缺口导致”“提供信息/继承”“仅时间先后”；职责=列双方、类型、固定证据、理由、反证/替代解释与状态；边界=不补造因果边，不把编号/时间顺序当因果；正式地图/网络修订须另行预注册+复核。

## 1. 规则与状态

- 关系类型沿用 `PROJECT_MAP.md`：`E` 展开、`D` 裁决/结果驱动、`I` 继承/实际进入产物、`N` 同一冻结规则内自然历程（当前无证据，不登记）；另标 `D 纠正`。
- 判定只看预注册/结果的明确引用、实际消费文件或代码 import；仅有编号相邻/时间顺序不登记关系。
- 状态：`SUPPORTED_BY_RECORD`（固定记录明确写出前因→后继且后继产物消费）；`CANDIDATE`（有部分证据但外部触发/多因/仅数据/概念需保留替代解释）；`UNKNOWN/GAP`（缺证据）。

## 2. 已支持/候选关系

| 关系 | 类型 | 理由/实际消费 | 反证/替代解释 | 状态 | 固定证据 |
|---|---|---|---|---|---|
| ROOT→N001 | E 展开 | 从根目标“科学演化系统如何实现”展开定义/判据 | 根目标+定义产出 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N001-define-scientific-evolution/PREREGISTRATION.md#sha256:11119de15c7bf133e8de5a412ed1efdd289808636eec4030c6edfd98d264a06e |
| N001→N002 | I/E | 定义 E1–E6 作治理输入 | 治理规则引用定义 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N002-governance/PREREGISTRATION.md#sha256:294d0d2e5a3cbb0e3b97755596950d77226e56f099d1275baf3be923a844f1fe |
| N001+N002→N003 | I/E | 定义与治理推出目录/子项目职责 | 结构文档引用定义/治理 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N003-structure/PREREGISTRATION.md#sha256:7fd8a3ebb0dcfd2d21d0bb44e682e2d2009ea6a44d27847e57bea5e8a3356d81 |
| N004→N005→N006 | D/I | N004/N005 复核 PARTIAL 阻断依次引出修复节点 | N005/N006 预注册直接引用前序 REVIEW/RESULT | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N005-provenance-fix/PREREGISTRATION.md#sha256:f2d77ed95be17b5616caa1e36995fc842f19af4a55a54a11ddafcdf6a75da18e ; f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N006-provenance-completion/PREREGISTRATION.md#sha256:b57a3baf321eeb0e247906579aa237b7d556eb8b8512b8417ff8d4d9052db9eb |
| N007→N008 | D/I | N007 模板缺口 PARTIAL 引出 N008 模板修复 | N008 预注册引用 N007 复核 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N008-hash-template-fix/PREREGISTRATION.md#sha256:7a9955139654697d8d3b554d238a4aae47919880b4e084f5cf99a362c706ba72 |
| N009→N010 | I | N010 评估沿用 N009 §6.4 的可推翻拒绝条件 | N010 预注册明确引用 N009 §6.4 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N010-five-question-evaluation/PREREGISTRATION.md#sha256:04114874e5ef1cf9debee5f048ccaa16152b2833e8891feac15aa696694bd3d9 |
| N010→N011 | D/I | N010 引用/审计精度 PARTIAL 引出 N011 修复 | N011 预注册引用 N010 REVIEW/RESULT | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N011-five-question-evaluation-fix/PREREGISTRATION.md#sha256:5242cc5f83e4eaa9c55c17294fc7a87982ebcf8b1fc944b356aa63bde410bde4 |
| N012→N013 | D/I | N012 复核缺口+文档漂移引出检查器/默认只读规则 | N013 预注册列出 N012 复核与漂移事实 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N013-root-docs-check/PREREGISTRATION.md#sha256:d5d650680c3c6ee9f525a66160debd782b1227de7db220e124bb08d87900f182 |
| N013→N015 | D/I | 检查器 fail-open/覆盖缺口引出固定快照九类缺陷试验 | N015 预注册引用 N013 复核缺口 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N015-first-empirical-cycle/PREREGISTRATION.md#sha256:5bd67da3474a844e720af884dc88341f8efbd035dc6c622968ac891f5fc9b42c |
| N016→N017 | D/I | N016 入口不一致 PARTIAL 引出 N017 修复与基线 v2 | N017 预注册引用 N016 REVIEW/RESULT | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N017-autonomy-e6-fix/PREREGISTRATION.md#sha256:632565e7b10fc87c18d35b035ab9676769c090ecec5a57319e0c58b9799a7f96 |
| N018→N019 | D 纠正 | N018 地图把系统自身历史标 non_science_history，委方纠正后 N019 修正 | N019 预注册引用 N018 地图错误 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N019-map-actual-evolution/PREREGISTRATION.md#sha256:7b8b325c5642a0fc29f8f421c16103217d4d601299d2f498f33abc11fb774707 |
| N019→N020→N021→N022 | D/I | N019/N020/N021 连续 PARTIAL 阻断引出后继修复；N022 统一入口 | 各后继预注册引用前序 REVIEW/RESULT | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N020-map-evidence-fix/PREREGISTRATION.md#sha256:d30ae1066ec60eda632eed6e2dbdf4ab74e0edb692be83679d01f396c64602b7 ; f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N021-entry-fix/PREREGISTRATION.md#sha256:cd68d6f4bd6fc0ca02639b47c7bad447b143f57625ff087f5f35118856700ce6 ; f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N022-state-cleanup/PREREGISTRATION.md#sha256:6d261a36ca38d7b80e76bb780e8c762c837156fd038de428732175d67d4d63c9 |
| N024→N025 | D/I | N024 复核/结果指出 STRUCTURE 未定义 handoffs/，N025 补职责 | N025 预注册引用 N024 报告/结果 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N025-handoffs-structure/PREREGISTRATION.md#sha256:c4f1a3908e447720a4876d55f926fa01a481b45772b3a5bdec9e703da2f68038 |
| N024+N027(handoff)→N029 | D/I | 中央索引状态滞后反复出现，N029 改纯导航+构造追加消费 | N029 预注册列举 N027/N024 索引滞后事实；N027 为任务非节点 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N029-handoff-state-protocol/PREREGISTRATION.md#sha256:f2f84a4baf7319167a8afa022bd10b2c1fce9565e7adf9bbe4191d5c3dd21a09 |
| N025→N026 | D/I（部分） | N025 给出回到 PR001/GAP 方向；N026 主要出处是 PR001 固定结果 | N026 预注册以 PR001 为主，N025 只提供方向 | CANDIDATE（部分） | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N026-pr001-successor-cycle/PREREGISTRATION.md#sha256:1361a6fa36fef25eb6c642ee6b640888827ab922f0b894871bc8ca850fb44bf0 |
| N030→N031 | D/I | N030 复核阻断（N025/N029 线归属冲突）引出 N031 修正并建 v6 | N031 预注册引用 N030 REVIEW/RESULT | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N031-baseline-v6-map-fix/PREREGISTRATION.md#sha256:d12412c4701321a437d44fc84966c2e7e449dac1edd2fe0099ef94b6b10f9d10 |
| N030/N031→N032 | D（候选） | N032 审计覆盖 N030/N031 遗留地图归因/覆盖缺口；直接触发是委方全项目审计指令 | N032 预注册写委方指令+入口/基线残留；未把 N031 写成唯一原因 | CANDIDATE（D，外部触发主导） | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N032-repository-integrity-audit/PREREGISTRATION.md#sha256:098022de316a1f73b3b9eda37046b3275f658907fcbdfcf7c61e14a0b78cabe2 |
| N032→N033 | D/I | N032 审计下一步+N028 缺口引出设计提案 | N033 预注册引用 N032 审计 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N033-scientific-evolution-design/PREREGISTRATION.md#sha256:bf79d29aabcbc880ef0e6d463e77dc45f5e94dbdb9ca052fd0a6164b9541dce3 |
| N032/audit→N036 | D/I | N032 审计下一步+远端审计 D1–D4 引出合并修复与基线 v7 | N036 预注册直接引用审计 §4/§6 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N036-consistency-merge/PREREGISTRATION.md#sha256:1f60dfeb98a7d5c014fc3c8c329c176fb6739dd3b4d81dda92623af339db696a |
| N033→N034 | D/I | N033 的 E1–E6 因果干预矩阵进入 N034 实验设计 | N034 预注册引用 N033 设计 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N034-causal-loop-experiment/PREREGISTRATION.md#sha256:47dc927ea1c4aca4a960ae9c8b1cc3f20363f3a6ffdb914c80981ea8a96351f8 |
| N033→N036 | I/D | N036 消费 N033 REVIEW 九项修订并作裁决；未采纳设计为权威 | N036 预注册/RESULT 明确处理九项修订 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N036-consistency-merge/RESULT.md#sha256:060a021bdb6c5017123635c9dfa106e48d4da089845d0151b12d246b66b590fb |
| N034→N035 | D/I | N034 固定假设空间闭环后推进到反例/反思/自修订思维原型 | N035 预注册引用 N034 结果与委方思维澄清 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N035-thinking-evolution-prototype/PREREGISTRATION.md#sha256:fb0db2411a1da77412051b253a3f223d9e9ae8883f517e075524087a47f75bf8 |
| N036→N037 | D/I | N036 下一步：停止纯治理、推进多候选问题/方法选择 | N037 预注册引用 N036 下一步 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N037-method-question-selection/PREREGISTRATION.md#sha256:ffdca580547802de9416b45f17e578a71d5f4b82405159bb6d6bf7276aa54d18 |
| N037/audit→N038 | D/I | N037 审计指出变化固定/边际 EIG 耦合，引出全联合变化检测 | N038 预注册引用 AUDIT-022f3d1 §4.3/§7 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N038-full-joint-change-detection/PREREGISTRATION.md#sha256:af48eb147635f5c8a594f96f22bc5fab01c8f0079d6d8564166fb9dc9fec5637 |
| N038/audit→N039 | D/I | N038 审计提出停止同构玩具、拆分 A/B、优先 PR001 固定阴性证据 | N039 预注册引用 AUDIT-8b06ae2 §7 + PR001 固定输入 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N039-pr001-method-selection/PREREGISTRATION.md#sha256:44a7d4fdc25eb2e80b4a6f13dede600af605a23f3f5e705067d283ed2d55ed5a |
| N039/audit→N040 | D（部分） | N039 审计建议停止 PR001 微调并拆分 A/B；同时委方科研推演网络定义是决定性新出处 | N040 预注册同时列委方定义与 N039 审计，非 N039 单一因果 | CANDIDATE（D，外部委方主导） | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N040-research-network-core/PREREGISTRATION.md#sha256:c64dd84febd347ace624bb6c2ffedb88760a264c5fc0376fcdab6c37a8d948ee |
| N040→N041 | D/I | N040 结果下一步（修正/使用/反事实/迁移）引出 N041 | N041 预注册直接引用 N040 RESULT §7 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N041-network-use-counterfactual/PREREGISTRATION.md#sha256:1506145c3396d9a925c907484d081ba5729afea29a528d8df966b3c20c22a650 |
| N015/N026/N034/N035/N037/N038/N039→N040 | I（能力/原型进入清单） | N040 将可执行脚本/检查器登记为能力节点并实际探针运行 | N040 预注册能力清单与 verify-capabilities 固定结果 | SUPPORTED_BY_RECORD | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N040-research-network-core/RESULT.md#sha256:47ccbee685d1b1c4d654918e1735573ea0a7a30858875b7beac0fc1ebf377e12 |
| N026→N039 | I（仅固定数据/证据） | N039 使用同一 PR001 固定 CSV/结果作输入；未 import/调用 N026 分析脚本 | 两节点 script 无相互 import；PR001 固定输入 hash 见各自 prereg | CANDIDATE（I 数据，非代码继承） | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N039-pr001-method-selection/PREREGISTRATION.md#sha256:44a7d4fdc25eb2e80b4a6f13dede600af605a23f3f5e705067d283ed2d55ed5a |
| N034→N035/N035→N037/N037→N038 | I（概念/对照设计，非代码） | 后继原型引用前序机制/对照缺陷设计新实验；脚本各自独立实现 | 各脚本 import 仅标准库；预注册/结果有概念引用 | CANDIDATE（I 概念，无代码 import） | f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N035-thinking-evolution-prototype/PREREGISTRATION.md#sha256:fb0db2411a1da77412051b253a3f223d9e9ae8883f517e075524087a47f75bf8 |

## 3. 不登记为实线的歧义与 UNKNOWN/GAP

| 候选/问题 | 判断 | 依据与替代解释 | 状态/触发 |
|---|---|---|---|
| N014→N017/N018/N022/N023/N031/N036 基线版本链 | I（产物版本继承），非节点因果 | N014 建立基线升级规则；后续节点按规则写入 v2–v7；不能写成 N014 导致每个节点。 | SUPPORTED_BY_RECORD（仅规则/版本继承） |
| N026→N039 代码复用 | 不成立 | N039 使用 PR001 固定数据，但脚本独立实现；无 import/调用 N026 脚本。 | UNKNOWN/无证据（仅数据/证据继承） |
| N034→N037/N038 代码复用 | 不成立为代码继承 | 各原型脚本仅 import 标准库，无跨节点 import；概念/对照设计有引用。 | CANDIDATE（概念继承） |
| N036→N040/N041 地图/网络登记 | 缺失 | N036 自身未入 PROJECT_MAP；N036–N041 未入图；N040/N041 仅 N037/N038 结果节点与能力在网络中。 | GAP（待正式修订建议） |
| N019 线表 node_refs | 缺失 | N019 节点表归 L007，但 L007 线表 node_refs 未列 N019；需核对后修。 | GAP（地图缺口） |
| N001–N003 复核轮次 3/2/2 超预算 1 | 历史偏差保留 | GAP-05；不因后续 PASS 追认或删除；未找到当时偏差裁定。 | UNKNOWN（偏差裁定缺失） |
| N027/N028 handoff 任务 | 非节点 | 是 handoff 任务编号，不写入节点账；任务存在≠节点已执行/消费。 | DOCUMENTED（handoffs/） |
| N024/N032 独立复核 | 记录形态不完整 | N024 无节点内 REVIEW.md（复核报告在 handoffs/ 并经更正）；N032 无独立复核。 | UNKNOWN/PARTIAL（不冒充独立复核） |
| N041→AI 选择因果 | 未证明 | 两 AI 会话均选 Q_E6B，仅出处变化；无法证明选择受关键证据消融影响。 | INCONCLUSIVE（负向/限域） |

## 4. 对正式地图/网络的最小修订建议（仅建议，未实施）

1. **PROJECT_MAP**：在下一地图修订节点中补 N036–N042 节点行与线归属（按固定 RESULT 的 `line_role/line_id`，不按主题猜）；补 L001/L007 线表 node_refs 中缺失的 N019/N036–N042；补 N032→N036、N033→N036、N036→N037、N037→N038、N038→N039、N039→N040、N040→N041、N041→N042 等关系（标外部触发/多因，不写成单一因果）；保留旧失败记录。
2. **network.json**：先迁入有明确关系的 N036（基线 v7/地图修复）、N040（网络核心）、N041（AI 使用/反事实）活动节点与边；N033–N035、N037–N039 已有结果节点但缺完整活动节点，须区分“原型结果”与“研究活动”；不要补造 N001–N003、N010–N018、N023–N025、N029、N032 的缺失历史边，除非逐项有证据。
3. **能力清单**：将 N015 检查器边界脚本、N040 query/validate、N041 make_counterfactual 是否纳入 capability 清单，须按“可执行+后继实际调用+scope”单独审计后再决定；当前 network.json 的 7 能力/8 探针只覆盖部分能力。
4. **N036/N040/N041 缺口**：`C_GOV` 未引 N036、`BR_PROTO` 标题 N034–N038 残留、`validate` 未覆盖 current_position 列表、反事实测试断言不足，进入下一网络修订时一并处理。

