# Day 05 · 查出多算的金额

[本周学习资料](../../resources/README.md#week1) · [对应练习与讲解](../../resources/sql/README.md)

[D04 · 给重复请求一个明确结果](../../days/day-04/README.md)　·　[日历](../../README.md)　·　[D06 · 建立对账规则](../../days/day-06/README.md)

**2027-01-03**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　能指出 T02、T04、T07 各自的问题。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D04 · 给重复请求一个明确结果](../../days/day-04/README.md) · [D02 · 让代码告诉你拒绝原因](../../days/day-02/README.md)

**算法练习 · 08:00–08:30　复盘 · 闭卷重写第一题**

用 D05 算法前 30 分钟重做首题，留下一个反例并用英语解释复杂度。余下 30 分钟学习 Two Sum。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 哈希表练 Two Sum。先写朴素解，换例子重写。 |
| 09:15–11:15 | 练异常处理与分层。分开输入解析、转账规则和结果显示。 |
| 11:30–13:00 | 做 SQL 4–7。对比左连接前后总和，找内部与渠道单边记录。 |
| 14:00–15:30 | 用 Java 生成两条带正负号的账户变动，按请求号查询。 |
| 15:45–16:45 | 构造重复流水，验证报表被放大。保留错误查询与修订记录。 |
| 17:00–18:00 | 向运营解释 14800 和 13000 差在哪里，写一封五句英文邮件。 |

**练习**　[SQL 题目](../../labs/BankLab/queries.md) · [建表样本](../../labs/BankLab/seed.sql)

**阅读**　[Two Sum](https://leetcode.com/problems/two-sum/) · [PostgreSQL 连接](https://www.postgresql.org/docs/current/tutorial-join.html)


## 合上资料再回答

对账时为什么不能用金额去重？

<details>
<summary>展开自查思路</summary>

不同交易可能同金额。应按业务流水号确定粒度，先查一对多，再按编号归并。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How can a join inflate a total?

复习日期　2027-01-04、2027-01-06、2027-01-10。将记不住的部分加入[错题本](../../review/errors.md)。

[D04 · 给重复请求一个明确结果](../../days/day-04/README.md)　·　[日历](../../README.md)　·　[D06 · 建立对账规则](../../days/day-06/README.md)
