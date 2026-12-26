# N069 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N069（修复 `query.py validate` 9 类漏检）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N069 起草/实施；只读检查/哈希重算/在 `/tmp` 克隆固定提交独立复现并清理；未修改主仓）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`f232758cb223957ec0b8354371977256fac75300`。
- 预注册提交：`1e24591132a4e0b6212c5663c167db57d2aefcb7`；产品提交：`363f5f1cb3c4c789d8ccdd6c57f7c61236ec6b43`；固定源提交：`2f193fe6c8e5d47482bfec77dbe4e3a68bd3f3e0`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（无 BLOCKER/MAJOR；核心目标与全部可判定证据成立：21/21 全检出、独立复现逐字节一致、当前/历史/消融零误报、保护文件未改、测试通过；但存在 5 MINOR、4 NOTE）。
- **科学/经验：`N/A`**（工程/验证节点，不产生新经验主张；E6b/I2/MW-001 保持原限域状态）。

## 3. 发现

1. **[MINOR] 历史快照版本标签错误**：`363f5f1...:nodes/N069-validator-miss-fix/run_fix_verification.py#sha256:09f8d828...` 第20行把 `76096c1b...` 标为 `N056_src_0.9`；实际 `meta.version=0.8`（`76096c1...:science/network/network.json#sha256:c0ce622c...ce3a`），`results.json` 同错；不影响 rc=0。
2. **[MINOR] RESULT 残留“待最终复跑确认”/未标证据状态**：`f232758...:nodes/N069-validator-miss-fix/RESULT.md#sha256:1ac0d2261c0e1073fccccb0b4920cd53073bc970da07c20389395ed29d3c5edc` 第42/44行；未按模板标 `DOCUMENTED/REPRODUCED/REPORTED/INFERRED/UNKNOWN`；复核已确认相关命令通过。
3. **[MINOR] CURRENT 第62行“N069 实施中”与 PENDING 不一致**：`f232758...:CURRENT.md#sha256:370f07fc...` 第62行 vs 状态表/README `PENDING`。
4. **[MINOR] RESULT 第37行叙述短哈希 `2f193fe...`**（正式引用完整，无 `...:`）。
5. **[MINOR] 新枚举校验对非标量值崩溃**：`363f5f1...:science/network/query.py#sha256:dc4dc11f...` 第183–184/193–194/211–212行直接用 `x not in SET`；若 type/status/kind 为 list/dict 会抛 TypeError traceback（rc=1）而非规则错误；已在 `/tmp` 复现。
6. **[NOTE] 单元测试覆盖 8 类未单独测 V14 `refuted_paths`**（代码同循环覆盖；验证脚本 V13/V14 均测；RESULT 已写 8 类断言）。
7. **[NOTE] `VERSION_RE` `^\d+\.\d+$` 接受尾随换行**（`"1.2\n"` 可匹配）；`fullmatch`/`\Z` 更严格。
8. **[NOTE] 验证脚本未 fail-closed 断言 query/源网络哈希**；未锁定导入 N064 脚本版本（本次结果一致）。
9. **[NOTE] 九问 §10–13 合并标题；N064 审计 §7.3 未附哈希；未做组合损坏测试**（RESULT §8 如实列为未测）。

## 4. 已核验命令与结果摘要

- `HEAD=f232758...`，工作树 clean；提交链 `1e24591→363f5f1→f232758`，预注册先行。
- 变更范围 `2f193fe..f232758` 仅 9 文件：CURRENT、README、N069 四产物、network README/query.py/test_network.py；CHARTER/DEFINITION/GOVERNANCE/HANDOFF/BASELINE/STRUCTURE/AGENTS/network.json/tools/history/subprojects 无改。
- 哈希：PREREG `b0acae41...`；产品 query `dc4dc11f...`、test_network `5ea527e6...`、README `b09f5be0...`、脚本 `09f8d828...`、results `e7af9887...`；固定源 query `bca1a33e...`、test_network `20b55746...`。
- 独立复现：`/tmp` 克隆固定提交运行脚本 → `results.json` SHA `e7af9887...` 逐字节一致；clean rc0；V1–V21 21/21 检出；4 历史快照 rc0。
- `tools/check_docs.py` OK；`tools.test_check_docs` 5 OK；`query.py validate` OK(85/115/8)；`science.network.test_network` 21 OK；`verify-capabilities` 7/8 PASS；`make_counterfactual ablate_pr001` 到 /tmp validate OK(79/107/8)。
- 规则覆盖：当前与 4 历史版本 0.6/0.7/0.8/1.1 枚举均覆盖；V13–V21 均返回指定错误；组合变异输出多条错误；`type/kind/status` 为列表触发 traceback（见 Finding 5）；`version="1.2\n"` 被接受（Note 7）。

## 5. 残余风险与后续

- 修订 Finding 1–5 并处理 NOTE：历史标签改 0.8；RESULT 去待办/标证据状态/完整提交；CURRENT 最终状态；query.py 对非字符串枚举值优雅报错、VERSION 用 fullmatch；补 `refuted_paths` 单测；验证脚本加 query/源网络 SHA fail-closed；组合损坏测试留待后续。
- 1/1 预算已用尽；修订后不追加第二轮独立复核，N069 工程/治理维持 `PARTIAL`，不签发 PASS。

## 6. 复核后修订记录（构造窗口）

- 构造窗口在后续修订提交（`REVISION.md` 记录）：修正历史标签 `N056_src_0.8`；query.py 枚举/状态校验对非字符串优雅报错并将 VERSION 改为 `fullmatch`；补 `refuted_paths` 断言；验证脚本增加源网络与 query.py 预期 SHA fail-closed 并重跑结果（新哈希记录）；更新 RESULT（去“待复跑”、标证据状态、完整提交）、CURRENT/README 最终状态；保留旧版。按 1/1 复核预算未追加第二轮，N069 工程/治理维持 `PARTIAL`。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N069 起草/预注册/实施；仅在 `/tmp` 克隆复现并清理，未修改主仓；未执行 I2；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `f232758cb223957ec0b8354371977256fac75300` 范围；科学/经验结论不成立。
