# N045 节点状态字段回填映射

> **对象契约**：类型=状态语义回填依据表；初衷=逐项记录 `engineering_status`/`scientific_status`/`scope` 的固定来源；职责=列出每个被回填节点的字段值与固定 RESULT/REVIEW 依据；边界=不改旧 `status`，不新增/删除节点/边/能力，不改科学裁定；未列出的节点保持字段缺失。

## 1. 固定依据

- N044 状态语义提案（方案 C；本节点只实施 engineering/scientific/scope 子集，不实施 lifecycle）：`72ee348fd6e5767f9427612b87c74b855882ba72:nodes/N044-history-network-consumption-validation/STATUS_SEMANTICS_PROPOSAL.md#sha256:3b1e9322c974ca1502fb85784e24a9020991948780fcaa4e1a1f9e7b25be6cd9`。
- N042 活动账/复核（逐节点工程/科学裁定摘要）：`9e913e4a17c12ec3242ca16569cca2721778ad93:nodes/N042-history-reconstruction-audit/ACTIVITY_LEDGER.md#sha256:2acef370be6da80e7973ed878adaad6b91c0f4c2d0cd2e3f6bb7200faeb69762`；`bbf296d43c16bf94b13caeed877ad90a34264f8b:nodes/N042-history-reconstruction-audit/REVIEW.md#sha256:2032eec003b370cae8c01c842da896b28d6f085eebfb1771ef8be8d269427751`。
- N043 迁移结果/复核（新增节点与固定引用）：`9c004604076d8122af6b15f67f3adc3cf1ac5800:nodes/N043-history-network-map-migration/RESULT.md#sha256:58a0d9d2e70620aaa5a7bf932a0d5187c35458517b2c03c31d08b04e9c5cc8cb`；`9c004604076d8122af6b15f67f3adc3cf1ac5800:nodes/N043-history-network-map-migration/REVIEW.md#sha256:1f75c6a6f78283a49efd103915dde436bc7f97ab287230b9219f5dedaf83f710`。
- 每个节点的固定 `PREREGISTRATION.md`/`RESULT.md`/`REVIEW.md` 为该节点 `source_refs` 所指向版本；状态映射不新增证据来源。

## 2. 回填映射

| 节点 ID | engineering_status | scientific_status | scope | 固定依据（节点 RESULT/REVIEW 摘要） |
|---|---|---|---|---|
| E_CHECK | PASS | SUPPORTED_LIMITED | 固定快照 9fa5214 九类缺陷检查器边界（D1–D5 检出、D6–D9 未检出） | N015：工程 PASS；科学 SUPPORTED 仅限九类/固定快照 |
| R_CHECK | PASS | SUPPORTED_LIMITED | 同上（N015 结果节点） | N015 RESULT/REVIEW |
| E_PR001 | PASS | REFUTED | PR001 固定合成数据 OLS 调整检验（阴性保留） | N026：工程 PASS；科学 REFUTED（仅 PR001 固定合成数据） |
| R_PR001 | PASS | REFUTED | 同上（N026 结果节点） | N026 RESULT/REVIEW |
| E_METHOD | PASS | SUPPORTED_LIMITED | PR001 固定合成数据、有限方法语法、5 折 CV 与随机化留出 | N039：工程 PASS；科学 SUPPORTED 仅 PR001 固定数据 |
| R_METHOD | PASS | SUPPORTED_LIMITED | 同上（N039 结果节点） | N039 RESULT/REVIEW |
| E_N004 | PARTIAL | N/A | N004 出处/自主性修订首轮；复核未通过按预算停止 | N004 RESULT/REVIEW |
| E_N005 | PARTIAL | N/A | N005 修复未彻底；复核未通过停止 | N005 RESULT/REVIEW |
| C_N006 | PASS | N/A | N006 E4/E6/盲评/ERRATA 修复 | N006 RESULT/REVIEW |
| E_N007 | PARTIAL | N/A | N007 哈希规则核心通过但模板缺口；停止 | N007 RESULT/REVIEW |
| C_N008 | PASS | N/A | N008 模板哈希字段修复 | N008 RESULT/REVIEW |
| E_N019 | PARTIAL | N/A | N019 地图自身演化字段/入口修订未通过 | N019 RESULT/REVIEW |
| E_N020 | PARTIAL | N/A | N020 地图证据字段/入口修复未通过 | N020 RESULT/REVIEW |
| E_N021 | PARTIAL | N/A | N021 残留入口矛盾修复未通过 | N021 RESULT/REVIEW |
| C_N022 | PASS | N/A | N022 入口状态统一并建立基线 v4 | N022 RESULT/REVIEW |
| E_N030 | PARTIAL | N/A | N030 地图补登记/基线 v6 因线归属冲突被复核阻断 | N030 RESULT/REVIEW |
| C_N031 | PASS | N/A | N031 修正线归属并建立基线 v6 | N031 RESULT/REVIEW |
| R_N034 | PASS | SUPPORTED_LIMITED | 合成因果闭环对照（80 种子/T=20；仅合成） | N034 RESULT/REVIEW |
| R_N035 | PASS | SUPPORTED_LIMITED | 受控布尔思维/自修订原型（固定修订步骤） | N035 RESULT/REVIEW |
| R_N037 | PASS | SUPPORTED_LIMITED | 受控方法/问题选择原型（两候选表示/固定规则） | N037 RESULT/REVIEW |
| R_N038 | PASS | SUPPORTED_LIMITED | 合成全联合变化检测/查询 EIG（T=10/一次变化） | N038 RESULT/REVIEW |
| N032 | PARTIAL | N/A | 全项目完整性审计（运行验证受环境阻塞、无独立复核） | N032 RESULT |
| N033 | PASS | N/A | 运行与自演化设计提案（未采纳 PROPOSAL） | N033 RESULT/REVIEW |
| N036 | PASS | N/A | 一致性合并、N033 九项裁决与基线 v7（治理维护） | N036 RESULT/REVIEW |
| N037 | PASS | SUPPORTED_LIMITED | 受控方法/问题选择原型 | N037 RESULT/REVIEW |
| N038 | PASS | SUPPORTED_LIMITED | 合成全联合变化检测/查询 EIG | N038 RESULT/REVIEW |
| N039 | PASS | SUPPORTED_LIMITED | PR001 固定合成数据/有限方法语法方法选择 | N039 RESULT/REVIEW |
| N040 | PASS | N/A | 科研推演网络种子、查询与能力探针（工程限定） | N040 RESULT/REVIEW |
| N041 | PARTIAL | INCONCLUSIVE | 网络修正/AI 上下文反事实（PR001 消融；目标未变仅出处变化） | N041 RESULT/REVIEW |
| N042 | PASS | N/A | N001–N041 历史重建证据审计（工程限定） | N042 RESULT/REVIEW |

## 3. 未回填与边界

- 未回填：`ROOT`、问题节点 `Q_*`、`BR_PROTO`、`C_DEF`、`C_GOV`、能力节点 `CAP_*` 等（缺少或不属于本次统一工程/科学裁定映射；保持可选字段缺失，旧 `status` 不变）。
- `N043` 不在网络节点集中（仍待迁移），故无字段。
- `lifecycle` 字段本节点不实施（延后）；不改变 `status` 旧值；不改变节点/边/分支/能力数量与拓扑。
- 若后续发现某映射与固定 RESULT/REVIEW 冲突，按 §6.2 修订并保留旧记录；不得静默改写。
