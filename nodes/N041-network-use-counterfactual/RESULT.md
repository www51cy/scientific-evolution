# N041 结果：N040 网络修正、AI 实际使用与上下文反事实测试

> **对象契约**：类型=科研上下文使用/反事实验证节点结果；初衷=执行 N040 结果下一步：修正网络小问题、让 AI 实际读取网络作下一初衷选择并测试关键结果移除后的上下文反事实；职责=记录修正、反事实变体、两次 AI 输出与裁定；边界=不新增科学实验/领域结论，不证明 E6b/真实领域科学，不改规范/基线/地图/历史/子项目。

## 1. 预注册与固定版本

- 预注册：`nodes/N041-network-use-counterfactual/PREREGISTRATION.md`。
- 预注册提交：`df930013ee1ee99b7d2a1e55e47af55a06fdb63b`。
- 基线提交：`4cf23b5f123df1aa786891b037460d92f1438a48`（N040 关闭）。
- 产品/工程提交：`31b513cd6717608da70d72eec5b68734ba3d0103`。
- 基线网络 SHA-256：`a5a9ef67a79ed62d4550feade739885c17e376311db3863adc68f53524ae3c16`。
- 反事实网络（`/tmp/n041_cf.json`）SHA-256：`cd24a34815322fbdefe74a8c895933d483fc631ba0d52540930e174be069f5ab`。
- 阶段状态：`PENDING`（待独立复核；复核后更新裁定）。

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

## 4. AI 上下文使用与反事实结果

- 详见 [AI_CONTEXT_USE.md](AI_CONTEXT_USE.md)。两个独立上下文只读 AI 会话使用同一提示，仅网络路径不同（基线/反事实）。
- 两次会话均选择下一初衷推进 `Q_E6B`/`B_E6B`（开放式候选生成/无前史窗口检验）；均未选 `Q_DOMAIN` 与继续 `BR_PROTO` 受控原型。
- 基线输出引用 `R_PR001 -> Q_METHOD -> R_METHOD` 链；反事实输出不引用被删节点，引用 `meta.counterfactual` 与保留能力节点 scope。**出处引用变化，但下一初衷目标/分支未变化。**
- 按预注册判据：`SUPPORTED` 要求目标/分支不同，未满足；`REFUTED` 要求选择完全相同且无网络出处变化，出处已变化，未严格满足。记为 **`INCONCLUSIVE`（负向/限域）**，不归入 SUPPORTED 或 REFUTED，不宣称 E6b 进展。

## 5. 边界与未证明事项

- 仅验证网络修正、反事实变体可生成/可查询，以及一次独立上下文 AI 使用输出；不证明 AI 选择科学正确、真实领域有效或 E6b `met`。
- 反事实消融按预注册保留 `CAP_N026`/`CAP_N039` 能力节点；反事实 AI 已注意并限定其 scope。
- 未新增科学实验/数据；未改规范/基线/地图/历史/子项目；未伪造边/能力。

## 6. 裁定

- 工程/治理验收：`PASS`（限定范围：修正/变体/查询/测试与文档一致性通过）。
- 科学/经验裁定：`INCONCLUSIVE`（负向/限域：目标未因消融改变，仅出处变化；不构成 E6b/真实科学证据）。
- 复核状态：待 1 轮独立上下文复核。
- 下一步（待复核后确认）：预注册更细的反事实/选择敏感度测试（如移除 `Q_E6B` 或改变开放问题集合，或让 AI 在真实/半真实任务使用网络），并避免把“网络可读/有出处”写成“选择受关键证据影响”。
