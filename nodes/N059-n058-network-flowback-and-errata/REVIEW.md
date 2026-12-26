# N059 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N059（N058 网络/地图回流与勘误）；职责=记录范围、裁定、发现、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N059 起草/实施；只读检查/哈希重算/实际运行校验与测试；未修改/提交/推送仓库文件）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 复核提交（对象）：`00a8e90f88550d9ccdc34642a0c20c1626097579`。
- 预注册（订正后）提交：`76853d7297b45ceaf6ef8e392d3cc57c1c60267f`（原提交 `49576ff041441157847fdd9013de0799579c78fb`）；产品提交：`ad3434b3bea286c836f368092ff2df6a1a0b436c`；固定源提交：`b2c851e00fd0350134be59523d099274d7043f26`。
- 复核轮次：1 / 1（预注册预算上限；预算已用尽）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（无 BLOCKER/MAJOR；核心回流/哈希/测试/受保护文件/ERRATA 全部通过并实际复跑，但 N059 RESULT 仍有 2 项 MINOR 内部文档不一致与若干 NOTE）。
- **科学/经验：`N/A`**（迁移/回流/勘误节点，不产生新经验主张；不改变 N058 `REFUTED`/E6b/I2 等）。

## 3. 发现

1. **[MINOR] RESULT §7 “修订记录：无/预注册未改”与同文件预注册哈希订正记录矛盾**
   - `00a8e90f88550d9ccdc34642a0c20c1626097579:nodes/N059-n058-network-flowback-and-errata/RESULT.md#sha256:f79ac660e3cc8709c85ebb99daac304d2f7735d8bcbfed5c52867f6214aa2356` 第52行写“修订记录：无（预注册/旧记录未改；N058 勘误为新增记录）”；同文件第8行记录预注册由 `49576ff...`（sha `280e899c...`）订正为 `76853d7...`（sha `268ae0c4...`），仅改 PROJECT_MAP 哈希；属内部矛盾。
2. **[MINOR] RESULT §2 标题残留“（产品提交待固定）”**，同文件第10行已固定产品提交 `ad3434b3...`；属陈旧文字。
3. **[NOTE] RESULT §3 “待最终复核前复跑 / 待最终复跑”**：属复核前待办注记；本次复核已实际复跑全部命令通过（见 §4），应记录完成而非静默覆盖原文。
4. **[NOTE] RESULT §7 笔误“登记出处处/下一轮问题关系”**（重复“处”）。
5. **[NOTE] 叙述性摘要仍用缩写提交**（如 PREREGISTRATION §1 的 `49576ff...`/`b2c851e...`、RESULT §1/§2 的缩写）；正式证据引用均为完整 `commit:path#sha256`，检查器通过，非阻塞；建议后续统一完整提交或“上述固定源提交”。
6. **[NOTE] `Q_GAP04` `status=open_partial`**：标题/引用/边与文档一致且明确下一轮未执行；若严格“未开始”可用 `open_not_started`，当前值不构成过度宣称，建议后续节点补充语义说明。

## 4. 已核验命令与结果摘要

- 全量证据哈希核验 0 处不匹配：N059 PREREG/RESULT、N058 ERRATA、network.json、PROJECT_MAP、测试/文档；N058 固定文件在 `b2c851e...` 的 PREREG/RESULT/REVIEW/EXPERIMENT/REVISION/`results.json` 与 N015 引用匹配；N059 RESULT 产品提交引用匹配 `ad3434b...`。
- `python3 -B science/network/query.py validate` → `OK: network valid (83 nodes, 111 edges, 8 branches)`，exit 0。
- `python3 -B science/network/query.py verify-capabilities` → 7 能力/8 探针全 PASS，exit 0。
- `python3 -B -m unittest science.network.test_network -q` → `Ran 18 tests ... OK`，exit 0。
- `python3 -B tools/check_docs.py` → `OK: links, evidence hash refs, node files and status tables valid`，exit 0。
- `python3 -B -m unittest tools.test_check_docs -q` → `Ran 5 tests ... OK`，exit 0。
- CLI 抽查：`node --id N058`（experiment/PARTIAL/REFUTED/5 refs）、`node --id Q_GAP04`（question/open_partial/2 refs）、`path --to N058`（含 `N015 --informs--> N058`）、`path --to Q_GAP04`（含 `N058 --informs--> Q_GAP04`）、`position`、`branches`（8 分支，B_MAIN 含 N058/Q_GAP04）均符合预期。
- 深比较：旧 81 节点逐字节保持；旧 109 边为前缀；仅新增 2 条边；旧 7 分支不变仅 B_MAIN 追加；能力 7/探针 8 未变；`meta.version=1.0`；`meta.note`/known_gaps/current_position/source_refs 与固定记录一致。
- PROJECT_MAP：N058 节点行、L001 追加、2 条关系、覆盖说明对 N057 未入图/网、§3.2 83/111/8 与 C 线行、GAP-04/GAP-07 与 network 一致；旧行未不当改写；Q_GAP04 未作为 N 节点加入节点表。
- N058 ERRATA：§1–§4 与脚本/结果一致；未改 N058 固定产物；N058 仍 PARTIAL/REFUTED。
- 预注册哈希订正：`76853d7` 相对 `49576ff` 仅改 1 行 PROJECT_MAP 哈希；规则/预测未变；顺序 `76853d7` → `ad3434b` → `00a8e90`。
- 变更范围 `git diff --name-status b2c851e..00a8e90` 恰为允许的 10 个文件；N058 固定文件、N051–N057、CHARTER/DEFINITION/GOVERNANCE/BASELINE/STRUCTURE/AGENTS/HANDOFF、handoffs、子项目与工具目录无差异；`git diff --check` exit 0；无 `PRODUCT_COMMIT_PLACEHOLDER`。
- 未发现把 N058 回流写成 E6b met/I2 执行/真实领域/连续闭环。

## 5. 残余风险与后续

- 本复核对象固定为 `00a8e90...`；复核期间远端 main 推进到 `2984dac...`（仅新增 `handoffs/20261226-n058-n059-audit-and-next-step.md` 与导航），不覆盖该三提交；后续记录复核结果须引用其提交号。
- N059 复核预算 1/1；Finding 1–2 文档修订应保留旧提交与修订记录；是否追加复核由委方/科研经理按治理决定，不默认增轮次。
- `Q_GAP04` `open_partial` 语义可在后续补充；本节点不构成新科学能力证据，不改变 N058 `PARTIAL/REFUTED`、E6b `partial`、I2 `NOT EXECUTED/NOT SATISFIED`、GAP-04 开放。

## 6. 复核后修订记录（构造窗口）

- 构造窗口已在后续修订提交（`REVISION.md` 记录）修正 Finding 1–4：RESULT 标题删“待固定”、§7 修订记录改为如实（预注册哈希订正/N058 勘误/复核后修订）、笔误修正、§3 注明独立复核已实际复跑通过并保留原待办记录；旧版保留于提交 `00a8e90...` 与 git 历史。按 1/1 复核预算未追加第二轮独立复核，N059 工程/治理维持 `PARTIAL`，不签发 PASS；旧复核对象保留。

## 7. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N059 起草/预注册/实施；未修改、提交或推送任何文件；实际运行校验与测试于仓库工作树只读执行；未执行下一轮 C 研究/B 线/I2；不是 I2 验证，也不是外部人类审计。工程/治理裁定仅针对固定提交 `00a8e90f88550d9ccdc34642a0c20c1626097579` 范围；科学/经验结论不成立，I2 仍未执行/未满足。
