# Day 15 · 从命令行走到可展示的工具

[D14 · 周复盘 02 · 从干净环境重跑](../../days/day-14/README.md)　·　[日历](../../README.md)　·　[D16 · 项目 C · 用 Python 复核报表](../../days/day-16/README.md)

**2027-01-13**　·　8 小时　·　[当日复盘](review.md)　·　[竞赛准备](../../competitions/README.md)

> 过关标准　能筛选四类差异，卡住可先交服务端列表。

## 课前回忆

用前 10 分钟合上资料，重答这些日期的自测题。[D14 · 周复盘 02 · 从干净环境重跑](../../days/day-14/README.md) · [D12 · 重试与并发](../../days/day-12/README.md) · [D08 · 启动 Spring Boot 服务](../../days/day-08/README.md)

**[备赛提醒](../../competitions/calendar.md) · 08:00–09:00　选做 · 安装 Tableau 并选公开数据**

替换 D15 算法时段。核对参赛资格，准备 Tableau Public 账号和 Desktop Public Edition。阅读 Time 主题要求。可从美联储商业 ACH 年表开始。

## 今日安排

| 太平洋时间 | 动手任务 |
|---|---|
| 08:00–09:00 | 练滑动窗口，求连续 3 日最大异常笔数。 |
| 09:15–11:15 | 学 TypeScript 类型与 React 组件，读懂一张对账表的数据结构。 |
| 11:30–13:00 | 用 SQL 生成只含异常类型、日期、笔数和金额的查询结果。 |
| 14:00–15:30 | 做一个只读页面，先静态数据后接接口，加类型筛选和空状态。 |
| 15:45–16:45 | 验证加载、失败、无数据三种界面，未联调则注明。 |
| 17:00–18:00 | 用 2 分钟英语演示页面，解释为什么没有转账按钮。 |

**练习**　[转账服务要求](../../labs/BankLab/PROJECTS.md) · [后端起步](../../labs/BankLab/README.md)

**阅读**　[TS 入门](https://www.typescriptlang.org/docs/handbook/typescript-in-5-minutes.html) · [React 入门](https://react.dev/learn)


## 合上资料再回答

页面空白时怎样区分没数据与服务出错？

<details>
<summary>展开自查思路</summary>

分开呈现加载、成功无结果、请求失败与成功有数据。提供可重试入口并显示筛选条件。

</details>

用英文录 60 秒，先给结论，再举一个自己跑过的例子。

> How would you explain an empty result?

复习日期　2027-01-14、2027-01-16、2027-01-20。将记不住的部分加入[错题本](../../review/errors.md)。

[D14 · 周复盘 02 · 从干净环境重跑](../../days/day-14/README.md)　·　[日历](../../README.md)　·　[D16 · 项目 C · 用 Python 复核报表](../../days/day-16/README.md)
