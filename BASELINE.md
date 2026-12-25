# Baseline

> **对象契约**：类型=周期参照基线；初衷=为真实经验周期提供可复现的固定规则版本，同时保留有据升级/回退的演化能力；职责=记录各基线版本的固定文件与 SHA-256、升级/回退规则与记录表；边界=不是不可变公理、不替代 `CHARTER.md`/`DEFINITION.md`/`GOVERNANCE.md`、不是运行授权或状态机、不自动等于科学演化成果。

## 当前基线：v7

- 状态：`ACTIVE`
- 固定提交：`f8c5f21d26d07c15677e2b3803301f3886d237a1`
- 建立节点：N036（`nodes/N036-consistency-merge/`；承接 N032 审计合并修复 PROJECT_MAP 的 N030–N035 登记/v6 归因；经 N036 独立复核 PASS）
- 与 v6 差异：`PROJECT_MAP.md` 补登记 N030–N035 节点/关系、修正 v6 归因与 GAP-02（N036）；其余 7 个规范/执行/结构文件与 v6 相同。
- 说明：以下列出构成基线 v7 的规范、执行与关系图文件；每个引用的 SHA-256 对固定提交 `f8c5f21d26d07c15677e2b3803301f3886d237a1` 中的文件字节计算。`README.md`/`CURRENT.md`/`science/README.md` 为入口/派生视图，不列入规范基线；`BASELINE.md` 自身由节点与基线记录管理。

### 基线 v7 文件清单

- `f8c5f21d26d07c15677e2b3803301f3886d237a1:CHARTER.md#sha256:737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0`
- `f8c5f21d26d07c15677e2b3803301f3886d237a1:DEFINITION.md#sha256:6d2322521c622f1d16f338c835b726db272233e3657fcb653ec31f250bda9b6b`
- `f8c5f21d26d07c15677e2b3803301f3886d237a1:GOVERNANCE.md#sha256:fa4eb3aef1526f9e468c495dfa2d73a54a03f002900a7a4fe899fac71660bb01`
- `f8c5f21d26d07c15677e2b3803301f3886d237a1:STRUCTURE.md#sha256:272b8ce95b8952965fc0ebe19a0f6b19130208ca5b28e852527dba36ef87acfd`
- `f8c5f21d26d07c15677e2b3803301f3886d237a1:AGENTS.md#sha256:6e77337d10683cf413219e94bd4dc884c5ec6a85a22b21f7f31d57805d3bf950`
- `f8c5f21d26d07c15677e2b3803301f3886d237a1:HANDOFF.md#sha256:68fc159ae2bd4d69a69e8ce4deb50fccae6a2ae8459afd5d7664d7e1b553deef`
- `f8c5f21d26d07c15677e2b3803301f3886d237a1:templates/NODE.md#sha256:ce1c6652cbf50acd6275844f61f15f3f56d8f2b6dd35d203e388cf3fd678b15a`
- `f8c5f21d26d07c15677e2b3803301f3886d237a1:PROJECT_MAP.md#sha256:bc6fa1996d0171980eb86634c736485e1911e0656177ffe4db189cbdbbeb404c`

## 历史基线：v6（已被 v7 取代，保留可查）

- 状态：`SUPERSEDED`（原 v6 清单与哈希保留）
- 固定提交：`3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a`
- 建立节点：N031（`nodes/N031-baseline-v6-map-fix/`；承接 N030 PARTIAL，修正 N025/N029 地图归属；经 N031 独立复核 PASS）
- 与 v5 差异：`STRUCTURE.md` 增 `handoffs/` 职责（N025）；`HANDOFF.md` 的 handoff 单一写入/追加消费记录、写回目标澄清与基线通用引用（N024/N029/N030/N031）；`PROJECT_MAP.md` 补登记 N020–N026/N029、关系/GAP 与线归属修正（N030/N031）；其余 5 个规范文件与 v5 相同。
- 说明：以下列出构成基线 v6 的规范、执行与关系图文件；每个引用的 SHA-256 对固定提交 `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a` 中的文件字节计算。`README.md`/`CURRENT.md` 为入口/派生视图，不列入规范基线；`BASELINE.md` 自身由节点与基线记录管理。已知非阻断文字：`PROJECT_MAP.md` §3.2 仍有一处把 v6 建立归因写作 N030 的残留；v6 实际由 N031 在 N030 PARTIAL 后按规则建立，该文字随固定快照保留，后续按规则修订，不影响哈希核验。

