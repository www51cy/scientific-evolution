# N025 结果：在 STRUCTURE.md 定义 `handoffs/` 职责（最小结构修订）

> **对象契约**：类型=建设/治理节点结果；初衷=补齐 N024 复核与裁定指出的 `handoffs/` 结构文档缺口；职责=记录实施、复核与裁定；边界=不证明自动派发、真实双窗口消费或科学演化能力，不修改旧基线。

## 1. 预注册与固定版本

- 预注册：`nodes/N025-handoffs-structure/PREREGISTRATION.md`。
- 初版预注册提交：`d682828dcbbab97f44f93da2b390e10f4b7a4f16`。
- 实施前范围修订提交：`b3f9efe91e84d258bbd781d27b0d6ab9619e6574`（仅允许同步 `HANDOFF.md` 节点状态指针）。
- 阶段状态：`PENDING`（实施产物待独立复核；尚未裁定）。

## 2. 实施摘要

- `STRUCTURE.md` §2.1 顶层承担/不承担加入 `handoffs/` 与自动派发/运行授权边界；
- `STRUCTURE.md` 新增 §2.4，定义 `handoffs/` 远端协作交接索引的承担、不承担、与 `nodes/`/`science/`/`GOVERNANCE.md`/子项目关系；
- `README.md`、`CURRENT.md`、`HANDOFF.md` 同步 N025 阶段状态；`README.md` 目录加入 N025。

## 3. 验证状态

- 实施者在阶段提交前运行 `python3 -B tools/check_docs.py` 与单测（结果见后续固定产物/复核记录）。
- 独立复核尚未完成；本文件不预填复核结论。

## 4. 阶段裁定

- 工程/治理验收：`PENDING`
- 科学/经验裁定：`N/A`
- 理由：待独立复核固定产物提交。
