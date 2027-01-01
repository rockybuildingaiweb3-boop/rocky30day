# Day 10 · 把转账接到数据库

[本周学习资料](../../resources/README.md#week2) · [对应练习与讲解](../../resources/projects/README.md)

[D09 · 接收、校验、拒绝](../../days/day-09/README.md)　·　[日历](../../README.md)　·　[D11 · 事务失败时钱去哪了](../../days/day-11/README.md)

**2027-01-08**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　成功路径可重现，能指出事务边界应放在哪里。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D09 · 接收、校验、拒绝](../../days/day-09/README.md) · [D07 · 周复盘 01 · 停止增加功能](../../days/day-07/README.md) · [D03 · 从一笔扣款到两边记账](../../days/day-03/README.md)

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 排序后合并相同编号。说清时间和额外空间。 |
| 09:15–11:15 | 学习 JDBC、依赖注入与配置环境变量。先连本地专用练习库。 |
| 11:30–13:00 | 写查余额、条件更新及新增流水 SQL，检查受影响行数。 |
| 14:00–15:30 | 服务层改用数据库，成功转账写入收付两条变动。只做隔离实验。 |
| 15:45–16:45 | 写集成测试并制造中途失败，记录尚未处理的部分写入风险。 |
| 17:00–18:00 | 英文画出请求到数据库的路径，限时回答 3 道设计追问。 |

**练习**　[转账服务要求](../../labs/BankLab/PROJECTS.md) · [后端起步](../../labs/BankLab/README.md)

**阅读**　[Spring JDBC](https://spring.io/guides/gs/relational-data-access/) · [数据库事务](https://www.postgresql.org/docs/current/tutorial-transactions.html)


## 合上资料再回答

UPDATE 语句没有抛错，是否证明扣款成功？

<details>
<summary>展开自查思路</summary>

检查受影响行数和最终状态。条件未命中时可能改动零行，不能继续给另一方入账。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How do you detect a failed update?

复习日期　2027-01-09、2027-01-11、2027-01-15。将记不住的部分加入[错题本](../../review/errors.md)。

[D09 · 接收、校验、拒绝](../../days/day-09/README.md)　·　[日历](../../README.md)　·　[D11 · 事务失败时钱去哪了](../../days/day-11/README.md)
