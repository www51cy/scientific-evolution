# N047 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N047 剩余历史活动迁移；职责=记录范围、裁定、非阻塞注记、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N047 起草/实施，未写入仓库文件；仅只读 git/文件查询、哈希重算与指定验证命令，测试/探针仅临时/`/tmp`）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 源提交：`c93c73d55115b4f0d26abf6c609a75496101422a`。
- 预注册提交：`c2c868deb9a96aff87f3180efb38f06adb626c59`。
- 产品/工程提交：`ad2e7606c4ca922cc8bc024a6fa7ed9ece3f9872`。
- 结果/待复核提交：`6f51b403cbcbc1fa2521798094f2b22981c04896`。
- 复核轮次：1 / 1（预注册预算上限）。

## 2. 总体裁定

- **工程/治理：`PASS`**（限定范围：N047 剩余历史活动最小迁移、节点/边/状态字段、测试与入口同步；无阻塞）。
- **科学/经验：`N/A`**（迁移/工程记录节点，未产生新经验主张，未升级 E6b/GAP-01/N041/MW-001）。

## 3. 阻塞问题

无。

## 4. 非阻塞注记

1. **`CURRENT.md` GAP-07 未同步**：`CURRENT.md` 仍写“N001–N003、N010–N018、N023–N025、N029、N034–N035 等缺完整活动节点”，与 N047 RESULT/network known_gaps/network README 已迁入 18 节点不一致；`CURRENT.md` 为派生视图，closure 同步该行及“N047 实施中”状态（`README.md` 同）。
2. **`C_GOV --informs--> N018` reason 未显式标候选/REPORTED**：reason 写“N018 由委方节点/主线关系纠正与旧治理 MAINLINE/BRANCH 重置事实引出”，有固定依据且双重来源，但未按 PREREG §2 标“候选/REPORTED”；其余外部/上下文边已标。建议补“（候选/REPORTED，非单一因果）”。
3. **叙述性短哈希**：PREREG/RESULT 用 `f7a1fa1` 叙述节点固定来源；正式 `source_refs` 与全部正式证据引用为完整 40 位 + 64 位 SHA-256 且重算匹配；属叙述简写。
4. **模板字段小缺口**：PREREG 未单列“核心判断”小节，内容分散 §2/§4；方法继承、线继承、反证、预算、禁止事项、复核预算与失败条件齐全。
5. **`current_position.source_refs` 未随摘要更新**：summary 已写 N047 迁移，source_refs 仍为较早引用；不影响 validate/节点出处链，可后续整理补注。

## 5. 已核验命令与结果摘要

- `python3 -B tools/check_docs.py` → OK，exit 0。
- `python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK。
- `python3 -B science/network/query.py validate` → `OK: network valid (67 nodes, 93 edges, 8 branches)`。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全 PASS。
- `python3 -B -m unittest science.network.test_network -q` → 13 tests OK。
- 查询抽查：`path --to N001` 为 `ROOT --expands--> N001`；`path --to N017` 经 `C_N006 --informs--> N016 --derives--> N017`；`path --to N034/N035` 经 `N033 --derives--> N034 --derives--> N035`；`node --id N017` 含 `N017 --returns_to--> C_DEF`；`node --id N010/N024/N034` 状态分别为 `PARTIAL/INCONCLUSIVE/stopped_partial`、`PASS/N/A/completed`（无节点内 REVIEW，scope 说明 handoffs/）、`PASS/SUPPORTED_LIMITED/supported_limited`；`position` known gaps 含 N043–N047 等；`branches` B_MAIN 追加 8 节点、B_PROV 追加 N016/N017，其余不变。
- 固定来源：18 节点 53 条 `source_refs` 全部可在 `f7a1fa1...` 解析且 SHA-256 匹配；N024 确实无节点内 REVIEW、未伪造；全部 9 条 N047 正式文档证据引用匹配。
- 状态映射：18 节点 `engineering_status`/`scientific_status`/`scope` 与固定 RESULT/REVIEW 一致（N010 `PARTIAL/INCONCLUSIVE`、N011 `PASS/INCONCLUSIVE`、N015/N034/N035 `SUPPORTED_LIMITED`、N016 `PARTIAL/N/A`、N024 `PASS/N/A` 等）；旧 `status` 保留。
- 边与依据：新增恰为声明 28 条，端点存在且可达；逐条核对 N042 关系候选及固定 PREREG/RESULT，未发现无依据补造；外部触发边除注记 2 外均标候选/REPORTED。
- 不变性：旧 49 节点逐字段一致（含 31 个状态字段节点/旧 status）；旧 65 边保留；8 分支仅 B_MAIN/B_PROV.node_refs 追加；能力 7/探针 8；新计数 67/93/8/7/8；`meta.version` 0.4→0.5，`meta.note`/`known_gaps`/summary 更新准确且声明非完整历史。
- 测试：原 12 项保留（仅 known-gap 断言 N043→N043–N047），新增 `test_remaining_history_migration` 通过真实 CLI 覆盖 N001/N017/N034/N035 路径、N017 回流、known gaps；共 13 项通过。
- 保护范围：`git diff --name-status c93c73d..6f51b40` 仅 8 文件（CURRENT、README、science/README、science/network/{README,network.json,test_network.py}、N047 PREREG/RESULT）；未改规范/地图/历史节点/N044–N046 产物/子项目。
- 边界/状态：复核前均 `PENDING`，无复核前 PASS；E6b `partial`、GAP-01 未开始、N041 `INCONCLUSIVE`、MW-001 `RECORDED` 未升级；方法继承 `MW-001 RECORDED` 未标 `REUSED`。

## 6. 复核边界声明

本次复核为 **I1 级独立上下文只读 AI 复核**：未参与 N047 起草/实施，未写入仓库文件；仅执行只读 git/文件查询、哈希重算与指定验证命令。不是 I2 级无前史远端窗口审计，也不是外部人类/第三方审计；哈希匹配与命令通过仅证明内容/版本一致和工程检查通过，不证明历史完整、真实科学结论或科学演化能力。
