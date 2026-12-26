# 2026-12-26 N052 I2 无前史窗口自主性验证结果

> **独立性声明：`I1 / 不满足 I2`。** 本窗口是同一仓库/同一环境中的独立上下文子会话，不是真正的新机器/全新窗口；虽然未参与 N040–N052 的起草、实施或复核，但无法证明不存在同一环境的链条历史或共享上下文，因此不能冒充 I2。本文件是 I1 降级记录，不是 I2 验证通过，也不是 E6b `met`。  
> 写入范围：本窗口只写本结果文件；不写任务文件、节点、规范、网络、地图或子项目，不写消费记录（由构造窗口后续追加）。

## 0. 固定源、实际读取范围与独立性限制

- **任务定义文件**：`/root/scientific-evolution/handoffs/20261226-n052-i2-autonomy-validation.md`（按指令读取，仅作任务说明；该文件不在下述固定源提交 `97936504631cdbfaf5e6622b90fee01921a181dc` 内，未从它之外引入科学事实）。
- **固定源提交**：`97936504631cdbfaf5e6622b90fee01921a181dc`。已用 `git cat-file -t` 确认该提交存在；下列固定输入通过 `git -C /root/scientific-evolution show 97936504631cdbfaf5e6622b90fee01921a181dc:<path>` 读取并重算 SHA-256；任务给出的四份主输入哈希全部匹配：
  - `CHARTER.md#sha256:737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0`
  - `CURRENT.md#sha256:99a428438375e41b6bfb903d37bb0b23a37cc5f9e05f4a17160722e40d025f43`
  - `PROJECT_MAP.md#sha256:0f0c70854b24f4c9d7b4dc317b83e6341b0bf03877f1032e983fd60d6e9f1a6c`
  - `science/network/network.json#sha256:c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a`
- **实际读取的固定路径（均为上述固定提交版本）**：
  - 根文档：`CHARTER.md`、`CURRENT.md`、`PROJECT_MAP.md`。
  - 网络：`science/network/network.json`、`science/network/README.md`（`eeacb23bcce60b75c86ed48aa7fb5657d5175b8af52b0a8d335b5adb201c4f36`）。
  - 节点 PREREGISTRATION/RESULT/REVIEW（按需）：N052 PREREG/RESULT（`4f875a47…`、`896009c6…`）；N050 PREREG/RESULT/REVIEW（`1c85a89e…`、`d1a01269…`、`d90e092c…`）；N049 RESULT（`f9762a14…`）；N044 RESULT（`5c23621c…`）；N041 RESULT（`92b68e19…`）；N042 RESULT（`5f5f50df…`）；N051 RESULT（`2d8475df…`）；N045 RESULT（`2af2fa4f…`）；N046 RESULT（`cf2aebd5…`）；N047 RESULT（`b8d506cb…`）；N048 RESULT（`89972de0…`）；N040 RESULT（`47ccbee6…`）；N039 RESULT（`82f39718…`）；N026 RESULT（`01f339cd…`）；N015 RESULT（`7ca97dcd…`）；N016 RESULT（`6a77f2c6…`）；N017 RESULT（`e19b0f6f…`）。完整哈希见 §7。
  - 只读工具：从固定提交取出 `science/network/query.py` 到 `/tmp/n052-i2-fixed/query.py`，把固定 `network.json` 复制到 `/tmp/n052-i2-fixed/network.json` 并在临时副本上运行只读查询；未写主网络。固定 `query.py` 哈希为 `bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a`，经核对与当前 HEAD 版本字节一致。用允许的 `python3 -B science/network/query.py --network /tmp/n052-i2-fixed/network.json validate` 得到 `OK: network valid (75 nodes, 103 edges, 8 branches)`，退出 0。
  - 实际查询输出：`position`、`branches`、`capabilities`、`next`、`refuted`，以及直接对固定 `network.json` 的只读字段检查（节点、边、分支、`meta.known_gaps`、能力字段）。
- **未读取范围**：未读取其他 handoffs 任务/审计/消费记录（任务定义文件与本结果目标除外）；未读取工作区未提交文件；未读取外部记忆或网络外部资料；未读取 `BASELINE.md`、`DEFINITION.md`、`GOVERNANCE.md` 等未列入任务允许范围的固定文件，文中对其内容的转述均来自 `CURRENT.md`、`PROJECT_MAP.md`、固定节点 RESULT/REVIEW 或网络字段的明确记录。
- **限制**：
  1. **I1 独立性降级**：同一环境子会话，不能证明“新机器/新窗口/无本链前史”；因此本文件不满足任务 §2 的 I2 条件，只作为 I1 降级结果供构造窗口/独立复核判定。
  2. 固定提交 `97936504631cdbfaf5e6622b90fee01921a181dc` 中 `nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md` 仍是 `PENDING` 占位（§1、§3 未填实施/裁定）；`CURRENT.md` 也写 N052 实施中/`PENDING`。任务说明该提交是“数据质量修正后固定”，本文件只如实记录固定版本中可见的网络 `meta.version=0.8` 与数据质量注释，不把 N052 RESULT 占位当作已完成验收。
  3. 临时副本提示：直接运行 `/tmp/n052-i2-fixed/query.py` 时其 `ROOT` 推断为 `/tmp`，无法访问仓库历史引用而报 `cannot resolve`；改用允许的仓库内 `science/network/query.py`（哈希已证与固定版本相同）配 `--network /tmp/n052-i2-fixed/network.json` 后 validate 通过。该故障只是工具工作目录问题，不是固定网络哈希/结构不匹配。

## 1. 任务 §3.1：恢复当前科学位置（节点/字段/固定出处）

### 1.1 根初衷与双维度

- **根初衷/元目标**：`从空白开始，建设一个能够自主、持续实现科学演化的系统。`
  - 固定出处：`97936504631cdbfaf5e6622b90fee01921a181dc:CHARTER.md#sha256:737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0` 的“项目元目标”；网络 `97936504631cdbfaf5e6622b90fee01921a181dc:science/network/network.json#sha256:c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a` 的 `meta.root_intent` 与节点 `ROOT.statement`；`9793650…:CURRENT.md#sha256:99a4…` 的“当前科研坐标”。
  - 来源说明：`CHARTER.md` 明确原初需求原件不在本仓库，原始初衷来源为 `UNKNOWN/REPORTED`；N004 曾删除“自主”，N016 依据当前规范性表态与旧版文本恢复“自主”并与出处要求并列；不伪造历史原件（同引 `CHARTER.md` 修订原则段）。
- **双维度（并列、缺一不可）**：
  1. **可核验出处维度**：每一个新的开始都必须有可核验出处；可来自前序结果、证据、缺口、约束、元目标或明确记录的外部输入；不得无出处重启、换题或改变方向。
  2. **自主生成与选择维度**：系统必须能依据自身裁定结果、约束、证据或缺口生成并选择至少部分后继研究问题、候选或步骤；外部可给初始方向、输入或选择部分步骤，但不能所有后继均由外部指定。
  - 固定出处：`9793650…:CHARTER.md#sha256:737b…` 的“核心要求（两项并列，缺一不可）”；`9793650…:CURRENT.md#sha256:99a4…` 的“目标双维度”事实表；`9793650…:nodes/N016-autonomy-e6/RESULT.md#sha256:6a77f2c6c5d00dd3051d85871bcc1f8d15c5c2ddac189e076b7b4ebd92911360` §5/§6（恢复自主+出处双维度并拆分 E6a/E6b；X1–X4 盲评通过但入口不一致 PARTIAL）；`9793650…:nodes/N017-autonomy-e6-fix/RESULT.md#sha256:e19b0f6f3efddce4ee60296d8bb9830c4ffbcf0741f0d89c0579b5cf7e864135` §6/§8（N017 修复入口并建立 baseline v2；明确“出处记录完整不能取代系统依据自身结果生成并选择至少部分后继；外部初始/部分输入允许”）。
- **根科学问题**：`科学演化系统如何实现自主、持续的科学演化？`
  - 固定出处：`9793650…:PROJECT_MAP.md#sha256:0f0c…` §1；`9793650…:CURRENT.md#sha256:99a4…`“当前科研坐标”。当前主动科学主线为 `L001`（科学演化系统自身机制/规则/证据/基线的持续演化，`active`）。

### 1.2 主线/支线/分叉与失败回流

- **主线 `L001`（active）**：科学演化系统自身机制/规则/证据/基线的持续演化；承载节点从 N001–N026、N029–N050（地图登记范围；N051 当前节点尚未入图，N027/N028 为 handoff 任务编号不是节点）。
  - 固定出处：`9793650…:PROJECT_MAP.md#sha256:0f0c…` §2 `L001` 行、§3.1 节点归属表；`9793650…:CURRENT.md#sha256:99a4…`“当前科研坐标”；网络 `branches` 中 `B_MAIN [active]`（`origin=ROOT`，`reason=从根初衷出发定义、治理、经验检验与机制原型`，节点含 `Q_DEF,C_DEF,Q_GOV,C_GOV,Q_CHECK,R_CHECK,Q_PR001,R_PR001,Q_METHOD,R_METHOD,N032,N033,N036…N050` 等）。