### 基线 v6 文件清单

- `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a:CHARTER.md#sha256:737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0`
- `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a:DEFINITION.md#sha256:6d2322521c622f1d16f338c835b726db272233e3657fcb653ec31f250bda9b6b`
- `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a:GOVERNANCE.md#sha256:fa4eb3aef1526f9e468c495dfa2d73a54a03f002900a7a4fe899fac71660bb01`
- `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a:STRUCTURE.md#sha256:272b8ce95b8952965fc0ebe19a0f6b19130208ca5b28e852527dba36ef87acfd`
- `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a:AGENTS.md#sha256:6e77337d10683cf413219e94bd4dc884c5ec6a85a22b21f7f31d57805d3bf950`
- `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a:HANDOFF.md#sha256:68fc159ae2bd4d69a69e8ce4deb50fccae6a2ae8459afd5d7664d7e1b553deef`
- `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a:templates/NODE.md#sha256:ce1c6652cbf50acd6275844f61f15f3f56d8f2b6dd35d203e388cf3fd678b15a`
- `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a:PROJECT_MAP.md#sha256:d54b4de17168628a582798d94bb4fd460c1c2dbaf6215125c323103324a60c1c`

## 历史基线：v5（已被 v6 取代，保留可查）

- 状态：`SUPERSEDED`（原 v5 清单与哈希保留）
- 固定提交：`7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c`
- 建立节点：N023（`nodes/N023-science-collab/`；经 N023 独立复核 PASS）
- 与 v4 差异：新增 `science/` 科研资产层（`science/README.md`、`science/MULTI_WINDOW_COLLABORATION.md` `MW-001 RECORDED`）；`CURRENT.md` 改为科研事实/未解问题/方法资产/执行入口并保留节点状态表；`HANDOFF.md` 增加当前最小充分交接；`STRUCTURE.md` §2.3 定义 science 职责；`GOVERNANCE.md` §2.2 方法资产与跨轮继承；`AGENTS.md` 方法继承约束；`templates/NODE.md` §13 科研方法与继承；`PROJECT_MAP.md` §3.2 科研成果与方法资产；其余规范文件与 v4 相同。
- 说明：以下列出构成基线 v5 的规范、执行与关系图文件；每个引用的 SHA-256 对固定提交中的文件字节计算。`README.md`/`CURRENT.md` 为入口/派生视图，不列入规范基线；`BASELINE.md` 自身由节点与基线记录管理。

### 基线 v5 文件清单

- `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c:CHARTER.md#sha256:737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0`
- `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c:DEFINITION.md#sha256:6d2322521c622f1d16f338c835b726db272233e3657fcb653ec31f250bda9b6b`
- `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c:GOVERNANCE.md#sha256:fa4eb3aef1526f9e468c495dfa2d73a54a03f002900a7a4fe899fac71660bb01`
- `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c:STRUCTURE.md#sha256:7498abc56070d709cc5bf8ec3c9bc98ecfb3c96e0ab4f70fe73b5088318a9a27`
- `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c:AGENTS.md#sha256:6e77337d10683cf413219e94bd4dc884c5ec6a85a22b21f7f31d57805d3bf950`
- `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c:HANDOFF.md#sha256:b873b87f73f91a7615aab4d1b3d6838f4ce159d7edc195478576b040fee76010`
- `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c:templates/NODE.md#sha256:ce1c6652cbf50acd6275844f61f15f3f56d8f2b6dd35d203e388cf3fd678b15a`
- `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c:PROJECT_MAP.md#sha256:4ed89618e07b4ebcd263ce91093ed33855e5d5bbe8e92bce480270767cfbb076`

## 历史基线：v4（已被 v5 取代，保留可查）

- 状态：`SUPERSEDED`（原 v4 清单与哈希保留）
- 固定提交：`b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e`
- 建立节点：N022（`nodes/N022-state-cleanup/`；承接 N019/N020/N021 地图重画与证据修复，经 N022 独立复核 PASS）
- 与 v3 差异：`PROJECT_MAP.md` 改为科学演化系统自身演化真实关系图（根科学问题、主线 L001、分支 L002–L007、E/D/I/N 关系、GAP-01–06）；`GOVERNANCE.md` §6.3 与 `templates/NODE.md` §12 去除 `non_science_history`；`CURRENT.md`/`HANDOFF.md`/`README.md` 入口与待复核/升级表述统一为通用引用；其余规范文件与 v3 相同。
- 说明：以下列出构成基线 v4 的规范、执行与关系图文件；每个引用的 SHA-256 对固定提交中的文件字节计算。`README.md`/`CURRENT.md` 为入口/派生视图，不列入规范基线；`BASELINE.md` 自身由节点与基线记录管理。

