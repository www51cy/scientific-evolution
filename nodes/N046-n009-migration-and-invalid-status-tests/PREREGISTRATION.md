# N046 预注册：N009 历史迁入与非法状态字段校验测试补强

> **对象契约**：类型=建设/验证节点；初衷=执行 N045 结果下一步中的最小明确缺口：按 N044 GAP_AUDIT 迁入缺失的 N009 活动（含其回流边/分支），并为 N045 新增状态字段补上“非法值被 validate 拒绝”的自动化测试；同时核验 N045 REVIEW 指出的 N044 历史残留（不改 N044）；职责=固定迁移范围、测试与核验输出；边界=不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/PROJECT_MAP/历史节点/N044 产物/子项目；不迁移其他历史；不改旧 status/裁定/拓扑能力；不宣称历史完整/E6b。

## 1. 起因、出处与承继

- 直接出处：N045 RESULT `f0b7d18fdb3346f31ca0f289b96ea087098b4212:nodes/N045-status-semantics-implementation/RESULT.md#sha256:2af2fa4f684836af25a95d1a63e72ef1cfc1de75eeb45274d8111056d4cac074` §9 下一步 (a)/(b) 与 N045 REVIEW 非阻塞注记 1/3；N044 `GAP_AUDIT.md` `72ee348fd6e5767f9427612b87c74b855882ba72:nodes/N044-history-network-consumption-validation/GAP_AUDIT.md#sha256:e2d7eedf6530472cf19c7d16ce1316f41dde1c5b4eeda71449e0a46cbe6a375e` N009 缺口行。
- 固定源提交：`f0b7d18fdb3346f31ca0f289b96ea087098b4212`（N046 预注册前 main HEAD）。
- 继承假设及状态：N009 固定节点文件在 `f7a1fa19c76c64bcad88ea4b31b2928f18f647cb`（`DOCUMENTED`）；network 当前 48 节点/63 边/7 分支/7 能力/8 探针、30 节点有状态字段（`DOCUMENTED`）；N044 历史残留摘要（`DOCUMENTED`，不在本节点修改）；`MW-001` 仍 `RECORDED`。
- 分析单元与边界：`science/network/network.json`（仅新增 N009 节点/边/分支与 known_gaps/version/note、N009 状态字段）、`science/network/query.py`（不改逻辑，仅可能测试用）、`science/network/test_network.py`、`science/network/README.md`、`science/README.md`、`README.md`、`CURRENT.md`、`nodes/N046-n009-migration-and-invalid-status-tests/`；不改 `PROJECT_MAP.md`/规范/历史/子项目。
- 对问题/框架本身的反证：若 N009 固定证据不足以支持边/分支（如回流关系无依据），则只加节点/必要边或停止相应迁移，保持 GAP；若非法字段测试无法稳定复现（受哈希/路径影响），改为记录限制，不伪造通过。

## 2. 目标与操作范围

