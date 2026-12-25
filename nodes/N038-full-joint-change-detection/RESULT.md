# N038 结果：未知变化时点/规则下的全联合模型选择与查询 EIG

> **对象契约**：类型=机制原型/受控实验节点结果；初衷=回应 N037 审计的设计耦合与边际并集 EIG 局限，检验全联合候选空间下的变化检测/查询选择；职责=记录预注册、实际输出、限制与裁定；边界=仅合成二输入布尔任务，不构成真实领域科学或 E6b `met`。

## 1. 预注册与固定版本

- 预注册：`nodes/N038-full-joint-change-detection/PREREGISTRATION.md`。
- 预注册提交：`a6c8e59506e75edec1cf5d06d546c06b4ee5bc3f`。
- 固定产物提交：`a15265b171cbeb625f3541f0d414a65cb6fba041`。
- 独立复核记录：见 [REVIEW.md](REVIEW.md)。

## 2. 实施与固定证据

- `full_joint_change.py`：`a15265b171cbeb625f3541f0d414a65cb6fba041:nodes/N038-full-joint-change-detection/full_joint_change.py#sha256:4c4318ac6b941af43401d2166e03597c95816be2223ee84de45f8723b074e816`
- `results.json`：`a15265b171cbeb625f3541f0d414a65cb6fba041:nodes/N038-full-joint-change-detection/results.json#sha256:412067ab1d4b51729b4ad887e6aa0c0e20ece10561984073cc2f11f97575b503`
- `EXPERIMENT.md`：`a15265b171cbeb625f3541f0d414a65cb6fba041:nodes/N038-full-joint-change-detection/EXPERIMENT.md#sha256:7ad5c35f1f17375ab1b8825224931d20a002dffde0a9b4f968cf235424b9c6f1`
- 预注册 SHA-256：`af48eb147635f5c8a594f96f22bc5fab01c8f0079d6d8564166fb9dc9fec5637`。

实际运行：

```text
python3 -B nodes/N038-full-joint-change-detection/full_joint_change.py \
  --output nodes/N038-full-joint-change-detection/results.json
```

实际汇总（12 任务/世界）：

| 世界 | 臂 | final rule MAP 正确率 | true final rule 后验 | MAP kind | 真假设后验 |
|---|---|---:|---:|---:|---:|
| 静态 | Full | 1.0 | 0.990654 | 1.0 | 0.897196 |
| 静态 | RandomQuery | 0.666667 | 0.772231 | 1.0 | 0.654850 |
| 静态 | StaticOnly | 1.0 | 1.0 | 1.0 | 1.0 |
| 切换 | Full | 1.0 | 0.979167 | 1.0 | 0.373710 |
| 切换 | RandomQuery | 0.666667 | 0.651929 | 0.833333 | 0.093935 |
| 切换 | StaticOnly | 0.0 | 0.0 | 0.0 | 0.0 |

- Full 切换辅助指标：MAP change point 正确率 0.5；真假设后验 0.373710（受观测等价/切分点歧义影响，非主判据）。
- StaticOnly 切换：4/12 任务显式反驳（`static_falsified_mean=0.333333`），其余因固定查询未触及变化输入而保持静态；最终规则正确率 0.0。
- 9 项预注册判据全部满足，阶段科学裁定 **`SUPPORTED`（仅限受控合成任务）**。

## 3. 复核与验证

- 独立上下文 AI 复核：`PASS`（限定范围；1/1 轮；I1 级，非外部人类/无前史远端独立窗口），见 [REVIEW.md](REVIEW.md)。复核独立复跑输出字节一致、独立重实现复算 72 行 per-task/聚合/判据一致、保护文件/历史未改。
- 产物树检查：
  ```text
  python3 -B tools/check_docs.py
  OK: links, evidence hash refs, node files and status tables valid
  exit 0

  python3 -B -m unittest tools.test_check_docs -q
  Ran 5 tests ... OK
  exit 0
  ```
- 复核非阻断注记：JSON 9 判据键与 prereg #7/#9 非 1:1；RESULT 摘要已补真假设后验 0.374；StaticOnly 是弱对照（静态后验坍缩后重复输入0，部分任务未触及变化输入）；切换空间含 `pre==post` 退化假设，静态任务保留 switch 后验质量；`map_change_point_correct` 静态 None；指标约定可显式说明。

## 4. 结果裁定

- 工程/治理验收：`PASS`（限定范围：预注册先于产物、脚本确定性可复算、判据未改、独立复核 1/1 轮 PASS；非外部人类/无前史窗口）。
- 科学/经验裁定：`SUPPORTED`（仅限：受控合成二输入布尔任务、static/one_switch 模型族、T=10、至多一次变化与预注册判据；不外推真实领域、开放方法发现或 E6b `met`）。
- 复核轮次与预算核对：1 / 1。
- 复核是否覆盖前提、继承假设与出处链：是；复核核对预注册、任务/模型/先验、脚本、结果、判据、保护文件与数值。
- 内部一致与外部/经验有效性分开：脚本/文档/结果一致；真实外部有效性未建立。

## 5. 认识变化与规则影响

- 相比 N037，解除“变化固定在第 5 次且与重复输入对齐”的耦合：任务随机 c=4–7/规则；候选空间完整联合 1552 假设；查询选择基于完整联合后验 EIG；Full 在静态/切换任务最终规则正确率 1.0、真规则后验约 0.98/0.99，优于 RandomQuery（0.667/后验 0.65–0.77）；StaticOnly 切换任务失败。
- 限制：合成二输入、候选仍为 static/one_switch 模型族、T=10、一次变化；切分点精确识别率仅 0.5、真假设后验 0.374；不是开放方法发现、真实领域科学或 E6b `met`。
- 对现行规则影响：`维持暂定`；不改规范/基线/地图。

## 6. 方法与线继承

- 继承方法资产：`MW-001`（`RECORDED`，未 `REUSED`）；消费证据：N037 审计关于设计耦合/边际 EIG 的批评、N033 E1–E6/反事实矩阵、N034/N037 对照经验；因该证据改变的决定：采用随机任务/变化时点、全联合后验 EIG 与随机查询/静态-only 对照；失败/反例拒绝条件：若 Full 不能优于随机/静态对照、静态任务错误偏向 switch、或切分/最终规则不可识别，则本机制失败；本节点不构成跨问题复用。
- `line_role`：`mainline`；`line_id`：`L001`；`parent_line`：N/A；来源：N037 审计下一步 + 委方“远端更新执行下一步裁决”；`line_transition`：`none`；本节点未改 `PROJECT_MAP.md`。

## 7. 能力增量、目标距离与下一步

- 能力增量：得到未知变化时点/规则下的全联合模型推断与查询 EIG 原型，显示相对随机查询/StaticOnly 的受控优势；未增加真实领域/机器能力，未证明开放科学/E6b。
- 目标距离：仍为合成任务、固定模型族/一次变化/10 查询；无真实领域数据、无开放候选问题/方法生成、无 I2 无前史窗口验证；E6b `partial`、MW-001 `RECORDED`、GAP-01 未开始；总目标仍有实质距离。
- 下一步：按审计 §7 把全联合推断/查询与“多候选问题/方法生成”迁移到真实/半真实任务（PR001 后继或 GAP-01），允许非预注册固定的候选问题/表示，并检验结果是否改变后续问题/方法选择；由无前史窗口复核；不再扩充纯治理或仅换参数的玩具。
