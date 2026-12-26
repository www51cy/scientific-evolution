# N045 预注册：N044 阻塞修正核验与科研网络状态语义最小实施

> **对象契约**：类型=建设/修订节点；初衷=执行 N044 结果下一步：先核验 N044 三项阻塞修正，再按 N044 状态语义提案（方案 C 子集）在 `science/network/network.json` 实施可追溯的工程/科学状态字段，避免 `status=completed` 掩盖 `PARTIAL/INCONCLUSIVE`；职责=核验修正、最小实施字段、校验/测试/说明与复核；边界=不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/PROJECT_MAP/历史节点/子项目；不改 N044 历史产物；不改网络拓扑节点/边/能力清单；不升级任何科学裁定；不实施 `lifecycle` 字段（延后）。

## 1. 起因、出处与承继

- 直接出处：N044 RESULT `89dbbc7c7dbc65848836e44c2570af36bd7dd25e:nodes/N044-history-network-consumption-validation/RESULT.md#sha256:5c23621c9da4dac34083a57722ac2d50e051ba77d1e64febad79bb2f812c0d63` §9 建议“(a) 优先预注册状态语义与数据质量最小修订（DQ-01/06/13/08/09）”；N044 REVIEW `89dbbc7c7dbc65848836e44c2570af36bd7dd25e:nodes/N044-history-network-consumption-validation/REVIEW.md#sha256:916eb220f77fa7bc13fec3b50031abaec8201ff0568dfc0e81730e40570e977c` 3 项阻塞；N044 `STATUS_SEMANTICS_PROPOSAL.md` 方案 C；N044 消费记录 `1d301008fdbbc922c40ab6c95844ff775d5dda2c:handoffs/20261226-n043-audit-and-n044-next-step.md#sha256:199dc94a381acc122ae909e4e8c6159754e20a46d18367e3fca803318fd7daec` 下一步建议。
- 固定源提交：`1d301008fdbbc922c40ab6c95844ff775d5dda2c`（N045 预注册前 main HEAD）。
- 继承假设及状态：N044 阻塞修正已提交于 `72ee348fd6e5767f9427612b87c74b855882ba72` / `89dbbc7...`（`DOCUMENTED`，待本节点核验）；N044 仍为工程 `PARTIAL`（历史记录不改）；网络当前 48 节点/63 边/7 分支/7 能力/8 探针（`DOCUMENTED`）；各节点工程/科学裁定来源见 N042/N043/N044 固定记录（`DOCUMENTED`）；`MW-001` 仍 `RECORDED`。
- 分析单元与边界：`nodes/N045-status-semantics-implementation/`、`science/network/network.json` 节点可选字段、`science/network/query.py` 校验、`science/network/test_network.py`、`science/network/README.md`、`README.md`、`CURRENT.md`；不改协议/历史节点/子项目/地图。
- 对问题/框架本身的反证：若某节点无法从固定 RESULT/REVIEW 唯一确定工程/科学状态，则不得填该字段（保留缺失/GAP），不得按猜测填；若字段实施导致 `status`/旧查询破坏、误升级裁定、或无法兼容旧网络，应回退该字段并保留失败记录。

## 2. 目标与操作范围

