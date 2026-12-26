# N057 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N057 独立复核（1/1 轮 I1，`PARTIAL`）发现的逐项修复；职责=保留旧/新状态、依据与可比状态；边界=不改旧提交/旧复核记录；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N057 工程/治理维持 `PARTIAL`。

## 1. 复核对象与依据

- 复核记录：`nodes/N057-n051-n056-network-capability-migration/REVIEW.md#sha256:0bf5b148e8ab6ee00bf5f3c984e1a75e54d4764b0da4a9a16a4d40e71347e230`（对象提交 `b078ba0cd8859f4d97e2da747dc7f92a9d511960`）。
- 复核裁定：`PARTIAL`（2 MAJOR、2 MINOR、1 MINOR/NOTE；核心迁移工程结果通过）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `795c38f336a2336a869a4dedaee7cdb19895b8b8`/`b078ba0cd8859f4d97e2da747dc7f92a9d511960` → 新本修订提交）

1. **MAJOR-1 能力继承审计/RESULT 对“调用实验脚本”的绝对否定与事实矛盾** →
   - `CAPABILITY_INHERITANCE_N051_N056.md`（旧 sha `a14340bae1c549724fd6346b523a95be3a5415b25441f2bda750b3bab9c264ec` → 新 sha `83e0bb2ac50d643613c37ac7ef587b08d32d72c8fd798bb701b4f0fbae6bb355`）：N051/N052 行改为如实记录运行 `verify-capabilities` 会 subprocess 执行全部既有能力探针（含 `CAP_N026/N039/N034/N035/N037/N038` 与 `CAP_CHECKER`），输出写 `/tmp`，仅校验可执行性、未用于科学/实验结论；§3“未发生的继承”更正；明确探针可执行性校验≠科学能力继承/跨问题复用；
   - `RESULT.md` 同步更正（不再写“未调用实验脚本”）。
2. **MAJOR-2 预注册 18 条节点证据引用省略 commit/路径** →
   - `PREREGISTRATION.md`（旧 sha `1741cd9eb6fb771b54b8ef99769facb22a3b003b88992655addd3962d28ae327` → 新 sha `7c12d68cc3c182c525c78718856b10714068934151467d3ed92ee02f1d691205`）：18 条引用全部扩展为 `76096c1b08003c6023470e047267de593b94e7ef:nodes/<dir>/(PREREGISTRATION|RESULT|REVIEW).md#sha256:<64hex>`；旧版本保留于 git 历史（`c693c43...`），本记录保留旧/新与依据（`GOVERNANCE.md` §6.2、`AGENTS.md` §5）；内容未改。
3. **MINOR-3 网络 known_gaps 笔误与摘要弱化限域事实** →
   - `science/network/network.json`（旧 sha `2809e3d3a1629dc7a62e9008093d3ba7a1a8c512c305b1d5256b84a71200b3bf` → 新 sha `f5d7cf49db298dddd6c97c26e6fae656f6f1bfaaed149af1b6dfe4937b00a761`）：`"无无前史窗口/目标敏感验证"` → `"无前史窗口与目标敏感验证"`；`current_position.summary` 恢复显式限域事实“N049 INCONCLUSIVE/N050 SUPPORTED 仅限 I1 既有记录，E6b 仍 partial（I2 未执行，N053/N055/N056 复核 PARTIAL）”；节点/边/分支/能力/旧 status 不变。
4. **MINOR-4 PROJECT_MAP 关系引用与多出关系行** →
   - `PROJECT_MAP.md`（旧 sha `3dc7ff866035626e8fcabd4c678712c1b195db87b0f1e053233b5a241f1fd051` → 新 sha `2d5c2612dcf8321d33e459f1651c8fd91e9eb714233a83f2727577e277149da7`）：`N050 → N051` 引用改为 `N050 RESULT.md` §9；移除关系表中预注册未列的 `N051–N056` 审计行（该审计信息仍保留于 §3.2 与 `CAPABILITY_INHERITANCE_N051_N056.md`，不构成网络边）。
5. **MINOR-5 RESULT/文档措辞与固定引用** →
   - 更新后的 `RESULT.md` 去除“待固定/待复跑”措辞，补 README/CURRENT 固定引用与修订后哈希，引用复核记录；其余文档同步修正。

## 3. 保留与复评

- 旧提交 `795c38f...`/`b078ba0...` 与旧文件版本保留于 git 历史；N051–N056 既有产物、规范/基线/历史节点/子项目/handoff 未改；未执行 I2/C 线；I2 仍 `NOT EXECUTED/NOT SATISFIED`；E6b 仍 `partial`。
- 按预注册 1/1 复核预算未追加第二轮独立复核；N057 工程/治理维持 `PARTIAL`，不签发 PASS；科学/经验 `N/A`。
- 复评触发：后继新工作包（新预注册+新复核预算）可对修订后 manifest/network/审计/预注册做独立复核；若发现能力继承审计仍有事实错误、旧记录被改、或把工具/探针调用写成科学能力/E6b，则按 `GOVERNANCE.md` §6.2 再次修订并保留旧版。
- 操作提醒：N055 `build_package.py` 无源 SHA fail-closed，若在 N057 后 HEAD 重跑会用 81 节点网络覆盖 N055 固定包；N056 build 硬编码旧源 SHA `c0ce622c...ce3a`，在 HEAD 会按设计 fail-closed（exit 2）；复现 N055/N056 包须固定到旧提交。
