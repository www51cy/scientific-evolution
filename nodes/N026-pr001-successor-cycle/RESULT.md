# N026 结果：由 PR001 阴性结果驱动的后继经验周期（C 调整检验）

> **对象契约**：类型=研究/经验节点结果；初衷=在 PR001 固定数据上检验由前序阴性结果与观测/随机化差异引出的后继问题，并记录后继生成/选择；职责=记录实施、证据、复核与裁定；边界=仅限 PR001 固定合成数据与预注册线性调整规则，不宣称真实领域科学结论、E6b 完全满足或科学演化能力。

## 1. 预注册与固定版本

- 预注册：`nodes/N026-pr001-successor-cycle/PREREGISTRATION.md`。
- 预注册提交：`482b7efb902256706aa3842eefc093e734f385cd`。
- 固定产物提交：`ae3237dd16ab4c852b39ec6485d1663d6333eb10`。
- 预注册固定引用：`482b7efb902256706aa3842eefc093e734f385cd:nodes/N026-pr001-successor-cycle/PREREGISTRATION.md#sha256:1361a6fa36fef25eb6c642ee6b640888827ab922f0b894871bc8ca850fb44bf0`（产物提交中字节相同，无事后判据修改）。
- 独立复核记录：见 [REVIEW.md](REVIEW.md)。

## 2. 实施与固定产物证据

- `run_pr001_adjustment.py`：只读 PR001 固定 CSV 与 `result.json`，核验输入 SHA-256，按预注册 OLS/CI/裁定规则运行；`ae3237dd16ab4c852b39ec6485d1663d6333eb10:nodes/N026-pr001-successor-cycle/run_pr001_adjustment.py#sha256:c4bb5d0f2785dee9cb80070d6c30cd9290664e22fde79a8d4102d3f842b6720c`。
- `results.json`：`ae3237dd16ab4c852b39ec6485d1663d6333eb10:nodes/N026-pr001-successor-cycle/results.json#sha256:c6e88ba801d5209b20f4a27e3a843641e095427b4231c7148527fa4584fb15f1`。
- `EXPERIMENT.md`：`ae3237dd16ab4c852b39ec6485d1663d6333eb10:nodes/N026-pr001-successor-cycle/EXPERIMENT.md#sha256:ae302a2f1d7104e2fa8a73f61e053138bfaaf8e7f308308c9d2010977b770625`。
- 固定输入（子项目 `scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c`）：
  - `scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c:preregistrations/PR001.md#sha256:a01e623206dd263019e2f2bf030ac4dd42dcca4e8e560715888615f7bb2203ab`
  - `scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c:evidence/PR001/observational.csv#sha256:77910e24d858e96f987ec379951f50738ff895bfc94baf3a40dbfe09964c041f`
  - `scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c:evidence/PR001/randomized.csv#sha256:030488ae2f9dede1a4799313395f4ada4746c306dbbfcc3fc637ca80ffd6177e`
  - `scientific_evolution_pilot@52cd4c1cf7a5560c6321bbde7caf8c706b46727c:evidence/PR001/result.json#sha256:5e7d49fc84dd274c4fd25f98c809fbe78229e00adcda20374e775f1025be2d34`

## 3. 实际结果与复核证据

- 实际运行：
  ```text
  python3 -B nodes/N026-pr001-successor-cycle/run_pr001_adjustment.py \
    --output nodes/N026-pr001-successor-cycle/results.json
  ```
  得到：观测粗差 `1.086782`，随机化差 `0.075878`；调整后 `b=-0.554057`，SE `0.245434`，95% CI `[-1.035108,-0.073007]`；与随机化差值绝对差 `0.629935 > 0.510904`；条件 `CI_high<0.5` 真、收缩门槛假；科学裁定 **`REFUTED`**。
- 独立上下文 AI 复核：`PASS`（1/1 轮预算；非外部人类审计），见 [REVIEW.md](REVIEW.md)。复核重跑脚本输出字节一致、独立复算数值一致、`REFUTED` 正确；子项目/基线/历史未改；预注册字节未变；`ground_truth` 未被访问用于裁定。
- 复核时在固定产物提交运行：
  ```text
  python3 -B tools/check_docs.py
  OK: links, evidence hash refs, node files and status tables valid
  exit 0

  python3 -B -m unittest tools.test_check_docs -q
  Ran 5 tests in 0.429s
  OK
  exit 0
  ```

## 4. 解释、限制与复核注记处理

