# N048 预注册：N043–N047 近期历史迁入网络与 PROJECT_MAP 覆盖更新

> **对象契约**：类型=建设/迁移节点；初衷=完成 N047 之后的自然下一步：把 N043–N047 自身活动迁入科研推演网络，并把 N043–N047 补入 `PROJECT_MAP.md` 节点/线/关系，更新覆盖与缺口；职责=5 节点/5 边/状态字段/地图行/测试/文档与裁定；边界=不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/历史节点/N043–N047 产物/子项目；不改能力清单/科学裁定；不迁移 N048 自身；不补造因果。

## 1. 起因、出处与承继

- 直接出处：N047 RESULT `e7ba12a822b0bf0fe539c991e2fd6288d00fd52c:nodes/N047-remaining-history-network-migration/RESULT.md#sha256:b8d506cb8a9c8747fdbbb205f399e32635b9cd005efed1dc0bda80505534a52a` §8 与 REVIEW `e7ba12a822b0bf0fe539c991e2fd6288d00fd52c:nodes/N047-remaining-history-network-migration/REVIEW.md#sha256:d74fd3483f9e1593954d25abb899bb9fb76d9b77725396b1c96998291b44edcb`；N044 GAP_AUDIT；`PROJECT_MAP.md` 当前缺 N043–N047 行。
- 固定源提交：`e7ba12a822b0bf0fe539c991e2fd6288d00fd52c`（N048 预注册前 main HEAD）。
- 继承假设及状态：N043–N047 固定 PREREG/RESULT/REVIEW 均在源提交可解析（`DOCUMENTED`）；网络当前 67 节点/93 边/8 分支/7 能力/8 探针（`DOCUMENTED`）；地图当前登记 N001–N042、缺 N043–N047；`MW-001` 仍 `RECORDED`。
- 分析单元与边界：`science/network/network.json`、`science/network/test_network.py`、`science/network/README.md`、`PROJECT_MAP.md`、`science/README.md`、`README.md`、`CURRENT.md`、`nodes/N048-.../`；不改规范/历史/子项目。
- 对问题/框架本身的反证：若某节点状态/边无固定依据或与固定 RESULT/REVIEW 冲突，则字段留空/不加边并保留缺口；若迁移改旧字段/拓扑/裁定或地图归属与固定 `line_id` 冲突，则回退并记录。

## 2. 目标与操作范围

1. **网络新增 N043–N047 活动节点**（`source_refs` 为 `e7ba12a...` 的 PREREG/RESULT/REVIEW；均 `kind=conclusion`、旧 `status=completed`）：
   - `N043`：`engineering_status=PASS`、`scientific_status=N/A`、scope「N036–N042 历史迁入 PROJECT_MAP/科研推演网络（限定工程）」。
   - `N044`：`engineering_status=PARTIAL`、`scientific_status=N/A`、scope「独立上下文消费验证与剩余缺口审计；复核 1/1 PARTIAL，3 阻塞修正未再复核；消费验证仅 I1」。
   - `N045`：`engineering_status=PASS`、`scientific_status=N/A`、scope「N044 阻塞修正核验与状态语义最小实施（engineering/scientific/scope；lifecycle 未实施）」。
   - `N046`：`engineering_status=PASS`、`scientific_status=N/A`、scope「N009 历史迁入与非法状态字段测试补强」。
   - `N047`：`engineering_status=PASS`、`scientific_status=N/A`、scope「剩余 18 个历史活动迁入网络（最小连接边/状态字段）」。
2. **网络新增 5 条边**（链式，均有固定预注册/结果依据）：
   - `N042 --derives--> N043`（N043 执行 N042 候选 A/下一步）；
   - `N043 --derives--> N044`（N044 由 N043 审计/N044 handoff 引出）；
   - `N044 --derives--> N045`（N045 执行 N044 RESULT/REVIEW 状态语义与核验下一步）；
   - `N045 --derives--> N046`（N046 执行 N045 RESULT/REVIEW 下一步：N009 缺口/非法状态测试）；
   - `N046 --derives--> N047`（N047 执行 N046 RESULT/REVIEW 下一步：剩余历史迁移）。
   - 不添加其他边；不改变既有边/节点/分支/能力。
   - `B_MAIN.node_refs` 追加 N043/N044/N045/N046/N047；其余分支不变。
   - `meta.version` 0.5→0.6；`meta.note` 记录 N048；`meta.known_gaps` 更新：N001–N047 活动/过程已覆盖（部分以结果/过程节点表示），仍缺 N048 自身、工具清单、lifecycle、部分分支归属；`current_position.summary` 更新。
