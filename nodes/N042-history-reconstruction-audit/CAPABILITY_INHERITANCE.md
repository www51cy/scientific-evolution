# N042 机器能力形成、验证与继承账

> **对象契约**：类型=能力审计草案；初衷=核定哪些机器能力已形成、可执行、验证范围为何、是否被后继实际调用/继承、哪些只是记录或原型；职责=逐项列实现、探针、复跑证据、scope、后继实际调用、缺口；边界=不把“列入清单/探针通过/文档存在”当作科学能力、跨问题复用或 E6b；不新增能力声明，不改 network.json。

## 1. 判定口径

- `verified_available`：在固定输入上可重复运行的脚本/检查器，scope 明确且后继可调用；不等于科学判断能力。
- `verified_prototype`：受控/合成/玩具环境可重复运行的原型，只证明该环境内机制；不外推真实领域或完整自主。
- `executable_not_registered`：可执行但未进入 `network.json` 能力清单（本次发现 N015 脚本与 N040/N041 网络工具）。
- `recorded_only`：仅有文档/规则/方法资产，无独立可执行探针或未在本仓库复用（例如 `MW-001` 仅 `RECORDED`）。
- `UNKNOWN/UNVERIFIED`：缺少固定运行证据或声称无实现。
- “后继实际调用/继承”只认：调用/import 代码、运行探针、使用同一固定输入/数据、或在后继预注册/结果中被明确作为输入消费；仅在清单列出不算实际继承。

## 2. 能力清单

