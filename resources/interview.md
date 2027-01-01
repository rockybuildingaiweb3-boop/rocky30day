# 复习时直接练 · 技术英语、数理与客户交付

[每日索引](README.md) · [十道数理与英文追问](../labs/BankLab/drills.md) · [模拟面试评分](../interviews/README.md)

## 每天 15 分钟的用法

用当日已有的英文或复盘时段。先花 3 分钟选一条实际跑过的输入，5 分钟读表和算数，5 分钟录两遍英文，最后 2 分钟写下最想改进的一句话。

| 课程 | 一句话问题 | 回答时带上什么 |
|---|---|---|
| DAY1–3 | What can go wrong even if the total balance stays the same? | 给错人、转错金额、回执写错。选一项，讲出你的一个断言 |
| DAY4–7 | Why did the total increase after a join? | 连接前后行数、T02 和多出的 1800 美分 |
| DAY8–14 | How do you know the transfer rolled back? | 失败插入点、独立读库的两侧余额与流水条数 |
| DAY15–21 | Which channel explains the change? | 两月分母、渠道增量、未能证明的因果 |
| DAY22–27 | What if the source ID is right but the answer is wrong? | B07 的时限和含义。先检查事实，再说明转人工条件 |
| DAY28–30 | What did you leave out of the pilot? | 明确范围、风险、验收方式和下一次回退条件 |

## 五道练习 · 每题先写单位

1. 转出 2500 美分后 A 还剩 7500。原金额的百分之几被转出？
2. 原来入账 13000 美分，错误报表有 14800。相对于原值高估多少？保留两位小数。
3. 异常率从 2.5% 升至 4.5%。分别说出百分点变化和相对增长率。
4. 8 个有答案的问题中 7 个命中。另有 4 个无答案或无权限问题。可回答题的 Recall@3 是多少？
5. 每月 3000 件，每件省 2 分钟，每人时按 30 美元折算，新增月费 1800 美元。理论工时价值扣费后还剩多少？

<details>
<summary>对照计算与追问</summary>

1. 2500 / (2500 + 7500) = 25%。
2. 1800 / 13000 ≈ 13.85%。误用 14800 作分母会回答另一个问题。
3. 增加 2 个百分点，相对增长 2 / 2.5 = 80%。
4. 7 / 8 = 87.5%。其余四题另记拒答与权限结果。
5. 节省 100 人时，折算 3000 美元，扣费后理论空间为 1200 美元。固定工资可能没有减少，复核与维护也需要成本，不能直接声称节省等额现金。

</details>

## 能直接跟读的 45 秒示例

> I checked a simulated transfer from A to B. Both accounts looked right, and the total stayed the same. Then I changed just the recipient on the receipt. A balance check still passed, but the receipt test caught the error. That gave me a clear way to explain the issue to operations. The test covers one local process. I still need to verify what happens when a request is retried after a restart.

第一次跟读练节奏。第二次替换成自己真实做过的实验。若只画过纸面例子，用 “I walked through a hypothetical case” 开头。

## 客户交付模板

| 需要交代的内容 | 一句示范 |
|---|---|
| 使用人和决策 | 运营主管要决定先排查哪个渠道 |
| 可核实的观察 | 两个月各 600 笔，异常增加 12 笔 |
| 尚缺证据 | 尚未看到 web 的版本、批次和故障日历 |
| 验收场景 | 看板切换月份或渠道后，数字与独立查询逐项一致 |
| 退出条件 | 汇总对不上或出现越权数据时，停止展示并回到已核对的离线表 |

[DAY20 模拟面试](../days/day-20/README.md) · [DAY28 限时任务](../days/day-28/delivery.md) · [DAY29 案例](../days/day-29/README.md) · [DAY30 终面](../days/day-30/README.md)