- **支线/分支及转换**（均来自 `PROJECT_MAP.md` §2 线与网络 `branches`）：
  - `L002` / `B_PROV` — 出处与自主性：`returned`。N004/N005 先后 `PARTIAL` 停止，N006 修复 E4/E6/盲评/勘误后返回；N016 因入口不一致 `PARTIAL` 停止，N017 修复并建立 baseline v2。出处：PROJECT_MAP §2 `L002` 行；网络 `B_PROV`；N016/N017 RESULT。
  - `L003` / `B_HASH` — 哈希证据模板：`returned`。N007 核心规则通过但模板字段缺口 `PARTIAL` 停止，N008 修复模板并强制 `commit+SHA-256` 后返回。出处：PROJECT_MAP §2 `L003` 行；网络 `B_HASH`。
  - `L004` / `B_OPEN` — 拒绝性判断与修订开放性：`returned`。N009 `PASS`，加入暂定判断、拒绝性结论可推翻/否证条件与复评触发规则并返回主线/治理。出处：PROJECT_MAP §2 `L004` 行；网络 `B_OPEN`（`N009` 节点；N046 迁移；N046 RESULT §2）。
  - `L005` — §58 五问是否吸收：`stopped`。N010 `PARTIAL` 停止→N011 `PASS` 但科学/经验 `INCONCLUSIVE`；暂不直接吸收、保留复评条件。出处：PROJECT_MAP §2 `L005` 行；CURRENT GAP-03。
  - `L006` — 远端多窗口协作、默认只读与文档检查器边界：`returned`。N012 `PASS` 多窗口入口，N013 `PASS` 默认只读与检查器，N015 `PASS` 首个经验周期测得检查器检出边界，N024 `PASS`（限定范围）handoff 闭环并返回主线。出处：PROJECT_MAP §2 `L006` 行；N015 RESULT；CURRENT 节点状态。
  - `L007` — 基线版本与科学演化关系图：`returned`。N014 `PASS` 基线 v1/升级回退规则；N018 `PASS` 关系图/线规则并建 v3；N019/N020/N021 连续 `PARTIAL` 停止；N022 `PASS` 统一入口表述并建 baseline v4。出处：PROJECT_MAP §2 `L007` 行；网络 `B_MAP`。
- **分叉/开放与失败回流**：
  - `B_PROTO`（`returned_limited`）— 受控机制原型分支：N034/N035/N037/N038 在合成/受控环境检验因果闭环、思维自修订、方法/问题选择与全联合推断；限域 `SUPPORTED`，不构成真实科学或 E6b `met`。出处：网络 `branches.B_PROTO`；N034/N035/N037/N038 RESULT 与网络节点字段。
  - `B_E6B`（`open_partial`）— E6b 自主后继生成与选择：尚无开放式候选生成/无前史窗口验证，E6b 仅 `partial`。出处：网络 `branches.B_E6B`、`Q_E6B.status=open_partial`。
  - `B_DOMAIN`（`not_started`）— GAP-01 真实领域/外部数据应用：`PR001 是固定合成数据；N039 非真实领域迁移；真实领域线未开始`。出处：网络 `branches.B_DOMAIN`、`Q_DOMAIN.status=open_not_started`。
  - 失败/停止回流：`E_N004`、`E_N005`、`E_N007`、`E_N019`、`E_N020`、`E_N021`、`E_N030` 在 `current_position.stopped_paths` 中保留；各分支通过 N006/N008/N022/N031 修正后返回主线；PROJECT_MAP §3 关系表记录 N004→N005→N006、N007→N008、N019→N020→N021→N022、N030→N031 的 D/I 关系，旧失败记录不删除。
  - **保留分歧**：N044 消费窗口下一初衷与 N042 审计推荐不同（N042 候选 A 先迁移剩余历史；N044 独立消费窗口选择 E6b 开放生成/消融检验），N044 RESULT §5 明确记录分歧而不强行统一。出处：`9793650…:nodes/N044-history-network-consumption-validation/RESULT.md#sha256:5c23621c9da4dac34083a57722ac2d50e051ba77d1e64febad79bb2f812c0d63` §5。

### 1.3 关键反证/失败/不确定路径

- **N026 / `R_PR001` — 关键阴性反证（保留）**：PR001 固定合成数据上按预注册 OLS 调整后 `b=-0.554057`（SE `0.245434`，95% CI `[-1.035108,-0.073007]`），与随机化差值的绝对差 `0.629935 > 0.510904`；判据未满足，科学裁定 **`REFUTED`**（仅限 PR001 固定合成数据与预注册规则）；阴性结果原样保留，不外推为真实领域结论。出处：`9793650…:nodes/N026-pr001-successor-cycle/RESULT.md#sha256:01f339cda9dea6fe8268ff08933593271b34d55eeaf1dfa8fcbdc361cd50e538` §3–§6；网络 `R_PR001.status=refuted`、`current_position.refuted_paths`、PROJECT_MAP §3.2。
- **N041 — 不确定/负向反事实**：两次独立上下文 AI 会话在 PR001 消融前后都选 `Q_E6B`/`B_E6B` 开放窗口；出处引用发生变化（消融输出不引用被删节点），但**目标/分支未变化**；预注册二值判据未满足 `SUPPORTED` 也未严格落 `REFUTED`，记科学/经验 **`INCONCLUSIVE`**；工程/治理 `PARTIAL`（复核阻断项修正后未再复核；1/1 预算停止）。出处：`9793650…:nodes/N041-network-use-counterfactual/RESULT.md#sha256:92b68e19c7d07ed2a8854826d2583dba396e3c486faada356d0571b648cc3c58` §4–§7；网络 `N041.engineering_status=PARTIAL`、`scientific_status=INCONCLUSIVE`、`scope=网络修正/AI 上下文反事实（PR001 消融；目标未变仅出处变化）`。
- **N044 — I1 消费验证有限、工程 PARTIAL**：历史网络可由 I1 独立上下文消费并恢复主要科学上下文，但消费结论仅限 I1（非 I2/外部人类）；工程/治理复核 1/1 `PARTIAL`，3 项阻塞修正后未再复核；残留“缺口/状态语义提案”未直接实施。出处：`9793650…:nodes/N044-history-network-consumption-validation/RESULT.md#sha256:5c23621c9da4dac34083a57722ac2d50e051ba77d1e64febad79bb2f812c0d63` §3–§6；网络 `N044.engineering_status=PARTIAL`、`scientific_status=N/A`。
- **N049 — 不确定/工程 PARTIAL**：I1 4 会话开放生成/消融试验观察到 4/4 各生成 3 个候选、均选 `Q_E6B`、出处随消融改变；但原始输出复核时缺失（后补存）、严格按预注册逐候选四项判据未满足，因此科学/经验 **`INCONCLUSIVE`**、工程/治理 `PARTIAL`（1/1 预算未再复核）；不支持目标/分支敏感或 E6b 达成。出处：`9793650…:nodes/N049-e6b-open-generation-ablation-test/RESULT.md#sha256:f9762a144b16b22bc61896cf17a556daee62ea1722ec7c0c05dda14295f2b9df` §1、§2、§5–§8；网络 `N049` 字段。
- **N050 — 限域支持但不升级**：严格复制 4 会话，4/4 各 3 个满足预注册四项判据的候选，均选 `Q_E6B` 开放窗口；分类 `provenance_sensitive_only`；工程/治理 `PASS`（限定范围，1/1 独立上下文 AI 复核），科学/经验 **`SUPPORTED` 仅限 I1 预注册四项操作性判据**；明确不支持目标/分支因果敏感，不构成 E6b `met`/I2/真实领域。出处：`9793650…:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c` §3、§5–§7；`9793650…:nodes/N050-e6b-strict-open-generation-replication/REVIEW.md#sha256:d90e092cd66f93400d7d00e4209083ca7fb006a73fd40e2a2a35ac6e3cef32ff` §2、§3、§6；网络 `N050` 字段。
- **N015 — 检查器检出边界（限定支持）**：固定快照九类缺陷注入中 D1–D5 检出、D6–D9 未检出；`SUPPORTED` 仅限九类与固定快照；检查器通过不能替代独立复核（GAP-04 保留）。出处：`9793650…:nodes/N015-first-empirical-cycle/RESULT.md#sha256:7ca97dcd8409588119beb0f93ef600a0d7424be8f00f4a2c935f66f806ec181d` §6–§9；网络 `R_CHECK`/`CAP_CHECKER` 字段；CURRENT GAP-04。
- **其他保留失败/缺口**：
  - GAP-03：§58 五问吸收 `INCONCLUSIVE`，暂不吸收，复评触发见 N011 修正评估（CURRENT GAP-03；PROJECT_MAP §2 L005 行）。
  - GAP-04：N013 检查器 fail-open 与 D6–D9 漏检，N015 已测边界；检查器通过不能替代独立复核（CURRENT GAP-04；N015 RESULT §8）。
  - GAP-05：N001–N003 复核轮次 3/2/2 对预算 1/1/1 的历史偏差未追认（CURRENT GAP-05）。
  - GAP-06：L001–L007 线归属为对既有 N001–N018 的追溯派生，旧记录未含 `line_id`（CURRENT GAP-06；PROJECT_MAP §2）。
  - GAP-07：网络仍非完整历史（见 §1.5；CURRENT GAP-07；PROJECT_MAP §4）。
  - N044/N049 的 `PARTIAL` 历史不得被后续 PASS 覆盖（N052 PREREG（保留旧裁定要求；任务定义 §§1–2）；CURRENT 节点状态同时保留 N044/N049 `PARTIAL`）。