3. **PROJECT_MAP 更新**：
   - 节点表补 N043–N047（line L001，链接 PREREG/RESULT，裁定摘要）；L001 node_refs 补 N043–N047；覆盖说明由 N001–N042 更新为 N001–N047（N048 当前未入图）；L001 current_state/transition_ref 同步。
   - 关系表补 `N042→N043`、`N043→N044`、`N044→N045`、`N045→N046`、`N046→N047`（D/I，标明依据）；§3.2 网络行更新为 N040–N048；GAP-07 更新为 N043–N047 已迁入/入图，仍缺 N048 自身、工具清单、lifecycle、部分分支归属等。
   - 不改其他节点/线/关系/历史失败记录；不把 N048 自身写入地图。
4. **测试/文档/入口**：
   - `test_network.py` 新增 `test_recent_history_migration`：`path --to N043` 含 `N042 --derives--> N043`；`path --to N047` 含 `N046 --derives--> N047`；`node --id N044` 含 `engineering_status": "PARTIAL"`、`scientific_status": "N/A"`；保留 13 项测试（共 14）。
   - `science/network/README.md` 更新 72 节点/98 边/8 分支计数、N043–N047 迁移与缺口；`science/README.md` 更新网络摘要；`README.md`/`CURRENT.md` 登记 N048 阶段与目录。

## 3. 预期、判据与验证

- 预期：网络节点 72、边 98、分支 8、能力 7/8 探针；N043–N047 可从 ROOT 到达且状态与固定记录一致；PROJECT_MAP 节点/线/关系覆盖 N043–N047；旧 67 节点/93 边/8 分支/能力/旧 status/旧字段不变（仅追加与 meta/summary/B_MAIN）。
- 成功标准：
  1. 预注册先于实施；保护文件/历史/N043–N047 产物/子项目未改；
  2. 5 节点 source_refs/状态/scope 与固定记录一致；5 边/地图行/关系有依据；无捏造；
  3. `validate`、`verify-capabilities`、`test_network`（14）、`check_docs`、5 项工具单测通过；旧计数/字段/拓扑不变（除追加）；
  4. 1 轮独立上下文 AI 复核 PASS（I1，非外部人类/I2）；README/CURRENT/RESULT 一致；
  5. 未改变 E6b `partial`、GAP-01 未开始、N041 `INCONCLUSIVE`、N044 `PARTIAL`、MW-001 `RECORDED` 等。
- 失败/停止：节点状态/边/地图归属无依据或冲突、旧字段/拓扑/裁定被改、测试/校验失败且预算内不能修正、复核未 PASS → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算 1 轮（I1）；超预算停止，不签发 PASS。
- 预算：一次迁移+地图更新+测试/文档+1 轮复核；无外部数据/网络/平台。
- 禁止事项：不改规范/基线/历史节点/子项目；不补造边/能力；不迁移 N048 自身；不把迁移/测试/节点数当科学能力/E6b；不静默改历史/预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N047 RESULT/REVIEW、N044 GAP_AUDIT、N043–N046 固定结果、N040/N041 网络 schema。
- 改变的决定：补 N043–N047 近期历史与地图覆盖，不扩为工具清单/lifecycle/能力修订；地图仅补登记不重排旧关系。
- 失败反例拒绝条件：若 N043–N047 状态/关系无固定依据、旧记录被改、或地图归属冲突，则回退对应项并保留缺口。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N047；来源：N047 RESULT/REVIEW 与 GAP_AUDIT；`line_transition`：`none`。
