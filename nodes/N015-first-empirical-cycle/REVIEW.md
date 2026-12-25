# N015 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对首个经验周期的评审与复现；职责=保留判定、重跑结果与固定证据；边界=不等同于外部人类独立审计。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与起草；只读检查预注册 `eda901afb7332ebc5f5c83504a29ff0c954edde1` 与产物 `59d723b0c11680beeeac256853dc4b9734ea3a90`。
- 非外部人类或第三方审计；预算 1 轮，本轮 `PASS`。

## 复核结论

**判定：`PASS`；科学/经验裁定：`SUPPORTED`（仅限预注册九类缺陷与固定快照 `9fa5214f9853cc477bcca5b4b726339bc42b168e`）。**

### 复核核验

- 预注册 `eda901a` 为产物 `59d723b` 父提交；产物未修改预注册；九类预测与判定规则未事后改写。
- 复核者实际重跑 `python3 -B nodes/N015-first-empirical-cycle/run_fault_injection.py`：退出 0，输出与 `results.json` `diff` 为空；CLEAN 退出 0；D1–D5 退出 1 且错误摘要匹配；D6–D9 退出 0。
- 隔离性：每例独立临时 detached worktree，`finally` 清理；重跑后无遗留 worktree、主工作区未污染；脚本无网络访问。
- `EXPERIMENT.md` 结果表与结果 JSON 一致；明确检查器不能替代独立复核、语义/来源审查；局限写明单一快照、人工注入、无外推、未测误报/跨版本、无因果主张。
- 受保护文件：`git diff --name-only 9fa5214 59d723b` 仅 README/CURRENT 与 N015 节点；基线 v1 七项、`BASELINE.md`、`tools/check_docs.py`、N001–N014、子项目未改；基线哈希重算一致。
- `python3 -B tools/check_docs.py` 与 5 项测试通过；预注册前状态一致。

### 非阻断观察

- `EXPERIMENT.md` 未显式写 Python/git/OS 版本；收尾在 RESULT 补充环境：Python 3.13.5、git 2.47.3、Linux 7.0.14-24-pve x86_64。
- D8 改动的是 BASELINE.md 的“固定提交”短哈希，而非文件级证据引用；符合预注册字面定义，未事后改判据。

### 固定证据（产物提交 `59d723b0c11680beeeac256853dc4b9734ea3a90`）

- `59d723b...:nodes/N015-first-empirical-cycle/PREREGISTRATION.md#sha256:5bd67da3474a844e720af884dc88341f8efbd035dc6c622968ac891f5fc9b42c`
- `59d723b...:nodes/N015-first-empirical-cycle/EXPERIMENT.md#sha256:8bb8d8a5d24bed953bf1f27ae31b09ebeb68f43186de8b2f8f4fe7fd6a07ae0b`
- `59d723b...:nodes/N015-first-empirical-cycle/results.json#sha256:e44c522fb980a68d135479583eae29bfa673c959bdb25b92e6bca516eee493d3`
- `59d723b...:nodes/N015-first-empirical-cycle/run_fault_injection.py#sha256:f2cda692c5299f56d3723c1950dd4178566608a4804c6353c44a66c2674be21b`
- 快照 `9fa5214...:tools/check_docs.py#sha256:8b49f157619109a090621bf26f48581571fbbae93e7e9e44a5b63e050e1952ed`
