# Day 03 · 从一笔扣款到两边记账

[本周学习资料](../../resources/README.md#week1) · [对应练习与讲解](../../resources/java/README.md) · [DAY3 完整离线课堂](../../DAY3/BankLab-Day03.html)

[D02 · 让代码告诉你拒绝原因](../../days/day-02/README.md)　·　[日历](../../README.md)　·　[D04 · 给重复请求一个明确结果](../../days/day-04/README.md)

**2027-01-01**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　演示成功一次和拒绝两次，保存初始余额。

[DAY3 完整时间表](../../DAY3/README.md) · [分时讲义](../../DAY3/lesson.md) · [起步练习](../../DAY3/Day03.java) · [晚间实验](../../competitions/twilio-voice-ai/day03.md) · [复盘卡](../../DAY3/review.md)

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D02 · 让代码告诉你拒绝原因](../../days/day-02/README.md)

**算法练习 · 08:40–09:00　Java 热身 · 数组判重**

用 D03 算法课最后 20 分钟练习第 217 题。独立提交一次，记录有没有通过，试一组没有重复值的输入。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 找数组中的重复编号。先写双循环，再估算比较次数。 |
| 09:15–11:15 | 用 Account 类封装账户编号、余额与方法，练对象和构造器。 |
| 11:30–13:00 | 安装 PostgreSQL，在空练习库导入 seed.sql。读懂两张表。 |
| 14:00–15:30 | 写转账函数，拒绝自转、金额非法和余额不足。只用模拟账户。 |
| 15:45–16:45 | 测试 A 转 B 前后总额相等，失败时两边都不变。 |
| 17:00–18:00 | 练英文自我介绍，读表格完成 5 道比例、单位换算题。 |

**练习**　[SQL 题目](../../labs/BankLab/queries.md) · [建表样本](../../labs/BankLab/seed.sql)

**阅读**　[类与对象](https://dev.java/learn/language/oop/classes-objects/) · [安装 PostgreSQL](https://www.postgresql.org/download/)


## 合上资料再回答

两账户总额没变，足以证明转账正确吗？

<details>
<summary>展开自查思路</summary>

不够。还要核对双方身份、每边变化额及对应流水，防止收款方错了仍然守恒。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> What invariants should a transfer preserve?

复习日期　2027-01-02、2027-01-04、2027-01-08。将记不住的部分加入[错题本](../../review/errors.md)。

[D02 · 让代码告诉你拒绝原因](../../days/day-02/README.md)　·　[日历](../../README.md)　·　[D04 · 给重复请求一个明确结果](../../days/day-04/README.md)
