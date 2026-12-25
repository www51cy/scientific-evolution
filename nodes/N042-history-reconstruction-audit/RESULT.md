# N042 结果：N001–N041 科研历史重建与网络补全第一轮证据审计

> **对象契约**：类型=建设/审计节点结果；初衷=执行远端交接任务（固定引用见 §1）：在正式改写地图/网络前，以固定历史证据重建 N001–N041 的活动、关系、能力继承、根初衷定位与当前位置；职责=提交可复核审计草案、复跑证据与裁定；边界=不改保护文件/历史/地图/网络，不补造因果，不宣称 E6b/真实领域科学。

## 1. 预注册、源提交与固定输入

- 预注册：`6cca9769e35194edd4ed54c1c1dec472e89e1934:nodes/N042-history-reconstruction-audit/PREREGISTRATION.md#sha256:66272aeee8b9cba037f0cc80eaf4ae0fb7508bad8dc9c016550f78cbf97e6fe5`。
- 任务文件：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:handoffs/20261226-network-history-reconstruction.md#sha256:ef166bfdd4db66a886dd30c3d51dd55acd7da5c18c46a86abf8566a17c0cecb2`。
- 固定源提交：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb`（main HEAD；本节点预注册前）。
- 审计产物提交（本结果引用版本）：`9e913e4a17c12ec3242ca16569cca2721778ad93`。
- 复核对象结果版本：`b9158525edc5013246aa1a7e397185ee65204f0a:nodes/N042-history-reconstruction-audit/RESULT.md#sha256:ab198f5c819d45aae655c610e93a5a9836fde66c1696329801640187744a0566`。
- 本节点范围：读取 N001–N026、N029–N041 共 39 节点及任务/远端固定记录；不改 CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/AGENTS/BASELINE/PROJECT_MAP/历史节点/子项目/network.json。

## 2. 交付物与固定引用

- 活动账：`9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/ACTIVITY_LEDGER.md#sha256:2acef370be6da80e7973ed878adaad6b91c0f4c2d0cd2e3f6bb7200faeb69762`。
- 关系候选：`9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/RELATION_CANDIDATES.md#sha256:3df27e409feed7b08b2c658fcc37491655d379d604bcc4242b3fe5acd5b97c5b`。
- 能力继承账：`9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/CAPABILITY_INHERITANCE.md#sha256:9d6d3fc856028f43f8d519350f923b7ef75599ef3a80671ce0bb4a0e309c2533`。
- 根初衷关系：`9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/ROOT_INTENT.md#sha256:6d7b1b6099931b5a28313e1e36f4b1197aadfede814a721a0c458a362687d679`。
- 当前科学位置与下一初衷候选：`9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/CURRENT_POSITION.md#sha256:884de012bbbdea94a08941796794b19954eb299bd5b0d916f600e87fbb695a39`。
- 机器可读节点/文件清单：`9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/inventory.json#sha256:80f0e570e9a741d8cbb1e60b127355ec2d907befa7549580230a82425bd6a4d1`；生成脚本：`9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/build_inventory.py#sha256:d6f9dc7052beb29bc2eb5788538d32e0905508762b90b26e97a50547b30047b6`。

## 3. 实施与验证

