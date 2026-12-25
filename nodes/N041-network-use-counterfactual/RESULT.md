# N041 结果：N040 网络修正、AI 实际使用与上下文反事实测试

> **对象契约**：类型=科研上下文使用/反事实验证节点结果；初衷=执行 N040 结果下一步：修正网络小问题、让 AI 实际读取网络作下一初衷选择并测试关键结果移除后的上下文反事实；职责=记录修正、反事实变体、两次 AI 输出与裁定；边界=不新增科学实验/领域结论，不证明 E6b/真实领域科学，不改规范/基线/地图/历史/子项目。

## 1. 预注册与固定证据引用

- 预注册：`df930013ee1ee99b7d2a1e55e47af55a06fdb63b:nodes/N041-network-use-counterfactual/PREREGISTRATION.md#sha256:1506145c3396d9a925c907484d081ba5729afea29a528d8df966b3c20c22a650`。
- 基线提交：`4cf23b5f123df1aa786891b037460d92f1438a48`（N040 关闭）。
- 产品/工程提交：`31b513cd6717608da70d72eec5b68734ba3d0103`。
- 基线网络：`31b513cd6717608da70d72eec5b68734ba3d0103:science/network/network.json#sha256:a5a9ef67a79ed62d4550feade739885c17e376311db3863adc68f53524ae3c16`。
- 查询/反事实/测试/说明：
  - `31b513cd6717608da70d72eec5b68734ba3d0103:science/network/query.py#sha256:10122a56f780a701e759077c226b4642e1c3a61784f864580128dff67b49f077`
  - `31b513cd6717608da70d72eec5b68734ba3d0103:science/network/make_counterfactual.py#sha256:03df57a365297805597775afbbffa05f9fc68935232bae4c838d4ce1b77d7149`
  - `31b513cd6717608da70d72eec5b68734ba3d0103:science/network/test_network.py#sha256:49aa21407c4a81ec3247611261ade2d60710cc490414de32c9a9762c1de0473c`
  - `31b513cd6717608da70d72eec5b68734ba3d0103:science/network/README.md#sha256:671f4f55e84d78c75111c3aa390053d475b6e448b5e33fb9a72a2d250cab18d1`
- 反事实网络（由上述脚本确定性重生成于 `/tmp/n041_cf.json`，非仓库持久文件）SHA-256：`cd24a34815322fbdefe74a8c895933d483fc631ba0d52540930e174be069f5ab`。
- AI 使用记录（复核版本）：`59d2f76e6b75cd84a6f2181166f25126614f8edf:nodes/N041-network-use-counterfactual/AI_CONTEXT_USE.md#sha256:c51918439b62657736195d01765ac87b840609a13e8e9dad8daaf8e3eddc3c8d`。
- 本结果复核版本：`59d2f76e6b75cd84a6f2181166f25126614f8edf:nodes/N041-network-use-counterfactual/RESULT.md#sha256:f140e90c0c87a526a27ed08ab6da84a3c9e762a5bf6136a2e99687a03367cb91`；本收尾版本对阻塞项的更正见 §7。

## 2. 实施摘要

- `science/network/README.md` 更正为 7 能力节点/8 探针，并记录 `--network` 与 `make_counterfactual.py`。
- `science/network/network.json`：`B_E6B.origin_refs` 的 `DEFINITION.md` 改为 `C_DEF`；`B_PROTO` 原因措辞明确为 N034/N035/N037/N038（不含 N036）；增加 `meta.known_gaps` 四项，保留未迁移/限域缺口说明。
- `science/network/query.py`：新增全局 `--network <path>`；`verify-capabilities --id <unknown>` 返回非零并报未知 ID；`validate` 校验分支 `origin_refs`；`position` 打印 `KNOWN_GAPS`。
- 新增 `science/network/make_counterfactual.py`：`ablate_pr001` 删除 `Q_PR001,E_PR001,R_PR001,Q_METHOD,E_METHOD,R_METHOD` 及 incident edges，清理分支/当前位置引用，其余节点/边/能力保留；输出 33 节点/33 边。
- `science/network/test_network.py` 增至 8 项测试，新增未知能力失败与反事实消融测试。

