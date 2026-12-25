# N030 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对 N030 基线/地图修订的评审；职责=保留 PARTIAL 裁定、阻断项与固定证据；边界=不等同于外部人类/无前史第三方审计。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与 N030 起草/实施；只读检查预注册 `96a3415d729160ce7a7715eec3aa1ba507bf64f7` 与固定产物 `eb7fd246738ef61694328fcb58a6f0a963acaaf3`；前序基线 `4add4e2d273b8a51464d3ada47e1632bd4d0327e`。
- 非外部人类/第三方审计机构/无前史独立窗口；复核预算 1 轮，实际 1 轮；本轮 `PARTIAL`。

## 复核结果

**判定：`PARTIAL`（阻断；不进入 closure；不建立基线 v6）。**

### 通过项

- 预注册先于产物；diff `4add4e2..eb7fd24` 仅改 `CURRENT.md`/`HANDOFF.md`/`PROJECT_MAP.md`/`README.md` 与 N030 节点文件；保护文件/历史/子项目未改，`BASELINE.md` 保持 v5 留给 closure。
- `PROJECT_MAP.md` 新增 N020–N026、N029 节点行；关系 D/I 有固定节点证据，无虚构边；GAP-02 与 N026 `partial` 一致；N027/N028 标注为 handoff 任务非节点。
- `HANDOFF.md` 基线引用通用化；§3 写入规则与 §4/N029 一致。
- `CURRENT.md`/`README.md` N030 `PENDING` 与阶段 RESULT 一致。
- 固定产物树 `python3 -B tools/check_docs.py` 通过；5 项单测全部通过；8 个基线文件在 P 的 SHA-256 可重算。

### 阻断项（违反预注册成功标准 2）

- `PROJECT_MAP.md` L006 线表及节点表把 **N025、N029 归入 `L006` branch**；
- 但固定节点结果显式自述为 `line_role: mainline; line_id: L001; parent_line: N/A`：
  - `nodes/N025-handoffs-structure/RESULT.md` 第 61 行；
  - `nodes/N029-handoff-state-protocol/RESULT.md` 第 67 行。
- 这与预注册“每条线归属与节点结果一致”冲突，也违反地图自身“与固定节点记录冲突时以后者为准”；因 `PROJECT_MAP.md` 属 v6 清单，若 closure 固化将使 v6 记录错误关系。必须在 closure 前修正归属（或给出明确、可反驳的派生差异裁定并保留旧记录），更新产物 P 并重算哈希。

### 非阻断注记

- `CURRENT.md` 仍写当前基线 v5；产品阶段属实，closure 建 v6 后须同步更新。
- `HANDOFF.md` §3 “按任务文件 §4”应明确为“按本文件 §4”，措辞略歧义。
- `README.md` N030 产品列可包含 `README.md`；小瑕疵。
- 其余未发现越界宣称；基线上线不等于科学能力/E6b。

### 复核轮次与结论

- 复核预算 1/1；因阻断项，按预注册停止，不追加第二轮，不进入 closure，不建立 v6；失败记录保留，由后继节点修复。
