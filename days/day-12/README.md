# Day 12 · 重试与并发

[本周学习资料](../../resources/README.md#week2) · [对应练习与讲解](../../resources/projects/README.md)

[D11 · 事务失败时钱去哪了](../../days/day-11/README.md)　·　[日历](../../README.md)　·　[D13 · 谁能看哪一笔账](../../days/day-13/README.md)

**2027-01-10**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　重启重放不重扣，同号异参被拒，保留测试。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D11 · 事务失败时钱去哪了](../../days/day-11/README.md) · [D09 · 接收、校验、拒绝](../../days/day-09/README.md) · [D05 · 查出多算的金额](../../days/day-05/README.md)

**算法练习 · 08:00–08:20　复盘 · 记录一个边界条件**

D12 算法课前 20 分钟。重写前一天的首题，记下最慢的一步和一组失败输入。后 40 分钟照原计划练 Map。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 用 Map 找首个不重复编号，复述 D04 的内存局限。 |
| 09:15–11:15 | 给请求主体和编号建唯一约束。重放前核对原始请求内容。 |
| 11:30–13:00 | 画余额 100 同时扣 80 的交错过程，学习行锁与固定加锁顺序。 |
| 14:00–15:30 | 实现持久化防重复。重启后重发原请求，再用同号换金额。 |
| 15:45–16:45 | 加练两条并发请求，确认最多一笔成功。没跑过就标未测。 |
| 17:00–18:00 | 向面试官解释唯一约束、事务和锁分别解决什么。 |

**练习**　[转账服务要求](../../labs/BankLab/PROJECTS.md) · [后端起步](../../labs/BankLab/README.md)

**阅读**　[并发与锁](https://www.postgresql.org/docs/current/explicit-locking.html) · [约束与主键](https://www.postgresql.org/docs/current/ddl-constraints.html)


## 合上资料再回答

编号唯一为什么还可能发生透支？

<details>
<summary>展开自查思路</summary>

两个不同的请求编号仍可能争用同一余额。并发测试应检验余额约束及最终成功次数。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How do you handle two simultaneous debits?

复习日期　2027-01-11、2027-01-13、2027-01-17。将记不住的部分加入[错题本](../../review/errors.md)。

[D11 · 事务失败时钱去哪了](../../days/day-11/README.md)　·　[日历](../../README.md)　·　[D13 · 谁能看哪一笔账](../../days/day-13/README.md)
