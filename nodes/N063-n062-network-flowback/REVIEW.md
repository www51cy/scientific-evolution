# N063 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N063（N062 网络/地图回流与 Q_GAP04 关系）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N063 起草/实施；只读检查/哈希重算/实际运行校验与测试；未修改/提交/推送仓库文件）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`49a67003d5e5099d5777d869aefdd494f2317497`。
- 预注册提交：`eee4c20a553c2f8500ba8bc1a57e282f65f494e9`；产品提交：`d685c5d81cfa95524e0ac7e3abb773ae1695e03f`；固定源提交：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（无 BLOCKER/MAJOR；核心网络/地图回流、计数/版本、旧节点/边/能力/探针保护、哈希/测试/受保护文件全部通过并实际复跑；但存在 3 项 MINOR 文档/缩略问题与 1 项 NOTE）。
- **科学/经验：`N/A`**（迁移/回流节点，不产生新经验主张；不改变 N062 `PARTIAL/SUPPORTED_LIMITED`、E6b/I2 等）。

## 3. 发现

1. **[MINOR] CURRENT 地图/网络覆盖摘要未同步 N062/N063**：`49a67003d5e5099d5777d869aefdd494f2317497:CURRENT.md#sha256:6fd16fa0dae8e955e8684d3c4900734206c70da79a3b2bd86d9ced3ec6b12d10` 第22行仍写地图范围为 N029–N056 与 N058/N060（缺 N062/N063）；第48行 GAP-07 开头仍写 N058/N060 覆盖、缺 N062/N063，而后半句已写 N058/N060/N062 三轮，同文件自相矛盾；与 PROJECT_MAP 第27/186行不一致。
2. **[MINOR] RESULT §2 标题残留“（产品提交待固定）”**：`49a67003d5e5099d5777d869aefdd494f2317497:nodes/N063-n062-network-flowback/RESULT.md#sha256:95c98609653e962a676d36346bf042f26f7c54faf47d806221b154935b8bca8f` 第12行；第9行已固定产品提交 `d685c5d8...`。
3. **[MINOR] 预注册/结果叙述使用缩写提交 `edc7f5a...`**：`49a6700...:nodes/N063-n062-network-flowback/PREREGISTRATION.md#sha256:5ed0d893df9886284e3634956248ad12cc8e1ee9c60c31530ad444e3d92d89b5` 第16行、RESULT 第15行；正式 evidence refs 均为完整 commit+path+SHA 且匹配，N061 复核曾要求统一完整提交。
4. **[NOTE] CURRENT 状态措辞不一致**：CURRENT 第61行写“N063 实施中（待独立复核…）”，而第132行与 README 第85行为 `PENDING`（实施完成待独立复核）；建议统一。

## 4. 已核验命令与结果摘要

- `HEAD=49a67003d5e5099d5777d869aefdd494f2317497`，工作树 clean。
- 提交顺序：`eee4c20`（PREREG）→`d685c5d`（产品）→`49a6700`（结果固定）；预注册先于产品。
- 变更范围 `git diff --name-status edc7f5a..49a6700` 仅 9 个允许文件（CURRENT、PROJECT_MAP、README、science/README、science/network/README、network.json、test_network.py、N063 PREREG/RESULT）；N062 固定产物、N051–N061、规范/基线/历史/AGENTS/HANDOFF/handoffs/tools/子项目未改。
- 哈希核验：N063 PREREG 9 条、RESULT 6 条正式引用全部匹配；network.json 的 195 条节点 source_refs 与 26 条 current_position source_refs 全部匹配；N062 六项固定引用在 `edc7f5a` 均匹配；产品哈希 network `7183b73a...`、PROJECT_MAP `4df281df...`、test_network `20b55746...`、network README `dc42f45b...`、science README `572ffd87...` 全部匹配。
- 网络结构：84→85 节点、113→115 边、8 分支/7 能力/8 探针、meta.version 1.2；新增仅 N062 与 `Q_GAP04 --derives--> N062`、`N062 --informs--> Q_GAP04`；旧 84 节点/113 边/旧 status/能力/探针不变；仅 B_MAIN 追加 N062；Q_GAP04 仍 `open_partial`；无过度宣称。
- `python3 -B science/network/query.py validate` → `OK: network valid (85 nodes, 115 edges, 8 branches)`，exit 0。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全 PASS，exit 0。
- `python3 -B -m unittest science.network.test_network -q` → 20 tests OK，exit 0。
- `python3 -B tools/check_docs.py` → OK，exit 0；`python3 -B -m unittest tools.test_check_docs -q` → 5 tests OK，exit 0。
- CLI 抽查：`node --id N062` PARTIAL/SUPPORTED_LIMITED 及双向边正确；`node --id Q_GAP04` open_partial 且含 N062 双向边；`path --to N062` 含 `Q_GAP04 --derives--> N062`；`position`/`branches` 正确；PROJECT_MAP 与 network 一致。

## 5. 残余风险与后续

- 修正 CURRENT 第22/48/61行与 RESULT 第12行，并统一叙述缩写；保留旧版与修订记录；1/1 预算已用尽，修订后未再复核前不得签发 PASS。
- 科学边界不变：N062 仍 `PARTIAL/SUPPORTED_LIMITED`（R7 仅窄矛盾、R9_STRONG 仍启发式、D7 一般语义未解决）；规则未采纳、GAP-04 未关闭、Q_GAP04 仍 `open_partial`；E6b partial、I2 未执行、GAP-01 未开始；N057 仍未入网/图。
- 派生文档易滞后：后续网络计数更新时同步检查 CURRENT 的“当前科研坐标”和 GAP-07 摘要，避免同类 MINOR。

## 6. 复核后修订记录（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）：CURRENT 第22/48/61行同步 N062/N063 覆盖与最终状态、RESULT 标题删“待固定”、叙述缩写统一为完整提交、PREREG 叙述缩写修正（旧版保留于 git 历史）、REVISION 记录旧/新哈希；网络/地图/测试未改。按 1/1 复核预算未追加第二轮独立复核，N063 工程/治理维持 `PARTIAL`，不签发 PASS；旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N063 起草/预注册/实施；未修改、提交或推送任何文件；实际只读运行校验与测试；未执行下一轮 C 研究/B 线/I2；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `49a67003d5e5099d5777d869aefdd494f2317497` 范围；科学/经验结论不成立，I2 仍未执行/未满足。
