# N044 剩余历史缺口审计

> **对象契约**：类型=缺口审计草案；初衷=执行 N044 handoff §6.1：对照 N001–N043 固定节点、地图与网络，核定剩余未迁移活动；职责=列已有固定证据、已有部分表示与缺失/UNKNOWN；边界=不补造节点/边，不改地图/网络/历史；缺口存在不是“不需要”，后续有固定证据可按规则迁移。

## 1. 核验输入（固定于 `8232dd6`）

- 源提交：`8232dd602f909080fdc1d786d5cd3f8e2226c88f`。
- 地图：`8232dd602f909080fdc1d786d5cd3f8e2226c88f:PROJECT_MAP.md#sha256:160ec6dbc02efe7d49f5078397132f44664393a05a5f78de1f1b88ac9db10f5e`。
- 网络：`8232dd602f909080fdc1d786d5cd3f8e2226c88f:science/network/network.json#sha256:7b683528f66b4a165e8fe5ff6a267500d1c1907d79e5b6d36fdff3138a6e60e8`（48 节点/63 边/7 分支；`N` 活动节点仅 N032/N033/N036–N042）。
- CURRENT：`8232dd602f909080fdc1d786d5cd3f8e2226c88f:CURRENT.md#sha256:879e93fbe32e8d62e4935d39f47609c408d5b77859cdea1ba1988c62dc470872`。
- 历史审计依据：`9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/RELATION_CANDIDATES.md#sha256:3df27e409feed7b08b2c658fcc37491655d379d604bcc4242b3fe5acd5b97c5b`；`9c004604076d8122af6b15f67f3adc3cf1ac5800:nodes/N043-history-network-map-migration/RESULT.md#sha256:58a0d9d2e70620aaa5a7bf932a0d5187c35458517b2c03c31d08b04e9c5cc8cb`。

## 2. 覆盖差异（事实）

| 维度 | 覆盖 | 缺失/缺口 |
|---|---|---|
| 节点目录（历史活动） | N001–N026、N029–N043 共 41 个历史节点；N044 为当前审计 | — |
| PROJECT_MAP 节点表 | N001–N026、N029–N042 共 40 行 | N043（及当前 N044）未入节点表；地图说明已注明 N043 尚未入图 |
| PROJECT_MAP 线归属 | L001 已含 N036–N042（及既有主线节点）；L007 含 N019 | N043/N044 未入线表；N043 生成活动尚未登记不构成历史矛盾，但属待办 |
| network 活动节点 | N032、N033、N036–N042（9 个） | N001–N003、N009、N010–N018、N023–N025、N029、N034–N035，以及 N043/N044 无完整活动节点 |
| network 既有结果/过程节点 | N004/5→6、N007→8、N019–21→22、N030→31、N015、N026、N034/N035、N037/N038、N039 等以结果/失败/能力节点部分表示 | 这些表示不等于完整活动节点；N026 为 R_PR001/CAP_N026；N034/N035 有结果节点 R_N034/R_N035 与能力节点 CAP_N034/CAP_N035；不能由结果节点反推活动全貌（N042 能力/活动账已指明） |
| 能力清单 | `network.json` 7 能力节点/8 探针（CAP_CHECKER、CAP_N026、CAP_N039、CAP_N034/N035/N037/N038） | N015 缺陷注入脚本、N040 network query/validate/test、N041 make_counterfactual 未入能力清单；`MW-001` 仅 RECORDED |
| 状态语义 | `N032`/`N041` 机器 `status=completed` | 未表达工程 PARTIAL、科学 INCONCLUSIVE 的细分；标题/摘要/refs 保留边界但按 status 过滤会丢失语义 |
| handoff 导航 | 已含 `20261226-network-history-reconstruction.md` 与 `20261226-n043-audit-and-n044-next-step.md` | 无（本项已满足）；后续新任务按导航规则登记 |

## 3. 逐项缺口与已有证据

