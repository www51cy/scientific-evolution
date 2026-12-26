# 2026-12-26 N062–N064 远端核验审计与下一步裁决

## 1. 审计对象与固定版本

- 仓库：`www51cy/scientific-evolution`，默认分支 `main`。
- 上次审计归档后的基准 HEAD：`e82dd44f2e2ec053b7882d7d61918ace8c2a1da6`。
- 本轮审计源 HEAD：`fb5faab3c51d7756ef0a2eb5e2609c725c605b80`。
- compare：ahead 10 / behind 0，无分叉。
- 新提交链（按时间顺序）：
  1. `eee4c20a553c2f8500ba8bc1a57e282f65f494e9` — N063 预注册；
  2. `d685c5d81cfa95524e0ac7e3abb773ae1695e03f` — N062 网络/地图回流；
  3. `49a67003d5e5099d5777d869aefdd494f2317497` — N063 待复核结果；
  4. `c86d83f4dabacf554443a20e22b7239a5c8e0986` — N063 I1 复核 PARTIAL、修订与引用修正；
  5. `504fefa42da4cf475f697a85061a17b52761998e` — N063 文档修订/入口状态收尾；
  6. `e92718081acb9d211d0383eae368ab75808e5326` — N064 预注册；
  7. `b5ade6179ff7743355752c5a06761d3105907510` — N064 实施及机器结果；
  8. `fb5faab3c51d7756ef0a2eb5e2609c725c605b80` — N064 结果记录待独立复核。
- 仓库连接显示 main 可写（push=true）。
- 审计源 HEAD combined status 无 status 项，push workflow runs 为空；这是未发现对应 CI 记录，不代表本窗口测试通过。

## 2. 读取范围与证据边界

按项目规定顺序读取根文件：README、CHARTER、DEFINITION、GOVERNANCE、STRUCTURE、AGENTS、templates/NODE、PROJECT_MAP、science/README、CURRENT、HANDOFF、BASELINE；并读取 handoffs/README、N062/N063/N064 节点记录、N064 脚本与机器结果、network.json、network README、network tests。

本窗口执行的是 GitHub 固定版本静态核验与文档/机器结果交叉比对；**没有在本窗口本地重跑** N062/N063/N064 脚本、网络校验器、能力探针或测试。N062/N063 REVIEW 中的命令运行属于复核者报告，不能改写成构造窗口本轮重跑。

## 3. N062：独立复核与修订状态

- 固定复核对象：`2f2d356f8c86762169050f3c46057be01a2c80eb`。
- I1 独立复核：1/1 预算已用尽；工程/治理 `PARTIAL`，无 BLOCKER/MAJOR，3 MINOR、2 NOTE；复核者报告在隔离副本独立复现 `results.json` 逐字节一致，并报告检查器/19 项网络测试/5 项工具测试通过。
- 复核后修订：`129b427a6f8e20f060d309279e1d5ee591d9f2bf`，修订 RESULT 标题、CURRENT 范围/GAP-07/状态入口，补充 R7/R6/子模块限制；未改原脚本、预注册和机器结果。
- 修订版没有第二轮独立复核；因此工程/治理仍为 **PARTIAL，不签发 PASS**。
- 科学/经验为 **SUPPORTED_LIMITED**，仅限固定 8 快照/16 注入/候选原型规则。R7 只处理窄全 PASS 声明矛盾；R9_STRONG 不验证来源真实性；D7 一般语义仍未解决；规则未采纳，GAP-04 未关闭。
- N062 的 3 MINOR 修订和 2 NOTE 限制已在 REVISION 中留痕，未发现把修订后的状态错误升级为 PASS 的情况。

## 4. N063：N062 网络/地图回流核验

- 固定源：`edc7f5a0c2c8f85c9945e621199b270090e2ec4e`。
- 产品提交：`d685c5d81cfa95524e0ac7e3abb773ae1695e03f`；待复核结果：`49a67003d5e5099d5777d869aefdd494f2317497`。
- I1 独立复核：对象固定为 `49a67003d5e5099d5777d869aefdd494f2317497`；1/1 预算已用尽；工程/治理 **PARTIAL**，无 BLOCKER/MAJOR，3 MINOR、1 NOTE。复核者报告实际复跑网络 validate、能力探针、20 项网络测试、文档检查器和 5 项工具测试，核心回流/哈希/旧拓扑保护通过。
- 修订提交：`c86d83f4dabacf554443a20e22b7239a5c8e0986`；CURRENT 覆盖/状态、RESULT 标题、提交引用缩写已修订；未二次独立复核，因此 N063 保持 **PARTIAL**。
- 当前 network.json 静态结构：**85 nodes / 115 edges / 8 branches / 7 capabilities / 8 probes，meta.version 1.2**。
- N062 已进入网络：工程 `PARTIAL`、科学 `SUPPORTED_LIMITED`；新增且仅新增两条关系：`Q_GAP04 --derives--> N062`、`N062 --informs--> Q_GAP04`；B_MAIN 已追加 N062；Q_GAP04 仍 `open_partial`。PROJECT_MAP 节点表、L001、关系表和 GAP-04 记录均可见 N062。N063 是迁移/审计过程节点，未作为实验节点入网，符合当前记录约定。
- 本窗口直接读取 network.json、PROJECT_MAP、CURRENT 与 README，确认上述 N062 回流存在；未在本窗口重跑 N063 REVIEW 所列命令。
- N063 没有升级 N062 的裁定，没有采纳候选规则，也没有关闭 GAP-04。

