# N036 独立复核记录

> **对象契约**：类型=复核证据；初衷=记录独立上下文复核者对 N036 合并一致性修复、N033 修订裁决与基线 v7 准备的评审；职责=保留 PASS 判定、复跑证据、哈希与非阻断注记；边界=不等同于外部人类/无前史窗口，不把治理修复当科学能力。

## 独立性说明

- 复核由独立上下文 AI 复核者完成，未参与 N036 起草/实施；只读检查预注册 `d81e9754b08984f70ef11a76fd38cc7467590782` 与固定产物 `f8c5f21d26d07c15677e2b3803301f3886d237a1`；基线前 `bc2d6aa1b3429f882d25bf4d1c13c3e16da614b0`。
- 非外部人类/无前史远端独立窗口（I1 级）；复核预算 1 轮，实际 1 轮；本轮 `PASS`（限定治理一致性范围）。

## 固定产物 SHA-256（`f8c5f21d26d07c15677e2b3803301f3886d237a1`）

- `PROJECT_MAP.md`：`bc6fa1996d0171980eb86634c736485e1911e0656177ffe4db189cbdbbeb404c`
- `CURRENT.md`：`1bfa2de80ca23ad838ded1de68f95e9ae0640d1ab81ed3f04a2dc61432f0f1da`
- `science/README.md`：`e2da773c5f484d465ef8d20b9b8dd0b112cd21a25f3fee7499ae0ef35cd75adb`
- `README.md`：`f51ca1cb87b66d26e3a080dea5606eff5801419524922048f562abcf45ef93f3`
- `nodes/N036-consistency-merge/N033-DESIGN-REVISION.md`：`3e184f462b4e8082bf6084978d95a8e373898b22902e468a654f59a036aab6d4`
- 阶段 `RESULT.md`：`2c2b6d2faf6e6249579e0f27b63be6e834f8084b0a40b139311c011dc6007ceb`

## 复核结果

**判定：`PASS`（限定范围；产品阶段 `PENDING`，v7 closure 仍待收尾）。**

- 预注册先于产物；diff `bc2d6aa..f8c5f21` 仅涉及 `CURRENT.md`/`PROJECT_MAP.md`/`README.md`/`science/README.md` 与 N036 三个文件；保护规范/历史/子项目/N033 DESIGN v0.1 未改；无新目录/平台/CI；入口 N036 `PENDING` 与阶段 RESULT 一致。
- `PROJECT_MAP.md`：L001 node_refs 与 §3.1 新增 N030–N035 行，均与各自 RESULT 的 `line_id=L001` 一致；新增五条 D/I 关系有固定引用且无虚构边；v6 归因已修正为 N031；GAP-02 注明 N034/N035 仅合成/玩具证据、E6b partial；旧记录保留。
- `CURRENT.md`/`science/README.md` 覆盖说明同步；`N033-DESIGN-REVISION.md` 覆盖 REVIEW 九项并逐项裁决，N033 DESIGN v0.1 字节未变、仍提案非权威；无 `SYSTEM_MODEL.md`。
- 产物树实跑：
  - `check_docs.py` OK；5 项单测 OK；
  - N034 脚本输出与提交 `results.json` 字节一致（SHA-256 `4832db7e...`），`SUPPORTED`；
  - N035 脚本 `results.json`（`59fe8a2b...`）与 `trace.md`（`1fe79dbd...`）字节一致，`SUPPORTED`。
- 基线 v7 closure 可行：8 文件哈希在 P 已核对（7 个同 v6，`PROJECT_MAP.md` 变 `bc6fa199...`）；closure 只改 `BASELINE.md`/`CURRENT.md`/`README.md`/`RESULT.md`/`REVIEW.md`，不碰 8 文件；计划满足 BASELINE 升级规则（旧/新、事实/反事实、验证、复核、旧版保留）。
- 未发现越界宣称；N036 为治理一致性维护，不产生科学能力。

## 非阻断注记（收尾/后续）

1. `CURRENT.md` line 22 称 N029–N036 已登记，而 `PROJECT_MAP` 登记仅到 N035；closure 应澄清“N036 自身未入地图”。
2. `N033-DESIGN-REVISION.md` 第 9 项写 N030–N036 地图覆盖，P 实际只登记 N030–N035；后续措辞收紧。
3. `CURRENT.md`/`science/README.md` 已用现在时写 N036 建立 v7；closure 必须实际写入 v7 后才成立。
4. `RESULT.md` 阶段 §3 未来时需在 closure 补实际复跑/复核输出。
5. `PROJECT_MAP` §3.2 行名“v1–v5”覆盖 v6/v7 内容；后续地图修订可整理。
6. 脚注 PARTIAL 列表未含 N032（其行准确）；后续可补。

## 复核结论

**`PASS`（限定范围：N036 工程/治理一致性范围，固定产物 `f8c5f21...`；I1 级独立上下文 AI，非外部人类/无前史窗口；不采纳 N033、不证明科学能力；v7 待 closure）。**
