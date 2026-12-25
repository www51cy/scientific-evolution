# N018 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对 N018 关系图与主线/支线规则的评审；职责=保留判定、模拟结果与固定证据；边界=不等同于外部人类独立审计。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与起草；只读检查预注册 `f93c3960cba0422b4f522d6da335bf4a2b40ef37` 与产物 `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4`。
- 非外部人类或第三方审计；预算 1 轮，本轮 `PASS`。

## 复核结论

**判定：`PASS`。**

### 逐条成功标准

| # | 标准 | 结果 | 摘要 |
|---|---|---|---|
| 1 | `PROJECT_MAP` 内容/诚实性 | 满足 | 派生非权威/非许可/非状态机；根为元目标；当前无科学主线/支线/候选线；N001–N017（含 N015）标 `non_science_history`；线格式、未知边 `GAP/UNKNOWN`、禁止预装齐全；未复制旧 PROJECT_MAP 状态机 |
| 2 | `GOVERNANCE §6.3` | 满足 | 线类型/来源/边界、开启支线、返回/停止、支线变主线、主线转支线/归档、默认至多一条主线、裁定与旧线保留、无 PROMOTE 许可/账本、未知边 GAP、可修订 |
| 3 | `templates/NODE §12` | 满足 | line_role/line_id/parent/来源、五态转换、依据/反事实/旧线保留/复核裁定、无旧许可要求；历史节点未改 |
| 4 | 入口/状态 | 满足 | README/HANDOFF/CURRENT 纳入 PROJECT_MAP；CURRENT 写明无科学主线、历史归属、基线 v2、N018 PENDING（复核前）一致 |
| 5 | baseline v3 closure | 复核后完成 | 产物未改 BASELINE v1/v2；closure 按规则写入 v3（下文固定证据） |
| 6 | 检查器/测试/受保护内容 | 满足 | `check_docs.py` OK；5 项测试通过；CHARTER/DEFINITION/STRUCTURE/AGENTS/N001–N017/子项目未改；无旧状态机/外部预置 |
| 7 | 预注册先行、1 轮 PASS | 满足 | `f93c396` 为 `5eb0c5f` 父提交；首次复核 PASS |

### 场景模拟

“主线开启支线→支线返回/变主线→旧主线归档”可仅据 `GOVERNANCE §6.3`、`templates/NODE §12`、`PROJECT_MAP.md` 记录；未发现阻断缺口。

### 非阻断观察

- `PROJECT_MAP` 的 `parent_line` 描述含“主线→ROOT/元目标”，建议后续改为“主线→元目标”避免 ROOT 误读；
- §6.3 可后续补充候选线成为首条主线的显式路径；
- 模板 `line_transition` 无单独 `stop`，可用 `stopped` 状态/`none` 说明；
- README 目录对 N018/§12 注释与 CURRENT 个别旧措辞可在后续小修。

### 固定证据（产物提交 `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4`）

- `5eb0c5f...:PROJECT_MAP.md#sha256:9a514d0496b1655e934f99b965b6bb90c44cb2fdbdb2e6b1b23c12f946729821`
- `5eb0c5f...:GOVERNANCE.md#sha256:163dd7ca2aa5be7217a9b4ddc9294cbb22218c34fed3d72b57cee160b3988d28`
- `5eb0c5f...:templates/NODE.md#sha256:e63fc664ee7b525a2c2f9c4d0f310305cce8fd5081afdf6425b98d587f3d2dbd`
- `5eb0c5f...:HANDOFF.md#sha256:f231f2802ba5753dd5f8ca7a997ba284805a12cdcdcbe291defe6fcbcba3ee55`
- 预注册 `f93c396...:nodes/N018-map-lines/PREREGISTRATION.md#sha256:4cbd20d29ac72ad7008f05fa26f04242de0991aef87815d2ac041253d4ef5057`
