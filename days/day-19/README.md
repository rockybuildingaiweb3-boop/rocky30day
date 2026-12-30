# Day 19 · 部署、回归与考前排错

[D18 · 交付一份客户能使用的分析](../../days/day-18/README.md)　·　[日历](../../README.md)　·　[D20 · 银行科技模拟面试](../../days/day-20/README.md)

**2027-01-17**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　能从新环境重建。容器与远程 CI 分开标注。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D18 · 交付一份客户能使用的分析](../../days/day-18/README.md) · [D16 · 项目 C · 用 Python 复核报表](../../days/day-16/README.md) · [D12 · 重试与并发](../../days/day-12/README.md)

**[备赛提醒](../../competitions/calendar.md) · 08:00–08:45　选做 · 发布并交 Iron Viz 链接**

使用 D19 算法前 45 分钟。合资格时自行发布到 Tableau Public，用未登录窗口检查访问，再用官方表单提交一次。截止为 1 月 18 日 11:59 PT。保留提交页面记录，次日只做模拟面试。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 限时完成一道数组与一道哈希题，复盘边界。 |
| 09:15–11:15 | 用 Maven Wrapper 跑项目 B，学习容器镜像、端口和配置。 |
| 11:30–13:00 | 对比开发与测试库的建表步骤，核对基础数据与权限差异。 |
| 14:00–15:30 | 写 Dockerfile 并尝试本机启动。用同一业务请求复验。 |
| 15:45–16:45 | 按 GitHub Actions 示例写 CI，故意让一个测试失败再恢复。 |
| 17:00–18:00 | 英文说明一次部署失败，整理银行模拟面需要的图与证据。 |

**练习**　[分析样本](../../labs/BankLab/C/operations.csv) · [项目说明](../../labs/BankLab/PROJECTS.md)

**阅读**　[Spring 与 Docker](https://spring.io/guides/gs/spring-boot-docker/) · [Maven CI](https://docs.github.com/en/actions/tutorials/build-and-test-code/java-with-maven)


## 合上资料再回答

本地测试通过，为什么还要在干净环境重跑？

<details>
<summary>展开自查思路</summary>

机器可能保留依赖、缓存或本地数据。用完整依赖和初始数据重建，记录外部服务替身。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> What does your CI job test?

复习日期　2027-01-18、2027-01-20、2027-01-24。将记不住的部分加入[错题本](../../review/errors.md)。

[D18 · 交付一份客户能使用的分析](../../days/day-18/README.md)　·　[日历](../../README.md)　·　[D20 · 银行科技模拟面试](../../days/day-20/README.md)
