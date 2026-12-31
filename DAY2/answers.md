# DAY2 · 对照与解释

[回到练习](lesson.md) · [完整 Java 参考实现](answer/Day02.java) · [晚间实验](../competitions/twilio-voice-ai/day02.md)

按时段展开。若答错，先用最小输入复现，再读答案。答案代码和起步版同名，分别在自己的目录用 `java Day02.java` 运行。

## 01　同一个零有几种含义

<details>
<summary>展开连续三次扣款与四组数组结果</summary>

从 350 连续扣 0、350、1，得到 `INVALID_AMOUNT / 350`、`APPROVED / 0`、`INSUFFICIENT_FUNDS / 0`。第二笔成功用完余额，第三笔被拒。两次都看到零，却需要给客户不同的解释。

| 输入 | 合计 | 最大值 |
|---|---:|---:|
| 空数组 | 0 | null |
| 单个 0 | 0 | 0 |
| -7, -2, -9 | -18 | -2 |
| 4, -2, 8, 8 | 18 | 8 |

先在访问 `values[0]` 之前拦住空数组。其余情况用第一个真实观测初始化最大值，和从零开始。遍历时每个数都加一次，遇到更大值才换最大值。排序会做额外工作，这里无需知道第二名。

</details>

## 02　如何解释两种拒绝

<details>
<summary>展开分支轨迹与客服文案</summary>

| 从 500 开始 | 非正数 | 超余额 | 结果 |
|---|---|---|---|
| 120 | 假 | 假 | APPROVED / 380 |
| 0 | 真 | 未执行 | INVALID_AMOUNT / 500 |
| 501 | 假 | 真 | INSUFFICIENT_FUNDS / 500 |

500 扣 500 成功后为零，500 扣 501 拒绝后仍有 500。只用“余额非零”就会同时漏报和误报。500 扣 0 与扣 501 同样保持 500，却需要不同的解决办法。布尔值只说是否成功，状态进一步指出用户下一步能做什么。

```java
static String explain(Status s) {
    if (s == Status.INVALID_AMOUNT) return "请输入大于零的金额。";
    if (s == Status.INSUFFICIENT_FUNDS) return "余额不足，本次未扣款。";
    return "扣款成功。";
}
```

先验证再扣款，让拒绝分支直接保留原余额。若先减，负数可能让结果变大，极端输入还可能引起整数溢出。分组读 `status()`，金额核对读 `balance()`。

</details>

## 03　十笔请求的两条核对路径

<details>
<summary>展开逐笔结果、三组汇总与业务答复</summary>

| 编号 | 状态 | 新余额 | 实扣 |
|---|---|---:|---:|
| R01 | APPROVED | 7500 | 2500 |
| R02 | APPROVED | 0 | 350 |
| R03 | INSUFFICIENT_FUNDS | 0 | 0 |
| R04 | INVALID_AMOUNT | 350 | 0 |
| R05 | INVALID_AMOUNT | 350 | 0 |
| R06 | INSUFFICIENT_FUNDS | 350 | 0 |
| R07 | APPROVED | 999 | 1 |
| R08 | INVALID_AMOUNT | 0 | 0 |
| R09 | INSUFFICIENT_FUNDS | 2400 | 0 |
| R10 | APPROVED | 4851 | 149 |

| 状态 | 笔数 | 带符号请求合计（分） | 实扣合计（分） |
|---|---:|---:|---:|
| APPROVED | 4 | 3000 | 3000 |
| INVALID_AMOUNT | 3 | -50 | 0 |
| INSUFFICIENT_FUNDS | 3 | 3352 | 0 |
| 总计 | 10 | 6302 | 3000 |

第一条路径，2500 + 350 + 1 + 149 = 3000。第二条路径，19800 − 16800 = 3000。实际扣了 30.00 美元。6302 是带符号的原始输入合计，包含了不应扣款的请求。

**给运营的两句话**　六笔拒绝中三笔金额无效，三笔余额不足，样本中没有限额拒绝的证据。建议先核查输入校验，再取有代表性的业务样本，按拒绝原因分组，并单独统计技术故障。

</details>

## 04　为什么“只查余额”会拿到虚高的分数

<details>
<summary>展开三条失败输出与最小修复</summary>

| 输入 | 起步版返回 | 正确结果 | 漏检风险 |
|---|---|---|---|
| R02 · 350 扣 350 | INSUFFICIENT_FUNDS / 350 | APPROVED / 0 | 两个字段都错 |
| R04 · 350 扣 0 | APPROVED / 350 | INVALID_AMOUNT / 350 | 余额正确，错误地报了成功 |
| R08 · 0 扣 0 | INSUFFICIENT_FUNDS / 0 | INVALID_AMOUNT / 0 | 余额正确，拒绝原因错 |

只查余额会得到 **9/10**。按两个字段同时核对只有 **7/10**。第一条判断包含零后 R04、R08 恢复，升到 9/10。再允许正金额等于余额，升到 10/10。

```java
static Result debit(long balance, long amount) {
    if (amount <= 0) return new Result(Status.INVALID_AMOUNT, balance);
    if (amount > balance) return new Result(Status.INSUFFICIENT_FUNDS, balance);
    return new Result(Status.APPROVED, balance - amount);
}
```

</details>

## 05　四条自己写的测试

<details>
<summary>展开 E1 至 E4 的预期与反向验证</summary>

```java
check("E1", 1, -1, Status.INVALID_AMOUNT, 1);
check("E2", 1, 0, Status.INVALID_AMOUNT, 1);
check("E3", 1, 1, Status.APPROVED, 0);
check("E4", 1, 2, Status.INSUFFICIENT_FUNDS, 1);
```

把 `>` 暂改成 `>=` 会让 E3 失败。把第一条 `<=` 暂改为 `<` 会让 E2 失败。分别试，再还原。若 E1 失败，先排查是否用负数做了减法。E4 必须保留原余额。

</details>

## 06　五题数理与 60 秒英文

<details>
<summary>展开计算过程与英文答题样本</summary>

1. 4 ÷ 10 = 40% 成功，6 ÷ 10 = 60% 拒绝。业务拒绝不自动等于系统故障。
2. 去掉两笔零和一笔负数后，4 ÷ 7 约为 57.14%。分母改变了，不能直接宣称系统改进。
3. 拒绝中 3 ÷ 6 = 50%，全部请求中 3 ÷ 10 = 30%。
4. 55% − 40% = 15 个百分点。相对增幅为 15 ÷ 40 = 37.5%。
5. (18 + 32) ÷ (20 + 80) = 50%。直接平均 90% 与 40% 得 65%，这会把仅 20 笔的渠道当成占一半。

*I check the decision and the remaining balance separately. Imagine I have three dollars and fifty cents and spend exactly that amount. The debit succeeds and leaves zero. If I then try to spend one more cent, the request fails, but the balance still reads zero. A balance alone cannot tell those two outcomes apart. In this exercise, each test checks both the status and the balance. I also test a zero amount, because the balance can stay correct even when the program reports success by mistake. These are local tests with synthetic data. They don’t cover two requests running at the same time.*

闭卷追问 *What would a customer see if the amount were zero?* 可以回答 *We’d ask them to enter a positive amount and confirm that no money was taken.*

</details>