## 5. N064：网络校验器故障注入研究

### 5.1 预注册、固定对象与实施链

- 固定源提交：`504fefa42da4cf475f697a85061a17b52761998e`。
- 预注册提交：`e92718081acb9d211d0383eae368ab75808e5326`。
- 实施/产品提交：`b5ade6179ff7743355752c5a06761d3105907510`。
- 结果记录提交：`fb5faab3c51d7756ef0a2eb5e2609c725c605b80`。
- 固定网络：85 节点/115 边/8 分支/7 能力/8 探针，SHA-256 `7183b73a4c6f527ffab110077a5e3abef0c0d48dcc4e902e98141bd3ebb7ebe8`。
- 固定校验器：`query.py` SHA-256 `bca1a33e71bbbcb51de728a40903fb482904c9510000d4a3ffd872cd6ea7405a`。
- 方法来源：N015 单一故障注入、逐例隔离、预注册预测方法。
- 预注册先于实施；compare 显示从固定源到产品提交仅修改 CURRENT、PROJECT_MAP、README 与 N064 五个产物文件，未改 `query.py` 或正式 network.json。固定源与审计 HEAD 的 `query.py` Git blob 均为 `51771897f20a2e1a6bb17c4932f2bef7e3882680`，因此本次实施时使用的工作树校验器与预注册固定对象一致。

### 5.2 机器结果静态核对

`results.json` 共 21 个案例，逐例的 `predicted_detected`、`observed_detected`、`matches_prediction` 与 EXPERIMENT/RESULT 摘要相符：

- H1 干净基线：rc=0，输出 `OK: network valid (85 nodes, 115 edges, 8 branches)`。
- H2 V1–V12：12/12 检出，包含重复节点 ID、缺 ROOT、悬空边、分支未知引用、孤立节点、坏 source_ref 格式/哈希、非法工程/科学状态、非字符串 scope、root_intent 不匹配、source_refs 为空。
- H3 V13–V21：9/9 按预注册预期漏检，均 rc=0：current_position.open_questions/refuted_paths 悬空引用、非法 edge type、缺 edge reason、非法 branch status、非法 node kind、缺 node title、重复边、meta.version 类型/值异常。
- H4：21/21 注入案例都产生可判定退出码/输出，脚本声明只改临时副本、不改正式网络。
- 当前结果支持一个重要边界：`query.py validate` 能检查部分节点/边端点/分支引用/状态/source_refs/哈希/可达性，但**不等于完整网络结构、枚举、必填字段和 current_position 引用完整性校验**。当前校验器对 9 类预注册损坏仍返回成功，故“network valid”只能按实际覆盖子集解释。

### 5.3 N064 审计发现

1. **N064 工程/治理仍 PENDING**：当前没有 N064 REVIEW；独立复核预算为 1 轮，尚未使用。实施结果、CURRENT 和 README 均明确为待独立复核。
2. **科学结果暂定 SUPPORTED_LIMITED**：H1–H4 按预注册结果成立，仅限固定网络快照、21 类单变量损坏和当前校验器；未测组合损坏、误报率、其他网络版本或跨仓库。
3. **脚本的校验器固定方式不够 fail-closed**：预注册固定了 query.py SHA，但脚本通过 `REPO/science/network/query.py` 读取当前工作树文件，没有在运行时重算并断言该 SHA，也没有从固定提交检出校验器。此次固定源到产品提交的 Git diff 未修改 query.py，且源/审计 HEAD blob 相同，因此本次结果的对象身份可由提交链旁证；但未来若在新 HEAD 重跑脚本，可能无声地测到新版本。建议后继补充运行时 SHA 断言或从固定提交取文件，并把 validator SHA 写入 results.json。
4. **AI 位置自选的证据不充分**：PREREGISTRATION/EXPERIMENT 叙述 AI 根据 position/known_gaps 与源码检查自行选择网络校验器问题，但未附候选问题集合、网络 position 原始输出、选择比较/排除理由的决策 trace，也未提供可独立核对“不是外部指定该具体问题”的过程证据。因此本节点可以确认有一项按网络缺口叙述的研究和 N015 方法迁移；不能仅凭节点自述把它算作已证明的 E6b 自主选题/自主选择。
5. **方法复用与 MW-001 必须分层**：N064 确实把 N015 的单变量故障注入/逐例隔离/预注册预测结构迁移到不同对象（网络校验器），构成一次候选的、限域跨问题方法复用证据；但这不等于 MW-001 整体协作能力已稳定继承或 `REUSED`，也不自动证明机器能力节点/探针已建立。
6. **GAP-07 入口需后续精确更新**：CURRENT/PROJECT_MAP 当前仍写“跨问题复用未证明”。在 N064 尚待 I1 复核时，不宜立即升级为已验证能力；但应在复核后将其精确表述为“出现一次限域方法复用证据（N064，待/经复核），尚未证明稳定能力继承、MW-001 REUSED 或自主连续闭环”，避免把这次候选证据永久遗漏。
7. **N064 未入 machine network/PROJECT_MAP 节点表**：当前只在 CURRENT/README 与 GAP-07 文字记录；N064 未在 network.json 中成为节点，也未进入 L001 node_refs。这与本轮只执行研究、尚未安排回流的范围相符，不视为已完成网络回流。
8. **结果/脚本的小型实现细节**：脚本中存在未使用的局部变量，不改变 21 例结果；结果 JSON 未记录 query.py blob SHA，作为第 3 项复现限制一并处理。

