# N056 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N056 修订包（V2 语义边界/源 SHA fail-closed/RUBRIC/PROTOCOL/TASK/视图）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N055/N056 起草/实施，未写入仓库文件；只读检查/哈希重算/临时 `/tmp` 复用测试）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`aaa4708d6f04b699bec3dae0e2b6fde75f6eaddb`。
- 预注册提交：`88ef13051fee625a47f74fb7e554ee411c01429b`。
- 产品/构建提交：`9414aacdbaa4af8156ccc9c7f99b1b65257dd761`。
- 源/前序提交：`6cc060cd0ec0fb8da8c6558c6b772610971d3273`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（核心实现与验证链通过：源 SHA fail-closed 实测在写包前退出 2 且不写包、正确源可确定性重建 13 个产物、manifest/计数/扫描与 JSON 一致、RUBRIC 已排除 V2 因果触发、N055 旧包未改、I2/E6b 未被冒充；但存在 3 项 MAJOR 与 3 项 MINOR 缺陷，需修订）。
- **科学/经验：`N/A`**（修订/预备节点，不产生新经验主张；I2 未执行、E6b 仍 `partial`）。

## 3. 阻塞/重要发现（被复核版本 `aaa4708d...`）

1. **[MAJOR] RESULT 四条 view 证据引用不完整**
   - `aaa4708d6f04b699bec3dae0e2b6fde75f6eaddb:nodes/N056-i2-package-revision/RESULT.md#sha256:354f1b669d3159f2d49b1f2dff0ff83e03a1239137a0aabf788a4fdaa2b05e2e` 第 23 行四条 view 引用省略完整 40 位 commit 与 `nodes/N056-i2-package-revision/` 路径（如 `...:package/view/v2.json#sha256:...`）。SHA 本身与实际文件匹配，但文本不满足 `AGENTS.md` §5、`GOVERNANCE.md` §4.1/§4.1.1 完整 commit + 路径 + 64 位 SHA-256 要求；`tools/check_docs.py` 仅匹配完整 commit 形式，未检出。

2. **[MAJOR] “所有 view 已清路径”声明与实际 JSON 不符且校验器漏检**
   - `9414aacdbaa4af8156ccc9c7f99b1b65257dd761:nodes/N056-i2-package-revision/package/SEMANTIC_BOUNDARY.md#sha256:9588b3d440aa8d3d084eeafee5380dddc155a7ec6096abacd80ad2a35c40dcf9` 第 8/21 行、`.../package/PROTOCOL.md#sha256:e087656987474d35f5182c705326f45a27ed65ca2a61af4f6d49a2cf700f9ed0` 第 16 行声称去除路径 token；
   - `...:nodes/N056-i2-package-revision/build_package.py#sha256:5f4c948810f2ab54713f1f7344f997e3c0aa31acddf22f45e11a93a5d1742f96` 第 180–193 行正则仅处理 `nodes/|handoffs/|science/|tools/`，`validate_view` 第 241 行不含 `network/` 或文档名；实际 `...:nodes/N056-i2-package-revision/package/view/v2.json#sha256:3d67150129249647a33b8b39a9fde95fc4c331a0a003172b8b63b954711e1659` 第 424 行仍有 `"summary": "建立 network/query/能力探针；PASS 限定工程，非科学能力"`，baseline/v1/v3 view 同 token；各 view 仍保留 `PROJECT_MAP`、`README/CURRENT`、`CURRENT/HANDOFF`、`GOVERNANCE`、`STRUCTURE` 等文档名 token。

3. **[MAJOR] V2 语义边界未逐字段列全状态/结果字段与分支元数据**
   - `PREREGISTRATION.md` 第 26 行要求逐字段列 V2 实际保留线索；`SEMANTIC_BOUNDARY.md` 第 9/20 行未列 `scientific_status`/`engineering_status`/`status` 与分支元数据；
   - 实际 `...:package/view/v2.json#sha256:3d67150129249647a33b8b39a9fde95fc4c331a0a003172b8b63b954711e1659`：N050 保留 `SUPPORTED/PASS/completed`、N049 与 N041 保留 `INCONCLUSIVE/PARTIAL`；57 节点有非空 `scientific_status`/`engineering_status`；`B_PROTO` 分支保留标题、`status: returned_limited`、`origin_refs: ["Q_MASKED_A"]`、`node_refs`；`B_MASKED_A/B` 分支保留状态/引用。V2 已被 RUBRIC 排除因果分类，非因果矛盾，但“逐字段边界”未覆盖。