- 覆盖：`inventory.json` 覆盖 39 个节点（N001–N026、N029–N041），每节点列出固定提交下全部文件字节数与 SHA-256；`ACTIVITY_LEDGER.md` 39 行全节点；`RELATION_CANDIDATES.md` 30 条关系及 9 项歧义/UNKNOWN；`CAPABILITY_INHERITANCE.md` 10 项能力/工具及 MW-001。
- 本审计实际只读复跑（2026-12-25，工作区未改）：
  - `python3 -B tools/check_docs.py` → exit 0，`OK: links, evidence hash refs, node files and status tables valid`。
  - `python3 -B -m unittest tools.test_check_docs -q` → exit 0，5 tests OK。
  - N015 `run_fault_injection.py` → exit 0；输出与固定 `results.json` 字节一致（SHA-256 `e44c522fb980a68d135479583eae29bfa673c959bdb25b92e6bca516eee493d3`）。
  - N026/N039/N034/N035/N037/N038 脚本 → 均 exit 0；输出与各自固定 `results.json` 字节一致（哈希见 `CAPABILITY_INHERITANCE.md` §2.1）；N035/N037 trace 与固定 trace 字节一致。
  - `python3 -B science/network/query.py validate` → exit 0，`OK: network valid (39 nodes, 40 edges, 7 branches)`。
  - `python3 -B science/network/query.py verify-capabilities` → exit 0，7 能力/8 探针 PASS。
  - `python3 -B -m unittest science.network.test_network -q` → exit 0，8 tests OK。
  - `python3 -B science/network/make_counterfactual.py --mode ablate_pr001 --output /tmp/n042_cf.json` → exit 0，33 节点/33 边，SHA-256 `cd24a34815322fbdefe74a8c895933d483fc631ba0d52540930e174be069f5ab`；变体 validate OK。
- 固定证据核对：节点文件清单（155 个文件）与 SHA-256 由 `build_inventory.py` 从固定提交读出并计算；其余（任务、规范、网络、工具）文件级引用由 `tools/check_docs.py` 复核通过；独立复核者重算 115 处引用（101 唯一）全部一致。

## 4. 审计结论摘要

- **活动账**：39/39 节点覆盖；失败/停止保留（N004/N005/N007/N010/N016/N019/N020/N021/N030 工程 PARTIAL；N026 科学 REFUTED；N011/N041 INCONCLUSIVE；N032/N041 PARTIAL）；无限域科学结论。
- **关系候选**：30 条支持/候选关系；明确区分 D/E/I 与外部委方触发；不按时间/编号补边；列出 N026→N039 仅数据继承无代码复用、N034→N035→N037→N038 仅概念/对照演进无代码 import、N039→N040 外部主导候选等。
- **能力继承**：7 个网络能力（3 `verified_available` + 4 `verified_prototype`）均经 N042 复跑一致；发现 N015 脚本、N040 query、N041 make_counterfactual 可执行但未入 network 能力清单；`MW-001` 仅 `RECORDED`，无跨问题实际复用证据；不把探针通过当科学能力。
- **根初衷**：暂定 A+B（CHARTER 元目标的操作化/派生建设性研究初衷），不判独立新元目标，不覆盖 CHARTER/ROOT；原始委方原件 `REPORTED/UNKNOWN`；关系为 `INFERRED`，列复评触发。
- **当前缺口**：PROJECT_MAP 节点表缺 N036–N042（N042 为当前节点）；L007 线表缺 N019；line 表缺 N036–N042；map 关系表缺 N032→N036、N033→N036、N036→N037、N037→N038、N038→N039、N039→N040、N040→N041 等；network 缺 N036/N040/N041 活动节点及 N010–N018/N023–N025/N029/N032/N033 等历史；N041 复核非阻塞项仍在。
- **下一初衷候选**：优先候选 A（按本审计草案在独立修订节点迁入 N036–N041 历史/关系/能力）；候选 B（继续加查询/反事实）、C（直接 GAP-01 真实领域）、D（现在升级 E6b/MW-001）均列未选理由与后续复评条件；不自动选择。

## 5. 边界与未证明事项

- 本审计只重建“固定历史中已有的证据与缺口”，不补造缺失活动/边，不证明 N001–N041 全部历史已被完整恢复；`UNKNOWN/GAP` 保留。
- 未修改保护文件、历史节点、正式地图/网络；未新增科学实验/真实领域数据；未改变 N041 `INCONCLUSIVE`、E6b `partial`、MW-001 `RECORDED`、GAP-01 未开始。
- 独立复核：1/1 轮 I1 只读复核 **工程/治理 PASS**（无阻塞项，列 7 条非阻塞注记），科学/经验 `N/A`；详见 [REVIEW.md](REVIEW.md)。

