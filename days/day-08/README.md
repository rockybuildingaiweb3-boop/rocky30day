# Day 08 · 启动 Spring Boot 服务

[本周学习资料](../../resources/README.md#week2) · [对应练习与讲解](../../resources/projects/README.md)

[D07 · 周复盘 01 · 停止增加功能](../../days/day-07/README.md)　·　[日历](../../README.md)　·　[D09 · 接收、校验、拒绝](../../days/day-09/README.md)

**2027-01-06**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　从新终端按 README 启动，能查询与报错。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D07 · 周复盘 01 · 停止增加功能](../../days/day-07/README.md) · [D05 · 查出多算的金额](../../days/day-05/README.md) · [D01 · 第一笔模拟扣款](../../days/day-01/README.md)

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 练栈与有效括号，口述空栈分支。 |
| 09:15–11:15 | 照 README 建 Maven 项目。理解 HTTP、JSON、控制器与路由。 |
| 11:30–13:00 | 给业务库写固定的测试数据与账户查询。与对账练习表分开。 |
| 14:00–15:30 | 实现健康接口与按编号查模拟账户，先复用内存对象。 |
| 15:45–16:45 | 用浏览器或 HTTP 客户端记录 200 和 404，验证重启。 |
| 17:00–18:00 | 英文描述一次请求经过哪些模块，复习 10 个接口术语。 |

**练习**　[转账服务要求](../../labs/BankLab/PROJECTS.md) · [后端起步](../../labs/BankLab/README.md)

**阅读**　[Spring Web](https://spring.io/guides/gs/rest-service/) · [MDN · HTTP 概述](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Overview)


## 合上资料再回答

一个健康探针返回成功，能说明查询也通了吗？

<details>
<summary>展开自查思路</summary>

只能说明被探测的路径成功。另用已知编号和不存在的编号测试业务路径与数据库。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> What does your health check actually cover?

复习日期　2027-01-07、2027-01-09、2027-01-13。将记不住的部分加入[错题本](../../review/errors.md)。

[D07 · 周复盘 01 · 停止增加功能](../../days/day-07/README.md)　·　[日历](../../README.md)　·　[D09 · 接收、校验、拒绝](../../days/day-09/README.md)
