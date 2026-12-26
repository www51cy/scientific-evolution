# N047 预注册：剩余历史活动迁入科研推演网络

> **对象契约**：类型=建设/迁移节点；初衷=执行 N046 RESULT 下一步与 N044 GAP_AUDIT 的剩余缺口：把网络仍缺的 18 个历史活动节点（N001–N003、N010–N018、N023–N025、N029、N034–N035）按固定证据迁入 `science/network/network.json`，并补最小连接边/状态字段/测试；职责=定义 18 节点、边、状态映射、更新说明/测试与裁定；边界=不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/PROJECT_MAP/历史节点/N044–N046 历史产物/子项目；不迁移 N043–N047 自身；不新增/删除能力或改变任何科学裁定；不补造无依据边。

## 1. 起因、出处与承继

- 直接出处：N046 RESULT `c93c73d55115b4f0d26abf6c609a75496101422a:nodes/N046-n009-migration-and-invalid-status-tests/RESULT.md#sha256:cf2aebd51a20b8a5f6e5969211155df8f06bb127cf9bedeaa132c0274cf70f1d` §9 与 REVIEW `c93c73d55115b4f0d26abf6c609a75496101422a:nodes/N046-n009-migration-and-invalid-status-tests/REVIEW.md#sha256:e38781d1e14669b04d720578999cc68e2393735ea0c2bbcdddac6b244ab8bae9`；N044 GAP_AUDIT `72ee348fd6e5767f9427612b87c74b855882ba72:nodes/N044-history-network-consumption-validation/GAP_AUDIT.md#sha256:e2d7eedf6530472cf19c7d16ce1316f41dde1c5b4eeda71449e0a46cbe6a375e`；N042 关系候选 `9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/RELATION_CANDIDATES.md#sha256:3df27e409feed7b08b2c658fcc37491655d379d604bcc4242b3fe5acd5b97c5b`。
- 固定源提交：`c93c73d55115b4f0d26abf6c609a75496101422a`（N047 预注册前 main HEAD）。
- 继承假设及状态：18 个节点均有固定 PREREG/RESULT/REVIEW（N024 无 REVIEW.md，复核在 handoffs/）于 `f7a1fa1...`；N042 已审活动账/关系/能力；N044 已列缺口；网络当前 49 节点/65 边/8 分支/7 能力/8 探针、31 节点有状态字段（`DOCUMENTED`）；`MW-001` 仍 `RECORDED`。
- 分析单元与边界：`nodes/N047-remaining-history-network-migration/`、`science/network/network.json`、`science/network/test_network.py`、`science/network/README.md`、`science/README.md`、`README.md`、`CURRENT.md`；不改 `PROJECT_MAP.md`/规范/历史/子项目。
- 对问题/框架本身的反证：若某节点状态无法由固定 RESULT/REVIEW 唯一确定，则字段留空并记 `GAP`；若某连接边无固定依据，则不加边并保留缺口；若迁移导致旧节点/字段/拓扑/查询回归或删除失败/阴性，则停止回退并保留记录。

## 2. 目标与操作范围

1. **迁入 18 个活动节点**（`source_refs` 为各自 `f7a1fa1` 固定 PREREG/RESULT，若存在 REVIEW 亦附；不新增 REVIEW 缺失声明）：
   - 定义/治理/结构：`N001`（PASS/N/A）、`N002`（PASS/N/A）、`N003`（PASS/N/A）；
   - 五问/多窗口/检查器/基线/自主/地图：`N010`（PARTIAL/INCONCLUSIVE）、`N011`（PASS/INCONCLUSIVE）、`N012`（PASS/N/A）、`N013`（PASS/N/A）、`N014`（PASS/N/A）、`N015`（PASS/SUPPORTED_LIMITED）、`N016`（PARTIAL/N/A）、`N017`（PASS/N/A）、`N018`（PASS/N/A）；
   - 资产/协作/结构：`N023`（PASS/N/A）、`N024`（PASS/N/A，限定；无节点内 REVIEW）、`N025`（PASS/N/A）、`N029`（PASS/N/A）；
   - 受控原型：`N034`（PASS/SUPPORTED_LIMITED）、`N035`（PASS/SUPPORTED_LIMITED）。
   - 每个节点新增 `engineering_status`、`scientific_status`、`scope`；旧 `status` 用既有词表（大多数 `completed`，失败活动 `stopped_partial`：N010、N016；N015/N034/N035 活动节点用 `completed` 或 `supported_limited`），与旧节点兼容；不得改任何旧节点/旧 status。
