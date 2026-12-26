# N069 预注册（九问骨架）：修复 `query.py validate` 已实证的 9 类漏检

> **对象契约**：类型=工程/验证节点（九问预注册）；初衷=执行 N064 实证结果与 N064 审计 §7.3 的下一步：修复 `query.py validate` 对 9 类网络损坏的漏检，并用正反例/历史快照验证零误报；职责=按九问预注册规则、测试、回归与复核；边界=不改 CHARTER/DEFINITION/GOVERNANCE/HANDOFF/BASELINE/网络数据/历史节点/子项目；不改其他校验语义；不把修复/测试通过当科学能力/E6b 或自主证明。

## 1. 起因（为什么上一步会产生这一步）

- 出处：N064（AI 位置自选研究，`PARTIAL/SUPPORTED_LIMITED`）以单一故障注入实测：`query.py validate` 检出 V1–V12 结构/引用/状态损坏，但漏检 V13–V21：`current_position` 的 `open_questions`/`refuted_paths` 悬空引用、非法 edge type、缺 edge reason、非法 branch status、非法 node kind、缺 node title、重复边、`meta.version` 类型错误（999）；N064 审计 §7.3 明确下一步优先修复或限定 `query.py validate` 的 9 类漏检，并加入正反例/组合损坏/误报测试，且不得在 N064 内改校验器。委方 2026-12-26 要求“执行下一步裁决”，并指出应从上一轮开始按九问思考。
- 固定源提交：`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0`。
- 固定引用（均在 `2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0`）：`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0:science/network/query.py#sha256:bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a`；`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0:science/network/network.json#sha256:7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`；`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0:science/network/test_network.py#sha256:20b557465af9597edb908114768b2a31f24b39344c6cacca36128dfdf19603ae`；`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0:nodes/N064-network-validator-fault-injection/RESULT.md#sha256:0c9403c622c2b591ee4f8194fa9d6e41776160bf4875994654c918c5992f2e8e`；`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0:nodes/N064-network-validator-fault-injection/EXPERIMENT.md#sha256:91e17fa79920243a6ff186679777e5c821ac02e357f3edc00238a8c07d6d2bdc`；`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0:nodes/N064-network-validator-fault-injection/REVIEW.md#sha256:5bee8c22561c4ab961166ba503af1529016567a32c641c4637b0d51f0ba13269`。
- 承继：N064 工程 `PARTIAL`、科学 `SUPPORTED_LIMITED`（固定网络/21 类单变量损坏/当前 validate）；N064 审计 §7.3 下一步；当前网络 85 节点/115 边/8 分支/7 能力/8 探针。继承假设：修复只收紧校验器、不改变网络数据/既有节点；若历史快照不满足新校验需如实报告而不静默放宽。

## 2. 目标

- 在 `science/network/query.py validate` 中新增校验：节点 `kind` 枚举与必填非空 `title`；边 `type` 枚举、必填非空 `reason`、重复边（from,to,type）；分支 `status` 枚举；`current_position` 五个节点引用列表（open_questions/refuted_paths/stopped_paths/verified_capabilities/prototype_capabilities）的引用存在性；`meta.version` 为非空匹配 `^\d+\.\d+$` 的字符串；保留既有全部校验。
- 明确不解决：不改变网络数据/拓扑/节点/能力；不新增语义/因果/科学正确性判定；不做自动修复；不改其他工具/基线/规范；不证明科学能力/E6b/自主。

## 3. 核心判断

- 判断：N064 的 9 类损坏属于网络数据结构/引用完整性问题，校验器应拒绝它们；补齐校验能在不改变合法网络的情况下消除“损坏网络仍返回 valid”的盲点。
- 为什么值得检验：`validate` 是网络可核验性的实际入口；修复后可被 N064 同一组 21 例对照直接检验。
- 可证伪条件：若新增校验遗漏任一 V13–V21、或对干净当前网络/历史固定网络快照产生误报、或破坏既有测试/合法变体（如反事实消融）校验，则本判断被否证/需收窄或回退。

## 4. 预注册与验收标准

