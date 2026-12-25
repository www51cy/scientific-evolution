# N043 预注册：N036–N042 科研历史迁入 PROJECT_MAP 与科研推演网络

> **对象契约**：类型=建设/上下文迁移节点；初衷=执行 N042 审计候选 A 与最小修订建议：把已证历史活动、关系、能力继承从审计草案正式迁入 `PROJECT_MAP.md` 与 `science/network/network.json`；职责=补 N032/N033 桥接、N036–N042 活动节点/关系、地图覆盖与网络查询/测试；边界=不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/历史节点/子项目；不补造边、不改变既有科学裁定、不宣称 E6b/真实领域科学；审计草案不等于新权威。

## 1. 起因、出处与承继

- 直接出处：N042 RESULT `bbf296d43c16bf94b13caeed877ad90a34264f8b:nodes/N042-history-reconstruction-audit/RESULT.md#sha256:5f5f50dfdb9c25c46c0973359992f399677c747f427f8067e0084c97acf50fdf` §9 与 `CURRENT_POSITION.md` 候选 A：优先将 N036–N041 历史/关系/能力迁入地图/网络；`RELATION_CANDIDATES.md` §4 最小修订建议。
- 远端交接消费记录：`0b5adef563dab49908f2d63fc9fd1d11abb6a53f:handoffs/20261226-network-history-reconstruction.md#sha256:9fb62b1f4b9e47785e6572df3b0327b4ade0d707d72042af77d4711a093ef468`（下一步：按候选 A 新节点预注册后实施地图/网络迁移与测试补强）。
- 固定源提交：`0b5adef563dab49908f2d63fc9fd1d11abb6a53f`（N043 预注册前 main HEAD）。
- 继承假设及状态：N042 审计草案已固定（`9e913e4a17c12ec3242ca16569cca2721778ad93`，产物；`bbf296d...` 复核 closure）；其关系候选有固定证据但部分为 CANDIDATE/外部触发；N042 非阻塞注记保留；`MW-001` 仍 `RECORDED`。
- 分析单元与边界：`PROJECT_MAP.md`、`science/network/network.json`、`science/network/README.md`、`science/network/test_network.py`、`science/README.md`、`README.md`、`CURRENT.md`、节点目录 `nodes/N043-history-network-map-migration/`；不改规范/基线/历史节点/子项目/既有地图旧证据。
- 对问题/框架本身的反证：若发现某关系无固定证据、或只有时间顺序/外部触发而非推导/继承，则不得作为实线写入；若地图/网络节点归属与固定 RESULT 的 `line_role/line_id` 冲突，则以固定记录为准并停止该条；若无法区分活动节点与既有结果节点，则保留 `UNKNOWN/GAP` 不强行合并。

## 2. 目标与操作范围

1. **PROJECT_MAP.md**：
   - 节点表补 N036–N042 行（line L001，链接 PREREG/RESULT，裁定摘要）；线表补 L001 node_refs 的 N036–N042、L007 node_refs 的 N019；更新覆盖范围/说明/GAP；关系表按 N042 关系候选补 `N018→N019`、`N032/audit→N036`、`N033→N036`、`N036→N037`、`N037→N038`、`N038→N039`、`N039→N040`（标外部委方并行触发）、`N040→N041`、`N041→N042`、`N015/N026/N034/N035/N037/N038/N039→N040 能力/原型进入清单`；保留所有旧失败/阴性记录。
   - 不把 N043 自身写入地图（自指留待后继）；旧地图内容不删除，只增补/更新派生摘要并注明依据。
