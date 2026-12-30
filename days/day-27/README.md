# Day 27 · 客户现场与云部署演练

[D26 · 评测和故障演练](../../days/day-26/README.md)　·　[日历](../../README.md)　·　[D28 · 周复盘 04 · 限时交付](../../days/day-28/README.md)

**2027-01-25**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　交一页架构图和客户验收单，明确演练范围。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D26 · 评测和故障演练](../../days/day-26/README.md) · [D24 · 让回答附上可核验的依据](../../days/day-24/README.md) · [D20 · 银行科技模拟面试](../../days/day-20/README.md)

**[备赛提醒](../../competitions/calendar.md) · 09:15–10:00　主赛 · 画审批与数据流**

D27 架构课前 45 分钟。标出助手、后端、审批人、沙盒和凭证，当场说明谁能够改变状态、哪里检查预算。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 给一组设备读数找重复与缺失时间点，模拟客户数据问题。 |
| 09:15–11:15 | 画出云上网络、入口、应用、数据库、模型与密钥边界。 |
| 11:30–13:00 | 把设备或交易数据做字段映射，说明时区、单位、缺失值。 |
| 14:00–15:30 | 在本地隔离环境启动服务并模拟依赖故障，写可回退的步骤。 |
| 15:45–16:45 | 记录环境变量名、健康检查和恢复结果。未上云须标为方案。 |
| 17:00–18:00 | 演练客户沟通，用英语解释上线风险、范围和下一次验证。 |

**练习**　[双语语料](../../labs/BankLab/A/policies.json) · [开发集](../../labs/BankLab/A/dev.json) · [项目说明](../../labs/BankLab/PROJECTS.md)

**阅读**　[Docker 入门](https://docs.docker.com/get-started/) · [Google SRE 监控](https://sre.google/sre-book/monitoring-distributed-systems/)


## 合上资料再回答

客户环境运行失败，应先提供哪些信息？

<details>
<summary>展开自查思路</summary>

说明影响范围、时间、可复现步骤和请求编号，再给出短期替代方案与验证时间，隐去敏感数据。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How do you communicate a deployment issue?

复习日期　2027-01-26、2027-01-28、2027-02-01。将记不住的部分加入[错题本](../../review/errors.md)。

[D26 · 评测和故障演练](../../days/day-26/README.md)　·　[日历](../../README.md)　·　[D28 · 周复盘 04 · 限时交付](../../days/day-28/README.md)
