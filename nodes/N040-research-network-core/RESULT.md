# N040 结果：科研推演网络最小核心、查询接口与能力清单

> **对象契约**：类型=重建/科研上下文基础设施节点结果；初衷=按“科学演化系统=真实科研推演网络”重建最小可运行核心；职责=记录网络、查询/验证、能力清单、证据与复核；边界=不自动选择下一步，不替代 AI 科学推演，不证明 E6b/真实领域科学，不改历史/规范/基线/地图/子项目。

## 1. 预注册与固定版本

- 预注册：`nodes/N040-research-network-core/PREREGISTRATION.md`。
- 预注册提交：`1f1d8cdd4bd711edac2490381eb9503aa291332e`。
- 固定产物提交：`dc8ee99ea83fdfacc9471a578195dd0f75e77605`。
- 独立复核记录：见 [REVIEW.md](REVIEW.md)。

## 2. 实施与固定证据

- `science/network/network.json`：`dc8ee99ea83fdfacc9471a578195dd0f75e77605:science/network/network.json#sha256:19936f3a92304ac9f98ceb70629016d7087b422f23e9e3eb4f36a207a910e64e`（39 节点、40 边、7 分支、7 个能力节点/8 个探针；根初衷、N015/N026/N039、N034/N035/N037/N038 原型、失败修正链 N004/5→6、N007→8、N019–21→22、N030→31、开放 E6b/GAP-01、当前位置；63 条 `source_refs`/33 唯一引用均绑定固定 commit+path+SHA-256）。
- `science/network/query.py`：`dc8ee99ea83fdfacc9471a578195dd0f75e77605:science/network/query.py#sha256:77ed7274052e7618437e541bfe981cddee07934760a86f9710d223ef5ea7a76d`——只读查询/校验 CLI：`position/path/branches/refuted/capabilities/next/node/validate/verify-capabilities`。
- `science/network/test_network.py`：`dc8ee99ea83fdfacc9471a578195dd0f75e77605:science/network/test_network.py#sha256:3a514882041ca53d5611c70a8a21a3922c98b4efac77d995c58dc62836b1de24`。
- `science/network/README.md`：`dc8ee99ea83fdfacc9471a578195dd0f75e77605:science/network/README.md#sha256:a1465c8ebff50572480d14471d1bb7a6cea4b45a9f832ba059b3f016853d3d3b`。
- `science/README.md`、`README.md`、`CURRENT.md` 登记入口/阶段状态；未改保护文件/历史/基线/地图/子项目。

## 3. 复核与验证

- 独立上下文 AI 复核：`PASS`（限定基础设施范围；1/1 轮；I1 级，非外部人类/无前史远端独立窗口），见 [REVIEW.md](REVIEW.md)。复核逐一重算 33 唯一证据引用 0 错误；validate 可检出篡改 SHA；8 能力探针全 PASS；6 网络测试/5 工具单测/检查器通过。
- 产物树实际运行：
  ```text
  python3 -B science/network/query.py validate
  OK: network valid (39 nodes, 40 edges, 7 branches)

  python3 -B -m unittest science.network.test_network -q
  Ran 6 tests ... OK

  python3 -B tools/check_docs.py
  OK: links, evidence hash refs, node files and status tables valid

  python3 -B -m unittest tools.test_check_docs -q
  Ran 5 tests ... OK

  python3 -B science/network/query.py verify-capabilities
  PASS CAP_CHECKER (check_docs + unittest) / CAP_N026 / CAP_N039 /
       CAP_N034 / CAP_N035 / CAP_N037 / CAP_N038 (8 probes)
  OK: all capability probes passed
  ```
- 查询示例：`position` 输出根初衷、主线、开放问题 Q_E6B/Q_DOMAIN、R_PR001 refuted、7 stopped paths、7 branches、能力分类；`path --to R_PR001` 输出 ROOT→Q_DEF→C_DEF→Q_PR001→E_PR001→R_PR001；`branches` 输出主线/失败修正/原型/E6b/真实领域分支及原因；`refuted` 输出 N026 REFUTED 与 7 个 PARTIAL 停止节点；`next` 只列开放问题及分支，不排序/不自动选择。
- 复核非阻断注记：文档写“8 能力节点”实际为 7 能力节点/8 探针；`B_E6B.origin_refs` 含 `DEFINITION.md` 非节点 ID；原型分支措辞 N034–N038 应仅指 N034/N035/N037/N038；C_GOV 未引 N036；`verify-capabilities --id unknown` 退出 0；网络为种子、未迁移历史未逐项标 UNKNOWN/GAP，部分边为解释性上下文。

## 4. 结果裁定

- 工程/治理验收：`PASS`（限定范围：科研推演网络最小核心、只读查询/校验、能力探针与固定证据绑定；独立复核 1/1 轮 PASS；非外部人类/无前史窗口）。
- 科学/经验裁定：`N/A`（基础设施/上下文重建，不产生新经验主张；不证明 E6b/真实领域科学）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核对固定引用哈希、网络/查询/能力/测试/保护文件。
- 内部一致与外部/经验有效性分开：网络/查询/探针/检查器一致；AI 科学推演效果与真实领域有效性仍未验证。

## 5. 认识变化与规则影响

- 将当前科学状态从分散的文档/状态表收敛为可查询的科研推演网络：可追溯根初衷、主线、失败/停止路径、结果回流、能力清单与开放问题；首次明确区分“可执行验证能力”和“仅受控原型/历史记录”。
- 该网络不是自动选择科学问题的程序；下一步选择仍由 AI 基于上下文完成。
- 对现行规则影响：`提出修订`（新增科研上下文核心 `science/network/` 与查询/能力清单）；不改核心规范/基线/地图；旧记录保留。

## 6. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`，未 `REUSED`）；消费证据：委方对科研推演网络/初衷链的定义、N039 审计对真实能力边界的限制、现有节点固定证据；因该证据改变的决定：建立机器可读网络+查询+能力探针，而非继续自动算法/治理文档；失败/反例拒绝条件：若网络无法回答位置/路径/失败/能力、依赖聊天记忆或伪造边/能力，则本节点失败；本节点不构成跨问题复用。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N/A；来源：委方科研推演网络定义 + “执行裁决”；`line_transition`：`none`；本节点未改 `PROJECT_MAP.md`。

## 7. 能力增量、目标距离与下一步

- 能力增量：得到可运行、可查询、可校验的科研推演网络种子与 7 个能力节点（3 verified_available + 4 verified_prototype）；可回答当前主线/路径/失败原因/停止路径/能力/开放问题。未证明 AI 使用后科学选择质量提升，未迁移全部历史，未新增真实领域/机器科学能力。
- 目标距离：网络为种子（39 节点，非全部历史/长期积累）；E6b `partial`、MW-001 `RECORDED`、GAP-01 未开始、无 I2 无前史窗口；无真实领域科学；总目标仍有实质距离。
- 下一步：
  1. 修正复核注记（能力节点数、origin_refs、措辞、unknown capability 退出码、N036 归因）；
  2. 由 AI 在真实/半真实问题（PR001 后继或 GAP-01）上实际使用该网络进行下一初衷生成/选择，并记录反事实测试（改变/删除关键结果或能力，看 AI 下一步选择是否变化）；
  3. 用独立窗口只读网络回答“我们在哪/怎么来/哪条路被撞碎/还剩什么能力”，检验重建是否有效；
  4. 逐步迁移缺失历史/能力，不虚构边；不再把网络存在或探针通过当作科学能力。
