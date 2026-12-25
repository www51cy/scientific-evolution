# N026 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对 N026 PR001 后继经验周期的评审；职责=保留判定、复算与固定证据；边界=不等同于外部人类/第三方审计，不把本实验等同于真实领域结论、E6b 完全满足或 MW-001 `REUSED`。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与 N026 起草/实施；只读审查预注册提交 `482b7efb902256706aa3842eefc093e734f385cd` 与固定产物提交 `ae3237dd16ab4c852b39ec6485d1663d6333eb10`；基线前提交 `8e4a79ef6c82886d633e0631364b8211e7a1085d`。
- 非外部人类或第三方审计；复核预算 1 轮，实际 1 轮，本轮 `PASS`（限定范围）。
- 复核期间未修改仓库；实验脚本只写 `/tmp/n026_review_results.json`；结束时工作区干净。

## 固定证据

- 预注册：`482b7efb902256706aa3842eefc093e734f385cd:nodes/N026-pr001-successor-cycle/PREREGISTRATION.md#sha256:1361a6fa36fef25eb6c642ee6b640888827ab922f0b894871bc8ca850fb44bf0`
- 产物 `run_pr001_adjustment.py`：`ae3237dd16ab4c852b39ec6485d1663d6333eb10:nodes/N026-pr001-successor-cycle/run_pr001_adjustment.py#sha256:c4bb5d0f2785dee9cb80070d6c30cd9290664e22fde79a8d4102d3f842b6720c`
- 产物 `results.json`：`ae3237dd16ab4c852b39ec6485d1663d6333eb10:nodes/N026-pr001-successor-cycle/results.json#sha256:c6e88ba801d5209b20f4a27e3a843641e095427b4231c7148527fa4584fb15f1`
- 产物 `EXPERIMENT.md`：`ae3237dd16ab4c852b39ec6485d1663d6333eb10:nodes/N026-pr001-successor-cycle/EXPERIMENT.md#sha256:ae302a2f1d7104e2fa8a73f61e053138bfaaf8e7f308308c9d2010977b770625`
- 阶段 `RESULT.md`：`ae3237dd16ab4c852b39ec6485d1663d6333eb10:nodes/N026-pr001-successor-cycle/RESULT.md#sha256:7d3c14dc73ed3ea372ab94e3d33c4ee3e2d37e4f59c36c8f2d85a59ccf4c4eed`

## 实际检查与复算

在固定产物提交上运行：

```text
python3 -B tools/check_docs.py
OK: links, evidence hash refs, node files and status tables valid
exit 0

python3 -B -m unittest tools.test_check_docs -q
Ran 5 tests in 0.429s
OK
exit 0
```

独立复算与重跑：

- 脚本重跑至 `/tmp/n026_review_results.json` 与提交的 `results.json` 字节一致；
- 独立 stdlib 复算：粗观测差 `1.086782`、随机化差 `0.075878`；调整后 `b=-0.5540572`、SE `0.2454339`、95% CI `[-1.0351076,-0.0730068]`；`|b-d_rand|=0.6299349`（0.629935）> 门槛 `0.510904`；条件 (i) 真、(ii) 假；按预注册规则 `REFUTED` 正确；
- 事后四格（C,X）样本数/均值独立核对一致，且未参与裁定；
- PR001 固定子项目 `52cd4c1cf7a5560c6321bbde7caf8c706b46727c` 未改；`BASELINE.md`、历史节点未改；预注册字节在产品提交中未变（`1361a6fa...`）；
- `ground_truth` 字段未被访问/用于裁定；脚本无网络、确定性、核验输入哈希。

## 逐项复核

1. **PASS — 预注册先于产物与范围**：`482b7ef` 仅预注册；`8e4a79e..ae3237d` 仅入口与 N026 文件；保护文件未改；无事后判据修改。
2. **PASS — 预注册完整性**：GOVERNANCE §3 必填字段、固定证据哈希、判据、否证、干预/反事实、预算/禁止事项、后继候选 A–D 记录与限制齐全。
3. **PASS — 脚本与复算**：OLS/SE/CI 与裁定规则正确；输入哈希校验；无 `ground_truth` 裁定；输出可复现；`REFUTED` 正确。
4. **PASS — 实验/结果报告**：数值与阴性结果准确保留；事后描述明确标注不参与裁定；无真实领域/E6b 完全满足/MW-001 REUSED 越界宣称。
5. **PASS — 入口状态一致**：README/CURRENT/HANDOFF N026 `PENDING` 与阶段 `REFUTED`、工程 `PENDING` 一致。
6. **PASS — 检查器与单测**：均通过。

## 非阻断注记（收尾处理）

1. 预注册/结果缺显式方法资产继承声明（`GOVERNANCE.md` §2.2）；收尾在 `RESULT.md` §7 增加 `MW-001 RECORDED` 消费与决定记录；预注册文件保持固定不改。
2. 阶段 `RESULT.md` 缺固定产物完整 commit+path+SHA-256 与复核命令；收尾补全。
3. `EXPERIMENT.md` 说 `ground_truth` “未被脚本读取”，实际 JSON 整文件加载但未访问字段；收尾记录精确措辞，固定证据不改。
4. 事后解释把负系数主要归因于稀疏格外推属 `INFERRED` 推测（层内粗差也均为负），不影响判据；收尾保留并加限制说明。
5. 预注册未列 `randomized.csv` 的显式哈希引用（脚本已校验、固定提交已记录）；收尾 RESULT 补全；预注册保持固定。
6. HANDOFF “N001–N026 已记录历史”与 N026 pending 状态行措辞略紧；收尾状态更新后消除。

## 复核结论

**判定：`PASS`（限定范围：预注册标准 1–6 与固定提交 `482b7ef`/`ae3237d`；独立上下文 AI 复核，非外部人类审计；不构成真实领域科学结论、E6b 完全满足或 MW-001 `REUSED`）。**