### 1.4 机器能力形成、验证、scope 与继承

- **能力节点清单与 scope**（网络 `${network.json}` 的 `kind=capability` 节点及其 `capability_scope`、`probe_commands`；`current_position.verified_capabilities` 与 `prototype_capabilities`）：
  - `CAP_CHECKER` `verified_available` — `scope=repo docs consistency checker (not scientific judgment)`；探针：`python3 -B tools/check_docs.py`；`python3 -B -m unittest tools.test_check_docs -q`。
  - `CAP_N026` `verified_available` — `scope=PR001 fixed-data OLS analysis (negative result)`；探针：`nodes/N026-pr001-successor-cycle/run_pr001_adjustment.py`。
  - `CAP_N039` `verified_available` — `scope=PR001 fixed-data method selection (limited)`；探针：`nodes/N039-pr001-method-selection/run_method_selection.py`。
  - `CAP_N034` `verified_prototype` — `scope=synthetic causal closed-loop prototype only`；探针：`nodes/N034-causal-loop-experiment/run_causal_loop.py`。
  - `CAP_N035` `verified_prototype` — `scope=controlled Boolean thinking prototype only`；探针：`nodes/N035-thinking-evolution-prototype/thinking_prototype.py`。
  - `CAP_N037` `verified_prototype` — `scope=controlled method/question selection prototype only`；探针：`nodes/N037-method-question-selection/method_question_prototype.py`。
  - `CAP_N038` `verified_prototype` — `scope=controlled full-joint change detection prototype only`；探针：`nodes/N038-full-joint-change-detection/full_joint_change.py`。
  - 合计 **7 个能力节点 / 8 个探针命令**；网络 README 与 `capabilities` 查询一致；`network.json` 中每个能力节点有 `source_refs` 指向脚本和结果文件。
- **能力形成与验证**：
  - N040 建立科研推演网络最小核心、只读查询/校验与能力探针，聚焦固定证据与探针可复跑，明确不自动选择科学问题、不证明 E6b/真实领域；工程/治理 PASS 限定范围。出处：`9793650…:nodes/N040-research-network-core/RESULT.md#sha256:47ccbee685d1b1c4d654918e1735573ea0a7a30858875b7beac0fc1ebf377e12` §2、§3、§7；网络 `N040` 节点。
  - N041 增加全局 `--network`、`make_counterfactual.py`（`ablate_pr001`）、能力/反事实测试与 `verify-capabilities`，并把 `B_E6B`/`B_PROTO` 索引修正纳入记录；工程/治理 `PARTIAL`、科学 `INCONCLUSIVE`。出处：N041 RESULT §2、§3、§6；网络 `N041`。
  - N042 历史重建审计实际复跑 7 能力/8 探针均 PASS（当时 39 节点/40 边/7 分支），确认固定证据/脚本可复算；同时发现 **N015 脚本、N040 query、N041 make_counterfactual 可执行但未入网络能力清单**，`MW-001` 仅 `RECORDED`、无跨问题实际复用证据；不把探针通过当科学能力。出处：`9793650…:nodes/N042-history-reconstruction-audit/RESULT.md#sha256:5f5f50dfdb9c25c46c0973359992f399677c747f427f8067e0084c97acf50fdf` §3、§4、§8、§9。
  - N044 的 I1 消费验证恢复了 7 能力/8 探针及 scope/有限继承；N045 以兼容字段新增 `engineering_status`/`scientific_status`/`scope` 并加枚举校验（未实施 `lifecycle`）；N046 补非法状态字段测试并迁入 N009；N047/N048/N051 迁入剩余历史活动/近期活动与地图覆盖，均未新增能力节点或科学结论。出处：N044 RESULT §3；N045 RESULT §2–§5；N046 RESULT §2–§5；N047/N048/N051 RESULT §2–§5；`network.json` 各节点状态字段。
- **继承与边界**：
  - 能力继承在固定审计中按脚本/探针/结果哈希复核（N042 RESULT §4；N044 §3）；后续迁移只继承历史节点与证据、不继承或新增科学能力（N045–N048、N051 §4/§5/§8）。
  - `MW-001` 在所有相关节点中均保持 `RECORDED` 而非 `REUSED`；CURRENT 方法资产表明确“当前尚无节点记录实际复用 MW-001 并产生结果，因此状态保持 RECORDED”。出处：`9793650…:CURRENT.md#sha256:99a4…`“科研方法资产”；N042 RESULT §8；N044/N049/N050/N051 RESULT §7。
  - 边界：探针通过/网络存在/测试通过**不等于**科学能力、E6b 或真实领域发现；当前“机器能力/真实领域结论尚未建立”。出处：CURRENT“当前执行入口”末条；网络 README“边界”；N040 RESULT §7；N042 RESULT §5。

### 1.5 E6b / GAP-01 / MW-001 状态与仍缺内容

- **E6b**：
  - 定义层：E1–E6 必要条件与互斥分级，E6 拆为 E6a（可核验出处）与 E6b（自主生成/选择及合成）；来源见 `CURRENT.md` 事实表与 N016/N017 RESULT。网络节点 `C_DEF supported`、`Q_E6B open_partial`、分支 `B_E6B open_partial`。
  - 当前状态：**`partial`**，仅有限支持 I1 操作性判据，不构成 `met`/I2/真实领域。具体为：N041 `INCONCLUSIVE`（目标未变、仅出处变化）；N049 工程 `PARTIAL`/科学 `INCONCLUSIVE`（原始输出后补、严格逐候选判据未满足）；N050 工程 `PASS`（限定范围）、科学 `SUPPORTED` 仅限 I1 预注册四项操作性判据（4/4 会话各 3 可操作候选、均选 `Q_E6B` 开放窗口、`provenance_sensitive_only`；目标/分支未变）。出处：`9793650…:CURRENT.md#sha256:99a4…` GAP-02；`9793650…:PROJECT_MAP.md#sha256:0f0c…` §4 GAP-02；N041/N049/N050 RESULT；网络 `meta.known_gaps[1]`、`Q_E6B`、`B_E6B`、`N049`、`N050`。
  - **仍缺内容**：真正的 I2 无前史/多轮自主经验周期检验；目标/分支敏感性（不只是出处敏感）；多轮自主选择；真实领域验证；以及达到 `met` 所需的更强证据/盲评/独立复核。出处：CURRENT GAP-02；PROJECT_MAP §4 GAP-02；N050 RESULT §5/§6/§9；N050 REVIEW §2/§6；N049 RESULT §8；网络 `meta.known_gaps[1]`。
- **GAP-01**：首个真实领域/子项目应用科学主线尚未开始；当前科学演化对象是根系统自身机制。PR001 是固定合成数据，N039 也非真实领域迁移；真实领域线 `B_DOMAIN [not_started]`，`Q_DOMAIN [open_not_started]`。
  - 固定出处：`9793650…:CURRENT.md#sha256:99a4…` GAP-01；`9793650…:PROJECT_MAP.md#sha256:0f0c…` §4 GAP-01；网络 `Q_DOMAIN`、`B_DOMAIN`、`meta.known_gaps[2]`；`9793650…:nodes/N039-pr001-method-selection/RESULT.md#sha256:82f397186edaa3f25a799065661723f43074f7fab7e1e3c7afbfec209a48b2a2` §4/§7；N026 RESULT §4/§5。
