# N061 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N061（N060 网络/地图回流与 Q_GAP04 关系）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N061 起草/实施；只读检查/哈希重算/实际运行校验与测试；未修改/提交/推送仓库文件）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`1b006d3c356e67081412148223e060723d7a5bfb`。
- 预注册提交：`679386c95c23bd7520ed62062e56730d029c2af3`；产品提交：`dbb8ed166ad57ef9ffe27f03b4fd4b9820fb492f`；固定源提交：`f66c71f0e7ed90ec5d818c681f0bf2232f327d98`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（无 BLOCKER/MAJOR；核心网络/地图回流、计数/版本、旧节点/边/能力/探针保护、哈希/测试/受保护文件全部通过并实际复跑；但 N061 RESULT 仍有 2 项 MINOR 文档口径问题与 3 项 NOTE）。
- **科学/经验：`N/A`**（迁移/回流节点，不产生新经验主张；不改变 N060 `PARTIAL/SUPPORTED_LIMITED`、E6b/I2 等）。

## 3. 发现

1. **[MINOR] N061 RESULT §2 标题残留“（产品提交待固定）”**：`1b006d3c356e67081412148223e060723d7a5bfb:nodes/N061-n060-network-flowback/RESULT.md#sha256:0424ef1105dbf80737cf3b707508c4397ac09e1508b01c9757fe5915d684b8a5` 第12行，而同文件第9行已固定产品提交 `dbb8ed166ad57ef9ffe27f03b4fd4b9820fb492f`；与 N058/N059/N060 同类 MINOR。
2. **[MINOR] RESULT §2 对 N060 `scope` 的引号内容不是网络字段原文**：RESULT 第15行 `scope「…」` 写入“候选规则未采纳、GAP-04 未关闭”等实际位于 `summary` 的内容；实际字段见 `1b006d3c356e67081412148223e060723d7a5bfb:science/network/network.json#sha256:a4f0d5193529dd5363207c64e57ef2c759b151461242d53e2f7f809da9c6ae38` 第1188行：“给定条件下固定 6 快照/11 注入受控研究；H1–H4/H6 限域支持、H5 D7 阴性；复核 1/1 PARTIAL，MAJOR 以复核后 baseline 补充记录、MINOR/NOTE 修订未再复核；非真实领域/不证明 E6b/I2/自主闭环”。事实不矛盾但字段引用不准确。
3. **[NOTE] 叙述缩写**：PREREG 第16行/RESULT 第15行叙述使用 `f66c71f...` 缩写；正式证据引用均完整 `commit:path#sha256` 且匹配，非最终证据违规；建议后续统一完整 commit 或“上述固定源提交”。
4. **[NOTE] RESULT §3 保留复核前待办注记**（“待最终复核前复跑/待最终复跑”）；本次复核已实际复跑全部命令通过，应按 N059 先例记录完成而非静默覆盖。
5. **[NOTE] CURRENT 部分摘要滞后**：`1b006d3c356e67081412148223e060723d7a5bfb:CURRENT.md#sha256:d125b0e4f133df5fd95268b8923219268cfbe470e0c91b527417d8a465029697` 第47行 GAP-07 仍只写 N001–N056 覆盖、第22行节点状态范围仍写 N029–N058，与 PROJECT_MAP 已更新 N058/N060 覆盖不一致；建议同步。

## 4. 已核验命令与结果摘要

- `HEAD=1b006d3c356e67081412148223e060723d7a5bfb`，工作树 clean，`origin/main` 一致。
- 提交链：`679386c^=f66c71f`、`dbb8ed1^=679386c`、`1b006d3^=dbb8ed1`；预注册先于产品提交。
- 变更范围 `git diff --name-status f66c71f..1b006d3` 恰为 9 个允许文件（N061 PREREG/RESULT、CURRENT、README、PROJECT_MAP、science/README、science/network/README、network.json、test_network.py）；N060 固定产物、N058/N059/N051–N057、规范/基线/结构/AGENTS/HANDOFF、handoffs、tools、子项目无差异；`git diff --check` exit 0。
- 哈希核验：N060 固定文件 6 条引用（PREREG `9241f7a1...`、RESULT `adc20723...`、REVIEW `ea731e60...`、EXPERIMENT `d02abc31...`、REVISION `1a8d115c...`、baseline_supplement `dcfd406e...`）在 `f66c71f` 全部匹配；N061 PREREG 10 条、RESULT 6 条正式引用全部匹配；产品文件在 `dbb8ed1` 的哈希（network `a4f0d519...`、PROJECT_MAP `6e81540d...`、test_network `a5989907...`、network README `a29ba555...`、science README `cc021611...`）全部匹配；network.json 全部 213 条 source_refs 均为完整 40+64 小写格式且哈希匹配。
- 网络结构：84 节点/113 边/8 分支/7 能力/8 探针；`meta.version=1.1`；深比较 `f66c71f`：仅新增 N060 与 2 条边（`Q_GAP04 --derives--> N060`、`N060 --informs--> Q_GAP04`）；旧 83 节点/111 边/旧状态/能力/探针逐字节不变；仅 B_MAIN 追加 N060，其余 7 分支不变；Q_GAP04 保持 `open_partial`。
- `python3 -B science/network/query.py validate` → `OK: network valid (84 nodes, 113 edges, 8 branches)`，exit 0。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全 PASS，exit 0。
- `python3 -B -m unittest science.network.test_network -q` → 19 tests OK，exit 0。
- `python3 -B tools/check_docs.py` → OK，exit 0。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK，exit 0。
- CLI 抽查：`node --id N060` 字段及双向边正确；`node --id Q_GAP04` 含 N060 incoming informs/outgoing derives；`path --to N060` 含 `Q_GAP04 --derives--> N060`；`position` 含 N060 限域摘要；`branches` 8 分支且 B_MAIN 含 N060。
- PROJECT_MAP：N060 节点行、L001、2 条关系、覆盖说明、§3.2 84/113/8 与 N060 行、GAP-04/GAP-07 与网络一致；旧记录未不当改写。线字段完整。

## 5. 残余风险与后续

- 修正 Finding 1–2 的标题/`scope` 引用，按修订规则保留旧 `1b006d3...`；是否追加复核由委方/科研经理按治理决定，不自动增轮次。
- 可选：N060 节点 `source_refs` 补充 `results.json` 引用；同步 CURRENT GAP-07/节点范围与 PROJECT_MAP 差异。
- 本次复核未改变 N060 `PARTIAL/SUPPORTED_LIMITED`、Q_GAP04 `open_partial`、GAP-04 开放、规则未采纳、E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始。

## 6. 复核后修订记录（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）：RESULT §2 标题删“待固定”、按网络实际字段逐字更正 N060 `scope` 引文并单列 summary 的“规则未采纳/GAP-04 未关闭”、§3 注明独立复核已实际复跑全部通过并保留原待办记录、叙述缩写改完整提交；CURRENT 同步 GAP-07/节点范围与 N061 最终状态。按 1/1 复核预算未追加第二轮独立复核，N061 工程/治理维持 `PARTIAL`，不签发 PASS；旧版/旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N061 起草/预注册/实施；未修改、提交或推送任何文件；实际只读运行校验与测试；未执行下一轮 C 研究/B 线/I2；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `1b006d3c356e67081412148223e060723d7a5bfb` 范围；科学/经验结论不成立，I2 仍未执行/未满足。