1. 预注册假设在该固定数据与判据下未获支持：线性 OLS 调整 `C` 后 `b` 偏负，未达到与随机化差值 `0.075878` 的收缩门槛；阴性结果原样保留。
2. 事后四格（C,X）计数/均值（`INFERRED`，不参与裁定）：(0,0) n=96 mean -0.042794；(0,1) n=15 mean -0.474465；(1,0) n=6 mean 2.320343；(1,1) n=83 mean 1.482536；正性/重叠支撑有限是可能解释之一，但层内粗差也为负，不能据此确认因果原因。
3. 仅限 PR001 合成数据与预注册 OLS 规则；随机化差值本身有抽样误差；不能外推为“C 调整无效”的一般结论或真实领域发现。
4. 复核注记：`ground_truth` 字段随整份 JSON 被加载但未被访问/用于裁定；预注册未显式列 `randomized.csv` 哈希（脚本与本节已核验）；固定证据文件未改，以上已在收尾记录中说明。
5. 未证明真实双窗口消费、MW-001 `REUSED` 或系统自主科学演化能力。

## 5. 结果裁定

- 工程/治理验收：`PASS`（实验可复现、预注册先于产物、判据未改、阴性结果保留、独立复核 1/1 轮 `PASS`；不含外部人类审计）。
- 科学/经验裁定：`REFUTED`（仅限：PR001 固定合成数据上“OLS 调整 C 后达到预注册收缩与阈值条件”的假设；待后继问题检验）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核验 PR001 固定哈希、预注册、脚本、判据、保护文件与候选选择记录。
- 内部一致与外部/经验有效性分开：脚本/文档/检查器一致且可复算；仅限受控合成数据，外部领域有效性未建立。

## 6. 认识变化

- 新增认识：在 PR001 固定观测臂中，虽然按 `C` 调整后系数从粗差 `1.087` 明显改变，但经典 OLS 调整为 `-0.554`（95% CI `[-1.035,-0.073]`），未达到预注册“接近随机化差值 0.076 且至少收缩 0.5”的条件；简单 OLS 调整在该稀疏重叠数据上并非可靠地复现随机化基准。
- 保留的反证/阴性：预注册预期 `SUPPORTED` 未成立；记录为 `REFUTED`，作为后续关于重叠/正性、分层估计与估计器选择问题的出处。

## 7. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`）；消费证据：PR001 固定预注册/结果与 N015 受控经验周期格式（固定输入、预注册判据、可复算、保留阴性）；因该方法/证据改变的决定：采用固定数据与前置判据而非事后叙事，记录后继候选 A–D 与选择依据；失败/反例拒绝条件：若判据事后修改或只保留阳性结果，则本节点证据无效；MW-001 未 `REUSED`。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N/A；来源：PR001 结果 + `GAP-01/GAP-02`；`line_transition`：`none`；本节点不改 `PROJECT_MAP.md`，关系以固定节点证据为准。

## 8. 对现行规则影响与 E6b 边界

- 对现行规则影响：`维持暂定`（不改定义/治理/基线）；本实验为 GAP-01/02 提供一次真实固定数据经验周期和后继生成/选择记录，但不裁定 E6b 已满足。
- 后继选择记录（实施前，见预注册 §1）：候选 A（PR001 C 调整，本节点）、B（检查器 D6–D9 扩展）、C（真实第二窗口消费，当前 `UNKNOWN` 不可用）、D（仅结构/基线文档）；系统以“消费固定前序结果、本地有数据与干预基准、可证伪、无需外部数据/窗口”为明示依据选 A。外部触发未指定具体问题；该记录是否足以支持 E6b `met`/`partial` 仍需独立过程评估，本节点不自我裁定。

## 9. 能力增量、目标距离与下一步

- 能力增量：首次在固定子项目数据上完成一个由前序阴性结果直接引出的后继经验周期，并保留阴性结果；未增加机器能力或证明自主科学演化。
- 目标距离：仍无真实领域数据/外部有效性；E6b 未裁定；MW-001 未 `REUSED`；真实第二窗口消费未证明；距离“自主、持续实现科学演化”仍有实质距离。
- 下一步出处：本节点 `REFUTED` + 稀疏重叠描述引出后继候选——预注册检验重叠/正性诊断与分层/匹配估计（或更大样本/不同估计器）能否在 PR001 数据上复现随机化基准，并保留阴性；另需真实第二窗口消费 `main` 根入口记录。未获新指派前窗口默认只读。