| 能力 | 形成节点/实现 | 探针/固定结果 | 本审计复跑（2026-12-25） | 验证范围（scope） | 后继实际调用/继承证据 | 结论/缺口 |
|---|---|---|---|---|---|---|
| `CAP_CHECKER` 文档检查器与测试 | N013 形成；`tools/check_docs.py`、`tools/test_check_docs.py` | `python3 -B tools/check_docs.py`；`python3 -B -m unittest tools.test_check_docs -q` | 均 exit 0：`OK: links, evidence hash refs, node files and status tables valid`；5 tests OK | 仓库文档链接/哈希/节点状态表一致性；不是科学判断 | N015 在固定快照实测其检出边界；N025/N026/N039/N040/N041 的收尾/复核运行；N040/N041 `verify-capabilities` 运行；本审计运行 | `verified_available`；跨节点实际调用最广；N013 fail-open/D6–D9 漏检保留（GAP-04） |
| `CAP_N026` PR001 固定数据分析 | N026 `run_pr001_adjustment.py`；结果 `results.json` | `python3 -B nodes/N026-pr001-successor-cycle/run_pr001_adjustment.py --output <path>` | exit 0；输出 SHA-256 `完整哈希见 §2.1` 与固定 `results.json` 字节一致 | 仅 PR001 固定合成数据的 OLS 调整/阴性结果 | N040 `verify-capabilities` 运行探针；N041 保留能力节点；N039 使用同一 PR001 数据但未 import/调用本脚本；本审计复跑 | `verified_available`（固定数据分析）；代码级后继复用未建立；阴性结果保留 |
| `CAP_N039` PR001 固定数据方法选择 | N039 `run_method_selection.py`；结果 `results.json` | `python3 -B nodes/N039-pr001-method-selection/run_method_selection.py --output <path>` | exit 0；输出 SHA-256 `完整哈希见 §2.1` 与固定 `results.json` 字节一致 | 仅 PR001 固定合成数据、有限方法语法、5 折 CV 选择+随机化留出 | N040 探针运行；N041 保留能力（消融不删能力节点）；本审计复跑；无后继科学调用 | `verified_available`；远未接近随机化基准，不证明 E6b/真实领域 |
| `CAP_N034` 合成因果闭环 | N034 `run_causal_loop.py`；结果 `results.json` | `python3 -B nodes/N034-causal-loop-experiment/run_causal_loop.py --output <path>` | exit 0；输出 SHA-256 `完整哈希见 §2.1` 与固定 `results.json` 字节一致 | 受控合成因果任务、80 种子、T=20、四臂对照 | N035/N037/N038 概念/对照设计引用；N040 探针运行；本审计复跑；无跨节点代码 import | `verified_prototype`；合成证据，不外推；H0/H3 仍低 MAP |
| `CAP_N035` 思维/自修订原型 | N035 `thinking_prototype.py`；输出 `results.json`/`trace.md` | `python3 -B nodes/N035-thinking-evolution-prototype/thinking_prototype.py --output <path> --trace <path>` | exit 0；results SHA-256 `完整哈希见 §2.1`、trace `完整哈希见 §2.1` 与固定文件字节一致 | 受控布尔环境、一次切换、固定修订方向/步骤 | N037 由固定修订推进到多候选选择；N040 探针运行；本审计复跑；无代码 import | `verified_prototype`；非开放科学/完整自主 |
| `CAP_N037` 方法/问题选择原型 | N037 `method_question_prototype.py`；`results.json`/`trace.md` | `python3 -B nodes/N037-method-question-selection/method_question_prototype.py --output <path> --trace <path>` | exit 0；results SHA-256 `完整哈希见 §2.1`、trace `完整哈希见 §2.1` 与固定文件字节一致 | 受控布尔环境、两候选表示、固定最简单一致/EIG 规则 | N038 审计/下一步；N040 探针运行；本审计复跑；无代码 import | `verified_prototype`；候选/规则预注册固定，非开放发现 |
| `CAP_N038` 全联合变化检测 | N038 `full_joint_change.py`；`results.json` | `python3 -B nodes/N038-full-joint-change-detection/full_joint_change.py --output <path>` | exit 0；输出 SHA-256 `完整哈希见 §2.1` 与固定 `results.json` 字节一致 | 合成二输入布尔任务、static/one_switch 模型族、T=10、至多一次变化 | N039 审计/下一步；N040 探针运行；本审计复跑；无代码 import | `verified_prototype`；切分点准确率 0.5、真假设后验 0.374 |
| `CAP_N015` 固定快照缺陷注入 | N015 `run_fault_injection.py`；`results.json` | `python3 -B nodes/N015-first-empirical-cycle/run_fault_injection.py` | exit 0；输出 SHA-256 `完整哈希见 §2.1` 与固定 `results.json` 字节一致（9 例 D1–D5 检出/D6–D9 未检出） | 固定快照 `9fa5214` 上九类缺陷；不证明一般检出率 | **未进入 network.json 能力清单**；后继节点运行 `check_docs`，无人调用本注入脚本；本审计复跑 | `executable_not_registered`；是否纳入能力清单待正式修订；不把脚本存在当科学能力 |
| `CAP_N040_NETWORK` 科研推演网络/查询/校验 | N040 形成 `science/network/network.json`、`query.py`、`test_network.py`；N041 增加 `--network`/未知能力非零退出 | `query.py validate`、`verify-capabilities`、`test_network`；`make_counterfactual.py` | `validate` OK（39 节点/40 边/7 分支）；`verify-capabilities` 7 能力/8 探针全 PASS；`test_network` 8 tests OK；反事实 `完整哈希见 §2.1` 与 N041 记录一致 | 科研上下文表示/只读查询/校验/能力探针；不自动选择科学问题、不证明科学能力 | N041 实际修改/使用；远端审计 f7a1fa1 静态读取；N042 读取/校验/复跑；`network.json` 内未自列为 capability 节点 | `verified_available`（上下文工具，非科学能力）；N036–N041 历史迁移缺口仍在 |
| `CAP_N041_CF` 反事实网络生成 | N041 `science/network/make_counterfactual.py` | `--mode ablate_pr001 --output <path>` | exit 0；生成 33 节点/33 边；输出 SHA-256 `cd24a34815322fbdefe74a8c895933d483fc631ba0d52540930e174be069f5ab`；变体 validate OK | 仅生成 `ablate_pr001` 变体（删 PR001/N026/N039 六节点及边，保留能力节点） | N041 AI 反事实使用；N042 读取/复跑；无科学后继调用 | `verified_available`（受限变体生成）；不证明选择因果敏感（N041 `INCONCLUSIVE`） |
| `MW-001` 多窗口科研协作方法资产 | `science/MULTI_WINDOW_COLLABORATION.md` | 无独立可执行探针；规则/方法文档 | N/A（本审计按固定引用读取，未作为代码运行） | 共同历史、角色独立、生产性复核、继承与失败识别；上游 `REPORTED` | 多节点在方法节声明读取/消费原则；无节点提供“跨问题实际复用并产生结果”的独立证据 | `recorded_only`（`RECORDED`，非 `REUSED`）；不宣称能力已稳定 |

### 2.1 固定引用（实现与结果）