4. **[MINOR] `v2_residual_scan` 覆盖不足**
   - `...:nodes/N056-i2-package-revision/package/manifest.json#sha256:cda9754271ff8dc5ab5813cc4331bb06ade9bf8f55627d44b5dfa898288748d0` 第 270–284 行只记录 13 词项；缺少 prereg 指定的 `能力`（实际 22）、`拓扑`（实际 0）、`根目标`（实际 2），无状态/结果字段扫描；已记录 13 项计数全部吻合。

5. **[MINOR] RESULT 第 62 行 “fail-open” 笔误**（实际为 fail-closed）。

6. **[MINOR] 构建脚本注释与实现不符**
   - `...:build_package.py#sha256:5f4c9488...` 第 4–5 行 docstring 仍写写往 N055 目录；第 172–176 行注释称保持 root intent 与 ROOT statement 相等，实际 V2 `root_intent` 仅遮罩 token `自主`（保留“持续实现科学演化”），`ROOT.statement` 为整句 `[MASKED]`。

7. **[NOTE] 残留 stale provenance**
   - manifest `source_commit_hint` 仍为 `7e494e98669f71249cefcb8866d3882dfa91ba80`（虽同 SHA 但非 N056 固定源提交 `6cc060c...`）；`RUBRIC.md` 第 3 行仍写“仅配合 N055 准备包使用”。

## 4. 已核验命令与结果摘要

- 工作区 `git status --porcelain=v1` 空；`HEAD=aaa4708d6f04b699bec3dae0e2b6fde75f6eaddb`。
- `git diff --name-status 2c522f11d153b4aac36347998f01761004699ee9 9414aacdbaa4af8156ccc9c7f99b1b65257dd761 -- nodes/N055-i2-preparation-package nodes/N056-i2-package-revision`：N055 目录无变更，仅新增 16 个 N056 文件。
- manifest 4 条件 full/view 哈希与 `_shared` 4 文档哈希 15/15 匹配（`9414aac...`）。
- 13 项 `v2_residual_scan` 计数与 V2 实际 text 全吻合；`能力/拓扑/根目标` 实际 22/0/2。
- `/tmp` 副本：错误源 SHA → `rc=2`，`FAIL-CLOSED: source network sha256 ... != expected c0ce...`，未创建 `package/`；正确源 → `rc=0`，13 产物与 `aaa4708...` 提交版本逐一 `MATCH`。
- `python3 -B tools/check_docs.py` → OK；`tools.test_check_docs` 5 tests OK；`query.py validate` → OK (75 nodes, 103 edges, 8 branches)；`test_network` 16 tests OK。
- 未发现 V2 被重新写成因果触发器的矛盾；RESULT 保留 I2/E6b 未执行与既有阴性/限域状态。

## 5. 残余风险与后续

- 修复发现 1–6 前不建议标 PASS；需补齐 view 完整引用、修正路径/文档名 token 声明并处理 `network/` 与文档名、在 `SEMANTIC_BOUNDARY.md` 逐字段声明/或遮罩状态结果字段与分支元数据、补齐 manifest 扫描、修正笔误/stale 标注。
- V2 仍按设计保留残余线索，只能作为探索性/描述性臂；`validate_view`/`check_docs` 仅为必要条件检查。
- 复核后应更新派生入口 `CURRENT.md`/`README.md` 的 N056 状态。

## 6. 复核后修订记录（构造窗口）

- 构造窗口已在后续修订提交中按本记录逐项修复（见 `nodes/N056-i2-package-revision/REVISION.md` 与更新后的 `RESULT.md`）；按预注册 1/1 复核预算未追加第二轮独立复核，N056 工程/治理维持 `PARTIAL`，不签发 PASS；旧提交/旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N055/N056 起草/预注册/实施；未写入或修改仓库文件；未执行 I2/模型会话/变体实验；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `aaa4708d6f04b699bec3dae0e2b6fde75f6eaddb` 范围；科学/经验结论不成立，I2 仍未执行/未满足。