## 6. 综合裁定

| 对象 | 工程/治理 | 科学/经验 | 本轮结论 |
|---|---|---|---|
| N062 | PARTIAL（修订未二次复核） | SUPPORTED_LIMITED | 独立复核已完成，但不签发工程 PASS |
| N063 | PARTIAL（修订未二次复核） | N/A | N062 网络/地图回流已完成，限域验收 |
| N064 | PENDING（待 1 轮 I1） | SUPPORTED_LIMITED（暂定） | 21 类单变量损坏研究结果自洽；校验器 12 检出/9 漏检；AI 自选/E6b 未证明 |

全局事实：
- Q_GAP04 仍 `open_partial`；GAP-04 未关闭；候选规则未采纳。
- GAP-07 新增了一个值得独立复核的单次方法迁移实例，但网络校验器仍存在 9 类已实测漏检。
- E6b 仍 `partial`；I2 `NOT EXECUTED/NOT SATISFIED`；GAP-01 未开始。
- MW-001 仍 `RECORDED`，不标 `REUSED`。
- 总体判断：**PARTIAL**。系统已经出现一次由既有方法迁移到新研究对象的可审查实例，但 N064 尚待独立复核，选择过程的自主性证据不完整，且网络完整性校验存在明确漏检边界。

## 7. 下一步科研经理裁决

1. **先对 N064 固定结果做 1 轮 I1 独立复核**，对象固定为审计源 HEAD `fb5faab3c51d7756ef0a2eb5e2609c725c605b80`；复核者未参与起草/实施。要求核对预注册先行、固定 network/query SHA、脚本与 21 例 JSON、每个注入的单变量性、退出码/错误类别、正式网络未改、N015 方法迁移真实性和所有限域表述。预算 1/1；不得由本构造窗口代签 PASS。
2. 复核任务应特别检查脚本是否在原执行环境确实调用固定 SHA 的 query.py；当前 Git diff 证明产品提交未改该文件，但脚本本身没有 fail-closed SHA 检查。若要修订脚本/结果记录，必须保留原对象与结果，另行记录修订，不得静默改写原实验。
3. 复核后再立后继工作包：优先修复或正式限定 `query.py validate` 的 9 类漏检（current_position 引用、edge type/reason、branch status、node kind/title、重复边、meta.version），加入正反例和组合损坏/误报测试；不得在 N064 内直接修改校验器。
4. 只有在 N064 复核后，才更新 GAP-07 的能力继承措辞，把“单次限域方法复用”与“稳定能力继承/MW-001 REUSED”分开记录；是否把 N064 作为研究节点及关系迁入 network/PROJECT_MAP，另立回流节点，不要把 N064 自己的文字登记误当成机器网络回流。
5. 若要把“AI 位置自选”作为 E6b 证据，后续实验必须保存 position 查询输入/原始输出、候选问题集合、候选生成和比较理由、被排除选项、外部输入边界及实际选择记录；再用真正无前史窗口验证，不能靠预注册中的一句自述。
6. A 线继续处理 N057 未入网、工具清单/lifecycle/分支归属及稳定能力继承；B 线 N056 修订版独立复核与 I2 仍未启动；C 线 GAP-04 后续修复/限域需另行预注册。不得因 N064 的一次方法迁移而宣称 E6b、I2 或自主连续科学演化已达成。

## 8. 距总目标的距离

本轮真实推进了三件事：N062 经过 I1 独立复核并以 PARTIAL 保留限制；N063 把 N062 与 Q_GAP04 双向关系写入可查询网络/地图；N064 将 N015 的故障注入方法迁移到网络校验器，首次形成一个跨对象方法复用实例，并发现校验器 9 类漏检。

距离总目标仍有决定性差距：N062/N063 的修订未二次复核；N064 尚未独立复核；AI 自选问题的过程证据不足；单次方法复用尚不足以证明可继承的稳定机器能力；E6b/I2/真实领域 GAP-01/自主多轮选择与持续研究闭环均未完成。因此当前结论是**受控研究和局部方法迁移有所推进，尚未证明自主、持续的科学演化系统**。
