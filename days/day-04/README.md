# Day 04 · 给重复请求一个明确结果

[本周学习资料](../../resources/README.md#week1) · [对应练习与讲解](../../resources/sql/README.md)

[D03 · 从一笔扣款到两边记账](../../days/day-03/README.md)　·　[日历](../../README.md)　·　[D05 · 查出多算的金额](../../days/day-05/README.md)

**2027-01-02**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　只扣一次，已入账 5 笔共 13000 美分。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D03 · 从一笔扣款到两边记账](../../days/day-03/README.md) · [D01 · 第一笔模拟扣款](../../days/day-01/README.md)

**算法练习 · 18:30–19:30　正式赛 · 力扣第 535 场周赛**

D04 早上 08:00 至 09:00 留空，移到晚间。此日历只留开赛后首 60 分钟，并非官方总时长。用 Java 专注第一题，先写能运行的解法。只使用一个账号，比赛结束前不使用 AI 或外援，不分享题目与解答。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 09:15–11:15 | 学习 List、Map，按请求号缓存结果。同号不同内容要报冲突。 |
| 11:30–13:00 | 完成 queries.md 第 1–3 题，写 WHERE、GROUP BY、HAVING。 |
| 14:00–15:30 | 模拟客户端连点 3 次，展示同号重放。再试同号改金额。 |
| 15:45–16:45 | 在 Git 建分支，加一次测试再合并。记录进程重启后的缺口。 |
| 17:00–18:00 | 用英语解释 idempotency，做 10 分钟有时限的图表阅读。 |
| 18:30–19:30 | 周赛限时练习。只记录自己的思路、疑问和需复练的知识点。 |

**练习**　[SQL 题目](../../labs/BankLab/queries.md) · [建表样本](../../labs/BankLab/seed.sql)

**阅读**　[Map](https://dev.java/learn/api/collections-and-streams/collections-framework/maps/) · [SQLBolt 互动练习](https://sqlbolt.com/)


## 合上资料再回答

同一个编号第二次换了金额，为什么不能复用原结果？

<details>
<summary>展开自查思路</summary>

同号异参属于冲突。先确认调用者和业务字段，只有同一请求的合法重放才返回原结果。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How do you recognize a retry?

复习日期　2027-01-03、2027-01-05、2027-01-09。将记不住的部分加入[错题本](../../review/errors.md)。

[D03 · 从一笔扣款到两边记账](../../days/day-03/README.md)　·　[日历](../../README.md)　·　[D05 · 查出多算的金额](../../days/day-05/README.md)