2. **science/network/network.json**：
   - 增加活动节点 `N032`、`N033`（桥接）与 `N036`–`N042`（7 个），共 9 个；每个含 `kind/title/status/source_refs`，固定引用 `f7a1fa1`（N032/N033/N036–N041）或 `bbf296d`/`9e913e4`（N042）文件；与既有结果节点/能力节点相连。
   - 新增边：`C_N031 --informs--> N032`（审计 N030/N031 遗留，外部触发，标候选）；`N032 --derives--> N036`；`N033 --informs--> N036`（九项修订裁决，非采纳）；`N032 --derives--> N033`（如证据足）；`N036 --returns_to--> C_GOV`；`N036 --derives--> N037`；`N037 --derives--> N038`；`N037 --supports--> R_N037`；`N038 --derives--> N039`；`N038 --supports--> R_N038`；`N039 --derives--> N040`（委方外部触发并行）；`N039 --supports--> R_METHOD`；`N040 --derives--> N041`；`N040 --informs--> CAP_*`（7 个能力节点）；`N041 --informs--> N042`；`N041 --informs--> Q_E6B`；`N042 --informs--> Q_E6B`。不添加无证据的 N001–N003/N010–N018/N023–N025/N029/N034–N035 边。
   - 更新 `branches`（B_MAIN node_refs 纳入 N032/N033/N036–N042）、`current_position` 摘要/known_gaps/source_refs（增加 N042 审计 refs），保留 `Q_E6B`/`Q_DOMAIN` 开放问题与 `R_PR001` 阴性路径不变。
   - 不改变 `network.json` 既有节点的科学裁定/能力 scope；不把 capability 状态升级为科学能力。
3. **README/测试/入口**：
   - `science/network/README.md` 更新节点/边/分支计数、迁移说明与边界（标题由 N040 修至 N040–N043）。
   - `science/network/test_network.py` 增加历史迁移测试：`path --to N042` 经 `N040 --derives--> N041`/`N041 --informs--> N042`；`node --id N036`；`position` 含更新摘要/known gaps；`validate` 通过；原 8 测试保留。
   - 更新 `science/README.md` 地图/网络覆盖摘要；`README.md`/`CURRENT.md` 登记 N043 阶段状态与目录入口。
4. **不解决**：不完成 N001–N003/N010–N018/N023–N025/N029/N034–N035 等全部缺失活动迁移；不新增能力节点（N015/N040/N041 工具入清单与否另行决定）；不改规范/基线/历史/子项目；不新增科学实验/E6b 声明。

## 3. 预期、判据与验证

- 预期：`PROJECT_MAP.md` 与 `science/network/network.json` 相互一致地覆盖 N036–N042，查询可回答 N036–N042 的位置/关系/能力；旧失败/阴性保留；无伪造边。
- 成功标准：
  1. 预注册先于实施；保护文件/历史节点/子项目未改；
  2. 地图补 N036–N042 节点行/线归属/关系，L007 含 N019，覆盖说明一致，无断链；
  3. 网络节点/边/分支/current_position/source_refs 新增且 `validate` 通过（哈希正确），所有新非能力节点从 ROOT 可达；N042 可通过 `path --to N042` 到达；
  4. 新增测试通过（原 8 + 新增），`tools/check_docs.py`、5 项工具单测、网络 validate/verify-capabilities 通过；
  5. 1 轮独立上下文 AI 复核 PASS（I1，非外部人类/I2）；
  6. README/CURRENT 状态与 RESULT 一致、无短哈希作为最终证据。
- 失败/停止：出现无证据边/节点、路径不可达、哈希不匹配、地图归属与固定 RESULT 冲突、删改旧失败/阴性、把 N041 `INCONCLUSIVE` 或原型能力升级、改保护文件、或复核未通过且预算内不能修正 → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算 1 轮；独立上下文只读 AI（I1）；超预算停止，不签发 PASS。
- 预算：一次地图/网络迁移 + 测试/入口更新 + 1 轮复核；不新增外部网络/数据/平台。
- 禁止事项：不补造因果边；不把时间顺序/外部触发写成单一因果；不删除失败/阴性；不把审计/网络/测试通过当科学能力；不预装权重/隐藏优先级；不改规范/基线/历史/子项目；不静默改预注册。
- 修订规则：可修订但须记录旧状态/新内容/因果事实依据/前后可比状态/显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001` 读取（仍 `RECORDED`，不宣称 `REUSED`）；消费 N042 审计产物与固定证据、N040/N041 网络 schema、地图派生规则与失败记录。
- 改变的决定：将 N042 草案中的“只建议”转为受控正式迁移，但仅限已固定证据关系；对 CANDIDATE/外部触发关系在边 reason/地图中显式标注，不写成单一因果。
- 失败反例拒绝条件：若新迁移导致查询依赖隐藏记忆、节点/边无固定引用、或无法区分活动/结果节点，则拒绝该迁移并回退对应节点/边，保留失败记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N042；来源：N042 RESULT §9/CURRENT_POSITION 候选 A 与 handoff 消费记录；`line_transition`：`none`。