| 缺口节点/主题 | 已有固定证据（可迁移依据） | 缺什么 | 当前判定 |
|---|---|---|---|
| N001–N003 定义/治理/结构 | N001–N003 PREREG/RESULT/REVIEW；C_DEF/C_GOV 结论节点 | 无完整活动节点/结果→活动的边；原节点有 3/2/2 轮预算偏差（GAP-05） | `GAP` 待迁移；不得把 C_DEF/C_GOV 直接等同活动；检查器相关 Q_CHECK/E_CHECK/R_CHECK 属 N015，不属 N001–N003 |
| N009 修订开放性 | N009 PREREG/RESULT/REVIEW（PASS；GOVERNANCE §6.4 规则） | 无活动节点/边；network 无任何节点或 source_refs 指向 N009 | `GAP` 待迁移 |
| N010–N018 五问/多窗口/检查器/基线/地图/自主修订 | 各节点 PREREG/RESULT/REVIEW；N015 有 Q_CHECK/E_CHECK/R_CHECK；N013 有 CAP_CHECKER | 活动节点/分支/失败链（N010/11、N012/13、N016/17 等）未完整入网；N018/N019 关系仅部分 | `GAP` 待迁移；先核对固定行/关系，不按编号补边 |
| N023–N025 科研资产/协作/结构 | N023–N025 PREREG/RESULT/REVIEW；`MW-001` 文档 | 活动节点、与后续 handoff/N029 的关系未入网；N024 无节点内 REVIEW.md（报告在 handoffs/） | `GAP` 待迁移（含证据形态说明） |
| N029 handoff 状态协议 | N029 PREREG/RESULT/REVIEW | 无活动节点；与 N024/N027、N030/N031/N042 的 handoff 关系未入网 | `GAP` 待迁移 |
| N034–N035 因果闭环/思维原型 | N034/N035 PREREG/EXPERIMENT/RESULT/REVIEW/结果/脚本；网络已有结果节点 R_N034/R_N035 与能力节点 CAP_N034/CAP_N035 | 缺完整活动节点与活动→结果/能力边；不能把 R_N034/R_N035 或 CAP 当完整活动 | `GAP` 待迁移；区分活动与结果/能力 |
| N043 迁移活动 | N043 PREREG/RESULT/REVIEW（已固定） | 未入 PROJECT_MAP 节点表/线表与 network；自身不迁入符合其预注册，但作为历史活动仍是缺口 | `GAP` 待后继迁移 |
| N044 当前审计 | 本节点 | 尚未入图/网；属当前节点 | `GAP`（当前） |
| 能力清单外工具 | N015/N040/N041 固定脚本与 RESULT | 是否登记为能力节点、scope/后继调用证据未定 | 待预注册决定；不静默扩充 |
| 状态语义 | N032/N041 固定 RESULT/REVIEW 与 network status | 工程/科学/限域状态字段未设计；见 `STATUS_SEMANTICS_PROPOSAL.md` | 提案待审，不改网络 |
| N042/N043 数据质量 | N043 REVIEW 7 条注记、N042 表格/叙述缺陷 | 未修订；见 `DATA_QUALITY_PROPOSAL.md` | 提案待审，不静默改历史 |

## 4. 结论与边界

- 地图已覆盖 N001–N042；网络已覆盖 N032/N033/N036–N042 活动，但仍**不是完整历史**；剩余缺口与 N042 GAP-07 一致（含本次补入的 N009 缺口）。
- 所有缺口均已有固定节点/文件作为迁移依据或已明确标为 `UNKNOWN`；未发现需要立即补造证据的关系。
- 本审计不新增/修改任何地图或网络条目；后续迁移须预注册、逐项绑定固定引用、区分活动/结果/能力、保留旧失败/阴性，并单独复核。
- 复评条件：若出现固定证据证明某缺口不属于历史/不应迁移，按 GOVERNANCE §6.4 记录反证与重评；不得以“当前网络已有 48 节点”关闭缺口。
