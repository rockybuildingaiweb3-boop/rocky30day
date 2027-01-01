# Day 23 · 让不同说法找到同一条款

[本周学习资料](../../resources/README.md#week4) · [对应练习与讲解](../../resources/projects/README.md)

[D22 · 项目 A · 双语制度问答](../../days/day-22/README.md)　·　[日历](../../README.md)　·　[D24 · 让回答附上可核验的依据](../../days/day-24/README.md)

**2027-01-21**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　交对照表，无真实模型则保留关键词基线并标待测。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D22 · 项目 A · 双语制度问答](../../days/day-22/README.md) · [D20 · 银行科技模拟面试](../../days/day-20/README.md) · [D16 · 项目 C · 用 Python 复核报表](../../days/day-16/README.md)

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 用排序实现 Top 3，手算两个短向量的点积。 |
| 09:15–11:15 | 学 Embedding 与相似度，能运行时安装本地模型并记录名称。 |
| 11:30–13:00 | 对相同开发集分别测关键词与向量检索，分开看两种语言。 |
| 14:00–15:30 | 写检索接口，比较原句和改写句，保存候选编号与耗时。 |
| 15:45–16:45 | 只调整一个因素，如标题权重。检查缓存不跨权限范围复用。 |
| 17:00–18:00 | 用英文解释一个召回失败，法语有余力再加一条测试。 |

**练习**　[双语语料](../../labs/BankLab/A/policies.json) · [开发集](../../labs/BankLab/A/dev.json) · [项目说明](../../labs/BankLab/PROJECTS.md)

**阅读**　[Embedding](https://docs.ollama.com/capabilities/embeddings) · [检索与重排](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html)


## 合上资料再回答

检索命中率高能代表回答准确吗？

<details>
<summary>展开自查思路</summary>

命中只说明候选里有标准条款。仍应独立核对回答内容、引用支持度和拒答。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How do you compare retrieval methods?

复习日期　2027-01-22、2027-01-24、2027-01-28。将记不住的部分加入[错题本](../../review/errors.md)。

[D22 · 项目 A · 双语制度问答](../../days/day-22/README.md)　·　[日历](../../README.md)　·　[D24 · 让回答附上可核验的依据](../../days/day-24/README.md)
