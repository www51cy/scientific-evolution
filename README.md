# Scientific Evolution

> **对象契约**：类型=科学推演主仓库；初衷=从空白开始，建设一个能够自主、持续实现科学演化的系统；职责=维护科研发生史、事件账本、判据、约束、许可和证据边界；边界=不承载第三方实现、不承载子项目实验细节、不预装结论；维护/验收见 [GOVERNANCE.md](GOVERNANCE.md)。

本仓库只保存科学推演本身。两个第三方实现和首个验收试验床作为 Git submodule 存在：

- [qlib](qlib/)：`https://github.com/www51cy/qlib.git`
- [nautilus_trader](nautilus_trader/)：`https://github.com/www51cy/nautilus_trader.git`
- [scientific_evolution_pilot](scientific_evolution_pilot/)：`https://github.com/www51cy/scientific-evolution-pilot.git`

子项目的实验协议、代码、数据、回测和原始证据留在各自仓库；主仓库只通过固定 commit、证据引用和事件记录消费它们。

## 阅读顺序

1. [CHARTER.md](CHARTER.md)：项目元目标、机器根问题与边界。
2. [AGENTS.md](AGENTS.md)：执行约束与禁止事项。
3. [GOVERNANCE.md](GOVERNANCE.md)：状态、判据、约束、许可、禁令、纪律和校验规则。
4. [CURRENT.md](CURRENT.md)：当前状态的派生视图。
5. [PROJECT_MAP.md](PROJECT_MAP.md)：推演关系的派生视图。
6. [history/PROVENANCE.md](history/PROVENANCE.md)：从元目标重建的节点发生史。
7. [templates/NODE.md](templates/NODE.md)：九问节点契约。
8. [ledger/events.jsonl](ledger/events.jsonl)：唯一不可变历史账本。

## 当前阶段

[D002](decisions/D002-provenance-audit.md) 已按九问重建 `N0–N4`，将项目元目标明确为“从空白开始，建设一个能够自主、持续实现科学演化的系统”，并采用九问节点契约。[D003](decisions/D003-evidence-and-hierarchy-review.md) 二次复核后确认：D002 方向有效但整体为有限通过（`PARTIAL`），并修正 N2/N3/N4 的证据边界、保持 `G004` 方案开放；D002/D003 仍待外部独立复核。现行机器 `ROOT` 仍由 [D001](decisions/D001-root-adjudication.md) 固定为机制验收问题，其与元目标的层级方案登记为 `G004`，不预设替换或迁移，未修改旧事件。

主线 `M001` 已初始化。PR001 受控验收步骤 `S001` 已执行并裁定为 `REFUTED`（仅限 PR001 合成基准）：随机干预差值 0.075878，95% CI [-0.158995, 0.310750]，证据绑定 `scientific_evolution_pilot@52cd4c1`；本地验证器复算、SHA256 校验与确定性重生成通过，工程复核为 `PARTIAL`（尚无 CI 或外部独立审计），阴性记录 `N001` 已留存。`G002` 保留为试验床局部缺口，不作为项目下一主线；`G001`、`G003`、`G004`、`G005` 仍未关闭。尚无机器能力、关系权重或真实领域科学结论。

校验命令：

```bash
python3 -B tools/check_state.py
python3 -B -m unittest tools.test_check_state -v
```
