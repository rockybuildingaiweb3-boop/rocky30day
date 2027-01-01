# 学习资料库 · Rocky 30 Day

[课程首页](../README.md) · [下载整个仓库 ZIP](https://github.com/rockybuildingaiweb3-boop/rocky30day/archive/refs/heads/main.zip) · [Windows 从零启动](setup.md) · [30 天手册](../plans/BankLab-30-Days.pdf) · [竞赛资料](../competitions/README.md)

**现在学 DAY3**　先打开[完整课堂](../DAY3/BankLab-Day03.html)，下载原文件后双击。点“开始之前”可单独保存 Java、CSV、SQL、语音回放与日历。想在 GitHub 直接阅读就看[分时讲义](../DAY3/lesson.md)。第一次运行 Java 见[环境指引](setup.md)。

## 前三天 · 完整课堂与可运行文件

| 日课 | 讲义与题目 | 数据与代码 | 独立核对 | 日历 |
|---|---|---|---|---|
| [DAY1](../DAY1/README.md) | [完整课堂](../DAY1/BankLab-Day01.html) · [扣款六例](../DAY1/exercises.md) | [起步版](../DAY1/Day01.java) | [参考版](../DAY1/answer/Day01.java) · [复习卡](../DAY1/review.md) | [全天](../DAY1/BankLab-Day01.ics) |
| [DAY2](../DAY2/README.md) | [完整课堂](../DAY2/BankLab-Day02.html) · [讲义](../DAY2/lesson.md) | [起步版](../DAY2/Day02.java) · [十笔请求](../DAY2/requests.csv) | [解析](../DAY2/answers.md) · [参考版](../DAY2/answer/Day02.java) · [复习卡](../DAY2/review.md) | [主课](../DAY2/BankLab-Day02-Study.ics) / [全天](../DAY2/BankLab-Day02.ics) |
| [DAY3](../DAY3/README.md) | [完整课堂](../DAY3/BankLab-Day03.html) · [讲义](../DAY3/lesson.md) | [起步版](../DAY3/Day03.java) · [12 笔请求](../DAY3/cases.csv) · [查表](../DAY3/inspect.sql) | [解析](../DAY3/answers.md) · [参考版](../DAY3/answer/Day03.java) · [复习卡](../DAY3/review.md) | [主课](../DAY3/BankLab-Day03-Study.ics) / [全天](../DAY3/BankLab-Day03.ics) |

已导入 [46 天赛历](../competitions/BankLab-Competitions.ics)时，DAY2 和 DAY3 只选主课版。完整课堂、简版练习页和不同机器的浏览器进度可能分开保存，收工前导出自己的笔记。

## 每天读哪一节

前三天已提供完整互动课堂。后续各天可以从下表进入原日课、专题讲解、可复用的练习和阅读材料。外部阅读按需选一项，先做表内的小任务，避免把整个网站从头看完。

<a id="week1"></a>
### DAY1–7 · Java 与对账

| 日课 | 仓库里的任务 | 对照阅读 |
|---|---|---|
| [01](../DAY1/README.md) | [Java 入门](java/README.md) · 给 900 扣 901，解释提前返回 | [变量与控制流](https://dev.java/learn/language/constructs/basics/) |
| [02](../DAY2/README.md) | 用[拒绝状态](../DAY2/lesson.md)解释两笔零余额 | [record 组件](https://docs.oracle.com/en/java/javase/21/language/records.html) |
| [03](../DAY3/README.md) | [追踪集合](java/README.md) · [看 T02](../DAY3/inspect.sql) · [旧回答晚到](../competitions/twilio-voice-ai/day03.md) | [构造器与 this](https://dev.java/learn/language/oop/classes-objects/) · [HashSet.add](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashSet.html) |
| [04](../days/day-04/README.md) | [重放与同号冲突](java/IdDrill.java) · [SQL 1–3](sql/README.md) | [Map 的 get、put](https://dev.java/learn/api/collections-and-streams/collections-framework/maps/) |
| [05](../days/day-05/README.md) | [SQL 4–7](sql/README.md) · 用连接前后的行数解释多出的 1800 | [左连接](https://www.postgresql.org/docs/current/tutorial-join.html) |
| [06](../days/day-06/README.md) | [SQL 8–10](sql/README.md) · 找齐四种异常，再按天排名 | [窗口函数](https://www.postgresql.org/docs/current/tutorial-window.html) |
| [07](../days/day-07/README.md) | [重跑十题](sql/run.py) · 复写一道错题后再看[解析](../labs/BankLab/reference/checks.md) | [Pro Git 第 2 章](https://git-scm.com/book/zh/v2) |

<a id="week2"></a>
### DAY8–15 · 从服务到页面

| 日课 | 仓库里的任务 | 对照阅读 |
|---|---|---|
| [08](../days/day-08/README.md) | [本地接口示例](projects/api.http) · 先验证前三个 GET | [REST 控制器](https://spring.io/guides/gs/rest-service/) |
| [09](../days/day-09/README.md) | [验收表 B](projects/README.md) · 正常请求与零金额请求 | [Web 层测试](https://spring.io/guides/gs/testing-web/) |
| [10](../days/day-10/README.md) | [项目 B 约定](../labs/BankLab/PROJECTS.md) · 核对受影响行数 | [JDBC 查询与参数](https://spring.io/guides/gs/relational-data-access/) |
| [11](../days/day-11/README.md) | [手动回滚](projects/rollback.sql) · 对照服务层异常 | [事务边界](https://spring.io/guides/gs/managing-transactions/) |
| [12](../days/day-12/README.md) | [请求重试与冲突](projects/api.http) · 重启之后再查 | [行锁与死锁](https://www.postgresql.org/docs/current/explicit-locking.html) |
| [13](../days/day-13/README.md) | [服务验收表](projects/README.md) · 对比本人、其他身份和未登录 | [授权检查](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) |
| [14](../days/day-14/README.md) | [面试练习](interview.md) · 新环境重跑并解释回滚证据 | [事务提交与撤销](https://www.postgresql.org/docs/current/tutorial-transactions.html) |
| [15](../days/day-15/README.md) | [静态筛选函数](projects/README.md) · 用 SQL 第 8 题验证空状态 | [React 列表与状态](https://react.dev/learn) |

<a id="week3"></a>
### DAY16–21 · 分析与交付

| 日课 | 仓库里的任务 | 对照阅读 |
|---|---|---|
| [16](../days/day-16/README.md) | [源数据](../labs/BankLab/C/operations.csv) · [Python 与 SQL 交叉核对](projects/metrics.py) | [pandas 分组](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html) |
| [17](../days/day-17/README.md) | [看板口径](projects/README.md) · 核对筛选后的分母 | [Power BI Desktop](https://learn.microsoft.com/zh-cn/power-bi/fundamentals/desktop-getting-started) |
| [18](../days/day-18/README.md) | [客户交付模板](interview.md) · 解释为何不能证明因果 | [案例访谈](https://www.bain.com/careers/hiring-process/case-interview/) |
| [19](../days/day-19/README.md) | [同一组请求](projects/api.http)在两套环境复测 | [Docker 入门](https://docs.docker.com/get-started/) |
| [20](../days/day-20/README.md) | [面试评分表](../interviews/README.md) · [数理十题](../labs/BankLab/drills.md) | [案例练习](interview.md) |
| [21](../days/day-21/README.md) | [错题本](../review/errors.md) · 列一张可复现证据表 | [变更记录](https://git-scm.com/book/zh/v2) |

<a id="week4"></a>
### DAY22–30 · AI、FDE 与面试

| 日课 | 仓库里的任务 | 对照阅读 |
|---|---|---|
| [22](../days/day-22/README.md) | [制度](../labs/BankLab/A/policies.json) · [按权限检索](projects/retrieval.py) | [FastAPI 中文教程](https://fastapi.tiangolo.com/zh/tutorial/first-steps/) |
| [23](../days/day-23/README.md) | [开发题](../labs/BankLab/A/dev.json) · 比较同一题的候选前三名 | [向量检索](https://docs.ollama.com/capabilities/embeddings) |
| [24](../days/day-24/README.md) | [B07 反例](projects/README.md) · 区分引用正确与事实正确 | [结构化输出](https://docs.ollama.com/capabilities/structured-outputs) |
| [25](../days/day-25/README.md) | [工具调用边界](../labs/BankLab/PROJECTS.md) · 拒绝越界参数 | [工作流与 Agent](https://www.anthropic.com/engineering/building-effective-agents) |
| [26](../days/day-26/README.md) | [评测步骤](projects/README.md) · 版本冻结后再去当日页打开留出集 | [Agent 评测](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| [27](../days/day-27/README.md) | [客户交付模板](interview.md) · 写出故障与回退步骤 | [服务监控](https://sre.google/sre-book/monitoring-distributed-systems/) |
| [28](../days/day-28/README.md) | [120 分钟任务](../days/day-28/delivery.md) · 截止后再对照[汇总脚本](projects/metrics.py) | [React 组件](https://react.dev/learn) |
| [29](../days/day-29/README.md) | [第五道估算题](interview.md) · 区分工时价值与现金节省 | [客户案例](https://www.bain.com/careers/hiring-process/case-interview/) |
| [30](../days/day-30/README.md) | [终面评分](../interviews/README.md) · 录制一个能复现的案例 | [英文追问](interview.md) |

## 竞赛资料

| 项目 | 练习顺序 | 官方入口 |
|---|---|---|
| Second Look | [双语改口](../DAY1/SecondLook/README.md) → [同额交易](../competitions/twilio-voice-ai/day02.md) → [迟到确认](../competitions/twilio-voice-ai/day03.md) → [来电测试](../competitions/twilio-voice-ai/CALLS.md) | [规则](https://twilio.devpost.com/rules) · [语音事件文档](https://www.twilio.com/docs/voice/conversationrelay/websocket-messages) |
| Last 120 | [需求与验收矩阵](../competitions/developerweek-2027/README.md) · 按[赛历](../competitions/calendar.md)到对应阶段再开发 | [规则](https://developerweek-2027-hackathon.devpost.com/rules) |

正式比赛的题目和提交服从当期规则。学习用模拟数据、离线代码和个人练习单独记录。第三方课程、软件与赛事保留官方入口，原创讲解、练习和可公开的样本均放在本仓库。

[查更多专题参考](../labs/BankLab/links.md) · [学习完成后的记录方法](../review/README.md)
