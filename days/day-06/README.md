# Day 06 · 建立对账规则

[本周学习资料](../../resources/README.md#week1) · [对应练习与讲解](../../resources/sql/README.md)

[D05 · 查出多算的金额](../../days/day-05/README.md)　·　[日历](../../README.md)　·　[D07 · 周复盘 01 · 停止增加功能](../../days/day-07/README.md)

**2027-01-04**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　10 题有自己的查询，能复述一条完整对账链路。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D05 · 查出多算的金额](../../days/day-05/README.md) · [D03 · 从一笔扣款到两边记账](../../days/day-03/README.md)

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 对有序数组做二分查找，测试未命中与两端元素。 |
| 09:15–11:15 | 设计账户、转账、流水三表，明确主键、外键、唯一键与状态。 |
| 11:30–13:00 | 完成 SQL 8–10。练子查询、窗口函数和每日排名。 |
| 14:00–15:30 | 生成四类互斥的差异报告，区分重复记录与重复扣款。 |
| 15:45–16:45 | 建立业务练习表，读一条执行计划，解释何时考虑索引。 |
| 17:00–18:00 | 按 STAR 结构讲一次发现数据错误的经历。只用真实练习经历。 |

**练习**　[SQL 题目](../../labs/BankLab/queries.md) · [建表样本](../../labs/BankLab/seed.sql)

**阅读**　[窗口函数](https://www.postgresql.org/docs/current/tutorial-window.html) · [约束与主键](https://www.postgresql.org/docs/current/ddl-constraints.html)


## 合上资料再回答

窗口函数和 GROUP BY 最容易混淆在哪里？

<details>
<summary>展开自查思路</summary>

聚合会合并行，窗口函数保留行。并列时给排序补充稳定的编号规则。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How would you break ties in a ranking?

复习日期　2027-01-05、2027-01-07、2027-01-11。将记不住的部分加入[错题本](../../review/errors.md)。

[D05 · 查出多算的金额](../../days/day-05/README.md)　·　[日历](../../README.md)　·　[D07 · 周复盘 01 · 停止增加功能](../../days/day-07/README.md)
