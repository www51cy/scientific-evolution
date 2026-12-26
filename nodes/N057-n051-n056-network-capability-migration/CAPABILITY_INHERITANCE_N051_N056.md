# N051–N056 机器能力继承记录审计（N057）

> **对象契约**：类型=能力继承审计记录；初衷=执行 2026-12-26 科研经理裁决 A 线：恢复 N051–N056 的实际工具/能力调用与继承记录；职责=逐节点列实际调用的既有能力/工具、固定证据、继承类型（工具调用/固定输入消费/无）与缺口；边界=不新增能力节点/清单/探针，不改既有能力，不把工具调用/检查器通过当科学能力、跨问题复用或 E6b，不补造证据。

## 1. 判定口径（沿用 N042）

- “实际调用/继承”只认：执行固定探针/命令、代码 subprocess/import 调用、把既有产物作为固定输入消费，或节点结果/复核中记录实际运行；仅文档提及/继承原则声明不算。
- `CAP_CHECKER`（`verified_available`，文档一致性检查器/测试）：工具能力，不是科学判断。
- 网络工具（`query.py validate`/`verify-capabilities`/`test_network`）在 N042 审计中为 `CAP_N040_NETWORK`（`verified_available`，上下文工具），尚未登记为 `network.json` 能力节点；`make_counterfactual.py` 为 `CAP_N041_CF`（未登记）。
- 来源：`76096c1b08003c6023470e047267de593b94e7ef`（N057 源提交）下各节点固定文件；当前审计日期 2026-12-26。

## 2. 逐节点记录

| 节点 | 实际调用的既有能力/工具（据固定 RESULT/REVIEW/代码） | 继承/复用类型 | 科学能力结论 | 缺口 |
|---|---|---|---|---|
| N051 | `CAP_CHECKER`（`tools/check_docs.py`、`tools.test_check_docs`，5 tests）；网络工具 `query.py validate`（75/103/8）、`verify-capabilities`（7 能力/8 探针全 PASS；**实际 subprocess 执行各能力探针脚本，含 CAP_N026/N034/N035/N037/N038/N039，输出写 `/tmp`，仅校验探针可用性，未用于科学/实验结论**）、`test_network`（15 tests）；修改 `network.json`/`project_map` 数据 | 工具调用 + 数据写入 + 探针可执行性校验（`verify-capabilities`） | 未产生科学能力；不把迁移/检查器通过/探针可执行当科学判断 | 能力继承仅工具层；网络工具未入能力清单（GAP-07） |
| N052 | `CAP_CHECKER`（`check_docs`、5 tests）；网络工具 `query.py validate`（75/103/8）、`verify-capabilities`（实际 subprocess 执行既有探针脚本，输出 `/tmp`，仅校验可用性，未用于科学/实验结论）、`test_network`（16 tests）；修改 `network.json` 数据质量字段；新增 handoff 任务文档（未执行） | 工具调用 + 数据修订 + 探针可执行性校验（`verify-capabilities`） | 未产生科学能力；handoff 任务未执行≠I2；探针执行≠科学能力继承 | 无模型/无前史窗口执行；任务未消费 |
| N053 | `CAP_CHECKER`（`check_docs`、5 tests）；网络工具 `query.py validate`、`test_network`（16 tests）；仅写设计文档（`I2_DESIGN.md`/`REVISION.md`） | 工具调用 + 文档产出 | 未产生科学能力；设计未执行；复核 PARTIAL | 无任何实验脚本/模型调用；设计层面残留见 N054 |
| N054 | `CAP_CHECKER`（`check_docs`、5 tests）；网络工具 `query.py validate`、`test_network`（16 tests）；读取 N053 修订版固定文件 | 工具调用 + 固定输入消费（文档核验） | 未产生科学能力；设计文档层面验证 PASS 限域 | 未执行 I2/变体；验证仅 I1 |
| N055 | `CAP_CHECKER`（`check_docs`、5 tests）；网络工具 `query.py validate`（经 build_package.py 的 subprocess 对 4 个 full 快照 validate）、`test_network`（16 tests）；`build_package.py` 读取 `science/network/network.json` 作为固定源生成包 | 代码级 subprocess 调用网络校验工具；固定源数据消费；无实验能力调用 | 未产生科学能力；准备包/校验通过≠I2/E6b；复核 PARTIAL | 无源 SHA fail-closed（N056 修）；V2 残余（N056 声明） |
| N056 | `CAP_CHECKER`（`check_docs`、5 tests）；网络工具 `query.py validate`（经 build_package.py subprocess）、`test_network`（16 tests）；`build_package.py` 固定源 `science/network/network.json` SHA-256 并 fail-closed；无模型/实验调用 | 代码级 subprocess 调用 + 固定源数据消费（含源哈希校验） | 未产生科学能力；修订/边界声明≠I2/E6b；复核 PARTIAL，7 项发现修订未再复核 | 修订后未再复核；I2 环境/模型/盲编码/≥8 会话未固定/不可得 |

