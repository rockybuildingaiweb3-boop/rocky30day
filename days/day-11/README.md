# Day 11 · 事务失败时钱去哪了

[本周学习资料](../../resources/README.md#week2) · [对应练习与讲解](../../resources/projects/README.md)

[D10 · 把转账接到数据库](../../days/day-10/README.md)　·　[日历](../../README.md)　·　[D12 · 重试与并发](../../days/day-12/README.md)

**2027-01-09**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　失败前后两侧余额及成功流水不变。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D10 · 把转账接到数据库](../../days/day-10/README.md) · [D08 · 启动 Spring Boot 服务](../../days/day-08/README.md) · [D04 · 给重复请求一个明确结果](../../days/day-04/README.md)

**算法练习 · 18:30–19:30　预留 · 力扣周赛或旧题 534**

将 D11 08:00 算法课换到此时。赛期未确认，提前查官网。若当晚同一时刻有周赛且已报名就参赛，否则独立限时做第 534 场旧题。区分正式与自练。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 09:15–11:15 | 学习事务提交、回滚及 Spring 事务。把账务写入放在同一事务内。 |
| 11:30–13:00 | 用 BEGIN 和 ROLLBACK 做一次可撤销的练习库实验。 |
| 14:00–15:30 | 扣款之后模拟运行时异常。确认收款、付款、流水均一起回滚。 |
| 15:45–16:45 | 补失败注入测试，比较正常与失败状态，检查孤立记录。 |
| 17:00–18:00 | 英文回答 “What if the service crashes halfway?” 并画时序。 |
| 18:30–19:30 | 限时 Java 练习。若无已确认的周赛，使用第 534 场往期首题。 |

**练习**　[转账服务要求](../../labs/BankLab/PROJECTS.md) · [后端起步](../../labs/BankLab/README.md)

**阅读**　[数据库事务](https://www.postgresql.org/docs/current/tutorial-transactions.html) · [Spring 事务](https://spring.io/guides/gs/managing-transactions/)


## 合上资料再回答

如何证明事务真的回滚了？

<details>
<summary>展开自查思路</summary>

在第一笔写入后主动触发异常，再从独立连接核对两边余额和成功流水。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How did you verify rollback?

复习日期　2027-01-10、2027-01-12、2027-01-16。将记不住的部分加入[错题本](../../review/errors.md)。

[D10 · 把转账接到数据库](../../days/day-10/README.md)　·　[日历](../../README.md)　·　[D12 · 重试与并发](../../days/day-12/README.md)
