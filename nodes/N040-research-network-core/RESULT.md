# N040 结果：科研推演网络最小核心、查询接口与能力清单

> **对象契约**：类型=重建/科研上下文基础设施节点结果；初衷=按“科学演化系统=真实科研推演网络”重建最小可运行核心；职责=记录网络、查询/验证、能力清单、证据与复核；边界=不自动选择下一步，不替代 AI 科学推演，不证明 E6b/真实领域科学，不改历史/规范/基线/地图/子项目。

## 1. 预注册与固定版本

- 预注册：`nodes/N040-research-network-core/PREREGISTRATION.md`。
- 预注册提交：`1f1d8cdd4bd711edac2490381eb9503aa291332e`。
- 阶段状态：`PENDING`（核心已实现，待独立复核；尚未最终裁定）。

## 2. 实施摘要

- 新增 `science/network/network.json`：39 节点、40 边、7 分支、8 能力节点；根初衷、定义/治理/检查器、N015、N026 `REFUTED`、N039 `SUPPORTED limited`、N034–N038 受控机制原型、失败/修正分支（N004/5→6、N007→8、N019–21→22、N030→31）、开放问题 E6b/GAP-01；每条 `source_refs` 绑定固定 commit+path+SHA-256。
- 新增 `science/network/query.py`：`position`、`path`、`branches`、`refuted`、`capabilities`、`next`、`node`、`validate`、`verify-capabilities`；`validate` 校验结构/可达性/证据哈希；`verify-capabilities` 实跑检查器/单测与脚本探针。
- 新增 `science/network/test_network.py`、`science/network/README.md`。
- 更新 `science/README.md`、`README.md`、`CURRENT.md` 入口/阶段状态；未改保护文件/历史/基线/地图/子项目。

## 3. 阶段验证

- 待固定产物提交前运行 `query.py validate`、`verify-capabilities`、`test_network.py`、`tools/check_docs.py` 与单测；独立复核尚未完成。

## 4. 阶段裁定

- 工程/治理验收：`PENDING`
- 科学/经验裁定：`N/A`
- 理由：待独立复核固定产物。
