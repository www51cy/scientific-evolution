# N038 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对 N038 全联合变化检测/查询 EIG 实验的评审；职责=保留 PASS 判定、独立复算、数值与限制；边界=不等同于外部人类/无前史独立窗口，不把合成结果外推真实领域科学/E6b。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与 N038 起草/执行；只读检查预注册 `a6c8e59506e75edec1cf5d06d546c06b4ee5bc3f` 与固定产物 `a15265b171cbeb625f3541f0d414a65cb6fba041`；基线前 `c879aa5ff20182274e3aaab50e715c4e3b05408f`。
- 非外部人类审计、非无前史远端独立窗口（I1 级）；复核预算 1 轮，实际 1 轮；本轮 `PASS`（限定受控合成阶段）。

## 固定产物 SHA-256（`a15265b171cbeb625f3541f0d414a65cb6fba041`）

- `PREREGISTRATION.md`：`af48eb147635f5c8a594f96f22bc5fab01c8f0079d6d8564166fb9dc9fec5637`
- `full_joint_change.py`：`4c4318ac6b941af43401d2166e03597c95816be2223ee84de45f8723b074e816`
- `results.json`：`412067ab1d4b51729b4ad887e6aa0c0e20ece10561984073cc2f11f97575b503`
- `EXPERIMENT.md`：`7ad5c35f1f17375ab1b8825224931d20a002dffde0a9b4f968cf235424b9c6f1`

## 复核结果

**判定：`PASS`（限定范围：固定受控合成任务与预注册判据）。**

- 预注册先于产物且字节未变；diff `c879aa5..a15265b` 仅改 `README.md`/`CURRENT.md` 与 N038 节点文件；保护文件/历史/子项目未改；README/CURRENT `PENDING` 与阶段 RESULT 一致。
- 脚本忠实实现：24 任务（12 静态、12 切换 c=4–7 各 3；随机规则；种子 38000+i）；1552 联合假设（16 静态 + 6×16×16 单切换），static/switch 先验各 0.5、假设内均匀；确定性预测/更新；全联合后验 EIG 查询（`1e-15` 并列、最小索引）；RandomQuery 同后验独立随机输入；StaticOnly 仅静态假设、被反驳停止；指标/判据与预注册一致，无硬编码/事后改判据。
- 独立复跑输出与提交 `results.json` 字节一致；独立重实现复算 72 行 per-task、世界聚合、判据/裁定一致：
  - Full 静态/切换 final-rule MAP 1.0/1.0，true final-rule 后验 0.990654/0.979167，MAP kind 1.0/1.0，真假设后验 0.897196/0.373710；
  - RandomQuery 0.666667/0.666667，后验 0.772231/0.651929，MAP kind 1.0/0.833333；
  - StaticOnly 切换 final-rule 0.0，4/12 任务显式反驳（`static_falsified_mean=0.333333`），其余未触及变化输入；
  - Full 切换 MAP change point 0.5（辅助指标）；9 项预注册判据全部满足，`SUPPORTED` 正确。
- 产物树 `check_docs.py` 与 5 项单测通过；文档/JSON 数值一致，限制明确（合成二输入、static/one_switch 模型族、T=10、至多一次变化、非真实领域、非开放方法发现、非 E6b met）。

## 非阻断注记（收尾/后续）

1. JSON `criteria` 9 键中 prereg #7 拆两项，#9 可复算性非 JSON 键（由字节一致复跑验证）；实质 9 项满足，映射非 1:1。
2. RESULT 摘要未写 true-hypothesis posterior 0.374（EXPERIMENT/JSON 有）；收尾可补。
3. StaticOnly 是弱对照：静态后验坍缩后 EIG 并列重复输入0，未触及变化输入的任务不反驳；不是广泛基线比较。
4. 切换空间按预注册含 `pre==post` 退化假设，静态任务保留 switch 后验质量（static MAP 1.0 但模型后验质量最高 0.897196）；限制模型后验解释。
5. `map_change_point_correct` 静态为 None；StaticOnly 切换真假设后验按构造 0；指标约定可显式说明。
6. 收尾需补固定哈希、REVIEW、状态 `PASS`/`SUPPORTED`；当前阶段 `PENDING` 正确。

## 复核结论

**`PASS`（限定范围：受控合成实验 `a15265b...` 与预注册判据；I1 级独立上下文 AI，非外部人类/无前史窗口；不构成真实领域科学、开放方法发现或 E6b `met`）。**