1. **N044 阻塞修正核验**：读取修正版 `GAP_AUDIT.md`/`STATUS_SEMANTICS_PROPOSAL.md`/`CONSUMPTION_TEST.md`，确认：(a) 无 `C_CHECK`，更正为 `Q_CHECK/E_CHECK/R_CHECK` 且说明 N015 归属；(b) 缺口清单纳入 N009 并说明无节点/source_refs；(c) 状态示例 `R_PR001`（非 `N026`）。记录核验结果于 `RESULT.md`；不改 N044 文件。
2. **状态语义最小实施**：
   - 在 `network.json` 中为有固定裁定的节点新增可选字段：`engineering_status`（`PASS|PARTIAL|FAIL|PENDING|N/A`）、`scientific_status`（`SUPPORTED|SUPPORTED_LIMITED|REFUTED|INCONCLUSIVE|BLOCKED|N/A`）、`scope`（限域/适用范围字符串）；保留所有旧 `status` 字段不变；不填无法唯一确定的节点；不实施 `lifecycle`（记录延后）。
   - 首轮回填清单（须逐项匹配固定 RESULT/REVIEW）：N004/5/7/19/20/21/30 失败/停止节点（engineering PARTIAL、scientific N/A）；N006/8/22/31 修复（PASS/N/A）；N015 `E_CHECK/R_CHECK`（PASS/SUPPORTED_LIMITED，scope 固定快照/九类）；N026 `E_PR001/R_PR001`（PASS/REFUTED，scope PR001 固定合成数据）；N039 `E_METHOD/R_METHOD`（PASS/SUPPORTED_LIMITED，scope PR001 固定合成数据/有限语法）；N034/N035/N037/N038 结果节点（PASS/SUPPORTED_LIMITED，scope 合成/受控）；N032（PARTIAL/N/A）；N033（PASS/N/A，scope 未采纳提案）；N036（PASS/N/A）；N037/N038/N039 活动节点（PASS/SUPPORTED_LIMITED）；N040（PASS/N/A）；N041（PARTIAL/INCONCLUSIVE）；N042（PASS/N/A）。具体每项 `scope` 与依据写入固定清单或 `NODE_STATUS_MAPPING.md`。
   - `query.py validate` 增加可选字段枚举校验；`test_network.py` 增加状态字段断言与 N036 迁移边断言（DQ-06）；`science/network/README.md` 记录 schema/兼容/限制；`meta.version` 升 `0.3` 并在 `meta.note` 记录；不新增/删除节点/边/分支/能力。
3. **不改**：不迁移 N009/其他历史；不改地图覆盖；不改能力清单；不改 N044 提案标记；不改任何科学/经验裁定或历史 RESULT/REVIEW。

## 3. 预期、判据与验证

- 预期：N044 修正核验通过；指定节点拥有与固定记录一致的状态字段；旧 `status` 与查询/反事实/测试兼容；校验器拒绝非法字段值；`validate` 48 节点/63 边/7 分支仍通过；N036 测试断言增强。
- 成功标准：
  1. 预注册先于实施；保护文件/历史/地图/子项目未改；未改 N044 产物；
  2. N044 三项修正核验记录有固定引用；未发现遗留阻塞；
  3. 所有回填字段逐项有固定 RESULT/REVIEW 依据；数值/状态/scope 无捏造；无法确定者留空；
  4. `network.json` 节点/边/分支/能力数量与拓扑不变（仅节点附加字段/meta/known_gaps 说明）；
  5. `query.py validate`、`verify-capabilities`、`test_network`（新增测试）、`check_docs`、5 项工具单测通过；
  6. 1 轮独立上下文 AI 复核 PASS（I1，非外部人类/I2）；README/CURRENT 状态与 RESULT 一致。
- 失败/停止：任一状态字段与固定记录不符、篡改旧 status/拓扑/裁定、删失败/阴性、N044 修正核验失败未记录、校验器错误/测试失败且预算内不能修正、复核未 PASS → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算 1 轮；独立上下文只读 AI（I1）；超预算停止，不签发 PASS。
- 预算：1 次 schema 最小实施 + 测试/校验 + 1 轮复核；无外部数据/网络/平台。
- 禁止事项：不改规范/基线/地图/历史节点/子项目；不补造节点/边/能力；不把 status/completed 当成功；不把本次字段实施当科学能力/E6b；不静默改 N044 产物；不把 `lifecycle` 未实施写成已实施。
- 修订规则：可修订但须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001` 读取（仍 `RECORDED`，不宣称 `REUSED`）；消费 N044 RESULT/REVIEW/提案、N042/N043 固定状态证据、N043 REVIEW 注记 1/6、N040/N041 网络 schema 与测试。
- 改变的决定：先把状态语义做成可兼容的最小字段修订，解决 `completed` 掩盖 PARTIAL/INCONCLUSIVE；不做生命周期字段、不改拓扑/历史迁移。
- 失败反例拒绝条件：若字段值与固定记录冲突、或校验/测试失败、或需改旧 status 才能实现，则拒绝实施并回退；若后续复核发现映射不可靠，改回留空/GAP。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N044；来源：N044 RESULT/REVIEW 与 handoff 消费记录下一步；`line_transition`：`none`。