## 3. 跨节点继承结论

- **可核验的实际继承**：
  1. `CAP_CHECKER`（文档一致性检查器/测试）被 N051–N056 每个节点收尾/复核实际调用（check_docs、5 tests）；
  2. 未登记的网络工具（`query.py validate`/`verify-capabilities`/`test_network`）被 N051–N056 调用，N055/N056 通过 `build_package.py` subprocess 对条件快照 validate；
  3. `science/network/network.json` 作为固定输入被 N052（数据修订）、N055/N056（读固定源生成准备包，N056 加 SHA fail-closed）消费。
- **未发生的继承**：N051/N052 运行 `verify-capabilities` 时会通过 `query.py` 以 subprocess 执行全部能力探针（含 `CAP_N026`/`CAP_N039`/`CAP_N034`/`CAP_N035`/`CAP_N037`/`CAP_N038` 实验/原型脚本与 `CAP_CHECKER`），输出写 `/tmp`，仅用于校验探针可执行/可用，未把输出用于科学/实验结论、能力继承或跨问题复用；N053–N056 未运行 `verify-capabilities`/上述实验脚本；无代码 import 其他实验脚本；无模型会话/无外部数据调用。N051/N052 的探针运行是对既有能力的可执行性复核，不等同于在后续问题中继承/复用该能力。
- **科学能力/跨问题复用**：无新增科学能力；工具调用、探针可执行性校验与固定输入消费不等于科学能力继承或跨问题复用；`MW-001` 仍 `RECORDED`（未 `REUSED`）；GAP-01 未开始；E6b 仍 `partial`，I2 `NOT EXECUTED/NOT SATISFIED`。
- **缺口（保留，不静默关闭）**：`CAP_N015`、`CAP_N040_NETWORK`、`CAP_N041_CF` 仍未入 `network.json` 能力清单（GAP-07）；能力继承跨问题/跨领域独立证据仍缺；lifecycle 未实施；部分分支归属未登记。

## 4. 固定引用

- `76096c1b08003c6023470e047267de593b94e7ef:science/network/network.json#sha256:c0ce622cce5d4a78725be7bd989edbed955aa8ad7ca544046613588c7fffce3a`（N051–N056 迁移前源网络）
- `76096c1b08003c6023470e047267de593b94e7ef:nodes/N056-i2-package-revision/build_package.py#sha256:ef59e54fe5be3cf44d610c4448d4193237fd737b4b23ada6e4c386bed53abbae`（subprocess `query.py validate` 与源 SHA fail-closed）
- `76096c1b08003c6023470e047267de593b94e7ef:science/network/test_network.py#sha256:da031a557200039866c9569a57b20ab0abdbb24427126db96c642e0e95b9908b`（迁移前 16 tests）
- 各节点固定 RESULT/REVIEW：见 `network.json` 中 N051–N056 的 `source_refs` 与 `PROJECT_MAP.md`。
