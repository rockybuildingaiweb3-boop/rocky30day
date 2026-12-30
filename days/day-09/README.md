# Day 09 · 接收、校验、拒绝

[D08 · 启动 Spring Boot 服务](../../days/day-08/README.md)　·　[日历](../../README.md)　·　[D10 · 把转账接到数据库](../../days/day-10/README.md)

**2027-01-07**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　请求失败不改变余额，服务层可单独测试。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D08 · 启动 Spring Boot 服务](../../days/day-08/README.md) · [D06 · 建立对账规则](../../days/day-06/README.md) · [D02 · 让代码告诉你拒绝原因](../../days/day-02/README.md)

**[备赛提醒](../../competitions/calendar.md) · 17:00–17:30　主赛 · 读题并确认沙盒权限**

使用 D09 英语时段前 30 分钟阅读 Bounded Spend 最新英文要求，记下额度、审批与核验证据。检查报名、测试额度及访问方式。启动会于当天 13:00 PT 开始，默认只读材料。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 重做括号题，加 3 个反例。 |
| 09:15–11:15 | 分开 Controller 与 Service。定义转账请求，检查必填和范围。 |
| 11:30–13:00 | 练参数化查询和更新。确认不存在的账户影响几行。 |
| 14:00–15:30 | 实现 POST /transfers 内存版本，返回编号、状态和错误码。 |
| 15:45–16:45 | 给正常、缺字段、余额不足、同号冲突各加一条测试。 |
| 17:00–18:00 | 向客户解释业务拒绝与系统异常。限时算 5 道比例题。 |

**练习**　[转账服务要求](../../labs/BankLab/PROJECTS.md) · [后端起步](../../labs/BankLab/README.md)

**阅读**　[Spring Web](https://spring.io/guides/gs/rest-service/) · [接口测试](https://spring.io/guides/gs/testing-web/)


## 合上资料再回答

输入格式正确，为什么仍可能拒绝交易？

<details>
<summary>展开自查思路</summary>

格式校验通过不代表业务允许。还要检查主体权限、账户状态、金额范围和余额。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> Which validations belong in the service?

复习日期　2027-01-08、2027-01-10、2027-01-14。将记不住的部分加入[错题本](../../review/errors.md)。

[D08 · 启动 Spring Boot 服务](../../days/day-08/README.md)　·　[日历](../../README.md)　·　[D10 · 把转账接到数据库](../../days/day-10/README.md)