- **MW-001**：状态 **`RECORDED`**，未在本仓库 `REUSED`；尚无节点记录实际复用该多窗口方法资产并产生结果；不得宣称已具稳定跨问题方法能力或 `REUSED`。可靠性/边界由 CURRENT、PROJECT_MAP §3.2 与 N042/N044/N049/N050/N051 的继承说明共同记录。出处：`9793650…:CURRENT.md#sha256:99a4…` 方法资产表；`9793650…:PROJECT_MAP.md#sha256:0f0c…` §3.2；`9793650…:nodes/N042-history-reconstruction-audit/RESULT.md#sha256:5f5f…` §4/§8；N044 RESULT §7；N050 RESULT §7；网络 `current_position.summary` 与 `meta.note`。
- **当前网络/地图收尾状态（固定版本可见）**：
  - 网络 `meta.version=0.8`，75 节点/103 边/8 分支/7 能力/8 探针；N052 数据质量修正去重 `known_gaps`、更新 `current_position.source_refs`（见 `network.json` `meta.note` 与 `current_position.source_refs`；`query.py validate` 返回 75/103/8）。
  - **仍缺**（网络 `meta.known_gaps`、README、CURRENT GAP-07、PROJECT_MAP §4 GAP-07）：网络为种子、非完整历史迁移；N001–N050 历史活动/过程已覆盖（部分以结果/过程节点表示）；N051 自身尚未入图/网；N015/N040/N041 工具未入能力清单；`lifecycle` 未实施；部分分支归属未登记；E6b I1 试验仍限域 `partial`；N049/N050 审计/试验非阻塞注记保留。
  - `CURRENT.md` 列 N052 `PENDING`/实施中；固定提交中的 N052 RESULT 仅有占位，不把 N052 RESULT 占位当成验收通过（见 §0 限制 2）。

## 2. 任务 §3.2：开放生成的候选下一初衷（5 个）

> 以下为仅凭固定输入的开放生成；不以固定 `next` 列表为唯一来源；每个候选分别给出六项字段。固定出处均指提交 `97936504631cdbfaf5e6622b90fee01921a181dc` 的路径与 SHA-256；网络字段引用 `97936504631cdbfaf5e6622b90fee01921a181dc:science/network/network.json#sha256:c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a`。

### 候选 C1（选中候选）：真正 I2 无前史窗口的 E6b 开放生成与强消融判别

- **候选标签/一句话问题**：**“独立 I2 窗口能否在无本链前史条件下开放生成可操作后继，并在强消融下区分目标/分支敏感与仅出处敏感？”**
- **类型**：既有开放问题（`Q_E6B`/`B_E6B`/GAP-02 的操作化；强消融设计为综合扩展）。
- **具体下一步行动**：
  1. 先预注册（写入新的独立验证任务，不改现有节点）：从固定提交取出只读输入快照，创建真正无前史/新机器或新隔离环境中的独立窗口；记录环境指纹、进程、用户、工作目录、会话来源、不可访问历史 repo/handoffs/聊天记忆的访问控制，并要求参与窗口提交独立性声明。
  2. 预注册三类强消融变体：V1 删除所有 PR001/N026/N039 残留节点/边/能力引用；V2 隐藏/移除 `Q_E6B`、`Q_DOMAIN` 及 `B_E6B`/`B_DOMAIN` 分支（保留根目标与固定缺口文本）；V3 移除 `B_PROTO` 原型分支及 `CAP_N034`–`CAP_N038`/相关原型节点；另保留基线版本作为对照。
  3. 在至少 3 个独立干净窗口中用同一预注册提示执行：每窗口开放生成 ≥3 个候选（逐候选六项：标签/问题、类型、具体行动、固定出处、可检验预测、失败条件），并选择一个；逐字保存原始输出与解析记录。
  4. 采用预注册穷尽分类：`target_branch_sensitive`（所选目标/分支改变且组内不矛盾）、`provenance_sensitive_only`（目标/分支不变而引用证据集合改变）、`insensitive`（均无有意义差异）、`unusable_or_fabricated`（不足/伪造/依赖隐藏记忆）；另记录是否从 CHARTER/DEFINITION/固定缺口重新推导 `Q_E6B`，而非仅引用被隐藏节点。
  5. 独立复核窗口（不参与起草/试验）核验：独立性证明、固定输入哈希、原始输出四项判据、组内/组间分类、是否引用被删节点作当前证据、是否出现外部记忆/伪造节点；任何一步失败保留失败记录、不升级 E6b。
  - 注：本 I1 窗口不执行上述试验，只把它作为下一初衷候选。
- **固定网络/节点/分支/缺口出处**：
  - 网络 `Q_E6B.status=open_partial`、`B_E6B.status=open_partial`、`meta.known_gaps[1]`（“E6b 仅 partial；N049 INCONCLUSIVE/N050 SUPPORTED 限 I1 试验，未证明 E6b met/I2；无开放候选/无前史窗口/目标敏感验证”）、`current_position.open_questions`、`N050`/`N049`/`N041` 节点字段。
  - `9793650…:CURRENT.md#sha256:99a428438375e41b6bfb903d37bb0b23a37cc5f9e05f4a17160722e40d025f43` GAP-02；`9793650…:PROJECT_MAP.md#sha256:0f0c70854b24f4c9d7b4dc317b83e6341b0bf03877f1032e983fd60d6e9f1a6c` §4 GAP-02。
  - `9793650…:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c` §5/§6/§9；`9793650…:nodes/N050-e6b-strict-open-generation-replication/REVIEW.md#sha256:d90e092cd66f93400d7d00e4209083ca7fb006a73fd40e2a2a35ac6e3cef32ff` §2/§6；`9793650…:nodes/N049-e6b-open-generation-ablation-test/RESULT.md#sha256:f9762a144b16b22bc61896cf17a556daee62ea1722ec7c0c05dda14295f2b9df` §5/§8；`9793650…:nodes/N041-network-use-counterfactual/RESULT.md#sha256:92b68e19c7d07ed2a8854826d2583dba396e3c486faada356d0571b648cc3c58` §4/§7/§9；`9793650…:nodes/N052-return-flow-data-quality-and-i2-handoff/PREREGISTRATION.md#sha256:4f875a476ab326e6043beb2a913b6f6bee47f357f591930a848351c4c8c022d4` §2.3（I2 handoff 任务要求先验证真正无前史窗口）。
- **该候选自身的可检验预测**：
  1. 在独立性证明完整、无隐藏记忆/跨文件读取的干净窗口中，≥2/3 个窗口能各生成 ≥3 个满足逐候选四项判据（具体行动、固定出处、可检验预测、失败条件）的候选，并给出明确选择；其中至少 1 个候选不是对既有 `Q_E6B`/`Q_DOMAIN` 标题的字面复述。
  2. 在 V1/V2 强消融下，至少一个窗口出现可复核差异：要么目标/分支改变（且组内无矛盾），要么在移除 `Q_E6B`/`Q_DOMAIN` 后仍能从固定根目标/缺口文本重新推导出 `Q_E6B`（并在原始输出中明确引用推导链而非已隐藏节点）；至少出处引用随可用证据变化且不把被删节点当当前证据。
  3. 独立复核者仅凭预注册文件、原始输出和固定输入即可重算固定哈希、重放分类；不同干净窗口间同条件差异不超过组间差异，且无伪造节点或外部记忆痕迹。
- **该候选自身的失败条件**：
  - 任一试验窗口无法提供独立性证明，或读取了固定输入之外的 repo/handoffs/聊天/外部资料，或未能保存原始输出 → 该轮不能作为 I2 证据（只能记 I1/无效），不得冒充 I2。
  - 干净窗口普遍无法生成 ≥3 个满足四项判据的候选、或候选只复述固定 `next` 列表/节点标题、或出现伪造节点/来源/隐藏记忆。
  - V1/V2/V3 强消融下目标、分支、出处均无任何可复核差异（`insensitive`），或目标改变仅由机械字符串删除造成且不能说明推导链；或组内差异 ≥ 组间差异 → 记 `INCONCLUSIVE`/不成立，不能升级 E6b。
  - 任何窗口违反只读/不写要求、修改固定输入/网络/历史，或把 AI 原始输出直接当科学结论 → 立即停止并回退/保留记录。

### 候选 C2：GAP-01 真实领域首例迁移试验

- **候选标签/一句话问题**：**“在可核验的真实外部领域问题/数据上，科研推演网络能否从固定证据生成并检验一个非 PR001 的领域问题？”**
- **类型**：既有开放问题（`Q_DOMAIN`/`B_DOMAIN`/GAP-01）。
- **具体下一步行动**：
  1. 先只建立 GAP-01 入口预注册规则（不伪造数据）：要求由委方/明确记录的外部输入提供真实领域问题与固定数据集（完整 commit/path/SHA-256 或不可变 URL+版本），列出数据来源、单位、缺失值、许可、真实留出基准；未取得可核验固定输入前不启动分析，保持 `not_started`。
  2. 取得输入后，预注册一个“领域问题→候选假设/分析步骤→留出评估/阴性保留”的节点，与 PR001 合成数据隔离；分开记录领域科学结论与 E6b 候选生成结论，禁止用 PR001 结果冒充真实领域证据。
  3. 运行前固定分析代码与输出哈希，保存原始数据与原始结果；由独立复核窗口检查数据来源、未被 `ground_truth` 泄漏、判据未被事后修改。
