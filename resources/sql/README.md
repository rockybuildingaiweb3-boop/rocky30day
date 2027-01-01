# SQL 对账实验 · 从读表到核对 10 道题

[30 天资料](../README.md) · [原始题目](../../labs/BankLab/queries.md) · [练习纸](practice.sql) · [核对工具](run.py) · [参考查询](answers.sql)

## 先做一题

从仓库根目录操作。第一次把练习纸复制到私人目录，保留 `-- Q01` 到 `-- Q10` 的标题。每题只写一条查询。Windows PowerShell 可运行下面两行，已有副本时不会覆盖。

```powershell
New-Item -ItemType Directory -Force -Path private | Out-Null
if (-not (Test-Path private/my.sql)) { Copy-Item resources/sql/practice.sql private/my.sql }
```

打开 `private/my.sql`，在第 1 题下面补充以下语句，自己填出 WHERE 条件。文件请存成 UTF-8。

```sql
SELECT transfer_id, amount_cents
FROM lab_book
WHERE /* 此处填写入账条件 */
ORDER BY transfer_id;
```

```powershell
py -3 resources/sql/run.py 1 --mine private/my.sql
py -3 resources/sql/run.py 1 2 3 --mine private/my.sql
py -3 resources/sql/run.py 1 --reference
```

macOS 或 Linux 先执行 `mkdir -p private` 和 `cp -n resources/sql/practice.sql private/my.sql`，将 `py -3` 改成 `python3`。每次脚本都会在内存中重新装入[原始样本](../../labs/BankLab/seed.sql)，使用 Python 3.10+ 自带的 SQLite，窗口题需要 SQLite 3.25+。空题、语法错或结果不匹配会以非零状态退出。列别名可变，列顺序和行顺序要与下表相同。只执行你自己信任的本地 SQL。

**PostgreSQL 路线**　按 [DAY3 建库指南](../../DAY3/lesson.md#s3)仅在空练习库装入种子一次，之后直接在 pgAdmin 跑自己的 SELECT。对照题目、列顺序与实际返回值。SQLite 的自动核对覆盖这些固定输入，PostgreSQL 的类型、执行计划、锁和事务需在该环境单独验证。

## 按课程分批练

| 题号 | 先想清楚 | 输出列与排序 |
|---|---|---|
| 01 | 拒绝请求的金额为何不能计入实付？ | 编号、金额，按编号升序 |
| 02 | 同一张表，状态不同就应分开统计 | 状态、笔数、金额，按状态升序 |
| 03 | WHERE 先挑行，HAVING 再筛选分组 | 日期、笔数、金额，只保留至少两笔入账的日期，按日期升序 |
| 04 | 渠道行号可以不同，交易编号却可能相同 | 重复的交易编号、出现次数，按编号升序 |
| 05 | LEFT JOIN 把同一笔内部金额带到了几行？ | 单行返回连接前笔数、前金额、后行数、后内部金额 |
| 06 | 仅在内部入账，渠道哪一笔缺失？ | 编号升序，试用 NOT EXISTS |
| 07 | 倒过来查时要排除内部的拒绝记录 | 仅渠道有的不同编号升序 |
| 08 | 一个编号只进一个异常类别 | 编号、分类，按编号升序，分类采用 report_only、book_only、duplicate、mismatch |
| 09 | 先合计每日入账，再与上一有记录日比较 | 日期、当天合计、差额，首日为 NULL，日期升序 |
| 10 | 并列最大先选编号最小者 | 日期、编号、金额，按日期升序 |

- **DAY3**　先跑 [inspect.sql](../../DAY3/inspect.sql)。用 T02 解释一笔交易与一行报告的区别。
- **DAY4**　完成 1–3。参考 [聚合函数](https://www.postgresql.org/docs/current/tutorial-agg.html)，画出过滤前后的行数。
- **DAY5**　完成 4–7。读 [JOIN](https://www.postgresql.org/docs/current/tutorial-join.html) 的 LEFT OUTER JOIN 一段。内部 T02 是 1800，两条报告记录会把同一笔带入两次。问自己，若增加一笔不同编号的 1800，`SUM(DISTINCT amount_cents)` 为什么也会算错？
- **DAY6**　完成 8–10。读[窗口函数](https://www.postgresql.org/docs/current/tutorial-window.html)的 PARTITION BY 和 ORDER BY。第 8 题先用两侧编号的并集，再逐侧连接。这样既保留渠道单边项，又能先按编号聚合。
- **DAY7**　运行 `py -3 resources/sql/run.py --mine private/my.sql`。10/10 后换一组输入复查，避免写死编号。只在新建的练习副本中给同一天增加一笔同额入账，请同伴先预测第 10 题胜出者。

<details>
<summary>核对一个容易被掩盖的错误</summary>

入账 5 笔合计 13000。原始左连接得 6 行 14800，多出的 1800 来自 T02。T04 在左连接后仍占一行，渠道列为 NULL。T07 只存在于右侧，因此左连接不能发现它。先按渠道编号归组，再以两侧所有编号为范围比较，才可以同时看到 T02 重复、T03 金额差、T04 仅内部、T07 仅渠道。详见[另一种 PostgreSQL 写法](../../labs/BankLab/reference/checks.md)。

</details>
