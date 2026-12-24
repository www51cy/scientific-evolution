# Scientific Evolution

> **对象契约**：类型=科学推演主仓库；初衷=让认识从唯一根问题出发，经判据、干预、反事实、约束和许可合法演化；职责=维护推演状态、事件账本、许可、禁令与纪律；边界=不承载第三方实现、不承载子项目实验细节、不预装结论；维护/验收见 [GOVERNANCE.md](GOVERNANCE.md)。

本仓库只保存科学推演本身。两个第三方实现和首个验收试验床作为 Git submodule 存在：

- [qlib](qlib/)：`https://github.com/www51cy/qlib.git`
- [nautilus_trader](nautilus_trader/)：`https://github.com/www51cy/nautilus_trader.git`
- [scientific_evolution_pilot](scientific_evolution_pilot/)：`https://github.com/www51cy/scientific-evolution-pilot.git`

子项目的实验协议、代码、数据、回测和原始证据留在各自仓库；主仓库只通过固定 commit、证据引用和事件记录消费它们。

## 阅读顺序

1. [CHARTER.md](CHARTER.md)：唯一根问题与边界。
2. [AGENTS.md](AGENTS.md)：执行约束与禁止事项。
3. [GOVERNANCE.md](GOVERNANCE.md)：状态、判据、约束、许可、禁令、纪律和校验规则。
4. [CURRENT.md](CURRENT.md)：当前状态的派生视图。
5. [PROJECT_MAP.md](PROJECT_MAP.md)：推演关系的派生视图。
6. [ledger/events.jsonl](ledger/events.jsonl)：唯一不可变历史账本。

## 当前阶段

根问题已按 [D001](decisions/D001-root-adjudication.md) 固定，主线 `M001` 已初始化。PR001 受控验收步骤 `S001` 已执行并裁定为 `REFUTED`：随机干预差值 0.075878，95% CI [-0.158995, 0.310750]，证据绑定 `scientific_evolution_pilot@52cd4c1`，独立复算通过。阴性记录 `N001` 已留存，后继缺口 `G002` 已产生；`G001` 仍未关闭。尚无机器能力、关系权重或真实领域科学结论。

校验命令：

```bash
python3 -B tools/check_state.py
python3 -B -m unittest tools.test_check_state -v
```
