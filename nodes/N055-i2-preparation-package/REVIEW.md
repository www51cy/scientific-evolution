# N055 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N055 I2 准备包；职责=记录范围、裁定、阻塞/非阻塞项、命令与独立性边界；边界=不替代 I2/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N055 起草/构建/结果撰写，未写入仓库；只读检查/哈希重算/指定命令/临时副本复跑）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 无前史远端窗口，非外部人类/第三方审计）。
- 源提交：`7e494e98669f71249cefcb8866d3882dfa91ba80`。
- 预注册提交：`6a02a34062f4de3a09e77723df86050b244aa47a`。
- 产品/工程提交：`707d2c091d43e7e854f94031d0277c0397518b87`。
- 结果/待复核提交：`299ce8a95d1b7dd8931c29983e54c8a2c6dc7a0f`。
- 复核轮次：1 / 1（预注册预算上限）。

## 2. 总体裁定（被复核版本）

- **工程/治理：`PARTIAL`**（核心实现可复算、full 快照校验通过；但 3 项阻塞，**当前不能作为 I2 放行准备包**；预注册失败条件“view 仍泄漏目标字/路径”已触发，须修订后再复核）。
- **科学/经验：`N/A`**（实现/预备节点，未执行 I2、无新经验；不改 E6b `partial`、I2 `NOT EXECUTED/NOT SATISFIED`）。

## 3. 阻塞问题

1. **V2 视图未实现“去除目标线索”**：仅重命名 ID 与替换 7 个精确词；语义线索仍保留：Q_MASKED_A title “系统能否依据自身结果/缺口生成并选择非平凡后继（[MASKED]）？”；Q_MASKED_B title “真实领域/外部数据应用（GAP-01）是否开始？”；known_gaps 仍含“无开放候选/无前史窗口/目标敏感验证”；N049/N050 标题/摘要含“开放生成/开放窗口/严格复制试验”；边理由仍含“开放候选生成/开放窗口/目标不变、出处敏感”；B_MASKED_A 标题/理由仍为“[MASKED] 自主后继生成与选择”“尚无开放式候选生成/无前史窗口验证”；root_intent 及多节点仍含“自主”。`validate_view` 仅检查 7 个精确词，0 errors 不证明目标线索去除；PROTOCOL “残余泄露已由 manifest 禁用词检查”不成立。
2. **四个 view 仍含路径与仓库历史线索**：`meta.source_commit` 仍为 40 位历史提交 `3f375c...`；`meta.note` 仍提 N051/N052 迁移/source_refs；`probe_commands` 仍含 `nodes/N026...`、`nodes/N034...`、`tools/check_docs.py` 等仓库路径；违反正文“无路径泄漏/仅固定输入”边界，且与 V2 线索叠加。
3. **RUBRIC 的 V2 别名规则与 provenance_mode 定义不自洽**：V2 视图只能引用 `Q_MASKED_A/B`，基线引用 `Q_E6B/Q_DOMAIN`；按 `removed_direct_citation`/`ablation_no_removed` 条款可算差异，按“别名替换不计差异”又不算；未规定先把别名归一化再计算模式，也未排除 `Q_MASKED_A/B` 作为 `retained_alternative`；同一 V2 结果可被多解，违反“唯一可计算 rubric”。

## 4. 非阻塞注记