### 基线 v4 文件清单

- `b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e:CHARTER.md#sha256:737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0`
- `b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e:DEFINITION.md#sha256:6d2322521c622f1d16f338c835b726db272233e3657fcb653ec31f250bda9b6b`
- `b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e:GOVERNANCE.md#sha256:d6d87491f87c305dd6725ff30d450a8792ac292b72373ab0d99a9f407ad3f0d1`
- `b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e:STRUCTURE.md#sha256:bc2de1a20fc745e2ef202943dd7225c1ec2b8b7517c0f4e49c8f50023f6ff559`
- `b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e:AGENTS.md#sha256:b1ebe98c92ddf4cf96effc668e5c31842978955a663dd215599a91ac97f74ba2`
- `b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e:HANDOFF.md#sha256:180d52c491944c8d4d8cb2e46b1420c1abc95c398f04e74a40a2947db1fc2cf4`
- `b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e:templates/NODE.md#sha256:359728c8deeef69241afa805b657d5b6789525998cc776bb5876836e2a397d96`
- `b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e:PROJECT_MAP.md#sha256:fe66c636564ddd2a55267a5522a7e753a6fea98b5be165bbdf1994771b6ca15e`

## 历史基线：v3（已被 v4 取代，保留可查）

- 状态：`SUPERSEDED`（原 v3 清单与哈希保留）
- 固定提交：`5eb0c5ffce4ad3c4b592d236eab5a95a296096e4`
- 建立节点：N018（`nodes/N018-map-lines/`；经 N018 独立复核 PASS）
- 与 v2 差异：新增 `PROJECT_MAP.md` 科学演化关系图（派生非权威，当前无科学主线/支线/候选线，N001–N017 为 `non_science_history`）；`GOVERNANCE.md` §6.3 加入主线/支线/候选线最小规则；`templates/NODE.md` 增加 §12 线与关系字段；`HANDOFF.md` 阅读顺序与状态同步；其余规范文件与 v2 相同。
- 说明：以下列出构成基线 v3 的规范、执行与关系图文件；每个引用的 SHA-256 对固定提交中的文件字节计算。`README.md`/`CURRENT.md` 为入口/派生视图，不列入规范基线；`BASELINE.md` 自身由节点与基线记录管理。

### 基线 v3 文件清单

- `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4:CHARTER.md#sha256:737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0`
- `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4:DEFINITION.md#sha256:6d2322521c622f1d16f338c835b726db272233e3657fcb653ec31f250bda9b6b`
- `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4:GOVERNANCE.md#sha256:163dd7ca2aa5be7217a9b4ddc9294cbb22218c34fed3d72b57cee160b3988d28`
- `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4:STRUCTURE.md#sha256:bc2de1a20fc745e2ef202943dd7225c1ec2b8b7517c0f4e49c8f50023f6ff559`
- `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4:AGENTS.md#sha256:b1ebe98c92ddf4cf96effc668e5c31842978955a663dd215599a91ac97f74ba2`
- `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4:HANDOFF.md#sha256:f231f2802ba5753dd5f8ca7a997ba284805a12cdcdcbe291defe6fcbcba3ee55`
- `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4:templates/NODE.md#sha256:e63fc664ee7b525a2c2f9c4d0f310305cce8fd5081afdf6425b98d587f3d2dbd`
- `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4:PROJECT_MAP.md#sha256:9a514d0496b1655e934f99b965b6bb90c44cb2fdbdb2e6b1b23c12f946729821`

## 历史基线：v2（已被 v3 取代，保留可查）

- 状态：`SUPERSEDED`（原 v2 清单与哈希保留）
- 固定提交：`61326bdac3bb10d535982f266fbe09c621cc9530`
- 建立节点：N017（`nodes/N017-autonomy-e6-fix/`；承接 N016 核心修订，经 N017 复核 PASS）
- 与 v1 差异：`CHARTER.md` 恢复“自主、持续”双维度目标（自主生成/选择后继 + 可核验出处）；`DEFINITION.md` 将 E6 拆为 E6a/E6b 并给出合成规则；`README.md`/`CURRENT.md` 入口与状态同步；其余规范文件与 v1 相同。
- 说明：以下列出构成基线 v2 的规范与执行文件；每个引用的 SHA-256 对固定提交中的文件字节计算。`README.md`/`CURRENT.md` 为入口/派生视图，不列入规范基线；`BASELINE.md` 自身由节点与基线记录管理。

