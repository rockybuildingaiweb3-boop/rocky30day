# 分段自查 · 先写预测，再展开

[讲义](lesson.md) · [起步程序](Day03.java) · [完整参考实现](answer/Day03.java) · [当日路线](README.md)

<a id="s1"></a>
<details>
<summary>01　余额与判重 · 先写完你自己的循环</summary>

初始 80 美分。扣 81 余额不足，仍有 80。扣 80 通过，剩 0。扣 0 属于非法金额，仍是 0。后两次只有前一次发生了扣款。收款人也应当只在成功时增加对应金额。

`[8,4,9,4]` 依次比较下标 (0,1)、(0,2)、(0,3)、(1,2)、(1,3)，第五次发现 4。最后一位换成 2 时还要比较 (2,3)，共六次。无重复时比较 n(n−1)/2 次，长度 100,000 时有 4,999,950,000 次，计数应用 long，乘法前先提升类型。

```java
for (int i = 0; i < ids.length; i++) {
    for (int j = i + 1; j < ids.length; j++) {
        if (ids[i] == ids[j]) return true;
    }
}
return false;
```

双循环最坏时间 O(n²)，额外空间 O(1)。集合版依次试插 4、7、4，前两次新增，第三次没有新增。`seen.add(id)` 返回 false 时说明此前已见过。散列分布良好时总时间通常 O(n)，额外空间 O(n)。本地 7 例通过只能说明这七个输入的结果正确，复杂度要靠分析。

</details>

<a id="s2"></a>
<details>
<summary>02　账户对象 · 哪两张卡会一起改变？</summary>

`a == alias` 为 true，`a == copy` 为 false，`a.id.equals(copy.id)` 为 true。修改 a 时 alias 读到 9900，copy 仍为 10000。提前保存的 long 数值仍为 10000。业务上这两个编号指向同一账户，拒绝自转。真实服务还需要让一个编号对应唯一可信的账户状态。

```java
if (id == null || id.isBlank() || opening < 0)
    throw new IllegalArgumentException("Invalid opening account");
this.id = id;
this.balance = opening;
```

从左到右判断，第一项为真时不会再执行 `id.isBlank()`。空字符串、全空格和 null 均应被拒绝。零余额是一张有效的空卡，可以收款。

</details>

<a id="s3"></a>
<details>
<summary>03　数据库 · 先分别数行和编号</summary>

| 表 | 行数 | 不同交易编号 | 唯一标识这一行的列 |
|---|---:|---:|---|
| lab_book | 6 | 6 | transfer_id |
| lab_report | 6 | 5 | report_line |

T02 在内部为一笔已入账的 1800 美分。渠道第 2、3 行各 1800，行号不同，所以两行都合法。若直接求和会得到 3600，尚不能判定实际扣款两次。T05 在内部为拒绝的 999，渠道无匹配行。T03 两边各一笔，内部 4000，渠道 3900，按内部减渠道差 100 美分。

给同事的写法可以是“内部只查到一笔 T02，渠道文件有两行同编号记录。请用原始结算凭证和账户流水核实，确认后再答复客户。” 这里能确认报告重复，资金后果还缺证据。

</details>

<a id="s4"></a>
<details>
<summary>04　12 行状态、余额和流水 · 前两列余额按参数顺序</summary>

M 表示 `Long.MAX_VALUE`，即 9223372036854775807。空白账户记作 —。除表内列出的四笔成功，其余均无流水。

| 行 | 状态 | 付款后 | 收款后 | 变化记录 |
|---|---|---:|---:|---|
| 01 | POSTED | 7500 | 5500 | A −2500，B +2500 |
| 02 | POSTED | 2875 | 10125 | B −125，A +125 |
| 03 | POSTED | 0 | 13000 | A −10000，B +10000 |
| 04 | INSUFFICIENT | 10000 | 3000 | 无 |
| 05 | INVALID_AMOUNT | 10000 | 3000 | 无 |
| 06 | INVALID_AMOUNT | 10000 | 3000 | 无 |
| 07 | SELF | 10000 | 10000 | 无，同一对象 |
| 08 | SELF | 10000 | 80 | 无，同编号、不同对象 |
| 09 | UNKNOWN_ACCOUNT | — | 3000 | 无 |
| 10 | UNKNOWN_ACCOUNT | 10000 | — | 无 |
| 11 | POSTED | 9999 | M | A −1，B +1 |
| 12 | OVERFLOW | 10000 | M | 无 |

第 11 行收款方只剩 1 美分空间，刚好能放下。第 12 行剩余空间为 0，若先付款，发现收不下才返回，就会只少一边。拒绝检查必须在第一次写入前完成。对照[参考版](answer/Day03.java)，避免复制整个文件覆盖自己的实现。

</details>

<a id="s5"></a>
<details>
<summary>05　为什么测试必须同时读余额和流水</summary>

| 场景 | A | B | C | 合计 | 哪项检查暴露错误 |
|---|---:|---:|---:|---:|---|
| 正确 | 7500 | 5500 | 0 | 13000 | 均符合 |
| 实际给 C | 7500 | 3000 | 2500 | 13000 | B 未增加、C 不应变化 |
| 多转 1 | 7499 | 5501 | 0 | 13000 | A、B 变化量不等于请求金额 |
| 只把流水写成 C | 7500 | 5500 | 0 | 13000 | 余额都对，收款流水编号不对 |

正常例子应检查 `a.balance() == 7500`、`b.balance() == 5500` 和 `r.legs().equals(List.of(new Leg("A",-2500), new Leg("B",2500)))`，并确认状态为 POSTED。若另有 C，也应验证它没变。前三行属于纸面三账户对照，Java 的故障实验对应最后一行。

连续演示第 1 步 POSTED 后 A=7500、B=5500。第 2 步 7501 超过 7500，INSUFFICIENT。第 3 步 SELF。后两步都没有流水，最终仍为 7500、5500。把同一笔合法请求重新交给今天的函数，它可能再转一次。请求重放留给 DAY4。

</details>

<a id="s6"></a>
<details>
<summary>06　数理五题、英文答辩与一句追问</summary>

1. (228 + 51) / (240 + 60) = 279 / 300 = **93%**。95% 和 85% 简单平均得 90%，错误地给两个渠道相同权重。
2. 228/240 − 51/60 = 95% − 85% = **10 个百分点**。
3. (570000 + 153000) / 100 = **7230 美元**。
4. 7230 / 279 ≈ **25.91 美元/已入账笔**。若除以 300，得到 **24.10 美元/请求**，表示平均每次请求带来的入账金额。
5. (12 + 3) × 8 / 60 = **2 人时**，一人连续处理需两小时。

以下为口语示例。没跑过的环节改成计划或假设，自行录音时换成自己的例子。

> Hi, I’m Rocky. I’m learning to build reliable banking software with Java. In a small transfer simulator, I check who paid, who received the money and how much changed. Say Alice sends Bob twenty-five dollars. Alice’s balance should fall by exactly twenty-five dollars, and Bob’s should rise by the same amount. Both entries must name the right accounts. If I credit a third person, the total still balances. That’s why I check each account and the receipt separately. On rejection, neither balance should change and there should be no entries. This version runs in memory. My next step is to handle retries so that a second click can’t repeat a payment.

追问 “What if a request times out?” 超时只说明暂时没收到结果。今天没有持久化请求记录，不能保证重试只扣一次。明天按请求人、编号和业务内容区分重放与冲突。

</details>