- 分析单元：`query.py validate` 函数与 `test_network.py` 测试；固定网络数据不改。
- 规则（固定）：
  - `KINDS = {intent,question,experiment,result,conclusion,branch,capability}`；非法/缺失报 `bad node kind <id>`；`title` 非空字符串，否则 `missing/empty node title <id>`。
  - `EDGE_TYPES = {expands,derives,supports,corrects,leads_to,returns_to,informs}`；非法报 `bad edge type`；`reason` 非空字符串否则 `missing edge reason`；重复 `(from,to,type)` 报 `duplicate edge`。
  - `BRANCH_STATUSES = {active,returned,returned_limited,open_partial,not_started,stopped,stopped_partial,completed}`；非法报 `bad branch status <id>`。
  - `current_position` 五个引用列表元素必须是存在节点 id，否则报 `current_position.<key> unknown node <val>`。
  - `meta.version` 必须为字符串且匹配 `^\d+\.\d+$`，否则报 `bad meta.version`。
- 对 N064 9 类 V13–V21 的预期：修复后全部 rc≠0 且输出相应错误；V1–V12 仍检出；干净当前网络（85/115/8）仍 rc=0；`verify-capabilities`/现有 20 项网络测试/文档检查/5 工具测试保持通过；5 个历史固定网络快照（`7197361310c0c6e6574cab089c80633affedef70`、`6a6f78b8f5abf770d21c037559e78069f4c59926`、`76096c1b08003c6023470e047267de593b94e7ef`、`edc7f5a0c2c8f85c9945e621199b270090e2ec4e`、`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0`）预期 rc=0；若任一历史快照因早于新 schema 失败，如实报告并记录为兼容性发现，不静默放宽当前校验（需显式裁定）。
- 预期结果：新校验通过全部 N064 21 例（V1–V21 全检出）；干净/历史快照无新增误报；新增单元测试覆盖 9 类规则。
- 成功标准：预注册先于实施；规则实现与上述一致；正反例与历史回归结果如实记录；`check_docs`、`tools.test_check_docs`、`verify-capabilities`（7/8）、`test_network`（≥21）、历史快照验证脚本通过/如失败如实记录；1 轮独立上下文 AI 复核 PASS（I1）。
- 失败或停止标准：漏检任一 9 类、误报干净当前网络/合法测试、破坏既有测试且预算内不能修正、复核未 PASS → `PARTIAL/FAIL` 保留记录，必要时回退校验器并用新预注册重做。
- 验证方法：新增 `run_fix_verification.py` 在 `/tmp` 副本上施加 N064 的 21 例（引用 N064 `mutate`）并对当前网络与历史固定快照运行 `query.py --network <copy> validate`；单元测试断言新规则；完整测试套件。
- 证据要求：完整 40 位 commit + 路径 + 64 位小写 SHA-256；不改写旧记录；阴性/失败保留。
- 复核预算：1 轮（I1），预算：1 个修复提交 + 验证脚本/测试 + 1 轮复核。
- 禁止事项：不改网络数据/历史/规范/基线/其他工具；不伪装测试通过；不放宽规则迎合历史快照；不把校验器通过当科学结论/自主性。
- 修订规则：可修订须记录旧/新、依据与显式裁定。

## 5. 实施（预注册时预留，实施后回填）

- 修改 `science/network/query.py`（增加上述校验/常量）与 `science/network/test_network.py`（新增严格校验测试）；新增本节点 `run_fix_verification.py` 与 `results.json`；必要时更新 `science/network/README.md` validate 说明（不改变其他规则）。

## 6. 实际结果与直接证据（预注册时预留）

- 将记录固定提交、query.py/test_network.py 新哈希、验证脚本 results.json、21 例结果、历史快照结果、完整测试输出。

## 7. 结果裁定（预注册时预留）

- 工程/治理与科学/经验分别按成功/失败标准记录；本文档不预判最终 PASS。

## 8. 认识变化（预注册时预留）

- 从“validate 漏检 9 类”到“补齐后是否零误报覆盖”的可检验变化；如历史快照冲突则记录兼容性边界。

## 9. 能力增量、目标距离与下一步（预注册时预留）

- 预期：网络校验器对 9 类结构/引用损坏的拒绝能力；不新增科学能力；下一步按复核结果处理兼容性/其他缺口。

## 10–13

- §10 修订记录（如有）；§11 对现行规则影响：预期 `维持暂定`（修实现，不改规范）；§12 线与关系：`line_role=mainline`、`line_id=L001`、`parent_line=N064`、来源 N064 结果/审计 §7.3 与委方指令，`line_transition=none`；§13 科研方法与继承：`MW-001 RECORDED`，消费 N064 结果/评审，不宣称 `REUSED`。
