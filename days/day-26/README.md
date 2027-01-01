# Day 26 · 评测和故障演练

[本周学习资料](../../resources/README.md#week4) · [对应练习与讲解](../../resources/projects/README.md)

[D25 · 工具调用与人工审核](../../days/day-25/README.md)　·　[日历](../../README.md)　·　[D27 · 客户现场与云部署演练](../../days/day-27/README.md)

**2027-01-24**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　项目 A 首次验收，标明哪些环节真实调用。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D25 · 工具调用与人工审核](../../days/day-25/README.md) · [D23 · 让不同说法找到同一条款](../../days/day-23/README.md) · [D19 · 部署、回归与考前排错](../../days/day-19/README.md)

**算法练习 · 08:00–08:20　复盘 · 改一处错误**

D26 的 Java 复习前 20 分钟重写最慢的一步，再按原计划做评测。记录实赛标记、用时和一组反例。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 用 Java 重做最慢的一题。记录耗时和另一种解法。 |
| 09:15–11:15 | 冻结版本后首次打开 A/holdout.json。检查双语表现和拒答。 |
| 11:30–13:00 | 按答案题、未知题、越权题分开记数。记录模型和语料版本。 |
| 14:00–15:30 | 固定条件跑 30 次本地检索，记错误、p50 和 p95。模拟服务超时。 |
| 15:45–16:45 | 按第 16 页整理失败案例与改进建议。不要把小样本当业务保证。 |
| 17:00–18:00 | 英语解释一项质量取舍，准备客户追问和下一步验证。 |

**练习**　[双语语料](../../labs/BankLab/A/policies.json) · [开发集](../../labs/BankLab/A/dev.json) · [项目说明](../../labs/BankLab/PROJECTS.md) · [留出集](../../labs/BankLab/A/holdout.json)

**阅读**　[Agent 评测](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) · [Google SRE 监控](https://sre.google/sre-book/monitoring-distributed-systems/)


## 合上资料再回答

为什么留出集不能边调边看？

<details>
<summary>展开自查思路</summary>

反复调参会让测量偏向已见题。保存首轮结果，修改后记为回归，另找新样本验证。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How do you keep evaluations honest?

复习日期　2027-01-25、2027-01-27、2027-01-31。将记不住的部分加入[错题本](../../review/errors.md)。

[D25 · 工具调用与人工审核](../../days/day-25/README.md)　·　[日历](../../README.md)　·　[D27 · 客户现场与云部署演练](../../days/day-27/README.md)
