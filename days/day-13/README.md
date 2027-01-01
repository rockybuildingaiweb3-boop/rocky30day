# Day 13 · 谁能看哪一笔账

[本周学习资料](../../resources/README.md#week2) · [对应练习与讲解](../../resources/projects/README.md)

[D12 · 重试与并发](../../days/day-12/README.md)　·　[日历](../../README.md)　·　[D14 · 周复盘 02 · 从干净环境重跑](../../days/day-14/README.md)

**2027-01-11**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　无权请求无业务数据，日志可定位请求。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D12 · 重试与并发](../../days/day-12/README.md) · [D10 · 把转账接到数据库](../../days/day-10/README.md) · [D06 · 建立对账规则](../../days/day-06/README.md)

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 用队列模拟按顺序处理工单，比较栈与队列。 |
| 09:15–11:15 | 练身份认证与授权。服务端把演练身份映射到允许的账户。 |
| 11:30–13:00 | 按授权范围查汇总，排除明细与无权账户，查日志字段。 |
| 14:00–15:30 | 写本人查、跨账户查、未登录三种测试，检查客户端伪造角色。 |
| 15:45–16:45 | 加请求号、状态与耗时，去掉令牌和敏感字段。用请求号排错。 |
| 17:00–18:00 | 英文写客户故障通报，区分已确认事实与待验证推断。 |

**练习**　[转账服务要求](../../labs/BankLab/PROJECTS.md) · [后端起步](../../labs/BankLab/README.md)

**阅读**　[OWASP 授权](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP 日志](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)


## 合上资料再回答

请求体携带管理员角色，可以直接采用吗？

<details>
<summary>展开自查思路</summary>

权限取自受信的服务器端身份，每个资源都要复核权限。日志避免原始密钥和敏感明细。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> Where do you enforce authorization?

复习日期　2027-01-12、2027-01-14、2027-01-18。将记不住的部分加入[错题本](../../review/errors.md)。

[D12 · 重试与并发](../../days/day-12/README.md)　·　[日历](../../README.md)　·　[D14 · 周复盘 02 · 从干净环境重跑](../../days/day-14/README.md)
