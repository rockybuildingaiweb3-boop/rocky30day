# Second Look · 说了 yes，究竟同意了哪一次？

[返回 DAY2](../../DAY2/README.md) · [项目总览](README.md) · [程序](SecondLook.java) · [重放输入](day02-replay.txt) · [电话验收场景](CALLS.md) · [Twilio 规则](https://twilio.devpost.com/rules)

**2026-12-31　19:00–20:30、20:45–22:15 PT**　今天用同一笔虚构咖啡店消费练习“询问、同意、建单”三个动作。白天核对状态和余额，晚上核对回复、版本和工单数。只做离线演练。

## 07　19:00–20:30　先辨认交易，再读程序

**19:00–19:15｜画出四笔交易。** 给 A、B、C 画三张同额卡片，圈出已入账的两张，在旁边加一张不同金额的 D。把“金额相同”和“已经入账”当成两个独立判断。

| 编号 | 金额 | 入账状态 | 练习用途 |
|---|---:|---|---|
| A | $42.80 | POSTED，已入账 | 第一笔 |
| B | $42.80 | PENDING，待入账 | 同额但仍需等待 |
| C | $42.80 | POSTED，已入账 | 与 A 一起可询问是否复核 |
| D | $18.70 | POSTED，已入账 | 排除不同金额的组合 |

这里用“不同编号、金额相同、都已入账”作为**本原型的候选规则**。它只能筛出需要人工检查的组合，不能认定重复扣款，也不发起退款。

**19:15–19:40｜本地验证。** 从仓库根目录进入竞赛项目。若已单独下载文件，在含 `SecondLook.java` 的目录运行后三行即可。

```sh
cd competitions/twilio-voice-ai
java SecondLook.java
java SecondLook.java test
java SecondLook.java play
```

第一条 Java 命令跑固定示例，第二条运行 18 项检查，第三条进入逐行输入模式。`status` 中的 `pair` 表示已建单的交易对，等待确认时它仍显示 `-`。用 `reset` 开始新会话，`exit` 退出。

**19:40–20:05｜先预测，再逐行输入。** 每组开始都输入 `reset`。每执行一步，记版本号、回复以及工单数。用户说的话可以自然表达，终端只接受这些简写指令。版本号在实际设计中应由系统关联，用户无需口述。

| 要验证的情况 | 按顺序输入，每个箭头表示一次回车 | 你认为最后能否建单 |
|---|---|---|
| 待入账 | `pair A B` → `yes 1` | ____ |
| 同一笔重复点选 | `pair A A` → `yes 1` | ____ |
| 金额不同 | `pair A D` → `yes 1` | ____ |
| 明确同意并重试 | `pair A C` → `yes 1` → `yes 1` | ____ |
| 被打断后迟到 | `pair A C` → `stop` → `yes 1` | ____ |

<details>
<summary>看五组对照，重点核对第四组</summary>

1. CHECK_LATER → NOT_READY，0 单。B 待入账。
2. SAME_ITEM → NOT_READY，0 单。没有第二笔交易。
3. DIFFERENT_AMOUNTS → NOT_READY，0 单。不满足本原型的候选规则。
4. ASK v1 A+C → FILED A+C → ALREADY_FILED，依次 0、1、1 单。
5. ASK v1 A+C → INTERRUPTED → STALE，0 单。打断后升为 v2。

</details>

**20:05–20:30｜排练双语对话。** 先读英语，再用自己的中文说一遍，保留关键信息。试着在助手播报中间打断，纸面记下应停止的旧语句。

> Caller — Why do I see two charges for forty-two eighty? I mean A and B.  
> Agent — B is still pending. I can’t tell whether this is a duplicate.  
> Caller — Wait, I meant A and C.  
> Agent — A and C have both posted. Would you like me to request a manual review of those two charges?  
> Caller — Actually, no.  
> Agent — Understood. I haven’t filed a review.

中文可以这样复述。“您改成了 A 和 C。两笔都已入账，金额相同。需要我把这两笔交给人工复核吗？”听到拒绝后明确答复“好的，没有提交复核单。”这段对话即使非常流畅，最后建单仍然是失败。

20:30–20:45 离开屏幕。回来先不看答案。

## 08　20:45–22:15　改口、拒绝、迟到和重试

**20:45–21:10｜手写一张状态表。** 下方是一个连续会话。列出每一步之后的版本、待确认对象、回复、累计单量。重点圈出两个问题，选不到 X 时原来的确认还有效吗？明确拒绝后，下次有效提问究竟是哪一版？

```text
reset
pair A C
pair A X
yes 1
yes 2
pair A C
no 3
yes 3
pair C A
yes 4
yes 5
yes 5
status
exit
```

**21:10–21:35｜回放并找第一个差异。** 逐行输入上面的命令，或用同目录的重放文件。以下两条命令按自己的终端选一个。

```sh
# macOS / Linux / Windows cmd
java SecondLook.java play < day02-replay.txt
```

```powershell
# Windows PowerShell
Get-Content .\day02-replay.txt | java SecondLook.java play
```

<details>
<summary>核对每次状态变化与错误原因</summary>

| 输入 | 版本 | 待确认 | 回复 | 累计单量 |
|---|---:|---|---|---:|
| reset | 0 | 无 | 初始状态 | 0 |
| pair A C | 1 | A+C | ASK v1 A+C | 0 |
| pair A X | 2 | 无 | UNKNOWN | 0 |
| yes 1 | 2 | 无 | STALE | 0 |
| yes 2 | 2 | 无 | NOT_READY | 0 |
| pair A C | 3 | A+C | ASK v3 A+C | 0 |
| no 3 | 4 | 无 | NO_CONSENT | 0 |
| yes 3 | 4 | 无 | STALE | 0 |
| pair C A | 5 | C+A | ASK v5 C+A | 0 |
| yes 4 | 5 | C+A | STALE | 0 |
| yes 5 | 5 | 无 | FILED C+A | 1 |
| yes 5 | 5 | 无 | ALREADY_FILED | 1 |
| status | 5 | 无 | v5 &#124; reviews=1 &#124; pair=C+A | 1 |

`select` 在检查编号前先提升版本并清空候选。听不懂改口时也不能继续信任旧问题。`STALE` 表示回答属于另一轮，`NOT_READY` 表示轮次虽对但没有可确认的对象。`no 3` 内部调用 `interrupt`，所以版本先到 4，再选 C 和 A 才是 5。

只看最终 1 单会漏检。若程序在 `yes 1` 就误建单，最后也可能是 1。第一张工单必须恰好出现在第一次 `yes 5`，而且只能是 C+A。

</details>

**21:35–21:50｜做一次反向实验。** 保留原始文件，只在草稿中把第一次 `yes 5` 改成 `no 5`，保留第二次 `yes 5`。先预测工单数再运行。若时间富余，把 `pair A X` 移除并重新计算后续版本，观察为什么不能机械地沿用旧编号。

<details>
<summary>查看改一行后的结果</summary>

`no 5` 取消当前候选并升到 v6。接着 `yes 5` 返回 STALE，最后是 `v6 | reviews=0 | pair=-`。这说明即使内容、说话者和交易对都相同，旧同意也不能复活。

</details>

**21:50–22:05｜录两遍 30 秒英文开场。** 第一遍照读，第二遍只看“A、X、过期、重选、一次”。把真实演示时的操作留给听众看。

> Two charges look identical. A caller asks about A and C, then corrects C to an unknown transaction. Watch what happens when the old yes arrives. The assistant ignores it. Now the caller selects the right pair and confirms again. We get one review, even if the confirmation arrives twice. This is a local simulation with fictional transactions.

**22:05–22:15｜收工。** 写一行“首次建单发生在 ____，重复确认后共 ____ 单，拒绝分支 ____ 单”。再写明实拨、语音识别、停止播报延迟、进程重启与持久化都未由这次本地实验验证。明天把“识别来电、查询交易、创建工单”分别交给哪一层？

**竞赛边界**　以上是 AI 辅助教学和本地验证。正式 Track 1 需要真实的 Twilio 语音接入和评委可用的拨测方式。按[官方规则](https://twilio.devpost.com/rules)另行核对资格、开源、英文材料和测试条件。当前练习不代表已报名、拨测或提交。DeveloperWeek 的 [Last 120](../developerweek-2027/README.md) 留在后续赛程，今日不分走时间。
