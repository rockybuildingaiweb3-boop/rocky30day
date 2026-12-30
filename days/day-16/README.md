# Day 16 · 项目 C · 用 Python 复核报表

[D15 · 从命令行走到可展示的工具](../../days/day-15/README.md)　·　[日历](../../README.md)　·　[D17 · 从异常定位到业务看板](../../days/day-17/README.md)

**2027-01-14**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　两个自然月均有 600 笔，结果能与原始数据对照。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D15 · 从命令行走到可展示的工具](../../days/day-15/README.md) · [D13 · 谁能看哪一笔账](../../days/day-13/README.md) · [D09 · 接收、校验、拒绝](../../days/day-09/README.md)

**[备赛提醒](../../competitions/calendar.md) · 16:15–16:45　选做 · 核对数据单位与年份**

用 D16 数据复核后半小时。先完成 BankLab 核心验证，再检查参赛数据的年份、笔数和金额单位。不同口径的年份不能直接比较。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 用 Java 闭卷重写分组计数，再观察 Python 字典写法。 |
| 09:15–11:15 | 建 Python 虚拟环境，学变量、列表、函数、CSV 读取和异常。 |
| 11:30–13:00 | 打开 C/operations.csv，看清一行一笔请求。写月度汇总 SQL。 |
| 14:00–15:30 | 用纯 Python 算月度异常数和总数，再用 pandas 交叉复核。 |
| 15:45–16:45 | 查空值、重复编号、状态和金额范围，保留被拒数据的原因。 |
| 17:00–18:00 | 英文向业务解释分母与时间范围，练 5 道增长率题。 |

**练习**　[分析样本](../../labs/BankLab/C/operations.csv) · [项目说明](../../labs/BankLab/PROJECTS.md)

**阅读**　[Harvard CS50P](https://cs50.harvard.edu/python/) · [pandas 分组统计](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html)


## 合上资料再回答

SQL 和 Python 两边总数一致，是否就能交报表？

<details>
<summary>展开自查思路</summary>

还要逐月逐渠道核对分子与分母，检查唯一键、空值、时间范围与异常标签。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How did you cross-check the numbers?

复习日期　2027-01-15、2027-01-17、2027-01-21。将记不住的部分加入[错题本](../../review/errors.md)。

[D15 · 从命令行走到可展示的工具](../../days/day-15/README.md)　·　[日历](../../README.md)　·　[D17 · 从异常定位到业务看板](../../days/day-17/README.md)
