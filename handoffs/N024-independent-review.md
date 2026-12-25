# N024 独立复核任务：远端 handoff 发现与回写闭环修正

## 任务状态

`CLOSED`。独立复核结果由复核窗口直接提交到 `review/N024-independent-review`，提交 `db941cb0622e17882ca23fb0e8f8b8b8ec2faf63`；报告见 [N024 独立复核结果](https://github.com/www51cy/scientific-evolution/blob/db941cb0622e17882ca23fb0e8f8b8b8ec2faf63/handoffs/N024-independent-review-result.md)。PR #1 已合并到 main，合并提交 `a7f0977e813ff84764702f5b42c61a985aa253c0`。独立复核建议 `LIMITED PASS`；完整 main 工作树复跑通过后，N024 工程/治理最终裁定为 `PASS`（限定范围）。此前“报告记录 `tools.test_docs`、待复跑”的状态记录为误记，保留于历史并已在下方更正；详见 [N024 RESULT](../nodes/N024-handoff-relay-closure/RESULT.md) §7。

## 固定复核对象

- 仓库：`www51cy/scientific-evolution`
- 实施分支：`work/MW-001-handoff-relay-closure`
- **必须锁定的实施提交**：`24e1e4768a26711d249891496c0e11dbc30719bc`
- PR：[#1 N024: close remote handoff discovery and writeback gaps](https://github.com/www51cy/scientific-evolution/pull/1)
- 预注册：`nodes/N024-handoff-relay-closure/PREREGISTRATION.md`
- 阶段结果：`nodes/N024-handoff-relay-closure/RESULT.md`

若实施分支后续前进，复核仍以以上固定提交为对象；不得悄悄改用新 HEAD。若发现必须复核的变更发生在该提交之后，停止并要求重新指定固定对象。

## 复核角色与边界

- 角色：独立复核窗口；不得参与 N024 起草或实施。
- 只读复核固定提交；复核报告由复核窗口直接提交到自己的独立分支，不能由构造窗口代写后冒充复核者回写。
- 不合并 PR，不修改实施文件，不扩大 N024 范围。
- 声明独立性范围（例如独立上下文 AI 复核，非外部人类审计）。

## 必做检查

1. 核验固定 SHA、PR 分支和六项实施文件：`README.md`、`CURRENT.md`、`HANDOFF.md`、`handoffs/README.md`、N024 预注册与阶段结果。
2. 在固定提交检出后运行：
   ```bash
   python3 -B tools/check_docs.py
   python3 -B -m unittest tools.test_check_docs -v
   ```
3. 检查根入口是否能发现 handoff 索引；handoff 索引能否区分任务存在、结果形成、独立窗口直接回写和后继消费。
4. 检查 `HANDOFF.md`、`CURRENT.md` 是否仍存在“无待执行任务”与已登记任务冲突；确认无需自动 consumer/trigger 才能从远端读取任务。
5. 检查 N024 状态表与 `RESULT.md` 的 `PENDING` 一致；检查链接、节点文件和目录说明。
6. 明确指出哪些事实只是文档约定，哪些已由实际运行/提交证明；不得把文档修正等同于真实双窗口接力成功。
7. 保持 MW-001 `RECORDED`；不得因 N024 文档通过而改为 `REUSED`。

## 结果回写

- **更正（已由事实核验推翻前一“更正”）**：前段由 `28867cad70c39e3ee7c048a3a316184c54423bf3` 追加、称“原任务模板使用 `tools.test_docs`、独立报告沿用原拼写”的记录不成立。固定任务提交 `1eba228472fb8bfcc8fd14de4aedc8251c100ce3` 第 31 行与独立报告 `db941cb0622e17882ca23fb0e8f8b8b8ec2faf63` 第 23 行均写 `tools.test_check_docs`，仓库实际有 `tools/test_check_docs.py`，不存在 `tools/test_docs.py`。前一“更正”保留于 git 历史，不作为裁定依据。完整 main 工作树复跑结果与更正记录见 `nodes/N024-handoff-relay-closure/RESULT.md` §3、§7。

在独立分支新增 `handoffs/N024-independent-review-result.md`，至少记录：
- 实际读取的任务提交与被复核的完整实施 SHA；
- 独立性声明与复核范围；
- 两条检查命令的完整结果（未运行须明确说明）；
- 发现的问题、证据、裁定及限制；
- N024 工程/治理验收建议（`PASS` / `PARTIAL` / `FAIL` / `INDETERMINATE`）；
- 下一步裁定与距总目标距离。

提交并推送后，在 PR #1 留下结果分支/提交链接。不得直接更新构造窗口的实施分支。
