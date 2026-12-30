# SQL 对照解法

先写再打开，按输出列名和顺序比对。不要把参考答案当成自己的项目提交。

## 01  筛选已支付的订单，按订单号升序取前三行。

```sql
SELECT order_id, amount_cents FROM orders
WHERE status = 'paid' ORDER BY order_id LIMIT 3;
```

## 02  统计全期已支付订单数、实付总额（美分）。

```sql
SELECT COUNT(*) AS paid_orders, SUM(amount_cents) AS paid_cents
FROM orders WHERE status = 'paid';
```

## 03  按下单月统计已支付订单数和实付总额。month 形如 2026-01，升序。

```sql
SELECT substr(ordered_at,1,7) AS month, COUNT(*) AS paid_orders,
       SUM(amount_cents) AS paid_cents
FROM orders WHERE status = 'paid'
GROUP BY month ORDER BY month;
```

## 04  按客户地区统计全期已支付订单数，按 region 升序。

```sql
SELECT c.region, COUNT(*) AS paid_orders
FROM orders o JOIN customers c ON o.customer_id = c.customer_id
WHERE o.status = 'paid' GROUP BY c.region ORDER BY c.region;
```

## 05  找出有多笔成功退款的订单，按订单号升序列出笔数。

```sql
SELECT order_id, COUNT(*) AS refund_count FROM refunds
WHERE status = 'succeeded'
GROUP BY order_id HAVING COUNT(*) > 1 ORDER BY order_id;
```

## 06  全期已支付订单中，没有任何成功退款的订单有多少？用 LEFT JOIN 或 NOT EXISTS。

```sql
SELECT COUNT(*) AS no_refund FROM orders o
WHERE o.status = 'paid' AND NOT EXISTS (
  SELECT 1 FROM refunds r WHERE r.order_id=o.order_id AND r.status='succeeded'
);
```

## 07  按下单月升序算净销售额。扣成功退款，保留没有退款的支付单，单位美分。

```sql
WITH r AS (
  SELECT order_id, SUM(refund_cents) AS cents FROM refunds
  WHERE status='succeeded' GROUP BY order_id
)
SELECT substr(o.ordered_at,1,7) AS month,
       SUM(o.amount_cents - COALESCE(r.cents, 0)) AS net_cents
FROM orders o LEFT JOIN r ON r.order_id=o.order_id
WHERE o.status='paid' GROUP BY month ORDER BY month;
```

## 08  按下单月升序列出支付单数和有成功退款的支付单数，每单仅计一次。比率留给 Python 计算。

```sql
WITH r AS (SELECT DISTINCT order_id FROM refunds WHERE status='succeeded')
SELECT substr(o.ordered_at,1,7) AS month, COUNT(*) AS paid_orders,
       COUNT(r.order_id) AS refunded_orders
FROM orders o LEFT JOIN r ON r.order_id=o.order_id
WHERE o.status='paid' GROUP BY month ORDER BY month;
```

## 09  按下单月升序列出支付金额和相对上月的变化额（美分）。用 LAG，首月变化额为 NULL。

```sql
WITH t AS (
  SELECT substr(ordered_at,1,7) AS month, SUM(amount_cents) AS paid_cents
  FROM orders WHERE status='paid' GROUP BY month
)
SELECT month, paid_cents, paid_cents-LAG(paid_cents) OVER (ORDER BY month) AS delta_cents
FROM t ORDER BY month;
```

## 10  按地区分别取全期实付金额最高的 2 笔支付单。金额并列时订单号小者优先。按地区升序、名次升序。

```sql
WITH ranked AS (
 SELECT c.region, o.order_id, o.amount_cents,
        ROW_NUMBER() OVER (PARTITION BY c.region ORDER BY o.amount_cents DESC, o.order_id) AS rn
 FROM orders o JOIN customers c ON c.customer_id=o.customer_id
 WHERE o.status='paid'
)
SELECT region, order_id, amount_cents, rn FROM ranked
WHERE rn<=2 ORDER BY region, rn;
```