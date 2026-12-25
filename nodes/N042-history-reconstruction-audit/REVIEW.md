# N042 独立复核记录

> **对象契约**：类型=独立上下文 AI 复核记录；初衷=按固定提交复核 N042 历史重建证据审计；职责=记录复核范围、裁定、核验命令、非阻塞注记与独立性边界；边界=不替代 I2 无前史窗口/外部人类审计，不写入产物，不改写构造者记录。

## 1. 复核对象与独立性

- 复核者：独立上下文只读 AI 复核会话（未参与 N042 起草/实施，未写入仓库文件，仅在 `/tmp` 生成复核输出）。
- 独立性范围：`I1`（独立上下文 AI；非 I2 远端无前史窗口，非外部人类/第三方审计）。
- 源提交/任务基线：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb`。
- 预注册提交：`6cca9769e35194edd4ed54c1c1dec472e89e1934`。
- 审计产物提交：`9e913e4a17c12ec3242ca16569cca2721778ad93`。
- 结果/待复核提交：`b9158525edc5013246aa1a7e397185ee65204f0a`。
- 复核轮次：1 / 1（预注册预算上限）。

## 2. 总体裁定

- **工程/治理：`PASS`**（有非阻塞文档格式与措辞注记；预注册成功标准均已满足）。
- **科学/经验：`N/A`**（本节点为历史/证据审计，不提出新经验主张；未改变 N026 `REFUTED`、N041 `INCONCLUSIVE`、E6b `partial`、MW-001 `RECORDED`、GAP-01 未开始等既有裁定）。

## 3. 阻塞问题

无阻塞问题。

## 4. 已核验的主要事实

1. **提交链与范围**：`f7a1fa1 -> 6cca976 -> 9e913e4 -> b915852` 祖先关系成立；`git diff --name-status f7a1fa1..b915852` 仅涉及 `CURRENT.md`、`README.md` 与 `nodes/N042-history-reconstruction-audit/` 下文件；未改 CHARTER/DEFINITION/GOVERNANCE/STRUCTURE/AGENTS/BASELINE/PROJECT_MAP/历史节点/`science/network/network.json`/子项目，未改 N041 记录或 `INCONCLUSIVE`。
2. **inventory 与覆盖**：`build_inventory.py` 重跑输出与仓库 `inventory.json` 逐字节一致；`node_count=39`，覆盖 N001–N026、N029–N041，无缺漏/多余；155 个文件与 `f7a1fa1` 的 `git ls-tree` 文件集合完全一致，哈希由固定提交 blob 重算一致。
3. **固定证据引用**：N042 文档中 115 处完整 `40位commit:path#sha256:64位hex` 引用（101 个唯一引用）全部可在 git 对象解析且 SHA-256 匹配；`RESULT.md` 引用的 `9e913e4` 审计产物哈希一致；预注册在 `6cca976` 的哈希与 `b915852` 一致（未静默改写）。
4. **复跑命令**：
   - `python3 -B tools/check_docs.py` → exit 0，`OK: links, evidence hash refs, node files and status tables valid`；
   - `python3 -B -m unittest tools.test_check_docs -q` → exit 0，5 tests OK；
   - `python3 -B -m unittest science.network.test_network -q` → exit 0，8 tests OK；
   - `python3 -B science/network/query.py validate` → exit 0，`OK: network valid (39 nodes, 40 edges, 7 branches)`；
   - `python3 -B science/network/query.py verify-capabilities` → exit 0，7 能力/8 探针全 PASS；
   - 复跑 N015/N026/N034/N035/N037/N038/N039 固定脚本均 exit 0、输出与固定 `results.json` 字节一致；N035/N037 trace 与固定 trace 一致；
   - `make_counterfactual.py --mode ablate_pr001` → 33 节点/33 边，SHA-256 `cd24a34815322fbdefe74a8c895933d483fc631ba0d52540930e174be069f5ab`，变体 validate 通过；
   - 未发现跨脚本 import（N026/N034/N035/N037/N038/N039 仅标准库），支持“仅数据/概念继承、非代码复用”判断。
5. **重点内容审查**：活动账 39/39 节点逐行含初衷/出处、操作、结果/裁定、反证/失败、认识变化/能力、后继消费与固定引用；失败/阴性保留；关系候选 30 条 + 9 项歧义/UNKNOWN，区分 E/D/I/N 与外部触发/多因；能力账区分 verified_available（3）、verified_prototype（4）、executable_not_registered（N015、N040 网络工具、N041 反事实）、recorded_only（MW-001）；根初衷结论为暂定 A+B 操作化/派生建设性研究初衷、`INFERRED`，不覆盖 CHARTER/ROOT；当前位置与候选 A–D 有出处、理由、可检验预测/失败条件，未自动选择；未改保护文件/补造边/升级 N041/E6b/MW-001；复核前状态仍为 `PENDING`，未自判 PASS。

## 5. 非阻塞注记（保留，不阻断 PASS）

1. `ACTIVITY_LEDGER.md` 表头列为 8 列，数据行为 9 个单元格（多“证据状态说明”一格）；内容完整但 Markdown 列错位，后续可补表头列或合并。
2. `ACTIVITY_LEDGER.md` N022 行 `地图仍为派生 \| 确认通用引用...` 有转义竖线导致语句断裂，后续可修措辞。
3. 叙述简写使用短写 `f7a1fa1`（如 `RESULT.md`、`CURRENT_POSITION.md`、`PREREGISTRATION.md`、`ACTIVITY_LEDGER.md` 部分叙述）；正式证据表均为完整 40 位 commit + 路径 + 64 位 SHA-256；后续可在导航简写处注明“完整引用见固定表”。
4. `README.md`/`CURRENT.md` 预复核状态写“PENDING；实施中”，与已实施完成、待复核略有差异；closure 时更新为复核裁定。
5. 部分关系（N033→N034、N036→N037、N040→N041）同时受委方外部触发影响，可像 N039→N040 一样在关系表注明并行外部触发，避免被误读为单一因果。
6. `build_inventory.py` 从当前工作树枚举节点目录/文件再按固定提交取内容；本次已核对文件集合与 `f7a1fa1` 一致（155/155），未来可直接 `git ls-tree -r <commit> -- nodes` 消除工作树依赖。
7. `RESULT.md` 措辞“所有 `f7a1fa1` 文件引用由 `build_inventory.py` 生成”略宽：脚本只索引 `nodes/N*` 文件；handoff/CHARTER/network/tools 等引用由 `check_docs.py` 校验。

## 6. 复核边界声明

本复核为 **I1 级独立上下文只读 AI 复核**：未参与 N042 起草/实施，未写入仓库文件；仅在 `/tmp` 生成复核用临时输出。本次复核不是 I2 远端无前史窗口，也不是外部人类/第三方审计。所有哈希与复跑一致仅证明内容/版本一致性，不证明科学结论或 E6b 能力。