## 3. 验证

- `python3 -B science/network/query.py validate` → `OK: network valid (39 nodes, 40 edges, 7 branches)`。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全部 `PASS`，`OK: all capability probes passed`。
- `python3 -B -m unittest science.network.test_network -q` → 8 tests OK。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `make_counterfactual.py --mode ablate_pr001` → 33 节点/33 边；`query.py --network /tmp/n041_cf.json validate` → `OK: network valid (33 nodes, 33 edges, 7 branches)`。
- 基线/反事实 `position` 可观察差异：反事实摘要为消融说明，`REFUTED_PATHS` 为空；`next` 均仍列 `Q_E6B` 与 `Q_DOMAIN`。
- 独立复核者另行重算：基线/变体 SHA-256 与记录一致；63 条 `source_refs`/33 唯一引用重算 0 错误；变体无悬挂引用（被删 ID 仅在 `meta.counterfactual`）；`verify-capabilities --id NO_SUCH_CAP` 退出 1。

## 4. AI 上下文使用与反事实结果

- 详见 [AI_CONTEXT_USE.md](AI_CONTEXT_USE.md)。两个独立上下文只读 AI 会话使用同一提示，仅网络路径不同（基线/反事实）；会话独立性为 `REPORTED`（I1 子会话），无法从仓库独立验证。
- 两次会话均选择下一初衷推进 `Q_E6B`/`B_E6B`（开放式候选生成/无前史窗口检验）；均未选 `Q_DOMAIN` 与继续 `BR_PROTO` 受控原型。
- 基线输出引用 `R_PR001 -> Q_METHOD -> R_METHOD` 链；反事实输出不引用被删节点，引用 `meta.counterfactual` 与保留能力节点 scope。**出处引用变化，但下一初衷目标/分支未变化。**
- 按预注册判据：`SUPPORTED` 要求目标/分支不同，未满足；`REFUTED` 要求选择完全相同且无网络出处变化，出处已变化，未严格满足。记为 **`INCONCLUSIVE`（负向/限域）**，不归入 SUPPORTED 或 REFUTED，不宣称 E6b 进展。
- 注：反事实输出字段路径写作 `current_position.known_gaps`，实际为 `meta.known_gaps`（由 `position` 打印）；原文保留，属字段路径小误，不改变选择。

## 5. 边界与未证明事项

- 仅验证网络修正、反事实变体可生成/可查询，以及一次独立上下文 AI 使用输出；不证明 AI 选择科学正确、真实领域有效或 E6b `met`。
- 反事实消融按预注册保留 `CAP_N026`/`CAP_N039` 能力节点；反事实 AI 已注意并限定其 scope。
- 未新增科学实验/数据；未改规范/基线/地图/历史/子项目；未伪造边/能力。

## 6. 复核、裁定与失败记录

- 独立上下文 AI 复核（1/1 轮预算，I1，非外部人类/I2）：**工程/治理 `PARTIAL`**，科学/经验 `INCONCLUSIVE`；见 [REVIEW.md](REVIEW.md)。
- 阻断项：(1) 复核前状态表/RESULT 自判 `PASS`，与“待复核”自相矛盾，违反 §2.1/§5.3/§2；(2) N041 文件未用 §4.1.1 文件级 `commit:path#sha256:` 引用；(3) 缺方法/线继承记录与模板字段。
- 本收尾提交已更正：(1) 状态改为 `PARTIAL` 并记录复核结果；(2) 在 §1/§7 补文件级固定引用；(3) 在 §7/§8 补方法继承与线继承。按预注册 1/1 轮预算未追加第二轮复核，故不签发 `PASS`；旧记录/复核对象保留。
- 工程/治理验收：`PARTIAL`（限定范围：修正/变体/查询/测试通过；复核阻断项已在收尾记录更正但未再复核）。
- 科学/经验裁定：`INCONCLUSIVE`（负向/限域：目标未因消融改变，仅出处变化；不构成 E6b/真实科学证据）。
- 复核轮次与预算核对：1 / 1；复核 `PARTIAL`，按规则停止，不宣称 closure PASS。
- 非阻塞项处理：N040 注记 4（`C_GOV` 未引 N036）与 `BR_PROTO` 标题 N034–N038 残留不在本收尾静默改写网络（保持已复核网络哈希/AI 输入不变）；记录为延期，复评触发为下一次网络迁移/修订节点或 N040 后继清理。`query.py validate` 未校验 `current_position` 列表与节点级引用；`test_counterfactual_ablation` 未断言完整删除集与能力保留；后续网络修订时补强。N040 复核注记 3 的措辞部分已在 `network.json` 分支 reason/summary 兑现。

