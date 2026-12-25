# N039 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对 N039 PR001 固定数据方法选择实验的评审；职责=保留 PASS 判定、独立复算、数值与限制；边界=不等同于外部人类/无前史独立窗口，不把 PR001 固定合成数据结果外推真实领域科学/E6b。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与 N039 起草/执行；只读检查预注册 `b4660038dd0cba9c7ab9570b83e787d662c4ba63` 与固定产物 `e7221769b9532b6464361517c0ee240948a9576e`；基线前 `1e27cb8a308cf2d4550a738f59ba50eb66c8643b`。
- 非外部人类审计、非无前史远端独立窗口（I1 级）；复核预算 1 轮，实际 1 轮；本轮 `PASS`（限定 PR001 固定数据/预注册判据）。

## 固定产物 SHA-256（`e7221769b9532b6464361517c0ee240948a9576e`）

- `PREREGISTRATION.md`：`44a7d4fdc25eb2e80b4a6f13dede600af605a23f3f5e705067d283ed2d55ed5a`
- `run_method_selection.py`：`71a20dc122d4c1a37ae79c6fb728c7b23e080ab1ec1b2a8aa44fd190bd0ea5c1`
- `results.json`：`833159760d989df0ee02fd9b1bbd9c28dbbb2a382443fd7517fc28c3e7648909`
- `EXPERIMENT.md`：`c165bab3195405f34784feb111241bcf22799fc39ace2db4560d44a3924dce83`

## 复核结果

**判定：`PASS`（限定范围：固定 PR001 数据与预注册方法选择判据）。**

- 预注册先于产物且字节未变；diff `1e27cb8..e722176` 仅改 `CURRENT.md`/`README.md` 与 N039 节点文件；保护文件/历史/子项目未改；README/CURRENT `PENDING` 与阶段 RESULT 一致。
- 脚本忠实实现：固定输入哈希核对一致；CSV 解析/方法实现（crude、ols_add、ols_interact、stratified 及 fallback）、5 折 `i%5`、仅观测 CV 选择、全观测重拟合 ATE、随机化留出基准、判据与预注册一致；未使用 `ground_truth`；无事后改方法/折/阈值。
- 独立复跑输出与提交 `results.json` 字节一致；独立 Fraction 复算全部数值一致：
  - crude CV MSE `1.544314`，ATE `1.086782`，abs err `1.010904`；
  - ols_add `1.132852`，`-0.554057`，`0.629935`；
  - ols_interact `1.174662`，`-0.612401`，`0.688279`；
  - stratified `1.174662`，`-0.612401`，`0.688279`；
  - d_rand `0.075878`；selected `ols_add`；3 项判据全真，`SUPPORTED` 正确。
- 产物树 `check_docs.py` 与 5 项单测通过；文档/JSON 数值一致，限制明确（PR001 固定合成数据、有限方法语法、误差仍约 0.63 远未接近 0.075878、非真实领域、未检验 A/E6b）。

## 非阻断注记（收尾/后续）

1. 二值 C 下 `ols_interact` 与 `stratified` 在四格齐全时代数等价，产生相同预测/CV/ATE；有效方法空间为 3 个不同方法，不是错误或预注册违规。
2. 失败路径（哈希不符/模型失败）以抛错/非零退出表示，未生成含 `INCONCLUSIVE` 的 JSON；预注册的失败编码偏隐式。
3. 阶段 RESULT 未含固定哈希、REVIEW、MW-001/线继承；收尾补全。
4. `result.json` 含 `ground_truth` 字段但脚本未读取；裁定只用观测 CV 与随机化留出差值。

## 复核结论

**`PASS`（限定范围：固定 PR001 数据与方法选择判据，产物 `e722176...`；I1 级独立上下文 AI，非外部人类/无前史窗口；不构成真实领域科学、开放方法发现或 E6b `met`）。**
