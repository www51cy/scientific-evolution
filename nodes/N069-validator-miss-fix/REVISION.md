# N069 复核后修订记录

> **对象契约**：类型=复核后修订记录；初衷=记录 N069 独立复核（1/1 轮 I1，`PARTIAL`）发现的 5 MINOR/4 NOTE 修订；职责=保留旧/新状态、依据与可比状态；边界=不改网络数据/规范/历史/旧复核对象；复核预算 1/1 已用尽，修订后未追加第二轮独立复核，N069 工程/治理维持 `PARTIAL`，科学/经验 `N/A`。

## 1. 复核对象与依据

- 复核记录：`nodes/N069-validator-miss-fix/REVIEW.md#sha256:b0b3b7ecf0583abead805d8284f0f8b8d70122dc893dd78d0a38ab4ac6851131`（对象提交 `f232758cb223957ec0b8354371977256fac75300`）。
- 复核裁定：`PARTIAL`（无 BLOCKER/MAJOR；5 MINOR、4 NOTE；核心 21/21 检出/历史回归/独立复现通过）。
- 复核预算：1/1 已用尽；本修订后未再复核。

## 2. 逐项修订（旧 `f232758...` → 本修订）

1. **MINOR-1 历史快照版本标签错误** → `run_fix_verification.py`（旧 `09f8d828...` → 新 `df6284ac627a9f04c1efa73107093b7c8b3cdee4b2c8330e47cc975cdab66681`）将 `N056_src_0.9` 改为 `N056_src_0.8`；重跑结果 `results.json`（旧 `e7af9887...` → 新 `e0f8d44fda863ed36db395517375e3d446f1f757fa62771ca03fe3443710fc10`）。
2. **MINOR-2 RESULT 残留待办/未标证据状态** → 更新后的 `RESULT.md` 删除“待最终复跑确认”，标注证据状态 `REPRODUCED`（脚本/验证可复现）与 `DOCUMENTED`（固定记录/哈希）；注明复核实际复跑通过。
3. **MINOR-3 CURRENT 状态不一致** → 更新后的 `CURRENT.md` 第62行/状态表与 README 统一为 N069 最终 `PARTIAL`（1/1 复核 PARTIAL，5 MINOR 修订、4 NOTE，未再复核，不签发 PASS；科学/经验 `N/A`）。
4. **MINOR-4 叙述短哈希** → 更新后的 `RESULT.md` 将 `2f193fe...` 等叙述统一为完整 `2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0`。
5. **MINOR-5 非标量枚举值崩溃** → `science/network/query.py`（旧 `dc4dc11f...` → 新 `2ffd5080d6699a5f4bdd017f80509106d4400b09b4af9472becacb71dcd148d9`）：edge type、branch status、node kind、engineering/scientific status 校验均要求 `isinstance(str)` 后再做集合判断，非字符串值输出规则错误而非 TypeError；`VERSION_RE` 改为 `\d+\.\d+` 并 `fullmatch`（拒绝尾随换行）。
6. **NOTE-6 测试覆盖** → `test_network.py`（旧 `5ea527e6...` → 新 `365e072e6e1c1d45f120d61910d9fef0469085db4ae59978153072876a5b53cf`）`test_validator_strict_checks` 增加 `refuted_paths` 断言（9 类新增规则测试齐全）。
7. **NOTE-7/8 验证脚本 fail-closed** → `run_fix_verification.py` 增加 `EXPECTED_SRC_NETWORK_SHA=7183b73a...` 与 `EXPECTED_QUERY_SHA=2ffd5080...` 断言，不匹配返回 2；重跑 21 例全检出、4 历史快照（0.6/0.7/0.8/1.1）rc=0、干净 rc=0；结果见 `results.json`（`e0f8d44f...`）。
8. **NOTE-9 九问标题/组合损坏**：RESULT 仍保留九问各节（§10–13 合并标题）、N064 审计 §7.3 哈希在 RESULT/预注册补记？组合损坏测试未做，保留在未测边界（后续预注册）。

## 3. 保留与复评

- 旧提交 `f232758...`、旧 query.py/test_network/results/RESULT/CURRENT/README 保留于 git 历史；网络数据/规范/历史/子项目未改。
- 按 1/1 复核预算未追加第二轮独立复核；N069 工程/治理 `PARTIAL`，科学/经验 `N/A`；不改变 N064 `PARTIAL/SUPPORTED_LIMITED`、E6b `partial`、I2 未执行、MW-001 `RECORDED`、GAP-01 未开始。
- 复评触发：后继新工作包（新预注册+新复核预算）可复核修订后校验器/测试或评估组合损坏/更大历史快照集/其他仓库；发现新误报按预注册失败标准回退/修订保留记录。