### 基线 v2 文件清单

- `61326bdac3bb10d535982f266fbe09c621cc9530:CHARTER.md#sha256:737b1db92769f6754be382f292ce8dda1ac2110090555487a4306688e52074a0`
- `61326bdac3bb10d535982f266fbe09c621cc9530:DEFINITION.md#sha256:6d2322521c622f1d16f338c835b726db272233e3657fcb653ec31f250bda9b6b`
- `61326bdac3bb10d535982f266fbe09c621cc9530:GOVERNANCE.md#sha256:f2f3fbfde3c1abe20fea61519c5c70ec7448145067fc3c4784d1d104950f342d`
- `61326bdac3bb10d535982f266fbe09c621cc9530:STRUCTURE.md#sha256:bc2de1a20fc745e2ef202943dd7225c1ec2b8b7517c0f4e49c8f50023f6ff559`
- `61326bdac3bb10d535982f266fbe09c621cc9530:AGENTS.md#sha256:b1ebe98c92ddf4cf96effc668e5c31842978955a663dd215599a91ac97f74ba2`
- `61326bdac3bb10d535982f266fbe09c621cc9530:HANDOFF.md#sha256:d450a7d82e75a3e2d2578f236258b46683df91fc96abfdf9848062250cc241b1`
- `61326bdac3bb10d535982f266fbe09c621cc9530:templates/NODE.md#sha256:f7abd69744b696d877629c4f6bdd86aa6acafeacda379b339634d17b052e02a4`

## 历史基线：v1（已被 v2 取代，保留可查）

- 状态：`SUPERSEDED`（原 v1 清单与哈希保留）
- 固定提交：`9b106f949938ed8d486655993f1691b17f88d01c`
- 建立节点：N014（`nodes/N014-baseline-v1/`）
- 说明：以下列出构成基线 v1 的规范与执行文件；每个引用的 SHA-256 对固定提交中的文件字节计算。`README.md`/`CURRENT.md` 为入口/派生视图，不列入规范基线；`BASELINE.md` 自身由本节点与后续基线记录管理。

### 基线 v1 文件清单

- `9b106f949938ed8d486655993f1691b17f88d01c:CHARTER.md#sha256:9a2320468d9caadd76b7743f73ecf735ddeefd58591e98db17ae8f16450ce0d3`
- `9b106f949938ed8d486655993f1691b17f88d01c:DEFINITION.md#sha256:66e8171048b7cda6607fdea5dcf15914e4f64fa50213fe5c169f1ff646a0d767`
- `9b106f949938ed8d486655993f1691b17f88d01c:GOVERNANCE.md#sha256:f2f3fbfde3c1abe20fea61519c5c70ec7448145067fc3c4784d1d104950f342d`
- `9b106f949938ed8d486655993f1691b17f88d01c:STRUCTURE.md#sha256:bc2de1a20fc745e2ef202943dd7225c1ec2b8b7517c0f4e49c8f50023f6ff559`
- `9b106f949938ed8d486655993f1691b17f88d01c:AGENTS.md#sha256:b1ebe98c92ddf4cf96effc668e5c31842978955a663dd215599a91ac97f74ba2`
- `9b106f949938ed8d486655993f1691b17f88d01c:HANDOFF.md#sha256:9022082f59209dc4cd3ef4e66676fec97f50612c2373b57ec75c2498d9dc79ba`
- `9b106f949938ed8d486655993f1691b17f88d01c:templates/NODE.md#sha256:f7abd69744b696d877629c4f6bdd86aa6acafeacda379b339634d17b052e02a4`

## 基线的性质

- 基线是**一次周期的固定参照版本**，便于比较改前/改后、复现和定位证据；不是永久冻结的规则，也不是不可变公理。
- 基线内规则仍按 `GOVERNANCE.md` §6 可修订；修订必须产出新的基线版本（v2、v3…）并按下列升级规则记录。
- 基线不是运行授权、不替代治理裁定、不自动构成科学演化或认识增量；基线是否有用于真实科学周期，须由实际结果、反例和独立复核检验。

