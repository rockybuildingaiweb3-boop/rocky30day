# Day 02 · 让代码告诉你拒绝原因

[本周学习资料](../../resources/README.md#week1) · [对应练习与讲解](../../resources/java/README.md) · [DAY2 完整离线课堂](../../DAY2/BankLab-Day02.html)

[D01 · 第一笔模拟扣款](../../days/day-01/README.md)　·　[日历](../../README.md)　·　[D03 · 从一笔扣款到两边记账](../../days/day-03/README.md)

**2026-12-31**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　状态和金额分别核对，测试包含恰好扣完。

[DAY2 完整时间表](../../DAY2/README.md) · [逐步练习](../../DAY2/lesson.md) · [晚间实验](../../competitions/twilio-voice-ai/day02.md)

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D01 · 第一笔模拟扣款](../../days/day-01/README.md)

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 遍历数组找最大值与总和，区分空数组和零。 |
| 09:15–11:15 | 学循环、布尔值、字符串和方法，写判断交易状态的函数。 |
| 11:30–13:00 | 用纸表给 10 笔请求分类，按状态统计笔数与总额。 |
| 14:00–15:30 | 写 Day02.java，分开保存结果状态和余额，拒绝 0 元与负数。 |
| 15:45–16:45 | 加 4 个边界测试。读 Git diff，自己写一句提交说明。 |
| 17:00–18:00 | 算成功率、失败率和百分点差。用英语解释一次输入验证。 |

**练习**　[DAY2 起步代码](../../DAY2/Day02.java) · [十笔请求](../../DAY2/requests.csv) · [安装与运行](../../labs/BankLab/README.md)

**阅读**　[Java 语法](https://dev.java/learn/language/constructs/basics/) · [Pro Git 中文版](https://git-scm.com/book/zh/v2)


## 合上资料再回答

等于余额和超过余额一分，应该返回相同状态吗？

<details>
<summary>展开自查思路</summary>

刚好够时允许扣完，超过时应明确拒绝，且原余额保持不变。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How do you distinguish rejection from a zero balance?

复习日期　2027-01-01、2027-01-03、2027-01-07。将记不住的部分加入[错题本](../../review/errors.md)。

[D01 · 第一笔模拟扣款](../../days/day-01/README.md)　·　[日历](../../README.md)　·　[D03 · 从一笔扣款到两边记账](../../days/day-03/README.md)