- `CAP_CHECKER`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:tools/check_docs.py#sha256:8b49f157619109a090621bf26f48581571fbbae93e7e9e44a5b63e050e1952ed`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:tools/test_check_docs.py#sha256:15ddd4b969fd7dbadf383f3244fbf2fbec6498cc388e8b37f1812c00ac1c273f`。
- `CAP_N026`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N026-pr001-successor-cycle/run_pr001_adjustment.py#sha256:c4bb5d0f2785dee9cb80070d6c30cd9290664e22fde79a8d4102d3f842b6720c`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N026-pr001-successor-cycle/results.json#sha256:c6e88ba801d5209b20f4a27e3a843641e095427b4231c7148527fa4584fb15f1`。
- `CAP_N039`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N039-pr001-method-selection/run_method_selection.py#sha256:71a20dc122d4c1a37ae79c6fb728c7b23e080ab1ec1b2a8aa44fd190bd0ea5c1`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N039-pr001-method-selection/results.json#sha256:833159760d989df0ee02fd9b1bbd9c28dbbb2a382443fd7517fc28c3e7648909`。
- `CAP_N034`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N034-causal-loop-experiment/run_causal_loop.py#sha256:804b7f688859c06cf79bda152ae1a6ad8c01f61d676c4b0b895b93b3fd857ceb`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N034-causal-loop-experiment/results.json#sha256:4832db7e31da217b60eb98edc4a872e8add4014047fbb640c90189cf46a6e12a`。
- `CAP_N035`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N035-thinking-evolution-prototype/thinking_prototype.py#sha256:62202e80a4b6c9e844480b9b6202dd530d820564368fcdf1dc95518b1e97f6bd`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N035-thinking-evolution-prototype/results.json#sha256:59fe8a2b2f32b8453f9522cb854979b3e611096e16ba69a637a0ca07be2f9430`。
- `CAP_N037`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N037-method-question-selection/method_question_prototype.py#sha256:fa7296a05bdb301779994d9ac750f86805212aa45609b5fadf69871669f0e3fb`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N037-method-question-selection/results.json#sha256:6d20c306fb734c21ed2a86e6272b5c18a18958d12d2ee8d026b3dd43b411bc45`。
- `CAP_N038`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N038-full-joint-change-detection/full_joint_change.py#sha256:4c4318ac6b941af43401d2166e03597c95816be2223ee84de45f8723b074e816`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N038-full-joint-change-detection/results.json#sha256:412067ab1d4b51729b4ad887e6aa0c0e20ece10561984073cc2f11f97575b503`。
- `CAP_N015`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N015-first-empirical-cycle/run_fault_injection.py#sha256:f2cda692c5299f56d3723c1950dd4178566608a4804c6353c44a66c2674be21b`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:nodes/N015-first-empirical-cycle/results.json#sha256:e44c522fb980a68d135479583eae29bfa673c959bdb25b92e6bca516eee493d3`。
- `CAP_N040_NETWORK`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:science/network/network.json#sha256:a5a9ef67a79ed62d4550feade739885c17e376311db3863adc68f53524ae3c16`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:science/network/query.py#sha256:10122a56f780a701e759077c226b4642e1c3a61784f864580128dff67b49f077`；`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:science/network/test_network.py#sha256:49aa21407c4a81ec3247611261ade2d60710cc490414de32c9a9762c1de0473c`。
- `CAP_N041_CF`：`f7a1fa19c76c64bcad88ea4b31b2928f18f647cb:science/network/make_counterfactual.py#sha256:03df57a365297805597775afbbffa05f9fc68935232bae4c838d4ce1b77d7149`。

## 3. 继承/复用结论与缺口

- **可执行 ≠ 被继承**：7 个能力被 N040 实际探针运行，N040/N041 网络工具被 N041/N042 使用；但各实验脚本之间没有代码 import/调用，所谓“后继”多为概念/数据/审计输入。`CAP_N026`/`CAP_N039` 共享 PR001 固定数据但非代码复用；N034→N035→N037→N038 为概念/对照演进，非代码库继承。
- **清单外能力**：N015 缺陷注入脚本、N040 网络查询/校验、N041 反事实脚本均实际可执行，但 `network.json` 能力清单未覆盖后两者，N015 也未列入；是否纳入需在后续网络修订按“实现+探针+scope+后继实际使用”单独预注册，不在本审计静默扩充。
- **仅记录方法**：`MW-001` 仅 `RECORDED`；多节点声明继承原则，但无跨问题实际复用并产生结果的独立证据，不能标 `REUSED`。
- **未验证能力**：没有任何真实领域数据分析、开放问题/方法生成、无前史 I2 窗口验证或 E6b `met` 的能力。网络查询/探针/测试通过只证明工具工作，不证明科学演化能力。

## 4. 对后继修订的建议（仅建议）

1. 在下一网络修订节点中，为能力节点增加字段：`formed_by`、`implementation_refs`、`probe_command`、`probe_result_ref`、`last_verified_commit`、`scope`、`consumed_by`、`reuse_type`（code/data/concept/probe/none）、`limitations`；对 `consumed_by` 只填有固定证据的后继，不填“列入即继承”。
2. 将 N015 脚本、N040 query/validate、N041 make_counterfactual 是否列为能力节点提交独立决定；若列入，需先补 scope 与后继调用证据。
3. 不得将 `CAP_CHECKER` 的“check_docs 通过”写成科学判断；不得将原型探针通过写成真实领域能力；不得将 `MW-001` 记为 `REUSED` 除非出现不同问题的实际复用结果。