2. **最小连接边**（均需固定预注册/结果/RESULT 依据；只加以下，不加其他）：
   - `ROOT --expands--> N001`；`N001 --supports--> C_DEF`；`N001 --informs--> N002`；`N002 --supports--> C_GOV`；`N001 --informs--> N003`；`N002 --informs--> N003`。
   - `N009 --informs--> N010`；`N010 --derives--> N011`。
   - `C_GOV --informs--> N012`；`N012 --derives--> N013`；`N013 --derives--> N015`；`N013 --informs--> CAP_CHECKER`；`N015 --supports--> R_CHECK`。
   - `C_GOV --informs--> N014`；`C_N006 --informs--> N016`；`N016 --derives--> N017`；`N017 --returns_to--> C_DEF`。
   - `C_GOV --informs--> N018`；`N018 --informs--> E_N019`（N019 纠正 N018 地图错误）。
   - `C_GOV --informs--> N023`；`C_GOV --informs--> N024`；`N024 --derives--> N025`；`N024 --informs--> N029`；`N029 --informs--> E_N030`。
   - `N033 --derives--> N034`；`N034 --derives--> N035`；`N034 --supports--> R_N034`；`N035 --supports--> R_N035`。
   - 上述外部触发/上下文边在 reason 中注明 `REPORTED/候选`，不写成确认单一因果；不连接无依据的 N001–N003 后续、N012–N018 全链等。
3. **分支/元数据**：
   - 将 L001 节点（N001,N002,N003,N023,N025,N029,N034,N035）加入 `B_MAIN.node_refs`；将 N016/N017 加入 `B_PROV.node_refs`；其余新节点暂不加入既有分支（记录为可后续整理，不新增分支）。
   - `meta.version` 0.4→0.5；`meta.note` 记录 N047；`meta.known_gaps` 更新：上述 18 节点已迁入，仍缺 N043–N047 自身/工具清单/lifecycle/部分分支归属；`current_position.summary` 更新。
4. **测试/文档**：`test_network.py` 新增剩余历史迁移测试（`path --to N001`、`path --to N017`、`path --to N034` 含 `N033 --derives--> N034`/`N034 --derives--> N035`；`node --id N017` 含 `N017 --returns_to--> C_DEF`）；`science/network/README.md` 更新节点/边/分支计数与迁移说明；`science/README.md`、`README.md`、`CURRENT.md` 同步。

## 3. 预期、判据与验证

- 预期：N001–N035 所有历史节点（除 N027/N028 任务）均有活动节点/既有结果节点；18 新节点可达、状态字段与固定记录一致；旧 49 节点/65 边/8 分支/7 能力/8 探针与旧 status 不变（除新增边/节点/B_MAIN/B_PROV node_refs 追加）。
- 成功标准：
  1. 预注册先于实施；保护文件/历史/N044–N046 产物/子项目未改；
  2. 18 节点 source_refs/状态/scope 与固定文件一致，无捏造；新增边均有固定依据且 reason 区分候选/REPORTED；
  3. 旧节点/边/能力拓扑不变（只追加），`validate`、`verify-capabilities`、`test_network`（12+新增）、`check_docs`、5 项工具单测通过；
  4. 1 轮独立上下文 AI 复核 PASS（I1，非外部人类/I2）；README/CURRENT 与 RESULT 一致；
  5. 未改变 E6b `partial`、GAP-01 未开始、N041 `INCONCLUSIVE`、MW-001 `RECORDED` 等。
- 失败/停止：任一状态/边/引用无依据或错配、旧节点/能力被改、测试/校验失败且预算内不能修正、复核未 PASS → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算 1 轮（I1）；超预算停止，不签发 PASS。
- 预算：一次迁移 + 测试/文档 + 1 轮复核；无外部数据/网络/平台。
- 禁止事项：不改规范/基线/地图/历史节点/子项目；不新增/删除能力；不补造边/关系；不迁移 N043–N047；不把迁移/测试当科学能力/E6b；不静默改历史/预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N042 活动账/关系候选、N044 GAP_AUDIT、N045 状态语义、N046 RESULT/REVIEW。
- 改变的决定：完成 N042/N044 列出的 18 个剩余历史活动最小迁移，不扩为 N043–N047 活动迁移、不改地图/能力清单。
- 失败反例拒绝条件：若无固定依据、旧记录被改、或分支/边造成误读（如把外部触发写成确定因果），则回退对应项并保留缺口/记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N046；来源：N046 RESULT/REVIEW 与 N044 GAP_AUDIT；`line_transition`：`none`。
