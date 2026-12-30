# Second Look · 来电者改口之后

[返回 DAY1](../README.md) · [起步程序](../../competitions/twilio-voice-ai/SecondLook.java) · [运行示例](../../competitions/twilio-voice-ai/sample.txt) · [测试对照](../../competitions/twilio-voice-ai/tests.txt) · [项目设计](../../competitions/twilio-voice-ai/BUILD.md) · [12 条电话脚本](../../competitions/twilio-voice-ai/CALLS.md)

**DAY1 用 35 分钟验证一件事。** 当来电人打断旧问题时，即使之前说的“同意”晚到，也不能创建复核单。此处是 Twilio 赛道的离线教学样例，无需账号、话费、模型或数据库。

网页练习用 50 和 15 美元区分旧查询。这里专门研究同额交易和人工复核，编号与网页练习相互独立。A、B、C 都是 42.80 美元。B 待入账，A 与 C 已入账。金额相同不足以认定重复扣款。只有经明确确认，程序才会生成模拟复核单。

## 19:25　先看演示，再跑检查

代码和测试统一放在 [Twilio 项目目录](../../competitions/twilio-voice-ai/README.md)。从仓库根目录执行下方命令。若当前位于 DAY1，先执行 `cd ..`。

```sh
cd competitions/twilio-voice-ai
java -version
java SecondLook.java
java SecondLook.java test
java SecondLook.java play
```

需要 JDK 21。测试模式包含 18 项本地检查，包括 32 个线程并发确认。交互模式输入以下内容，每行回车。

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

## 19:40　逐步核对

| 动作 | 预期 | 为什么 |
|---|---|---|
| pair A B | CHECK_LATER | B 仍待入账，不能直接认定重复 |
| pair A C | ASK v2 A+C | 等待用户同意，复核单数量仍为 0 |
| stop → yes 2 | STALE | 第 2 轮已失效 |
| pair A C → yes 4 | FILED A+C | 只对新问题的确认生效 |
| 再次 yes 4 | ALREADY_FILED | 重复确认不重复创建 |
| status | reviews=1 | 只有一张模拟复核单 |

## 19:50　闭卷重做

重启交互模式，把第一次 `yes 4` 换成 `no 4`，保留第二次 `yes 4`。预测是否会产生复核单，实测后再解释。最后回到 [DAY1](../README.md) 的网页练六个来电场景。

这个 AI 辅助教学示例只验证单次 Java 进程内的行为。真实电话、跨进程重试与重启恢复仍需独立验证。参赛前独立理解、改写，按主办方要求披露工具使用情况。不要将模拟计数写成实拨结果。
