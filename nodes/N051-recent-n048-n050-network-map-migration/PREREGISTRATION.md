# N051 预注册：N048–N050 近期活动迁入网络与 PROJECT_MAP 覆盖更新

> **对象契约**：类型=建设/迁移节点；初衷=执行 N050 后的自然下一步：把 N048–N050 活动迁入科研推演网络并补入 PROJECT_MAP 节点/线/关系，保持历史上下文完整；职责=3 节点/5 边/状态字段/地图行/测试/文档与裁定；边界=不改 CHARTER/DEFINITION/GOVERNANCE/BASELINE/历史节点/N048–N050 产物/子项目/能力；不迁移 N051 自身；不补造因果。

## 1. 起因与固定出处

- 直接出处：N050 RESULT/REVIEW（N050 严格复制试验完成）与 N048/N049 固定结果；`PROJECT_MAP.md` 当前缺 N048–N050；网络当前 72 节点/98 边/8 分支缺少 N048–N050。
- 固定源提交：`7197361310c0c6e6574cab089c80633affedef70`（N051 预注册前 main HEAD）。
- 固定引用：
  - N048：`7197361310c0c6e6574cab089c80633affedef70:nodes/N048-recent-history-and-map-coverage/RESULT.md#sha256:89972de06e7535a9328de8c090b92df5dac72b79cc7111586b75822c317f7d1b`；REVIEW `7197361310c0c6e6574cab089c80633affedef70:nodes/N048-recent-history-and-map-coverage/REVIEW.md#sha256:07be2861e4f09db17944aef6788f48ecacbfc370dbf8d07fc416b9e6c5ff277d`。
  - N049：`7197361310c0c6e6574cab089c80633affedef70:nodes/N049-e6b-open-generation-ablation-test/RESULT.md#sha256:f9762a144b16b22bc61896cf17a556daee62ea1722ec7c0c05dda14295f2b9df`；REVIEW `7197361310c0c6e6574cab089c80633affedef70:nodes/N049-e6b-open-generation-ablation-test/REVIEW.md#sha256:9e5d2b00295cb9be91decdfc957b9563a0fc9ee5470ba22b0bf589352e66d2d0`。
  - N050：`7197361310c0c6e6574cab089c80633affedef70:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c`；REVIEW `7197361310c0c6e6574cab089c80633affedef70:nodes/N050-e6b-strict-open-generation-replication/REVIEW.md#sha256:d90e092cd66f93400d7d00e4209083ca7fb006a73fd40e2a2a35ac6e3cef32ff`。
- 继承假设：N048/N049/N050 固定状态分别为 PASS/N/A、PARTIAL/INCONCLUSIVE、PASS/SUPPORTED（仅 I1 限域）；`MW-001` 仍 `RECORDED`；E6b 仍 `partial`。

## 2. 操作范围

1. **网络新增 N048–N050**（`kind=conclusion`、旧 `status=completed`、`source_refs` 为 `7197361310c0c6e6574cab089c80633affedef70` 的 PREREG/RESULT/REVIEW）：
   - `N048`：PASS/N/A，scope「N043–N047 迁入网络与 PROJECT_MAP 覆盖更新（工程限定）」；
   - `N049`：PARTIAL/INCONCLUSIVE，scope「I1 4 会话开放生成/消融；复核 PARTIAL；原始输出后补；严格逐候选判据未满足」；
   - `N050`：PASS/SUPPORTED，scope「仅 I1 4 会话/预注册四项可操作判据；分类 provenance_sensitive_only；E6b 仍 partial」。
2. **网络新增 5 边**：`N047 --derives--> N048`（N048 执行 N047 后续）；`N048 --derives--> N049`（N049 执行 N048/N044 建议）；`N049 --derives--> N050`（N050 严格复制 N049）；`N049 --informs--> Q_E6B`、`N050 --informs--> Q_E6B`（I1 试验限域信息，不构成 E6b met）。不增其他边。
3. **分支/元数据**：`B_MAIN.node_refs` 追加 N048/N049/N050；其余分支不变；`meta.version` 0.6→0.7；`meta.note` 记录 N051；`meta.known_gaps` 更新（N001–N050 活动/过程已覆盖，N051 当前未入；工具清单/lifecycle/部分分支仍缺）；`current_position.summary` 更新。
4. **PROJECT_MAP**：节点表补 N048–N050（L001）；L001 refs/current_state/transition_ref 补 N048–N050；关系表补 `N047→N048`、`N048→N049`、`N049→N050`、`N049/N050→Q_E6B`（I 限域，不构成 E6b met）；覆盖说明更新 N001–N050（N051 当前未入图）；§3.2 行更新 N040–N051；GAP-07 更新。不改旧 N001–N047 节点/关系/失败记录。
5. **测试/文档/入口**：`test_network.py` 新增 `test_n048_n050_migration`（`path --to N050` 含 `N049 --derives--> N050`；`node --id N049` 含 PARTIAL/INCONCLUSIVE；`node --id N050` 含 SUPPORTED）；共 15 tests。更新 `science/network/README.md`（75 节点/103 边/8 分支）、`science/README.md`、`README.md`、`CURRENT.md`。

## 3. 判据与边界

- 成功标准：预注册先于实施；保护文件/历史/N048–N050/子项目未改；N048–N050 状态/引用与固定记录一致；5 边有依据；旧 72 节点/98 边/8 分支/能力/旧 status 不变（仅追加/meta/B_MAIN）；`validate`、`verify-capabilities`、`test_network`（15）、`check_docs`、5 项工具单测通过；1 轮独立上下文 AI 复核 PASS（I1）。
- 失败/停止：状态/引用错配、旧记录/拓扑被改、测试/校验失败且预算内不能修正、复核未 PASS → `PARTIAL/FAIL` 停止并保留记录。
- 复核预算 1 轮（I1）；超预算停止。
- 预算：一次迁移+地图/测试/文档+1 轮复核；无外部数据/平台。
- 禁止事项：不改规范/基线/历史/子项目/能力；不补造边/因果；不迁移 N051 自身；不把 N049/N050 试验写成 E6b met/I2/真实领域；不静默改历史/预注册。
- 修订规则：可修订须记录旧/新、因果事实、前后可比与显式裁定。

## 4. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`；不宣称 `REUSED`）；消费 N048–N050 RESULT/REVIEW、N044 GAP_AUDIT、N040/N041 网络 schema。
- 改变的决定：补 N048–N050 活动与地图覆盖，不扩能力清单/lifecycle/更强消融。
- 失败反例拒绝条件：若状态/边无固定依据、旧记录/拓扑被改、或把 I1 试验写成 E6b met/target 敏感，则回退并保留记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N050；来源：N048–N050 固定结果与地图缺口；`line_transition`：`none`。
