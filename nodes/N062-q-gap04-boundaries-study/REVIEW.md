# N062 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N062 C 线第三轮受控研究（Q_GAP04 机制边界）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N062 起草/实施；只读检查、哈希重算、临时隔离副本独立复现并清理 `/tmp/n062-*`；未修改主仓）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`2f2d356f8c86762169050f3c46057be01a2c80eb`。
- 预注册提交：`a3052996c8e85f70c6cd29330b460822e4eeaae4`；产品/实验提交：`c6992e77cb7046733da25e12f6ed46756e1fd8f8`；固定源提交：`069fa74cca185dd056b6262cbdf67b7a3b0590a8`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（无 BLOCKER/MAJOR；核心产物/预注册一致性/16 注入与干净对照/独立复现/受保护文件/四项检查/科学限域表述全部通过；但存在 3 项 MINOR 文档/入口滞后与 2 项 NOTE）。
- **科学/经验：`SUPPORTED_LIMITED`**（仅限固定 8 快照/16 注入/候选原型规则；R7 仅窄矛盾；R9_STRONG 仍启发式；一般 D7 语义未解决；非真实领域、不证明 E6b/I2/科学能力/自主闭环；候选规则未采纳、GAP-04 未关闭）。

## 3. 发现

1. **[MINOR] RESULT §2 标题残留“（产品提交待固定）”**：`2f2d356f8c86762169050f3c46057be01a2c80eb:nodes/N062-q-gap04-boundaries-study/RESULT.md#sha256:625c60521873492eb28113f91e8498b88361be8cb5137829d4a71dee3b24866a` 第12行；第14–16行已用完整产品提交 `c6992e77...`，属陈旧占位文字（与 N059–N061 同类 MINOR）。
2. **[MINOR] CURRENT GAP-07 摘要漏记 N062 第三轮**：`2f2d356f8c86762169050f3c46057be01a2c80eb:CURRENT.md#sha256:5ebb4a3f9fe98ad23444b9d15aeb7417fbaeb9af595275177a23a9ddd7a50c55` 第48行写“C 线完成 N058/N060 两轮…”，同文件第36/45行已记录 N062；内部口径不一致。
3. **[MINOR] CURRENT 节点状态范围遗漏 N062**：同 CURRENT 第22行仍写 N029–N061，而第131行已新增 N062 `PENDING` 行；派生入口滞后。
4. **[NOTE] R7_CLAIM 正则泛化风险**：`c6992e77cb7046733da25e12f6ed46756e1fd8f8:nodes/N062-q-gap04-boundaries-study/run_boundaries_study.py#sha256:60700e2bb564c02ea91ce9c80704243b03a42aab01a8480f9fc315f08078ef25` 的 `CLAIM_RE` 不要求“全/均”集合语义；状态行用 `\b(PARTIAL|FAIL|INCONCLUSIVE)\b` 子串匹配，PASS 行含说明词也可能误命中；固定 8 快照 0 误报、16 注入符合预注册且报告未外推一般 D7，不构成阻塞。
5. **[NOTE] R6_PARSE 过滤与预注册措辞未逐字展开**：实现含 README/CHARTER token 过滤，对固定快照与 D6/R6_ORDER 结果无影响，属实现细化；另独立复现依赖 `scientific_evolution_pilot` 子模块 git 历史，结果未记录子模块提交号，后续可补。

## 4. 已核验命令与结果摘要

- `HEAD=2f2d356...`，`origin/main` 一致，工作树 clean；预注册 `a3052996` → 产品 `c6992e77` → 固定 `2f2d356`；预注册哈希 `de2db701...` 匹配；全部正式证据引用哈希匹配：script `60700e2b...`、results `600acea6...`、EXPERIMENT `15c55bf7...`、RESULT `625c6052...`。
- 变更范围 `git diff --name-status 069fa74..2f2d356` 恰为 8 文件（CURRENT、PROJECT_MAP、README、N062 五文件）；checker/BASELINE/规范/AGENTS/HANDOFF/network.json/历史节点/N058–N061/handoffs/子项目无差异。
- 独立复现（临时隔离副本）：`results.json` 字节一致 `600acea6d6b308a94b291840cabee6e0199847793c5553253e73fd1ce18f4a08`；S0–S7 baseline rc 全 0、7 规则计数全 0；16 注入逐例与预注册/EXPERIMENT/RESULT 完全一致；子模块边界 fixed_skip=0、without_skip=1；阴性结果（R9_CONTENT 漏检 D9_FAKE=0、R9_HEAD 对 D9_CONTENT=0、R7 一般 D7 未解）均保留。
- 语义核查：D7_ORIG 仅存在于 S0；D7_CLAIM 确为全 PASS 断言；D9_FAKE 压缩后 62 非空白字符含 `SHA-256` 无 64hex/链接；H1–H6 与预测一致。
- `python3 -B tools/check_docs.py` → OK；`tools.test_check_docs` 5 tests OK；`science/network/query.py validate` → OK(84/113/8)；`science.network.test_network` 19 tests OK。
- 治理：科学裁定 `SUPPORTED_LIMITED`（限固定 8 快照/16 注入/候选规则）；line 字段完整；MW-001 `RECORDED` 未 `REUSED`；无过度宣称。

## 5. 残余风险与后续

- 修正 Finding 1–3（RESULT 标题、CURRENT 第48/22行与状态），保留旧版与修订记录；是否追加复核由委方/科研经理按治理决定。
- R7 仅窄矛盾启发式、R9_STRONG 仅弱标记/链接启发式，不能推广为一般 D7 语义或来源真实性验证；后续扩大快照/变异范围应重核误报与绕过面。
- 复现依赖 `scientific_evolution_pilot` 子模块 git 历史，结果未记录子模块提交号；后续可补复现环境引用。
- N062 按预注册未迁入网络/地图；后续由后继节点单独预注册迁入。

## 6. 复核后修订记录（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）：RESULT §2 标题删“待固定”、§3/§7 补复核与修订引用；CURRENT 第22/48/60行与状态表同步 N062 第三轮、范围 N029–N062、最终 `PARTIAL`；R7/R6/子模块 NOTE 记录为限制不改脚本/结果/预注册；旧版与旧复核对象保留。按 1/1 复核预算未追加第二轮独立复核，N062 工程/治理维持 `PARTIAL`；科学/经验 `SUPPORTED_LIMITED`（限定）不变。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N062 起草/预注册/实施；仅在临时隔离副本复现并清理，未修改主仓；未执行下一轮 C 研究/B 线/I2；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `2f2d356f8c86762169050f3c46057be01a2c80eb` 范围；科学/经验结果仅限固定快照/候选规则。
