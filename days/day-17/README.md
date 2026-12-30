# Day 17 · 从异常定位到业务看板

[D16 · 项目 C · 用 Python 复核报表](../../days/day-16/README.md)　·　[日历](../../README.md)　·　[D18 · 交付一份客户能使用的分析](../../days/day-18/README.md)

**2027-01-15**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　验证变化来自哪一渠道，不把相关性当因果。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D16 · 项目 C · 用 Python 复核报表](../../days/day-16/README.md) · [D14 · 周复盘 02 · 从干净环境重跑](../../days/day-14/README.md) · [D10 · 把转账接到数据库](../../days/day-10/README.md)

**[备赛提醒](../../competitions/calendar.md) · 14:45–15:30　选做 · 在 Tableau 独立制作**

D17 保留前 45 分钟做项目 C，后 45 分钟独立制作参赛工作簿。分析、图表、设计和叙事由本人完成，全部可视化在 Tableau 内完成。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 练 Top K，先用排序找最多异常的两个渠道。 |
| 09:15–11:15 | 学习维度与指标。区分异常率、异常笔数和涉及金额。 |
| 11:30–13:00 | 按月和渠道拆解增量，用 SQL 与 pandas 检查每组数字。 |
| 14:00–15:30 | 选 Power BI 或 Tableau，做趋势、渠道筛选与 3 个指标。 |
| 15:45–16:45 | 检查汇总分母、过滤条件和空值，保存截图和口径表。 |
| 17:00–18:00 | 用英语给经理讲结论和两项待验证原因，练案例澄清。 |

**练习**　[分析样本](../../labs/BankLab/C/operations.csv) · [项目说明](../../labs/BankLab/PROJECTS.md)

**阅读**　[Power BI 入门](https://learn.microsoft.com/zh-cn/power-bi/fundamentals/desktop-getting-started) · [Tableau 入门](https://help.tableau.com/current/guides/get-started-tutorial/en-us/get-started-tutorial-home.htm)


## 合上资料再回答

总体异常率能取几个渠道异常率的简单平均吗？

<details>
<summary>展开自查思路</summary>

通常不行。要用分子总和除以分母总和，检查分母为零的分组。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> Why might the average of rates be wrong?

复习日期　2027-01-16、2027-01-18、2027-01-22。将记不住的部分加入[错题本](../../review/errors.md)。

[D16 · 项目 C · 用 Python 复核报表](../../days/day-16/README.md)　·　[日历](../../README.md)　·　[D18 · 交付一份客户能使用的分析](../../days/day-18/README.md)