## 升级规则

从基线 `vN` 升级到 `vN+1`（或回退）须同时满足：

1. **出处**：来自真实周期中的具体缺口、失败、反例、阻塞或有用结果，或明确记录的上游/外部输入；不得因“想让框架更完整”而升级。
2. **旧/新差异与可比状态**：写明旧基线版本（commit + 文件哈希）与新版本（commit + 文件哈希）、变动对象与差异，保留旧版本可查。
3. **依据**：给出事实证据与必要反事实（若无此升级/若保留旧规则会怎样；新规则如何避免或改善）；不得以选择理由替代事实依据，也不得把选择伪装成事实。
4. **验证方法**：说明如何检验升级是否有效、何时算失败、是否需回归/盲评/复算。
5. **独立复核与显式裁定**：按 `GOVERNANCE.md` §3、§5 预注册并独立复核，记录工程/治理与科学/经验裁定；不得以记录完整或检查器通过代替效果验证。
6. **旧版保留**：不覆盖旧基线、旧证据、阴性结果与旧裁定；如需回退，同样按显式变更记录。

### 周期中途变更

- 一个真实经验周期默认固定使用某一基线版本；周期中途不得静默修改基线或判据。
- 若发现阻断性错误或反例必须中途变更：暂停周期并记录偏差、原因与旧/新版本；经显式裁定后新建基线版本，并决定重启周期、拆分分析或分别报告，不得把不同基线下的结果混为同一周期证据。

### 升级与回退记录

