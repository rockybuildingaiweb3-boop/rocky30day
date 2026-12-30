# 先独立做，再核对

## Java 第一天

```java
static long debit(long balance, long amount) {
    if (amount <= 0 || amount > balance) return balance;
    return balance - amount;
}
```

这只模拟单个余额，尚未展示另一账户、数据库事务、并发或审计。第 2 晚请把拒绝原因与余额一起返回，确认 0 被拒绝。

## SQL 对照

1. 入账 T01、T02、T03、T04、T06。
2. 已入账 5 笔共 13000，拒绝 1 笔共 999。
3. 三天金额为 4300、7500、1200，笔数 2、2、1。HAVING 后只留前两天。
4. T02 在渠道中出现两次。
5. 原始左连接 6 行，错误的内部金额合计 14800。
6. 内部有、渠道无的是 T04。
7. 渠道有、内部无的是 T07。
8. 另有 T03 金额不符，渠道少 100。T01 和 T06 正常。四项异常各一个，重复记录不再归到金额不符。
9. NULL、3200、-6300。
10. T01、T03、T06。

第 8 题的 PostgreSQL 参考写法。先合并成每个编号一行，再比较。

```sql
WITH b AS (
  SELECT transfer_id, amount_cents FROM lab_book WHERE status = 'posted'
), r AS (
  SELECT transfer_id, COUNT(*) AS n, MIN(amount_cents) AS cents
  FROM lab_report GROUP BY transfer_id
), compared AS (
  SELECT COALESCE(b.transfer_id, r.transfer_id) AS id,
     CASE WHEN b.transfer_id IS NULL THEN 'report_only'
          WHEN r.transfer_id IS NULL THEN 'book_only'
          WHEN r.n > 1 THEN 'duplicate'
          WHEN b.amount_cents <> r.cents THEN 'mismatch'
          ELSE 'ok' END AS result
  FROM b FULL OUTER JOIN r ON b.transfer_id = r.transfer_id
)
SELECT * FROM compared WHERE result <> 'ok' ORDER BY id;
```

真实业务还需要确认时间范围、时区、币种、延迟到账、冲正、拆分与合并等规则。这里简化成一个批次、同币种、预期一笔对一笔。