1. **N044 历史残留核验**：确认 N044 `RESULT.md` 摘要仍写“缺 N009/仅结果节点”、`STATUS_SEMANTICS_PROPOSAL.md` 枚举示例仍写 N026 简称；记录为 N044 历史已知残留，不改 N044 文件（N045 REVIEW 已记录）。
2. **N009 迁移（最小范围）**：
   - 在 `network.json` 增加 `N009` 活动/结论节点（`kind=conclusion`、旧 `status=completed`、`source_refs` 为 N009 PREREG/RESULT/REVIEW 在 `f7a1fa19c76c64bcad88ea4b31b2928f18f647cb` 的文件级引用；新增 `engineering_status=PASS`、`scientific_status=N/A`、`scope=修订开放性/拒绝性判断否证规则（N009 PASS；规则并入治理/模板）`）。
   - 新增边：`C_GOV --informs--> N009`（治理已有可修订原则，实际错误暴露执行约束缺口；来源 N009 预注册 §1 REPORTED + 治理 §6.1）；`N009 --returns_to--> C_GOV`（N009 将暂定判断/拒绝性结论否证与复评规则并入 GOVERNANCE §6.4/AGENTS/模板 §11；来源 N009 RESULT）。
   - 新增分支 `B_OPEN`（`line_type` 无此字段；`status=returned`、`origin_refs=["C_GOV"]`、`reason=N009 修订开放性/拒绝性判断规则，返回到治理 §6.4/模板`、`node_refs=["N009"]`）；不改其他分支。
   - `meta.known_gaps` 移除 N009 缺失项，改为仍缺 `N001–N003/N010–N018/N023–N025/N029/N034–N035` 等；`meta.version` 0.3→0.4；`meta.note` 记录 N046 迁移 N009。
   - 不改 N009 之外任何节点/字段/拓扑；不改 `current_position` 开放问题/refuted/stopped 列表（N009 为已返回规则修订，不是开放问题/反例）；可在 `current_position.summary` 补“N009 修订开放性活动已迁入”或保持（若改需固定依据）。
3. **非法状态字段自动化测试**：
   - 在 `test_network.py` 新增测试：以临时副本对 `N041` 分别注入非法 `engineering_status`、非法 `scientific_status`、非字符串 `scope`，运行 `query.py --network <tmp> validate`，断言非零退出且 stderr 含对应错误；不改主 `network.json`。
   - 保留现有 10 项测试。
4. **文档/入口**：`science/network/README.md` 更新 49 节点/65 边/8 分支、N009 迁移、known gaps（仍缺列表）、N046 边界；`science/README.md` 更新网络迁移摘要；`README.md`/`CURRENT.md` 登记 N046 状态。

## 3. 预期、判据与验证

- 预期：N009 进入网络可经 `C_GOV -> N009 -> C_GOV`；`B_OPEN` 可查；非法状态字段校验被测试覆盖；N044 残留有记录且未改历史。
- 成功标准：
  1. 预注册先于实施；保护文件/历史/N044/子项目未改；
  2. N009 节点/2 边/1 分支有固定引用与依据；N009 状态字段与固定 RESULT 一致（PASS/N/A）；其余 47 节点字段/旧 status/拓扑不变；
  3. 节点/边/分支/能力计数为 49/65/8/7/8（能力 7/探针 8）；`validate`、`verify-capabilities`、`test_network`（10+新增）、`check_docs`、5 项工具单测全部通过；
  4. 非法字段测试在临时副本上真实运行并通过；不修改正式文件；
  5. 1 轮独立上下文 AI 复核 PASS（I1，非外部人类/I2）；README/CURRENT 与 RESULT 一致。
- 失败/停止：N009 无足够固定证据、边/分支依据不足；非法字段未被拒绝；validate/测试失败且预算内不能修正；误改历史/规范/地图/其他节点；复核未 PASS → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算 1 轮（I1）；超预算停止，不签发 PASS。
- 预算：一次最小迁移 + 测试/文档更新 + 1 轮复核；无外部数据/网络/平台。
- 禁止事项：不改规范/基线/地图/历史节点/N044/子项目；不补造边/能力；不迁移其他历史；不删失败/阴性；不把 N009 迁移/测试通过当科学能力/E6b；不静默改预注册。
- 修订规则：可修订但须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N044 GAP_AUDIT、N045 RESULT/REVIEW、N042 关系候选（N009→N010 仅部分，不扩）、N009 固定文件。
- 改变的决定：先补 N009 单一明确缺口并自动化验证 N045 校验错误路径；不扩为全量剩余历史迁移。
- 失败反例拒绝条件：若 N009 边/回流无固定依据或非法字段测试不能复现，则拒绝该部分并保留缺口；若后续发现 N009 归属/关系错误，按 §6.2 修订保留旧版。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N045；来源：N045 RESULT/REVIEW 与 N044 GAP_AUDIT；`line_transition`：`none`。
