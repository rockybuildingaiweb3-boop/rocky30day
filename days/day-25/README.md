# Day 25 · 工具调用与人工审核

[本周学习资料](../../resources/README.md#week4) · [对应练习与讲解](../../resources/projects/README.md)

[D24 · 让回答附上可核验的依据](../../days/day-24/README.md)　·　[日历](../../README.md)　·　[D26 · 评测和故障演练](../../days/day-26/README.md)

**2027-01-23**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　能演示从问题到证据和审批的路径。禁止真实付款。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D24 · 让回答附上可核验的依据](../../days/day-24/README.md) · [D22 · 项目 A · 双语制度问答](../../days/day-22/README.md) · [D18 · 交付一份客户能使用的分析](../../days/day-18/README.md)

**算法练习 · 18:30–19:30　预留 · 力扣周赛或旧题 533**

将 D25 的 08:00 算法课换到此时，状态转换练习并入下午项目课。此场尚待官宣，若无同时段周赛则计时重做第 533 场的首题。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 09:15–11:15 | 把制度搜索和 C 的汇总查询定义成两个只读工具，参数用枚举。 |
| 11:30–13:00 | 问数只允许白名单指标、月份和渠道，调用已写好的模板。 |
| 14:00–15:30 | 让模型提出工具选择，后端验权、限次。异常只生成待审草稿。用状态机测试重复提交和非法转换。 |
| 15:45–16:45 | 测未知工具、缺参数与重复提交。没有模型时做固定工作流。 |
| 17:00–18:00 | 英语演示一次人工接管，解释为何助手不能直接操作账务。 |
| 18:30–19:30 | 限时 Java 练习。若无已确认的周赛，使用第 533 场往期首题。 |

**练习**　[双语语料](../../labs/BankLab/A/policies.json) · [开发集](../../labs/BankLab/A/dev.json) · [项目说明](../../labs/BankLab/PROJECTS.md)

**阅读**　[工具调用](https://docs.ollama.com/capabilities/tool-calling) · [Anthropic 工作流](https://www.anthropic.com/engineering/building-effective-agents)


## 合上资料再回答

模型提出工具调用，后端要核对什么？

<details>
<summary>展开自查思路</summary>

依次检查身份、工具名、参数、资源范围、调用上限与是否需要人工确认。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> When would you stop an agent?

复习日期　2027-01-24、2027-01-26、2027-01-30。将记不住的部分加入[错题本](../../review/errors.md)。

[D24 · 让回答附上可核验的依据](../../days/day-24/README.md)　·　[日历](../../README.md)　·　[D26 · 评测和故障演练](../../days/day-26/README.md)