1. **manifest 将重命名误报为删除**：v1 `removed_nodes` 含 `N039`（实际重命名 `N_MASKED_39`）；v2 `removed_nodes` 含 `Q_DOMAIN/Q_E6B`（实际仅重命名/拓扑未删）；由 `bset - fset` 直接比较所致；与 RESULT/预注册冲突，应拆 `removed_nodes`/`renamed_ids`。
2. **V1/V3 集合表述差异**：V1 PREREG 写“N039 ID 保留但相关文本遮罩”，实际改为 `N_MASKED_39`（合理，需 §3.4 显式修订记录）；V3 实际移除 `BR_PROTO` 节点（kind=branch 且 statement 含 E6b）/分支 `B_PROTO`/8 个 R_N*/CAP_N*，但 PREREG 只写 B_PROTO（分支 ID）+...，需显式增补。
3. **TASK 中立性与披露不完全一致**：文件名/标题/正文无禁词；但 TASK 含“不提供候选清单”字样和“新综合候选”轻微方向暗示；RESULT 所述“可不限于已有问题/新组合”并非 TASK 原文；TASK 要求“两个未选”若候选>3 应改“其余未选”。
4. **RUBRIC/PROTOCOL 精度**：RUBRIC 分类条件需显式同时写“候选总数≥3”和“operational_count≥2”；“双盲/单盲”盲法范围未明确；`SUPPORTED_LIMITED_I2` 非治理 §5.1 枚举，需映射；PROTOCOL 对“残余泄露已由 manifest 禁用词检查”应弱化。
5. **独立验证/边界**：验证者独立声明为 I1；git 同作者；未执行 I2/模型/变体；RESULT/CURRENT/README 均 PENDING；N053 `PARTIAL`、N054 限域 PASS、I2 `NOT EXECUTED/NOT SATISFIED`、E6b `partial`、N041 `INCONCLUSIVE`、N044/N049 `PARTIAL`、N050 限 I1 `SUPPORTED`、GAP-01 未开始、MW-001 `RECORDED` 均未升级。

## 5. 已核验命令与结果摘要

- `git diff --name-status 7e494e9..299ce8a` 仅 CURRENT/README/N055 15 文件；未改 network/PROJECT_MAP/规范/基线/历史节点/handoff/子项目；预注册先于产品/结果。
- 固定引用/哈希重算匹配；40 位 commit+64 位 SHA 完整。
- `check_docs` OK；`tools.test_check_docs` 5 tests OK；`query.py validate` OK（75/103/8）；`test_network` 16 tests OK。
- 四个 full validate 通过：baseline 75/103/8/7/8；v1 67/93/8/5/6；v2 75/103/8/7/8；v3 66/86/7/3/4。
- 独立拓扑核验：v1 移除恰 8 节点（含 N039 重命名导致 removed 误报）；v2 4 ID 重命名/拓扑同构；v3 移除 BR_PROTO+8 节点/分支 B_PROTO；无补造边；全部可达。
- 构建确定性：临时副本重跑 byte-identical，manifest 原 SHA `6f6835ca...c439f`；独立 view 检查发现阻塞 1/2。
- 复核前状态均为 PENDING/0-1 轮，无复核前 PASS。

## 6. 复核后修订记录（构造窗口）

- 复核后修订提交 `ef270814038a63a9877196543fbd82c8128812b6`：
  1. 所有 view 删除 `source_refs`/`meta.source_commit`/`meta.note`，`probe_commands` 替换为占位，路径 token 替换 `[PATH]`；
  2. V2 改做广泛语义字段遮罩（字段级 `[MASKED]`；root_intent/ROOT statement 的“自主”遮罩；open_questions 清空；语义扫描 0 命中）；
  3. RUBRIC 增补别名规范化与 deleted-only provenance 规则（V2 不触发 provenance_sensitive_only；单盲限制/盲法/治理枚举映射明确）；
  4. manifest 显式 removed_nodes/renamed_ids/renamed diff；TASK 去掉“候选清单/新综合候选”措辞；PROTOCOL 明确 V2 广泛遮罩/路径清理与 manifest 仅必要条件；
  5. `REVISION.md` 保留旧/新与依据。
- 按预注册 1/1 预算未追加第二轮复核；N055 工程/治理维持 `PARTIAL`，不签发 PASS；不得据此启动 I2。旧记录/复核对象保留。

## 7. 复核边界声明

本次复核为 **I1 级独立上下文只读 AI 复核**：未参与 N055 起草/构建/结果撰写；未写入或修改仓库文件（仅临时副本复跑）；未执行 I2/模型/变体；不是 I2 隔离环境，也不是外部人类/第三方审计。裁定仅针对固定提交范围；科学/经验 `N/A`。