## 6. 裁定

- 工程/治理验收：`PASS`（限定范围：39/39 节点活动账、30 条关系候选、能力继承账、根初衷关系、当前位置与最小修订建议；1 轮独立上下文 AI 复核 PASS；非外部人类/I2）。
- 科学/经验裁定：`N/A`（本节点为历史/证据审计，不提出新经验主张；不改变 N026 `REFUTED`、N041 `INCONCLUSIVE`、E6b `partial`、MW-001 `RECORDED`、GAP-01 未开始等既有裁定）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验覆盖 39 节点/155 文件、固定哈希、复跑、关系/能力/根初衷/当前位置与保护文件未改。
- 内部一致与外部/经验有效性分开：覆盖清单/固定哈希/复跑/文档检查为工程证据；历史完整性与因果解释仍受固定记录限制，不把审计通过当科学演化能力。
- 非阻塞注记处理：活动账表头列错位、N022 行转义竖线、部分导航短写、README/CURRENT 预复核措辞、部分关系并行外部触发、`build_inventory.py` 枚举依赖、`RESULT.md` 措辞 7 项保留于 REVIEW §5；closure 仅更新状态/REVIEW/本结果，不在未复核对产物静默改写，后续可按需要另节点修订或随下一地图/网络修订处理。

## 7. 认识变化与对现行规则影响

- 认识变化：当前核心缺口已从“是否有网络工具”转为“真实科研历史未完整进入网络/地图”；网络可读/探针通过未带来 E6b 或选择因果敏感；N036–N041 的活动、关系、能力继承需逐项迁移而非按时间补边。
- 对现行规则影响：`维持暂定`；不改规范/基线/地图/网络。建议下一修订节点按本审计的最小修订建议预注册；本审计不授权直接改写。
- 修订记录：无（预注册与固定源提交未改）。

## 8. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；本审计读取其共同历史/角色独立/固定证据/消费原则，并按固定提交与独立复核分离工作；仍不宣称 `REUSED`（需不同问题实际复用并产生结果）。
- 消费的证据/代码/反例：固定源提交 `f7a1fa19c76c64bcad88ea4b31b2928f18f647cb` 的任务文件、N001–N041 固定节点文件、N040/N041 网络/能力/反事实记录、N026/N039 阴性/限域结果、N030/N041 失败/复核阻断。
- 改变的决定：暂停继续增加网络查询/反事实功能，先完成历史证据审计；只提交草案与修订建议，不改正式地图/网络；保留 N041 `INCONCLUSIVE` 为负向结果。
- 失败拒绝条件：若发现遗漏节点、伪造因果、按时间顺序补边、改写保护文件/历史、把审计文档/测试通过当科学能力，则本审计失败并停止；若后续固定证据推翻本审计关系/根初衷判断，按 GOVERNANCE §6.2 修订并保留旧版。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N041（及远端交接源提交 `f7a1fa19c76c64bcad88ea4b31b2928f18f647cb`）；来源：任务文件 §6 与委方“远端更新，执行下一步裁决”；`line_transition`：`none`；本节点未写入地图。

## 9. 能力增量、目标距离与下一步

- 能力增量：新增可重跑历史清单脚本与机器可读 inventory；形成活动账/关系候选/能力继承/根初衷/当前位置五份可复核审计草案；复跑固定实验与网络工具；未增加科学判断或真实领域能力，未新增正式地图/网络节点。
- 目标距离：E6b 仍 `partial`；GAP-01 未开始；MW-001 `RECORDED`；网络/地图未覆盖 N036–N041；无 I2 无前史窗口；完整科研推演网络尚未恢复。
- 下一步出处：本审计 `CURRENT_POSITION.md` 候选 A 与任务 §6；建议后续独立预注册修订节点，按 `RELATION_CANDIDATES.md` §4 最小修订建议迁入 N036–N041 活动/关系/能力并补测试覆盖；不得直接以本草案静默改图。若复核发现缺口，先修正并保留旧记录。
