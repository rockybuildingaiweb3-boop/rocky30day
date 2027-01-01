# Day 22 · 项目 A · 双语制度问答

[本周学习资料](../../resources/README.md#week4) · [对应练习与讲解](../../resources/projects/README.md)

[D21 · 周复盘 03 · 只修已有问题](../../days/day-21/README.md)　·　[日历](../../README.md)　·　[D23 · 让不同说法找到同一条款](../../days/day-23/README.md)

**2027-01-20**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　已授权候选可追溯，未知身份无可见文档。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D21 · 周复盘 03 · 只修已有问题](../../days/day-21/README.md) · [D19 · 部署、回归与考前排错](../../days/day-19/README.md) · [D15 · 从命令行走到可展示的工具](../../days/day-15/README.md)

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 字符串切分与词频统计。对比中文和英文的分词问题。 |
| 09:15–11:15 | 学 Python 的模块和类型，启动 FastAPI，先做健康探针。 |
| 11:30–13:00 | 读 A/policies.json，保留条款号、语言与可见角色，先按权限筛选。 |
| 14:00–15:30 | 实现中英文关键词检索，返回前三条候选和来源编号。 |
| 15:45–16:45 | 对 ops、reviewer 和未知身份测试，检查受限条款不能泄漏。 |
| 17:00–18:00 | 录英语需求访谈，问清业务边界、拒答和人工审核规则。 |

**练习**　[双语语料](../../labs/BankLab/A/policies.json) · [开发集](../../labs/BankLab/A/dev.json) · [项目说明](../../labs/BankLab/PROJECTS.md)

**阅读**　[FastAPI 第一步](https://fastapi.tiangolo.com/zh/tutorial/first-steps/) · [OWASP 授权](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)


## 合上资料再回答

双语检索什么时候过滤权限？

<details>
<summary>展开自查思路</summary>

在召回和构建上下文前过滤，缓存与来源编号也要遵守权限边界。未知身份默认无可见资料。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How do you avoid exposing restricted policies?

复习日期　2027-01-21、2027-01-23、2027-01-27。将记不住的部分加入[错题本](../../review/errors.md)。

[D21 · 周复盘 03 · 只修已有问题](../../days/day-21/README.md)　·　[日历](../../README.md)　·　[D23 · 让不同说法找到同一条款](../../days/day-23/README.md)