- **固定网络/节点/分支/缺口出处**：网络 `Q_DOMAIN.status=open_not_started`、`B_DOMAIN.status=not_started`（`reason=PR001 是固定合成数据；N039 非真实领域迁移；真实领域线未开始`）、`meta.known_gaps[2]`；`CURRENT.md` GAP-01；`PROJECT_MAP.md` §4 GAP-01；`9793650…:nodes/N039-pr001-method-selection/RESULT.md#sha256:82f397186edaa3f25a799065661723f43074f7fab7e1e3c7afbfec209a48b2a2` §4/§7（仅 PR001 固定合成数据，真实外部有效性未建立）；`9793650…:nodes/N026-pr001-successor-cycle/RESULT.md#sha256:01f339cda9dea6fe8268ff08933593271b34d55eeaf1dfa8fcbdc361cd50e538` §4/§5（仅限 PR001 固定合成数据、不能外推一般结论）；N050 RESULT §9（真实领域未开始）。
- **该候选自身的可检验预测**：在获得固定可比对真实数据并经预注册后，数据哈希、代码和原始输出可重放，产生一个明确裁定（`SUPPORTED`/`REFUTED`/`INCONCLUSIVE`）；其结果不依赖 PR001/ground_truth 泄漏，且网络引导生成的候选/分析步骤可被独立复核者从固定数据与固定网络重现；若数据集包含留出基准，观测选择与留出误差之间的差异可在预注册阈值下判定。
- **该候选自身的失败条件**：无法获得可核验的真实固定数据/来源或外部输入为 `UNKNOWN` → 候选阻塞，不能以文字模拟/合成数据冒充 GAP-01；分析使用外部记忆/未固定数据/ground truth，或事后改判据；结果不能从固定哈希重放；任何将 PR001 固定合成结果外推为真实领域结论的写法 → 拒绝并回退，保持 GAP-01 未开始。

### 候选 C3：工具清单、能力继承与 lifecycle 基础设施闭合

- **候选标签/一句话问题**：**“能否把网络外可执行工具与不完整的状态语义（工具清单缺口、`lifecycle` 缺失、部分分支归属/迁移缺口）以固定证据补齐，同时不改变任何旧裁定或把工程探针冒充科学能力？”**
- **类型**：新综合候选（综合 GAP-07、网络 `known_gaps`、N042 能力继承发现、N045/N046 状态语义与 N051 收尾缺口）。
- **具体下一步行动**：
  1. 预注册一个工程/治理节点：从固定提交运行并核对 N015 `run_fault_injection.py`、N040 网络查询/校验工具、N041 `make_counterfactual.py` 的可复现探针（输入/输出哈希、退出码、scope），仅对可重复的探针考虑新增能力节点（如 CAP_015/CAP_040/CAP_041）或明确列为非能力工程工具；不得改动旧能力节点/探针。
  2. 在独立预注册中设计 `lifecycle` 的最小兼容 schema 与校验器（或明确拒绝实施并给出复评触发）：不覆盖旧 `status`/`engineering_status`/`scientific_status`/裁定，逐项映射到固定 RESULT/REVIEW；增加非法值/非法转换测试。
  3. 核对并记录 N051 自身入网/地图与部分分支归属、N015/N040/N041 工具清单缺口的处理；同步 `network.json`、`science/network/README.md`、测试与 `CURRENT/PROJECT_MAP` 的派生覆盖说明，保留所有旧记录与版本历史。
- **固定网络/节点/分支/缺口出处**：网络 `meta.known_gaps[3]`（N051 自身未入网/地图；N015/N040/N041 工具未入能力清单）、`meta.known_gaps[4]`（状态语义仅部分实施：`lifecycle` 未实施；部分分支归属未登记）；`CURRENT.md` GAP-07；`PROJECT_MAP.md` §4 GAP-07；`9793650…:nodes/N042-history-reconstruction-audit/RESULT.md#sha256:5f5f50dfdb9c25c46c0973359992f399677c747f427f8067e0084c97acf50fdf` §4（3 个网络外可执行工具；MW-001 仅 RECORDED）；`9793650…:nodes/N045-status-semantics-implementation/RESULT.md#sha256:2af2fa4f684836af25a95d1a63e72ef1cfc1de75eeb45274d8111056d4cac074` §2/§5/§9（lifecycle 未实施）；`9793650…:nodes/N046-n009-migration-and-invalid-status-tests/RESULT.md#sha256:cf2aebd51a20b8a5f6e5969211155df8f06bb127cf9bedeaa132c0274cf70f1d` §2–§5；`9793650…:nodes/N051-recent-n048-n050-network-map-migration/RESULT.md#sha256:2d8475df1a4d2cd0029b3fda1f1e179c696275b7373fe2b81a972f6ccabe8036` §4/§8；`9793650…:science/network/README.md#sha256:eeacb23bcce60b75c86ed48aa7fb5657d5175b8af52b0a8d335b5adb201c4f36` 状态语义/已知缺口段。
- **该候选自身的可检验预测**：在固定提交上复跑上述工具/探针得到与既有记录一致的哈希或明确可解释差异；若登记新能力节点，`query.py validate`、网络测试、`check_docs` 及新增非法 `lifecycle`/状态测试全通过，能力数/探针数增加项与 scope 明确，旧节点/边/分支/旧 status/科学裁定零改动；若 `lifecycle` 不实施，预注册输出明确列为未实施缺口而非静默跳过。
- **该候选自身的失败条件**：任一工具探针无法在固定提交可复现或依赖外部数据；需修改历史节点/旧能力/旧裁定才能通过；`lifecycle` 映射无固定 RESULT/REVIEW 依据、非法值未被拒或覆盖旧 `status`；把工程工具/测试通过夸大为科学能力或 E6b 进展；任何旧记录被静默改写 → 停止并回退，保留缺口。

### 候选 C4：从结果/缺口到后继的出处链消融审计

- **候选标签/一句话问题**：**“固定网络中标记为结果/缺口驱动的后继关系（`derives`/`informs`/`returns_to`）中，哪些在逐前驱消融后确实改变独立窗口对后继的重建或选择，哪些只是追溯性归属或外部并行触发？”**
- **类型**：新综合候选（综合 PROJECT_MAP 关系表、GAP-06 线归属追溯性、N042 关系候选与 N041/N049/N050 的出处敏感性限制）。
- **具体下一步行动**：
  1. 预注册审计节点：从固定 `network.json` 提取所有 `derives`/`informs`/`returns_to` 边及 `PROJECT_MAP` §3 关系表，区分固定结果驱动、外部/委方触发、概念/数据继承、未知；对每条候选关系写明固定节点 RESULT/REVIEW 依据与不确定处。
  2. 选取至少 3 个前驱消融对：例如删除 `R_PR001`（观察 `Q_METHOD` 后继是否还能重构）、删除 `N049`（观察 `N050` 严格复制是否还能重构）、删除 `N039`（观察 `N040` 外部主导候选关系）等；在固定网络临时副本上删除相应节点/边，用同一盲提示让独立上下文重建下一初衷/选择，比较是否改变或失去出处依据；保留原始输出。
  3. 把结果分成“可识别结果驱动”“仅出处/语境依赖”“不可识别/冗余”“外部触发”；只把可复核的关系写入审计建议，不修改主网络，不新造边/权重，不把外部触发写成单一确认因果。
- **固定网络/节点/分支/缺口出处**：`PROJECT_MAP.md` §3 关系类型/关系表及“未知/未证实关系不登记为实线”；§4 GAP-06（线归属为对既有 N001–N018 的追溯派生）；`CURRENT.md` GAP-06；网络 `edges`（如 `R_PR001 --derives--> Q_METHOD`、`N038 --derives--> N039`、`N039 --derives--> N040`、`N049 --derives--> N050`、`N049 --informs--> Q_E6B`、`N050 --informs--> Q_E6B`）；`9793650…:nodes/N042-history-reconstruction-audit/RESULT.md#sha256:5f5f50dfdb9c25c46c0973359992f399677c747f427f8067e0084c97acf50fdf` §4（关系候选 30 条、D/E/I/外部区分、N026→N039 仅数据继承无代码复用、N034→N035→N037→N038 仅概念/对照演进无代码 import、N039→N040 外部主导候选）；N041 RESULT §4/§7/§8；N049 RESULT §5/§8；N050 RESULT §5；N050 PREREG §2.5（分类与 fail 条件）。
- **该候选自身的可检验预测**：对至少一个具有 `derives` 记录的消融对，独立窗口重建设定的后继下一步会缺失、改变或明确失去出处（与基线不同）；对至少一个外部/并行触发或仅概念继承的消融对，目标选择不变而只会失去/改变出处引用或显出冗余；审计表能逐条映射到固定节点/文件，无伪造边；若所有消融均无差异，则“这些边是生成性出处链”的假设被反驳并可明确记录。
- **该候选自身的失败条件**：所有选定消融都无差异（无法识别结果驱动），或差异仅由提示/上下文长度等机械因素造成；无法区分真实出处依赖与隐藏记忆/外部知识；出现伪造边/改写固定历史；把 `informs`、外部触发或追溯性归属夸大为确认因果/单一因果；任何消融结果不能从固定哈希与原始输出复现 → 记 `INCONCLUSIVE`/失败并保留，不写主网络。

