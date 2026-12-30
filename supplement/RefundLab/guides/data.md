# D06–10 · 数据字典和核对方法

在练习包根目录运行。首次创建演练数据库，后续用只读连接执行你自己写的一条查询。

```text
python lab.py build
python lab.py try
python lab.py sql 1
```

先打开 `sql/q01.sql`，按开头的题意补写 SELECT，保存后再运行第三条命令。最后一个数字可换成 1 到 10。文件开头有列名及排序要求。`sql/scratch.sql` 用来实验。核对程序按文本逐格比较，PASS 只表示在给定数据上通过。请勿在这里执行不受信的 SQL，也不要将该脚本接入模型。

| 表 | 一行是什么 | 重点字段 |
|---|---|---|
| customers | 一位模拟客户 | customer_id 主键，region 地区，channel 获客渠道 |
| orders | 一张订单 | order_id 主键，customer_id 外键，ordered_at 下单日，amount_cents 标价或实付，status 为 paid 或 cancelled |
| refunds | 一笔退款记录 | refund_id 主键，order_id 外键，refunded_at 退款记录日，refund_cents 金额，status 为 succeeded 或 pending |

只分析 2026 年 1 至 3 月下单的已支付订单。金额为整数美分。以快照内的所有成功退款回溯至下单月，包括 4 月发生的退款。待处理和取消都不算。按退款发生月统计是另一种业务问题。统计时先将退款按订单汇总再左连接，不要用 SUM(DISTINCT amount_cents) 修补重复，它会合并金额相同的不同订单。

- 退款订单率 = 有成功退款的支付订单数 / 支付订单数。分母 0 返回空值。按月算比率，汇总时再用总分子除以总分母。
- 净销售额 = 支付金额合计减去成功退款金额。练习内不扣税费或运费。
- 1 号订单有两笔成功退款，可手算验证连接粒度。在纸上先画 3 列，写下订单号、实付、每笔退款，再看重复在哪里。

## pandas 与 BI

第 10 天先导出一张每行一张支付单的表。下方为提示，尝试独立写完再核对。Python 环境的安装命令在 service.md，今天装 pandas 即可。

```python
import pandas as pd

o = pd.read_csv("data/orders.csv")
c = pd.read_csv("data/customers.csv")
r = pd.read_csv("data/refunds.csv")
paid = o[o.status == "paid"].copy()
done = r[r.status == "succeeded"].groupby("order_id", as_index=False).refund_cents.sum()
t = paid.merge(c, on="customer_id", validate="many_to_one")
t = t.merge(done, on="order_id", how="left", validate="one_to_one")
t["refund_flag"] = t.refund_cents.notna().astype(int)
t["net_cents"] = t.amount_cents - t.refund_cents.fillna(0).astype(int)
t["month"] = t.ordered_at.str[:7]
assert t.order_id.is_unique
t.to_csv("work/paid.csv", index=False)
print(t.groupby("month").agg(paid=("order_id", "size"), refunded=("refund_flag", "sum"), net=("net_cents", "sum")))
```

第 24 天导入 paid.csv。以 month 为文本或年月维度，检查显示顺序。已支付笔数用行数，退款订单率用 refund_flag 平均值并显示为百分比，净销售额用 net_cents 总和除以 100。先核对总数，再用 region、channel 筛选。仅练习合成数据，不上传真实资料。若暂时不能使用 BI 软件，先保存 pandas 汇总和图，并把 BI 技能标为待补。
