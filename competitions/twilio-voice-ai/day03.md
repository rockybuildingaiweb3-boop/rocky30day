# Second Look · 一张工单也可能建错了

**DAY3 · 2027-01-01 · 19:00–20:30 与 20:45–22:15 PST**

[白天课表](../../DAY3/README.md) · [DAY2](day02.md) · [Java 原型](SecondLook.java) · [三组输入](day03-replay.txt) · [自动核对](check_day03.py) · [实拨验收表](CALLS.md) · [工程计划](BUILD.md)

DAY2 练过先撤销、再等旧回答。今天把旧回答再延迟一步，等下一道新问题已经问出口才让它到达。**最终都只有一张单，怎么证明它是在正确的那个瞬间创建的？**

<a id="s7"></a>
## 07　19:00–20:30　把“改口”写成可以验证的需求

**19:00–19:15　选定一个来电者。** 假设有人在咖啡店看见三笔 42.80 美元记录。A 和 C 已入账，B 待入账，另有 D 为已入账的 18.70 美元。今天只解决「来电者想请人核查两笔已入账的同额交易，途中改变主意」。同额只是筛选线索，练习不判定真实重复扣款、不承诺退款。

**19:15–19:40　按下表画三层。** 先遮住最后一列，自己填“什么情况必须停下”。注意，终端中手写的版本号代表测试事件，来电者不需要说出版本号。

| 层 | 输入与职责 | 输出与禁止动作 |
|---|---|---|
| 语音与对话 | 识别选择、打断和明确答复。每次提问记住会话和原始版本。 | 提交选择或回答事件。打断时停止旧播报，无法归属的回答要求澄清。不能直接写单。 |
| 查询与候选判断 | 读取合成交易。收到更正先撤销旧候选，再核对编号、金额、入账状态。 | 不符合条件就解释原因。符合时只问是否复核，返回带版本的提问。 |
| 工单与确认 | 核对同一会话、同一版本、候选仍有效、明确同意、尚未建单。 | 仅首次有效确认创建模拟单。过期、拒绝、重试分别留痕。不能执行资金操作。 |

当前 `SecondLook.Session` 把后两层放在同一 Java 对象里，语音事件用键盘输入。停止真实音频、模型理解、跨会话来源校验和数据库写入都还需要实现与实测。即使两次提问涉及同样两笔交易，也不能借用上次的同意。

**19:40–20:00　写一页最小需求。** 用下面四行各写一句自己的话。写完把“稳定”“准确”换成观察得到的数字或状态。

- 谁在什么情况下求助？听见两笔已入账交易的描述时，可以选择申请人工复核。
- 哪一步必须先停？来电者插话后，旧提问立即失效。改成未知编号也保持零单。
- 谁能建单？只有当前提问收到明确同意时才建单。记录第一次建单的步骤和触发版本。
- 怎么证明？重放三组输入，每一步核对版本、回复、累计单量和已建单交易对。真实电话延迟留空待测。

**20:00–20:20　排练 30 秒通话。** 搭档或自己分饰两角。第一遍正常念，第二遍在追问中间打断。第二轮的 C、A 与原 A、C 是同一组，刻意调换说法，检验系统会不会沿用旧同意。

> Caller — Could you check the first and third charges?
>
> Agent — Both charges have posted. Would you like me to request a review of…
>
> Caller — Wait. Let me check. The third one and the first one, please.
>
> Agent — I haven’t submitted anything. Shall I send those two charges for manual review?
>
> Caller — Yes, please.
>
> Agent — I’ve filed one review request for those two charges.

中文追问可以是“还没有提交。您要复核的是第三笔和第一笔，两笔各 42 美元 80 美分。需要我现在提交人工复核吗？” 旧回答是稍后人为插入的测试事件，演示时单独标注。