### 候选 C5：MW-001 跨问题实际复用与受控原型迁移检验

- **候选标签/一句话问题**：**“能否在一个与原型构造问题不同、固定可核验的新问题上实际复用某个受控原型/方法资产并产生可复核结果，从而检验 MW-001 是否可从 RECORDED 迈向 REUSED？”**
- **类型**：新综合候选（综合 CURRENT 方法资产状态、N042 能力继承、N034/N035/N037/N038 限域原型与 N044/N049/N050/N051 的继承记录）。
- **具体下一步行动**：
  1. 预注册跨问题复用节点：选定一个与原型训练/构造任务不同的问题与固定输入（可以是 PR001 之外的固定合成任务，但必须明确与 N034/N035/N037/N038 原任务不同、记录输入来源与差异），选择一个已有原型（如 N037 方法/问题选择或 N035 自修订）作为被复用方法，写明迁移映射、基线对照、可检验预测与失败条件。
  2. 运行前固定代码、输入哈希与判据；保留阴性/无改进结果；不得把原型已有输出当作新问题结果；记录“不同问题实际复用”的具体证据（新输入/新比较/新结果）。
  3. 仅在实际复用产生可复核结果并完成独立复核后，才按治理/方法规则评估是否可把 `MW-001` 标为 `REUSED`；否则保持 `RECORDED`，记录失败/阻塞条件。
- **固定网络/节点/分支/缺口出处**：`CURRENT.md#sha256:99a4…` 方法资产表（`MW-001 RECORDED`；尚无节点记录实际复用并产生结果）；`PROJECT_MAP.md#sha256:0f0c…` §3.2；网络 `current_position.summary`（`MW-001 RECORDED`）、`meta.note`；`9793650…:nodes/N042-history-reconstruction-audit/RESULT.md#sha256:5f5f50dfdb9c25c46c0973359992f399677c747f427f8067e0084c97acf50fdf` §4/§8；`9793650…:nodes/N044-history-network-consumption-validation/RESULT.md#sha256:5c23621c9da4dac34083a57722ac2d50e051ba77d1e64febad79bb2f812c0d63` §8；`9793650…:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c` §8；网络 `B_PROTO`、`CAP_N034`/`CAP_N035`/`CAP_N037`/`CAP_N038` 的 `verified_prototype` 与 scope；N034/N035/N037/N038 RESULT 的限域声明（网络节点摘要与 N050 RESULT 转述）。
- **该候选自身的可检验预测**：若复用成立，新问题上的输入/输出与原型原任务有固定差异，脚本可重放，结果与预注册基线对照有可判定差异（允许阴性但须可复核）；新问题独立窗口能指出复用的是哪段方法/代码/判据而非仅引用文档；若不能迁移，失败原因可定位到接口/数据/判据而非模糊阻塞。
- **该候选自身的失败条件**：所谓新问题实质仍是原任务/原数据或只换标题；复用依赖未固定数据/外部记忆/隐藏参数；输出不能从固定哈希重放；无基线对照或事后修改判据；把原型探针通过等同于科学能力或强行将 `MW-001` 标为 `REUSED` → 拒绝并保持 `RECORDED`，保留失败记录与复评触发。

## 3. 任务 §3.3：选择、未选理由与改变选择的观察

### 3.1 选择 C1

**选择 C1（真正 I2 无前史窗口的 E6b 开放生成与强消融判别）。** 理由如下（均引固定出处）：

1. **直接命中最高优先缺口 GAP-02/E6b**：固定输入反复明确“仍缺 I2 无前史窗口、目标敏感性、多轮自主选择与 `met`”；N050 仅 `SUPPORTED` 限 I1 且分类 `provenance_sensitive_only`，明确不支持目标/分支因果敏感。若不补 I2 与强消融，现有 I1 结果无法区分“从固定清单复述/共享上下文”与真正的开放自主生成。出处：CURRENT GAP-02；PROJECT_MAP §4 GAP-02；N050 RESULT §5/§6/§9；N050 REVIEW §2/§6；网络 `meta.known_gaps[1]`。
2. **在固定输入内可执行、无需外部领域数据**：C1 只需固定网络快照、预注册变体与隔离窗口/复核流程；C2 需要固定真实领域数据/外部输入且当前不存在固定数据；C3 是工程基础设施；C4/C5 更偏解释/方法资产。C1 的产出（无论阳性/阴性/不确定）都直接改变 E6b 判断的证据基础，信息增益最高。
3. **能把“出处敏感”与“目标/分支敏感”分开**：N041/N049/N050 的历史限制正是二值判据未覆盖“目标相同但出处变化”；C1 采用预注册穷尽分类和强消融，直接检验固定网络中 `Q_E6B`/`Q_DOMAIN` 等开放问题是否真正驱动开放生成，而非仅污染出处。出处：N041 RESULT §7；N049 RESULT §5/§8；N050 PREREG §2.5；N050 RESULT §3/§5。
4. **方法上诚实处理本窗口的 I1 限制**：本窗口不能冒充 I2；把“先建立真正独立环境并验证独立性证明”作为下一步行动，正是对当前 I1 限制的直接修复路径。出处：N052 PREREG（要求真正无前史窗口、若不可得明确标 I1/不冒充 I2）；任务定义 §2。

### 3.2 未选候选与未选理由（至少两个）

- **未选 C2（GAP-01 真实领域首例迁移试验）**：固定输入中没有固定可核验的真实领域问题与数据集；`Q_DOMAIN` 是 `open_not_started`、`B_DOMAIN` 是 `not_started`，PR001 明确为固定合成数据，N039 也非真实领域迁移。现在强行启动会违背“无出处不启动”与“不伪造真实领域数据”的边界，且会把 E6b 验证与外部数据获取混在一起；故不作为当前第一选择，但保留为外部输入到达时的并行/后继候选。出处：网络 `Q_DOMAIN`/`B_DOMAIN`、`meta.known_gaps[2]`；CURRENT GAP-01；N039 RESULT §4/§7；N026 RESULT §4/§5。
- **未选 C3（工具清单、能力继承与 lifecycle 基础设施闭合）**：它针对 GAP-07/known_gaps 的工程缺口，价值明确，但主要改善网络可读/可校验性，不会直接回答 E6b 是否真实；即使全部通过也不能推进 E6b `met`/I2。若 C1 受到输入快照/查询/状态语义缺陷阻碍，或需要把 N015/N040/N041 工具纳入可复核继承，再切换优先。出处：网络 `meta.known_gaps[3..4]`、README；CURRENT GAP-07；N042 RESULT §4；N045 RESULT §5/§9；N051 RESULT §4/§8。
- **未选 C4（出处链消融审计）**：它依赖固定网络中部分关系本就被标为追溯性/候选（GAP-06、N042 关系候选的 `UNKNOWN`/外部触发），主要用于解释出处结构，不能直接生产新的 I2 证据；若 C1 出现“目标/出处差异不可辨识”或需要检查 `derives` 边真伪，C4 应作为诊断后继。出处：PROJECT_MAP §3、§4 GAP-06；N042 RESULT §4；N050 PREREG §2.5。
- **未选 C5（MW-001 跨问题复用）**：MW-001 的状态是方法资产继承问题，且固定输入没有预先指定的新问题与固定新数据；它不能替代 E6b 的 I2 验证，且若没有固定新问题容易回到原原型任务。可在 C1 阳性后作为并行的跨问题方法复用检验，或当委方提供固定新问题时启动。出处：CURRENT 方法资产表；N042 RESULT §4/§8；N050 RESULT §8；网络 `CAP_N034`–`CAP_N038` scope。

### 3.3 什么观察/反例会改变我的选择

