# Current

> **对象契约**：类型=派生当前状态入口；初衷=让新窗口快速恢复科研与治理现状；职责=汇总当前基线、节点状态、暂定判断与下一步输入；边界=不是权威来源，不替代固定 commit、`nodes/` 记录或裁定；与它们不一致时以固定提交和节点记录为准。

## 权威与过期核对

本文件是**派生视图**，不是运行授权、不是规范、不是状态机。使用前必须：

```bash
git fetch origin
git rev-parse HEAD
git branch --show-current
```

- 本文件随最近节点收尾更新，不绑定旧节点时点；使用前必须以 `git rev-parse HEAD` 为准，若不同，先读 `nodes/` 中较新的 `RESULT.md`/`REVIEW.md` 和 `git log`，不得把本页旧摘要当成现状。当前周期参照基线以 `BASELINE.md` 当前版本为准（现为 v3；后续复核 PASS 后按升级规则建 v4）。
- `CURRENT.md` 与 `HANDOFF.md` 只是导航/恢复入口；规范见 `GOVERNANCE.md`、`DEFINITION.md`、`AGENTS.md`。

## 当前状态摘要

- N001–N021 均已裁定或按预算停止；N022 本轮待复核（以 `nodes/N022-state-cleanup/RESULT.md` 为准），不存在其他进行中的节点。
- 现行元目标：见 `CHARTER.md`（要求“自主、持续实现科学演化”，同时要求每个新开始有可核验出处；N016/N017 修订，历史基线 v2 已由 v3 取代）。
- 现行规则：`DEFINITION.md`（E1–E6/分级）、`GOVERNANCE.md`（含 §4.1.1 强制 commit + SHA-256、§5.5 复核预算、§6.4 暂定拒绝、多窗口协作）、`STRUCTURE.md`、`AGENTS.md`、`templates/NODE.md`。
- 当前周期参照基线：`BASELINE.md` v3（固定提交 `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4`；v1/v2 保留于历史基线，可依证据升级/回退，不是永久冻结；后续复核 PASS 后按升级规则建 v4）。
- 当前科学演化：主动科学主线 `L001`（科学演化系统自身机制/规则/证据/基线演化，active）；分支 L002–L007（返回或停止，见 `PROJECT_MAP.md`）；N001–N018 为科学演化系统自身演化历史；首个领域/子项目应用线尚未开始（GAP-01）。后续复核 PASS 后将按 `BASELINE.md` 升级规则建 v4。
- 本项目尚未被证明具备科学演化能力；尚无真实经验节点走完 E1–E6。

## 节点状态

| 节点 | 结果 |
|---|---|
| N001 | `PASS`；定义科学演化 |
| N002 | `PASS`；从定义推出治理 |
| N003 | `PASS`；结构职责 |
| N004 | `PARTIAL` 停止；出处修订方向有效但定义/案例歧义 |
| N005 | `PARTIAL` 停止；修复未彻底 |
| N006 | `PASS`；完成 E4/E6/盲评/勘误修复 |
| N007 | `PARTIAL` 停止；哈希规则已过核心，模板字段缺口 |
| N008 | `PASS`；修复模板哈希证据字段，强制 commit+SHA-256 生效 |
| N009 | `PASS`；暂定判断/拒绝性结论规则 |
| N010 | `PARTIAL` 停止；§58 五问评估 `INCONCLUSIVE` |
| N011 | `PASS`；修复评估精度，最终裁定 `INCONCLUSIVE` |
| N012 | `PASS`；远端多窗口协作入口（CURRENT/HANDOFF/AGENTS/GOVERNANCE；见 `nodes/N012-multi-window-collaboration/RESULT.md`） |
| N013 | `PASS`；角色默认只读规则与文档校验器（`tools/check_docs.py`；见 `nodes/N013-root-docs-check/RESULT.md`） |
| N014 | `PASS`；基线 v1 与升级/回退规则（`BASELINE.md`；见 `nodes/N014-baseline-v1/RESULT.md`） |
| N015 | `PASS`；首个经验周期：检查器检出边界实验（科学/经验 `SUPPORTED`，仅限九类缺陷与固定快照；见 `nodes/N015-first-empirical-cycle/RESULT.md`） |
| N016 | `PARTIAL` 停止；恢复自主与出处双维度并拆分 E6（见 `nodes/N016-autonomy-e6/RESULT.md`） |
| N017 | `PASS`；修复 N016 入口一致性并完成双维度修订（基线 v2；见 `nodes/N017-autonomy-e6-fix/RESULT.md`） |
| N018 | `PASS`；科学演化关系图与主线/支线规则（基线 v3；见 `nodes/N018-map-lines/RESULT.md`） |
| N019 | `PARTIAL` 停止；科学演化系统自身演化关系图修正（见 `nodes/N019-map-actual-evolution/RESULT.md`） |
| N020 | `PARTIAL` 停止；地图证据字段与入口状态修复（见 `nodes/N020-map-evidence-fix/RESULT.md`） |
| N021 | `PARTIAL` 停止；N020 残留入口矛盾与升级表述修复（见 `nodes/N021-entry-fix/RESULT.md`） |
| N022 | `PENDING`；入口统一待复核/升级表述（待独立复核） |

## 未决/暂定判断

- **§58 五问吸收**：`INCONCLUSIVE`，当前暂不直接吸收、不改九问模板；复评触发条件见 `nodes/N011-five-question-evaluation-fix/RESULT.md` 与 `EVALUATION-FIXED.md`。
- **科研方法跨轮次继承**：未评估；与 §58 五问分开，不自动引入。
- **N004/N005/N007/N010**：失败/停止记录保留，不删除、不改成阳性。
- **N001–N003 复核预算超支**：历史偏差未追认裁定，保留记录。

## 下一输入

- 当前下一步：根规则/工具层面首个经验检验（N015）已完成并经独立复核 `SUPPORTED`（仅限九类缺陷与固定快照）；仍无真实领域/子项目经验周期。后续如建立新基线须按 `BASELINE.md` 升级规则预注册，且应从真实问题/缺口引出下一经验周期。
- 多窗口接入先读 `HANDOFF.md`；任何新开始须有可核验出处。
- 任何拒绝/不吸收/不改变必须按 `GOVERNANCE.md` §6.4 给出否证/复评条件，不得以本页现状作为不可改变理由。