**20:20–20:30　给评委留证据。** 按[官方规则第 6 节](https://twilio.devpost.com/rules)的五个等权维度，每项留一句准备工作。技术看打断后哪一步拒绝旧事件，设计听打断后的追问是否自然，影响说明错误建单会让谁多做什么，创新展示“同一对交易、不同授权”的反例，呈现用时间线标出第一次建单。离线日志不能证明电话接通和时延。

<a id="s8"></a>
## 08　20:45–22:15　故意让旧回答闯进新提问

**20:45–21:00　只看输入，先预测。** 从空会话 v0 开始。选一对会让版本增加 1，打断也加 1，明确拒绝有效提问会撤销候选并加 1。`pair=` 只显示已经建单的对象。给下面六步各写「当前版本、候选、回复、累计单量」。

```text
pair A C
stop
pair C A
yes 1
yes 3
yes 3
```

**21:00–21:20　运行现有 Java。** 从仓库根目录进入项目。先跑原型自测，再用 play 逐行键入上面六行，最后输入 `exit`。第 4 步后先停下，看看有没有提前建单。

```sh
cd competitions/twilio-voice-ai
java SecondLook.java test
java SecondLook.java play
```

接着重放全部三组。Windows PowerShell 用第一组，macOS 或 Linux 用第二组。每组第一行执行回放，第二行自动核对。Python 检查器会调用同一个 Java 文件，并比较完整输出。仅有 Java 时直接读[输入](day03-replay.txt)，用 reset 分开三通电话。

```powershell
Get-Content .\day03-replay.txt | java SecondLook.java play
py -3 check_day03.py
```

```sh
java SecondLook.java play < day03-replay.txt
python3 check_day03.py
```

<details>
<summary>运行后展开，逐步核对三组结果</summary>

| 第 1 组 | 当前版本 | 待确认对象 | 回复 | 累计单量 |
|---|---|---|---|---:|
| pair A C | 1 | A+C | ASK v1 A+C | 0 |
| stop | 2 | 无 | INTERRUPTED | 0 |
| pair C A | 3 | C+A | ASK v3 C+A | 0 |
| yes 1 | 3 | C+A | STALE | 0 |
| yes 3 | 3 | 无 | FILED C+A | 1 |
| yes 3 | 3 | 无 | ALREADY_FILED | 1 |

第 2 组先选择 A、C，再改为 A、X。v2 的回复为 UNKNOWN，旧 yes 1 返回 STALE，yes 2 虽对版却没有有效候选，返回 NOT_READY。最终 0 单。

第 3 组重新提问后收到 no 3，返回 NO_CONSENT 并进入 v4，之后 yes 3 返回 STALE。最终 0 单。核对脚本共 17 步，含 2 次 reset。原型自身的 18 项测试另计。三个场景覆盖[电话计划](CALLS.md)的部分业务状态，不能填写任何实拨通过记录。

</details>

**21:20–21:40　造出一个看似正常的错误。** 重新运行 play，重放第一组。只改第 4 步，把原来属于 v1 的 yes **人为错标为 yes 3**，其他步骤不变。这在模拟接入层按“到达时版本”给旧回答盖章。保留那条原始事件，记录改标前后输出。这是人为注入的输入错误，Java 只看到了修改后的值。

| 对照组 | 第 4 步后 | 第 5 步后 | 最后 |
|---|---|---|---|
| 保留原版本 | STALE，0 单 | FILED，1 单 | 1 单 |
| 错贴新版本 | FILED，1 单 | ALREADY_FILED，1 单 | 1 单 |

只看最终单量会放过两组。更强的检验是“收到有效确认之前每一步都必须是零单”。再把第 5 步换成 no 3，错标组已经提前写单，用户实际拒绝也无法阻止它。由此写出一个设计决定，回答事件必须带上原提问的会话和版本，无法可靠归属时重新询问。今天不改生产服务。

**21:40–21:55　设计 DAY4 的一个回归用例。** 把 `pair A X` 改成 `pair A B`。预计 v2 返回 CHECK_LATER，yes 1 过期，yes 2 没有候选，仍然零单。用新会话手测。明天 08:00–09:00 走查版本，19:45–21:45 再封装查询和复核接口。DeveloperWeek 的 [Last 120](../developerweek-2027/README.md) 保留在后续赛程，今天不给它另拨工时。

**21:55–22:05　录一段 45 秒英文演示。** 先问问题，再指向第 4 步，最后说明限制。把末句换成自己的下一步。

> Both runs finish with one review. Which one is wrong? Watch the fourth event. The caller interrupted the first question, but an old “yes” arrived after the new question. In the first replay, the server rejects it. In the second, I deliberately give it the new version. That creates a review before the caller agrees. Counting tickets alone misses the error. This is a local simulation. I still need to test how a live call associates each answer with its question.

**22:05–22:15　保存复盘。** 写下第 4 步的两组证据、失败后果、明天第一条测试，以及仍未测的电话部分。不要上传个人通话。

## 参赛条件与今天的边界

按 [Twilio 活动页](https://twilio.devpost.com/) 和[官方规则第 1、3、4、5、6 节](https://twilio.devpost.com/rules)核对，选择 Track 1。允许符合条件的成年人单人参与，仍需自行核实所在地及排除条款。报名和提交截止为 2027-01-25 17:00 PT，计划 1 月 24 日晚交付。正式作品需接 Twilio 实时语音及 AI，提供可拨打或触发外呼的入口、可识别开源许可证的公开仓库、英文材料或对应翻译、公开 YouTube 演示，视频按三分钟内准备。评审访问须免费持续至 2 月 16 日 17:00 PT。保留原创与第三方授权记录，披露 AI 辅助范围，正式提交前重查最新表单。

参赛本身无需购买。规则列明试用账号不能直接用 ConversationRelay，活动额度数量有限，12 月 23 日至 1 月 4 日暂停发放。今天不等额度，也不开通付费服务。以上仅为离线学习与备赛，未代表报名、实拨、服务上线或交赛。