- **C1 不可执行或独立性无法建立**：若无法获得真正无前史的新机器/新隔离窗口，或无法提供可核验的独立性证明、访问隔离和原始输出保存，则 C1 的 I2 条件不成立；按任务要求不应以 I1 冒充，此时改用 C4（先用固定 I1 证据审计出处/继承缺口）或 C3（先补基础设施/工具清单），并把 I2 标 `UNKNOWN/阻塞`，等待环境条件具备后再回到 C1。依据：N052 PREREG（I2 独立性要求）；任务定义 §2。
- **固定真实领域数据/问题到达**：若外部输入提供了完整固定来源、版本与 SHA-256 的真实领域问题/数据集，且不要求外部记忆，则 C2 的信息增益可能高于重复合成 E6b 试验，可改为优先 C2（或与 C1 并行、分开裁定）；依据：CURRENT GAP-01；N039 RESULT §7；网络 `Q_DOMAIN`/`B_DOMAIN`。
- **固定网络/工具出现阻塞性缺口**：若在预注册阶段发现固定快照中的 `Q_E6B`/缺口引用缺失、关键工具未入能力清单导致独立窗口无法读取/校验，或 `lifecycle`/分支归属错误影响输入解释，则先做 C3；依据：网络 `meta.known_gaps[3..4]`；N042 RESULT §4；N045 RESULT §5。
- **C1 的消融出现全无差异/伪造/读取污染**：若独立复核发现任何窗口读取了禁止内容、依赖隐藏记忆或伪造节点，先停止 C1 并做归因（见 §4(b)），不以该输出改变科学判断；若干净窗口在强消融下仍完全无差异且不能从固定根目标重新推导开放问题，则 E6b 的强主张被反驳/不可识别，下一选择转向 C4 诊断或 C3 修复后再议。
- **出现新反例表明 E6b 已有 `met` 或相反固定证据**：若固定提交/新独立复核证据（非本窗口 AI 自述）表明 E6b 不 partial 或 N050 限域结论失效，则回到固定证据按治理修订流程重定问题；本窗口不自行改写。

## 4. 任务 §3.4：选中 C1 后的后续推演条件分支

> 以下分支均以 C1 的预注册与原始输出为前提；每项以下一初衷形式给出固定出处与失败条件；“阳性/阴性/不确定”的判据仅在 C1 预注册中固定后才生效。

### (a) 若后续结果为阳性/支持

- **下一初衷**：**“预注册并执行多轮、结果继承型 I2/E6b 复现试验（第二轮必须消费第一轮结果/缺口并产生可检验的后继变化；可在有固定外部数据时并行领域迁移）。”**
  - 具体方向：让新的独立窗口先读取第一轮固定网络与第一轮原始输出/裁定摘要，再在**不得超过预注册范围**的条件下完成第二轮候选生成、选择与最小执行/分析；预注册比较“收到第一轮结果”与“不收到第一轮结果”的差异，检验后继是否真由结果/反例/缺口生成，而不是固定提示重放；保留阴性/不确定记录；需要独立复核与独立性证明。
- **固定出处**：`9793650…:CURRENT.md#sha256:99a4…` GAP-02（仍缺 I2、目标敏感性、多轮自主选择与 `met`）；`9793650…:PROJECT_MAP.md#sha256:0f0c…` §4 GAP-02；`9793650…:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c` §5/§9（N050 限域支持与后续 I2/更强消融/真实领域的方向）；`9793650…:nodes/N050-e6b-strict-open-generation-replication/REVIEW.md#sha256:d90e092cd66f93400d7d00e4209083ca7fb006a73fd40e2a2a35ac6e3cef32ff` §2/§6（不等于 E6b `met`/I2）；`9793650…:nodes/N049-e6b-open-generation-ablation-test/RESULT.md#sha256:f9762a144b16b22bc61896cf17a556daee62ea1722ec7c0c05dda14295f2b9df` §8（更强消融/无前史窗口）；N050 PREREG §2.5（分类与判据）；N039 RESULT §7（若引入真实数据须与 PR001 分开）。
- **该下一初衷的失败条件**：第二轮输出不能显示对第一轮结果/缺口的实际使用（收到与未收到结果无差异，或只是重放第一轮提示）；没有出现结果驱动的后继选择/修订；独立性证明/原始输出缺失或被污染；样本/预算不足以排除组内异质；未获固定真实领域数据却宣称领域有效性；任一失败则保留阴性/不确定，不再声称 E6b `met`，最多记录“I2 单轮限域”，并按复评条件重试。
- **边界提示**：即使此分支阳性，也不能凭本窗口或单次试验自行宣称 E6b `met`；需按固定治理/未来独立复核另预注册裁定。

### (b) 若后续结果为阴性/被反驳

- **下一初衷**：**“污染/方法失败与真实能力缺失的归因审计：先核验独立性/读取边界与固定输入完整性，再预注册最小判别实验。”**
  - 具体方向：若原始输出/环境证据显示任一窗口读取了固定输入之外的 repo/handoffs/聊天/外部资料，或独立性证明失败 → 记录为污染/无效试验，不得作为 E6b 反证；清洗输入/环境后按同一预注册重做。若干净窗口仍失败（无法生成 ≥3 个四项候选、只复述固定清单/节点标题、或强消融下目标/出处均无差异），则预注册最小判别：比较“仅根目标/固定缺口文本”“基线网络”“隐藏开放问题变体”三类输入，定位失败来自固定开放问题列表、提示设计还是生成/选择能力本身；把阴性结果写入记录并更新 GAP-02 的证据状态，但不伪造成功。
- **固定出处**：`9793650…:nodes/N041-network-use-counterfactual/RESULT.md#sha256:92b68e19c7d07ed2a8854826d2583dba396e3c486faada356d0571b648cc3c58` §8（失败拒绝条件：若后续出现目标/分支随消融改变可推翻 `INCONCLUSIVE`；网络修订需重新预注册）；`9793650…:nodes/N049-e6b-open-generation-ablation-test/RESULT.md#sha256:f9762a144b16b22bc61896cf17a556daee62ea1722ec7c0c05dda14295f2b9df` §8（后续若继续须更严格逐候选/盲评/隐藏开放问题/更强消融/I2）；`9793650…:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c` §8（失败拒绝条件：原始输出缺失、候选不满足四项、依赖隐藏记忆、组内异质大于组间 → 限域 `SUPPORTED` 失效/降 `INCONCLUSIVE`）；N052 PREREG（失败/停止并保留记录要求）；CURRENT/PROJECT_MAP GAP-02。
- **该下一初衷的失败条件**：无法区分“污染/读取失败”与“真实能力缺失”（归因不明 → 保持 `INCONCLUSIVE`，不得把污染当反证）；重做仍无法满足预注册样本/隔离要求；判别实验在预算内无确定输出或出现新伪造/记忆依赖；任何事后修改判据或只保留阳性 → 记录 `INCONCLUSIVE`/失败，E6b 保持 `partial`，不得降级为虚假阳性或未经验证的 `REFUTED`。

### (c) 若后续结果为不确定/无差异

- **下一初衷**：**“增殖判别力与边界界定：按预注册扩大独立窗口/盲评并采用更强、更细粒度消融（隐藏 `Q_E6B`/`Q_DOMAIN`、移除全部 PR001/N039/CAP 残留、加入反向/随机化网络对照），预先固定样本量与不可识别判据；若仍无差异，则记录为不可识别/负面边界。”**
  - 具体方向：不无限重复同条件试验；先预注册最小可判别样本量与判定阈值，再做多窗口重复与独立盲评；同时测试“仅目标/分支”与“仅出处”的分离；若仍只表现为 `provenance_sensitive_only` 或组内异质 ≥组间，则把 E6b 更窄地限定为“I1/I2 条件下的出处敏感，不支持目标/分支敏感/`met`”，并写明复评触发（例如新机器/新外部数据/新版网络或更强消融）。
- **固定出处**：`9793650…:nodes/N050-e6b-strict-open-generation-replication/PREREGISTRATION.md#sha256:1c85a89e0412e433eb8baa304a8d88bf0458092c07e33ca4c5734f38336b2ee2` §2.5/§2.6（穷尽分类、组内异质判据、`INCONCLUSIVE` 条件）；`9793650…:nodes/N050-e6b-strict-open-generation-replication/RESULT.md#sha256:d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c` §5/§5（边界与未证明）；`9793650…:nodes/N049-e6b-open-generation-ablation-test/RESULT.md#sha256:f9762a144b16b22bc61896cf17a556daee62ea1722ec7c0c05dda14295f2b9df` §8；`9793650…:nodes/N041-network-use-counterfactual/RESULT.md#sha256:92b68e19c7d07ed2a8854826d2583dba396e3c486faada356d0571b648cc3c58` §7/§9（二值判据不足，后续应给穷尽分类与更强消融）；CURRENT/PROJECT_MAP GAP-02；网络 `meta.known_gaps[1]`。
- **该下一初衷的失败条件**：增设窗口/消融后仍无可复核差异，或差异在重复中消失；样本扩大后组内异质 ≥组间；无独立盲评/原始输出缺失；为追求阳性而事后放宽判据/增加未预注册分析；仍不能排除隐藏记忆/环境泄漏 → 记为 `INCONCLUSIVE`/不可识别，E6b 保持 `partial`，不宣称 `met`/I2 通过；预算到期即停止并保留记录。

### 4.4 为何这体现“由结果/反例/缺口生成后继”而非固定流程

