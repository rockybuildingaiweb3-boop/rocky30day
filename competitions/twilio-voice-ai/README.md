# Second Look · 通话中改口后，旧确认还有效吗？

[竞赛总览](../README.md) · [官方赛题](https://twilio.devpost.com/) · [规则](https://twilio.devpost.com/rules) · [资源与测试额度](https://twilio.devpost.com/resources)

选择 Track 1。演示一家虚构银行的语音复核助手。来电者把第二笔改成第三笔时，系统必须撤销原提问，重新核对对象，并在得到明确同意后才创建人工复核单。所有数据为合成记录，无任何实际资金操作。

## 从一次打断开始

1. 先排练 “I meant fifteen, not fifty.” 让旧查询比新查询晚返回。助手只能朗读已更正的结果。见 [DAY1 实验讲义](../../DAY1/SecondLook/README.md)。
2. [Java 示例](SecondLook.java) 把这个问题改成三笔同额交易。A、C 已入账，B 待入账。选择 A、B 只给出等待提示，选择 A、C 才询问是否发起复核。
3. 进入本目录，在 JDK 21 下执行以下命令。程序不需要密钥、网络或数据库。

```sh
java SecondLook.java
java SecondLook.java test
java SecondLook.java play
```

交互模式逐行输入以下命令。

```text
pair A B
pair A C
stop
yes 2
pair A C
yes 4
yes 4
status
exit
```

第一个 yes 必须返回 STALE。第二次确认创建工单，重发不得新增。最后的状态为 `reviews=1 | pair=A+C`。对照[样例输出](sample.txt)和[18 项本地测试](tests.txt)。这里的并发验证只覆盖同一 JVM 中同一会话对象，持久化、模型和实拨仍待实现。

[DAY2 · 改口、拒绝和重试](day02.md) 提供五个短场景与一条可直接重放的长对话，演练如何核实首次建单时机。

[DAY3 · 三层职责与迟到的回答](day03.md) 对照两次最终都只有一单的回放，逐步核实是否提前建单。[输入](day03-replay.txt) · [逐步检查](check_day03.py)

## 交付节点

- **1 月 6 日**核对开源许可、号码可用性、实拨和评审期成本。若只等额度，1 月 8 日再判断是否继续。25 美元额度限量，最迟 1 月 22 日中午申请，1 月 25 日 17:00 失效。
- **1 月 14 日起**按 [12 个电话场景](CALLS.md) 分开记录实拨、模拟异常、未测和失败。任何一次误建单都优先修复。
- **1 月 24 日晚**计划交件。核对公开开源仓库、许可证、英文说明、可拨测入口和公开 YouTube 演示。官方截止为 1 月 25 日 17:00 PT，评审测试需维持至 2 月 16 日 17:00 PT。

[工程步骤与 165 秒演示脚本](BUILD.md) 说明从离线原型到正式作品的差距。学习示例由 AI 辅助生成，正式参赛须核实规则、独立理解实现并按要求披露。这里的学习仓库不直接作为交赛仓库。