| 时间 | 旧基线 | 新基线 | 变动对象/差异 | 事实与反事实依据 | 验证方法 | 独立复核/裁定 | 提交 |
|---|---|---|---|---|---|---|---|
| 2026-12-25 | v1（`9b106f9`） | v2（`61326bd`） | `CHARTER.md` 恢复自主+出处双维度；`DEFINITION.md` E6→E6a/E6b+合成；`README/CURRENT` 同步 | 事实：N004/N006 以 `REPORTED` 会话输入删除自主且只做内部复核；X2 表明全外部指定但出处完整在旧 E6 可得 `met`；当前委方明确认同自主理解；原初来源 `UNKNOWN/REPORTED`。反事实：仅出处无法区分外部全指定与系统自主选择；新规则 E6b `not_met`→E6 `not_met` | X1–X4 盲评（X1 met/met/met；X2 met/not_met/not_met；X3 met/partial/partial；X4 na/na/na）+ N016/N017 独立复核 | N016 `PARTIAL`（入口问题）→ N017 独立上下文 AI 复核 `PASS`（非外部人类审计） | `61326bdac3bb10d535982f266fbe09c621cc9530` |
| 2026-12-25 | v2（`61326bd`） | v3（`5eb0c5f`） | 新增 `PROJECT_MAP.md` 与线记录格式；`GOVERNANCE` §6.3 主线/支线/候选线规则；`templates/NODE` §12 线与关系字段；入口/状态同步 | 事实：N001–N017 只能平铺为节点，旧 `eb39fae:GOVERNANCE.md` 的主线/支线在 `5aea496` 被删；当前无科学主线/支线/候选线。反事实：继续平铺无法表达支线开启/返回/变主线及旧主线归档；`PROJECT_MAP` 与模板字段可记录而不恢复旧许可/账本状态机 | 独立复核模拟“主线→支线→返回/晋升→旧主线归档”可记录；检查器与 5 项测试通过 | N018 独立上下文 AI 复核 `PASS`（非外部人类审计） | `5eb0c5ffce4ad3c4b592d236eab5a95a296096e4` |
| 2026-12-25 | v3（`5eb0c5f`） | v4（`b7d2f8d`） | `PROJECT_MAP.md` 改为科学演化系统自身演化关系图（L001 主线、L002–L007 分支覆盖 N001–N018、E/D/I/N 关系、GAP-01–06）；`GOVERNANCE §6.3`/`templates/NODE §12` 去除 non_science_history；入口待复核/升级表述通用化 | 事实：委方指出科学演化的演化本身就是科学演化，N001–N018 实为科学演化系统自身演化；N019/N020/N021 PARTIAL 记录保留。反事实：继续把根机制演化标为“非科学/空”会删掉科学演化对象；地图以证据关系表示主线/分支/反证/GAP | 地图线表 origin_ref/transition_ref、N001–N019 节点证据表、检查器与 5 项测试通过 | N019/N020/N021 依次 PARTIAL 停止 → N022 独立上下文 AI 复核 `PASS`（非外部人类审计） | `b7d2f8d5f4ba386e708494e7a4f7c9284a5ea92e` |
| 2026-12-25 | v4（`b7d2f8d`） | v5（`7c3554b`） | 新增 `science/` 科研资产层与 `MW-001`；`CURRENT` 改为科研事实/未解问题/方法资产/执行入口；`HANDOFF` 增当前最小交接；`STRUCTURE`/`GOVERNANCE`/`AGENTS`/模板加入 science 职责与方法跨轮继承；`PROJECT_MAP` 增科研成果/方法资产 | 事实：委方提供多窗口协作经验文档并要求落位；此前缺 `science/`，CURRENT/HANDOFF 偏状态/流程，方法跨轮继承未建。反事实：仅引用上游文档无法形成可继承科研资产与角色协作；补 MW-001/方法字段/科研入口可支持共同历史协作（仍待实际复用验证） | 独立复核核对 science 资产、CURRENT/HANDOFF 科研/交接内容、结构/治理/模板/地图一致性、保护文件未改；检查器与 5 项测试通过 | N023 独立上下文 AI 复核 `PASS`（非外部人类审计）；MW-001 仍 `RECORDED` 未 `REUSED` | `7c3554bea4ad2a5bc8c748e6afdc56a108c0ba6c` |
| 2026-12-25 | v5（`7c3554b`） | v6（`3c5940c`） | `STRUCTURE.md` 增 `handoffs/` 职责（N025）；`HANDOFF.md` 改 handoff 单一写入/追加消费记录与基线通用引用（N024/N029/N030/N031）；`PROJECT_MAP.md` 补登记 N020–N026/N029、关系/GAP 与 N025/N029 线归属修正（N030/N031） | 事实：N024–N029 修改/使用 `STRUCTURE.md`、`HANDOFF.md`、`PROJECT_MAP.md` 后，`BASELINE.md` 仍将 v5 标 ACTIVE 而当前文件哈希与 v5 清单不符；`PROJECT_MAP.md` 未登记 N020–N026/N029；N030 复核 PARTIAL 发现 N025/N029 线归属与固定结果冲突，N031 修正。反事实：继续保留 v5 ACTIVE 会让当前基线记录与 HEAD 规范文件不一致，地图缺节点使演化链无法恢复；不建立 v6 会持续误导后续节点/窗口 | 重算 8 个基线文件在固定 P 的完整 commit+path+SHA-256；独立上下文 AI 复核核对 N030 失败/阻断修复、地图归属与 HANDOFF 一致性、保护文件未改、检查器与 5 项测试通过；closure 后 8 文件与 v6 清单一致 | N030 复核 `PARTIAL` 停止、未建 v6 → N031 独立上下文 AI 复核 `PASS`（非外部人类/无前史独立窗口）；科学/经验裁定 `N/A` | `3c5940ca8a0bf8ee6f73f0459a9f9f398c97e37a` |
| 2026-12-25 | v6（`3c5940c`） | v7（`f8c5f21`） | `PROJECT_MAP.md` 补登记 N030–N035 节点/关系、修正 v6 归因为 N031、更新 GAP-02（N036）；其余 7 个规范文件与 v6 相同 | 事实：N030/N031 结果自述 L001 且 N032 审计确认 PROJECT_MAP 缺 N030–N035 登记、v6 归因误写 N030；N033 九项修订、N034/N035 当前复跑亦记录在 N036。反事实：不补登记则地图缺 N030–N035 且 v6 归因持续错误，后续窗口/关系图不可恢复；N036 合并修复并保留旧版 | 重算 8 个基线文件在固定 P 的完整 commit+path+SHA-256；独立上下文 AI 复核核对 N030–N035 归属/关系、v6 归因、N033 修订、N034/N035 脚本字节一致与检查器/5 项测试；closure 后 8 文件与 v7 清单一致 | N036 独立上下文 AI 复核 `PASS`（限定治理范围；非外部人类/无前史窗口）；科学/经验裁定 `N/A` | `f8c5f21d26d07c15677e2b3803301f3886d237a1` |

## 与检查器的关系

`BASELINE.md` 中的证据引用使用完整 commit + 路径 + SHA-256，受 `tools/check_docs.py` 校验；哈希一致只证明文件内容/版本一致，不证明基线规则正确或科学演化成立。