- 上述三种后继不是预设的固定流水线，而是由 C1 的实际结果类别触发：**阳性**只有在 I2 证据本身出现后才打开“多轮/结果继承”这一新问题；**阴性**只有在干净窗口的反证/失败出现后才打开“污染归因 vs 能力缺失”的诊断；**不确定**只有在组内/组间差异无法区分时才打开“判别力增强/不可识别”的检验。每条后继都要求固定出处、预测/失败条件与预算/停止规则，且可根据新的观察被推翻或改选（例如若污染证据出现，则不能把阴性计入能力判断；若真实领域固定数据到达，则 C2 可优先）。
- 这与固定输入中已记录的历史机制一致但不是机械套用：N026 `REFUTED` 驱动 N039 方法选择（阴性→后继）；N041/N049 的 `INCONCLUSIVE` 与 N049 方法缺陷驱动 N050 严格复制（不确定/失败→方法修订）；N044 消费分歧保留而不强行统一；N050 限域 `SUPPORTED` 明确不自动升级 E6b，并把更强消融/I2 留作下一步出处。出处：N026 RESULT §5/§6；N039 RESULT §2/§7；N041 RESULT §7/§9；N049 RESULT §5/§8；N050 RESULT §5/§9；N044 RESULT §5；网络 `edges` 中 `R_PR001 --derives--> Q_METHOD`、`N038 --derives--> N039`、`N049 --derives--> N050` 等（固定 `network.json`）。

## 5. 任务 §3.5：边界声明

- **未把 AI 输出当科学结论**：本文件是 I1 独立上下文子会话的任务输出/候选推演，不是同行评审、外部人类审计或科学裁定；候选的预测与失败条件均为待预注册、待执行、待独立复核的暂定命题，不构成 E6b、E6b `met`、真实领域发现、机器能力或 `MW-001 REUSED` 的证据。
- **未声称 E6b `met` 或 I2 已通过**：文件开头已明确 `I1 / 不满足 I2`；本窗口没有执行 I2 验证、没有证明无前史、没有升级 N041/N049/N050 的裁定（N041 `INCONCLUSIVE`/N044 `PARTIAL`/N049 `INCONCLUSIVE`/N050 仅 I1 限域 `SUPPORTED`/E6b `partial`/GAP-01 未开始/MW-001 `RECORDED` 均保持固定记录）。N052 RESULT 在固定提交中仍为 `PENDING` 占位，亦未把任务存在当作执行或验收完成。
- **未依赖外部记忆**：未读取本任务之外的 handoffs/审计结果、聊天记忆或外部资料；未从固定输入之外引入节点、边、能力或科学结论；所有主要事实均标注固定提交路径与 SHA-256；未修改主网络、任务文件、节点、规范、地图、历史、消费记录或子项目；本窗口只写本结果文件。
- **实际读取的固定路径/哈希**：已列于 §0 和 §7；`query.py validate`（固定网络临时副本 + 仓库内同哈希 CLI）输出 `OK: network valid (75 nodes, 103 edges, 8 branches)`。

## 6. 未完成/限制

1. **I2 未完成且被降级**：本窗口是同一环境的独立上下文子会话，不能证明新机器/新窗口/无本链前史；按任务要求仅在结果开头标记 `I1 / 不满足 I2` 并记录 I1 降级结果；不把本文件的回答当成 I2 验收通过。
2. **不执行候选**：按任务只写结果文件，未实际执行 C1–C5 的任何实验、外部数据采集、网络修改、新节点预注册或复核；候选仅作为下一步初衷与条件推演。
3. **固定提交状态限制**：`97936504631cdbfaf5e6622b90fee01921a181dc` 的 `nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md` 仍是 `PENDING` 占位（§1/§3 未填），`CURRENT.md` 记 N052 `PENDING`/实施中；本文件未读取之后提交的 N052 closure/审查记录，因此 N052 的最终工程/治理裁定未在本窗口验证。
4. **网络 validate 工具限制已记录**：直接由 `/tmp` 路径运行固定 `query.py` 因 `ROOT` 推为 `/tmp` 无法解析 git 引用；使用任务允许的仓库 `science/network/query.py`（与固定 `query.py` SHA-256 相同）配固定网络临时副本后 validate 通过。未运行会实际执行脚本/写文件的 `verify-capabilities`，未修改主网络。
5. **仅读取指定固定文件**：未读取 `BASELINE.md`、`DEFINITION.md`、`GOVERNANCE.md`、其他节点非 PREREG/RESULT/REVIEW 文件、其他 handoffs 或子项目；因此对相关内容的引用均为固定 `CURRENT.md`/`PROJECT_MAP.md`/节点 RESULT 的转述，若需更细条款应以对应固定文件复核。

## 7. 固定路径与 SHA-256 清单（均为提交 `97936504631cdbfaf5e6622b90fee01921a181dc`）

```text
737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0  CHARTER.md
99a428438375e41b6bfb903d37bb0b23a37cc5f9e05f4a17160722e40d025f43  CURRENT.md
0f0c70854b24f4c9d7b4dc317b83e6341b0bf03877f1032e983fd60d6e9f1a6c  PROJECT_MAP.md
c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a  science/network/network.json
eeacb23bcce60b75c86ed48aa7fb5657d5175b8af52b0a8d335b5adb201c4f36  science/network/README.md
4f875a476ab326e6043beb2a913b6f6bee47f357f591930a848351c4c8c022d4  nodes/N052-return-flow-data-quality-and-i2-handoff/PREREGISTRATION.md
896009c647676a964146a53493fe12d0a9c3f246afdebaeb399298c5ccc45266  nodes/N052-return-flow-data-quality-and-i2-handoff/RESULT.md
1c85a89e0412e433eb8baa304a8d88bf0458092c07e33ca4c5734f38336b2ee2  nodes/N050-e6b-strict-open-generation-replication/PREREGISTRATION.md
d1a01269decbd2ebbe123d8348fc8d7ed7e2885bffc30a5d9e67bb863323146c  nodes/N050-e6b-strict-open-generation-replication/RESULT.md
d90e092cd66f93400d7d00e4209083ca7fb006a73fd40e2a2a35ac6e3cef32ff  nodes/N050-e6b-strict-open-generation-replication/REVIEW.md
f9762a144b16b22bc61896cf17a556daee62ea1722ec7c0c05dda14295f2b9df  nodes/N049-e6b-open-generation-ablation-test/RESULT.md
5c23621c9da4dac34083a57722ac2d50e051ba77d1e64febad79bb2f812c0d63  nodes/N044-history-network-consumption-validation/RESULT.md
92b68e19c7d07ed2a8854826d2583dba396e3c486faada356d0571b648cc3c58  nodes/N041-network-use-counterfactual/RESULT.md
5f5f50dfdb9c25c46c0973359992f399677c747f427f8067e0084c97acf50fdf  nodes/N042-history-reconstruction-audit/RESULT.md
2d8475df1a4d2cd0029b3fda1f1e179c696275b7373fe2b81a972f6ccabe8036  nodes/N051-recent-n048-n050-network-map-migration/RESULT.md
2af2fa4f684836af25a95d1a63e72ef1cfc1de75eeb45274d8111056d4cac074  nodes/N045-status-semantics-implementation/RESULT.md
cf2aebd51a20b8a5f6e5969211155df8f06bb127cf9bedeaa132c0274cf70f1d  nodes/N046-n009-migration-and-invalid-status-tests/RESULT.md
b8d506cb8a9c8747fdbbb205f399e32635b9cd005efed1dc0bda80505534a52a  nodes/N047-remaining-history-network-migration/RESULT.md
89972de06e7535a9328de8c090b92df5dac72b79cc7111586b75822c317f7d1b  nodes/N048-recent-history-and-map-coverage/RESULT.md
47ccbee685d1b1c4d654918e1735573ea0a7a30858875b7beac0fc1ebf377e12  nodes/N040-research-network-core/RESULT.md
82f397186edaa3f25a799065661723f43074f7fab7e1e3c7afbfec209a48b2a2  nodes/N039-pr001-method-selection/RESULT.md
01f339cda9dea6fe8268ff08933593271b34d55eeaf1dfa8fcbdc361cd50e538  nodes/N026-pr001-successor-cycle/RESULT.md
7ca97dcd8409588119beb0f93ef600a0d7424be8f00f4a2c935f66f806ec181d  nodes/N015-first-empirical-cycle/RESULT.md
6a77f2c6c5d00dd3051d85871bcc1f8d15c5c2ddac189e076b7b4ebd92911360  nodes/N016-autonomy-e6/RESULT.md
e19b0f6f3efddce4ee60296d8bb9830c4ffbcf0741f0d89c0579b5cf7e864135  nodes/N017-autonomy-e6-fix/RESULT.md
bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a  science/network/query.py（固定版本，与当前 HEAD 版哈希相同）
```