## 7. 认识变化、对现行规则影响与修订记录

- 认识变化：反事实消融 PR001/N026/N039 节点/边后，AI 仍选择推进 `Q_E6B`，仅出处引用变化；说明“网络可读/有出处”不等于“下一初衷选择对关键证据消融敏感”。预注册二值判据未覆盖“目标相同但出处变化”，本次保守记为 `INCONCLUSIVE`。
- 对现行规则影响：`维持暂定`；不改规范/基线/地图。后续预注册应给出穷尽分类（目标敏感/仅出处敏感/不敏感），并在预注册中显式写入模板字段与证据引用格式。
- 修订记录：复核前状态误标 `PASS` 已在收尾改为 `PARTIAL` 并保留原复核对象 `59d2f76...`；未静默覆盖旧记录。N041 证据引用格式由散文改为 §4.1.1 文件级引用。

## 8. 方法与线继承

- 继承方法资产：`N/A`（本节点为科研推演网络修正与 AI 上下文反事实使用，不涉及 `MW-001` 等具体科研方法资产复用；`MW-001` 未 `REUSED`，保持 `RECORDED`）。
- 消费的证据/代码/反例：N040 固定网络/查询/能力清单（`4cf23b5...`）、N040 REVIEW 非阻塞注记、`GOVERNANCE.md` §4.1.1/§2.1/§5.3、N039/N040 复核流程先例、本次两次独立 AI 输出与复核阻断项。
- 改变的决定：将工程状态由误标 `PASS` 改为 `PARTIAL`；不签发 closure PASS；不宣称 E6b 进展；把 N040 残留注记与测试覆盖缺口显式延期而非静默忽略。
- 失败拒绝条件：若后续出现目标/分支随消融改变的可复核输出，可推翻本次 `INCONCLUSIVE`；若网络修订改变已复核哈希/AI 输入，则本次输出仅适用于 `31b513c...` 网络版本并须重新预注册；若补充证据证明 N040 残留注记应改，则按新节点修订而非覆盖本记录。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N040；来源：N040 RESULT 下一步与委方“执行下一步裁决”；`line_transition`：`none`；本节点自身未写入地图。

## 9. 能力增量、目标距离与下一步

- 能力增量：网络修正、全局 `--network` 查询、`ablate_pr001` 反事实生成、8 项网络测试与一次独立上下文 AI 使用记录；未增加科学能力/E6b 能力。
- 目标距离：E6b 仍 `partial`；MW-001 `RECORDED`；GAP-01 未开始；无 I2 无前史窗口；网络仍为种子非完整历史。
- 下一步出处：本节点 REVIEW 阻断/非阻塞项与 `AI_CONTEXT_USE.md` 结果。建议后继预注册：(a) 更细选择敏感度反事实（如改变开放问题集合/移除 `Q_E6B`，但须注意不得伪造能力/自动选择）；(b) 让 AI 在真实/半真实问题（GAP-01/PR001 后继）使用网络并记录“上一初衷→结果/缺口→下一初衷”；(c) 在下一网络修订中处理 N040 残留注记与测试覆盖缺口，而非继续纯治理扩张。
