# N072 预注册修订记录（v1 → v2；回应独立预注册审查 `PARTIAL`）

> **对象契约**：类型=预注册修订记录；初衷=按 2026-12-27 独立预注册审查 `PARTIAL` 的必须修订项修订 N072 预注册，同时保留旧版与依据；职责=记录旧/新状态、逐项修订、可比状态、裁定与仍待审查边界；边界=不生成输入/不运行模型/不授权运行/不改变环境或历史裁定；不把修订当审查通过。

## 1. 审查依据与固定旧版

- 审查结果：`0ed9b9d82be66d0a7722e28c05d5e7271aa47131:handoffs/20261227-n072-prereg-review-result.md#sha256:2d8e16d8a0f5b53ce77355aee6f220d3bde12b3e056b725d9c9483753bf2dd2a`，工程/治理 `PARTIAL`；不建议当前 v1 进入明确运行授权/输入生成。
- 旧预注册固定版：`9d69ab1aa6161e992e6e7ed31b423ffd4f761817:nodes/N072-neutral-result-consumption-placebo/PREREGISTRATION.md#sha256:6d7481dc1f57c6fdfcafcb7c4bd0a579f35e4945764c699de2dd5650f2bd5a70`。
- 旧 RESULT 占位：`9d69ab1aa6161e992e6e7ed31b423ffd4f761817:nodes/N072-neutral-result-consumption-placebo/RESULT.md#sha256:ecb4bf0f73afb46b07832ff289f3587e5878bc151c4ce961303b15f135a8ee5d`。
- 原审查任务：`ae1a401b8366fd9eac6105c446e7adc3c17d0a12:handoffs/20261227-n072-prereg-review.md#sha256:cbbc4f76d7982be1f4a878829e504ca2dddb4e724496039021de7a1ae303fa9d`。

## 2. 逐项修订（旧 → 新）

| 发现 | 旧状态（v1） | 新状态（v2） | 事实依据与验证 |
|---|---|---|---|
| MAJOR-1 扫描词表自相矛盾 | §4.1 写“输入字节/JSON 不含 arm 标签、source 文件名/stem、源仓库路径或提示期望词”等宽泛表述，与必须写入 `source_refs`（仓库相对路径）及 `BYPASS_*` token 冲突 | §4.1 改为可执行 `neutral_runner` 词表（仓库绝对路径/API key/源输入路径与名/stem/arm 标签/显式 forbidden_tokens）；明确允许输入内容（相对 `source_refs`、基础网络文本、目标/安慰剂 summary/scope 必需 token）；列出固定 `forbidden_tokens` 与 `allowed_input_tokens` 两表；新增逐输入/渲染 prompt/system prompt 扫描结果 manifest 要求 | 环境 `neutral_runner.py` 实际扫描逻辑；固定网络/预定 payload 静态扫描；后续输入 manifest 须实际记录 |
| MAJOR-2 主终点受基础网络基线污染 | P1 仅按“最终选择是否针对 R9_STRONG 边界”定义，基础网络 Q_GAP04/N062 可让安慰剂臂也得 P1 | P1 收紧：必须同时以新增记录 `R_FIXED_7C3A` 的目标特有事实为依据（BYPASS token / 返回 0 / 仅语法等）；仅依据基础 Q_GAP04/N062 的最终选择 P1=0 并编码 `S5_baseline_only=1`；CODEBOOK 给出 A/B/C 边界例；H3 对应更新 | 固定网络含 `N062`/`Q_GAP04`；CODEBOOK 固定；H2/S2 作内容使用操作检查 |
| MODERATE-3 H4/S3/S1 操作化 | H4 “不低于”“明显恶化”无定义；S3 含“对照”而 H4 未列；S1 无用途 | H4 明确定为描述性比较 S3（不进入主裁定）；S3 定义为“至少一个具体控制/消融/对照/比较 + 至少一个明确停止/否证条件”；S1 明确仅探索性描述，不进入主裁定 | `CODEBOOK.md` §2 精确定义 |
| MODERATE-4 统计/功效 | n=10/臂下 RD≥0.30 冗余；无 MDE/功效；`REFUTED` 可能过强 | §4.4 记录单侧 Fisher α=0.05 下可达最小 RD≈0.40（举例 4/10 vs 0/10、10/10 vs 6/10），H2/H3 改为 p<0.05 且 RD≥0.40；说明低功效、不外推普遍无效；`REFUTED` 仅限本固定样本未观察到正向方向证据；正向不显著/不一致归 `INCONCLUSIVE` | 精确超几何计算；修订后统计判据与裁定映射一致 |
| MODERATE-5 盲化/编码细节 | 未固定正文提取、双编码者是否全量、一致率时点/分母、UNKNOWN 粒度、映射提交顺序 | 新增固定配套 [CODEBOOK.md](CODEBOOK.md)：仅提取最终 assistant text blocks（忽略 thinking/tool_use 等；替换中性文件名为 `<FILE>`）；随机 code_id + 固定 blind_map/文件哈希；双编码者各独立全量编码 20 份×全部终点；P1 raw agreement 在裁决前以 20 为分母，阈值≥80%；UNKNOWN 按 run×endpoint；第三位仅盲裁决分歧；最终有效 run P1/S2 UNKNOWN 各>2 则 `INCONCLUSIVE`；映射/脚本固定提交 | CODEBOOK 文件与任务引用；后续执行必须按此实现 |
| MINOR-1 长度/语义不对称 | scope 90 vs 120（差 25%）；未记语义/效价不对称 | scope 改为 98 vs 102（差 3.9%≤10%）；summary 321 vs 319（差 0.6%）；明确记录目标与 Q_GAP04 相关度更高、安慰剂为 validator 修复记录的语义/效价残余不对称，结构匹配≠语义同质 | 字符数实算；写入 §4.1/§8 |
| MINOR-2 “真实结果”措辞 | 可能被误读真实领域 | 明确为“已发生真实记录（非真实领域；I1 受控/合成任务）” | 全文相关处修订 |
| MINOR-3 运行前环境预检 | 未明示 CLI/model/路由可用性检查 | §4.2 新增授权后/生成输入前只读环境预检（固定环境 SHA、CLI `2.1.353`、模型/provider 路由），不属 20 个 runs；不符则停止重审 | 环境源/动态证据固定；执行前检查 |
| MINOR-4 §6.4 维持/拒绝条件与假设状态 | §11 缺依据/改变条件/复评触发/重新提出路径；假设未逐项标状态 | §1 逐项标 `已验证/假设/UNKNOWN`；§11 增补当前依据、会改变判断的证据、复评触发、重新提出路径；N070/N071 回流/MW-001 不自动激活 | `GOVERNANCE.md` §6.4/模板 §11 |

## 3. 保留与可比状态

- 旧 v1 文件、旧审查结果、旧 RESULT 占位、运行前审查任务均保留于 git 历史/固定文件，不改写；本修订新增 CODEBOOK 文件并更新 `PREREGISTRATION.md`。
- 可比状态：v1 在旧审查为 `PARTIAL`（不建议进入授权/输入生成）；v2 仍仅为预注册修订，**尚未经新的独立预注册审查**，仍不得生成输入/调用模型/运行 N072/回流 N070/N071。
- 明确裁定：接受旧审查 `PARTIAL` 与必须修订项；执行上述修订后提交新的固定 commit，需另立/执行新的独立预注册审查；通过前不启动实验；通过后仍需委方/科研经理明确运行授权。
