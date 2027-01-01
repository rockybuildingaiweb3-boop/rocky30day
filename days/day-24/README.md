# Day 24 · 让回答附上可核验的依据

[本周学习资料](../../resources/README.md#week4) · [对应练习与讲解](../../resources/projects/README.md)

[D23 · 让不同说法找到同一条款](../../days/day-23/README.md)　·　[日历](../../README.md)　·　[D25 · 工具调用与人工审核](../../days/day-25/README.md)

**2027-01-22**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　四种失败路径有记录，区分模型与固定测试回答。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D23 · 让不同说法找到同一条款](../../days/day-23/README.md) · [D21 · 周复盘 03 · 只修已有问题](../../days/day-21/README.md) · [D17 · 从异常定位到业务看板](../../days/day-17/README.md)

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 复练栈与 Map 各一题，限时解释复杂度。 |
| 09:15–11:15 | 学习 Prompt、上下文、结构化输出。定义回答、引用与状态。 |
| 11:30–13:00 | 把可见片段送入回答步骤。检验引用编号与主要结论。 |
| 14:00–15:30 | 做 POST /ask。资料不足就拒答，越权在应用层拦截。 |
| 15:45–16:45 | 模拟错误 JSON、乱编来源、正确编号配错误事实与超时。 |
| 17:00–18:00 | 用中英两种语言演示相同问题，解释为什么引用仍需核查。 |

**练习**　[双语语料](../../labs/BankLab/A/policies.json) · [开发集](../../labs/BankLab/A/dev.json) · [项目说明](../../labs/BankLab/PROJECTS.md)

**阅读**　[结构化输出](https://docs.ollama.com/capabilities/structured-outputs) · [Pydantic 模型](https://docs.pydantic.dev/latest/concepts/models/)


## 合上资料再回答

引用编号存在，答案为什么可能是错的？

<details>
<summary>展开自查思路</summary>

编号合法与内容相符是两个判断。检查时间、单位、主体和适用条件是否与证据一致。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> Can a valid citation support a false answer?

复习日期　2027-01-23、2027-01-25、2027-01-29。将记不住的部分加入[错题本](../../review/errors.md)。

[D23 · 让不同说法找到同一条款](../../days/day-23/README.md)　·　[日历](../../README.md)　·　[D25 · 工具调用与人工审核](../../days/day-25/README.md)
