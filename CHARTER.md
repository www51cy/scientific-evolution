# Charter

> **对象契约**：类型=根宪章；初衷=固定唯一初始问题与允许边界；职责=保存 `ROOT` 的状态、问题和边界；边界=不记录实验步骤、当前任务、推演图或临时结论；维护/验收见 [GOVERNANCE.md](GOVERNANCE.md)。

## 根状态

```text
ROOT_STATUS: UNRESOLVED
ROOT_QUESTION: null
ROOT_BOUNDARY: null
```

当前没有可执行的研究方向。任何实验、支线、机器能力写入或主线声明都必须在 `ROOT_DEFINED` 事件之后才能开始。

`ROOT` 只能通过追加 `ROOT_DEFINED` 事件一次性定义；它必须给出非空问题与非空边界。定义之前的空白是有效状态，不得用默认目标或预设路线填充。
