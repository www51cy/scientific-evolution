# N030 结果：修复基线 v5 漂移并补登记 PROJECT_MAP N020–N026/N029

> **对象契约**：类型=治理/基线节点结果；初衷=修复当前基线与 HEAD 规范文件不一致及地图未登记 N020–N026/N029；职责=记录地图补登记、HANDOFF 规则澄清、基线 v6 建立与复核；边界=不改历史节点/证据/子项目，不新建目录/平台/实验，不重写 v1–v5 历史。

## 1. 预注册与固定版本

- 预注册：`nodes/N030-baseline-v6-map-sync/PREREGISTRATION.md`。
- 预注册提交：`96a3415d729160ce7a7715eec3aa1ba507bf64f7`。
- 阶段状态：`PENDING`（产品改动已形成，待独立复核与 closure 建 v6）。

## 2. 实施摘要

- `PROJECT_MAP.md`：补登记 N020–N026、N029 节点行与行归属；更新 L001/L006/L007 节点列表/说明；追加有固定证据的 D/I 关系（N019→N020→N021→N022；N024→N025；N024+N027 handoff→N029；N025→N026 部分）；更新 GAP-02 说明 N026 经验周期但 E6b 仍 partial；不新增无据边。
- `HANDOFF.md`：当前基线引用改为以 `BASELINE.md` 为准；§0 节点状态改为通用指针；§3 澄清节点/规范修改与任务结果直接写 main 的边界，与 §4 一致。
- `CURRENT.md`/`README.md`：更新节点历史范围/关系图覆盖/基线说明，登记 N030 阶段状态；`README.md` 目录加入 N030。
- `BASELINE.md`：将在复核 PASS 后由 closure 写入 v6 固定清单（N030 产物提交 P 的 8 文件完整哈希），v5 标 SUPERSEDED 保留。

## 3. 阶段验证

- 实施者将在固定产物提交前运行 `python3 -B tools/check_docs.py` 与单测；独立复核尚未完成；current baseline 仍为 v5（阶段）。

## 4. 阶段裁定

- 工程/治理验收：`PENDING`
- 科学/经验裁定：`N/A`
- 理由：待独立复核固定产物与 closure 基线 v6。
