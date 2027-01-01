# 把 Java 读成一笔业务 · DAY1–DAY5

[返回资料索引](../README.md) · [环境与命令](../setup.md) · [编号实验](IdDrill.java)

每次只打开当天一节。先写出输出，再看答案。外部阅读放在节末，圈出的题目可以全部使用本地文件完成。

## DAY1　为什么负数会加钱

`long balance = 900;` 是一个以美分为单位的整数。表达式 `balance - (-5)` 的结果为 905，计算本身没错，业务规则漏了校验。把条件写在减法之前。`return` 会结束本次方法，之后的语句不会再执行。

| 自测 | 先口述，再去核对 |
|---|---|
| 900 扣 900 | 哪个符号能允许正好扣完？ |
| 900 扣 901 | 哪个判断可以避免负余额？ |
| 900 扣 0 | 余额相同，能说明系统明确拒绝吗？ |

[起步版](../../DAY1/Day01.java) · [六笔推演](../../DAY1/exercises.md) · [可运行参考版](../../DAY1/answer/Day01.java) · [Java Language Basics](https://dev.java/learn/language/constructs/basics/) 只读变量、比较和控制流。

## DAY2　给每个数字补上含义

`enum` 约定有限的状态名。`record` 给一组结果命名，并生成读取各分量的方法。对 `record Result(Status status, long balance) {}` 而言，可以用 `r.status()` 问原因，用 `r.balance()` 读余额。它们各自回答一个问题。

拿 `[−8,−2,−5]` 手推最大值。若初始最大值是 0，结果会冒出一个从未出现过的数字。先单独处理空数组，再从真实元素起步。把初始化改对，逐次写下每一步的和与最大值。

[十笔独立输入](../../DAY2/requests.csv) · [逐笔对照](../../DAY2/answers.md) · [Oracle Java 21 Records](https://docs.oracle.com/en/java/javase/21/language/records.html) 只看组件与自动生成的方法。

## DAY3　重复编号、同一个对象和同一个账户

在纸上画两张卡片。第一张写 A、10000，第二张写 B、3000。`Account alias = a;` 让一个新变量也指向第一张卡片，`new Account("A",10000)` 则另造一张卡片。即使造了两张卡，编号文字相同仍应拒绝自转。Java 判断字符串内容用 `equals`。

### 先追踪，再动手

| 输入 | 旧集合 | 新增成功 | 是否停下 |
|---|---|---|---|
| 8 | 空 | 是 | 否 |
| 4 | 8 | 是 | 否 |
| 9 | 8、4 | 是 | 否 |
| 4 | 8、4、9 | 否 | 是 |

集合只关心是否已经见过。朴素双循环要逐对比较，无重复的 n 项最多检查 n(n−1)/2 对。散列分布良好时，用集合做成员检查通常可以把总耗时降到线性，代价是存储已见编号。面试时同时说出时间和空间。

```sh
java resources/java/IdDrill.java
java DAY3/Day03.java account
java DAY3/Day03.java transfer
```

第一条运行独立示例，只看前三次 PASS 就可以停下来。后两条运行留有 TODO 的练习。先把 [12 行输入](../../DAY3/cases.csv)中的 03、04、08、11、12 标出预期状态。再解释余额、收款人、回执为什么需要分别验证。

**纸面加练**　模拟整数的最大值只有 99，收款人原有 96。收 3 可以，收 4 会越界。应先比较金额和 `99 − 96`。把 99 换成 `Long.MAX_VALUE`，就能读懂第 11 和第 12 行。避免将长整数交给会自动舍入的电子表格。

[Dev.java 类与对象](https://dev.java/learn/language/oop/classes-objects/) 选构造器、创建对象和 this。再读 [HashSet](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashSet.html) 中 add 的返回值。最后独立做 [217](https://leetcode.com/problems/contains-duplicate/)。

## DAY4　一个集合为什么还不够

重放同一条请求时，除了见过编号，还需要知道当时的内容和答复。用 `Map<Key,Saved>` 保存“调用者与请求号 → 原始业务字段与原回执”。比较业务内容之前要先有可信的身份和权限。示例假定这些已经检查，只模拟一个线程的付款端。

先用手算预测 [IdDrill.java](IdDrill.java) 的后六个检查。R1 申请 A→B 2500，同内容再来一次，再把金额改成 2501 或把目标换成 C。接着提交完全独立的 R2，最后回放 R1。此时 R1 当年的回执余额和当前余额各是多少？

<details>
<summary>展开最后两个数字和一次反向验证</summary>

R1 成功后 7500，重试复用原回执，两个冲突不改变余额。R2 成功后当前余额 5000。重新查 R1，原回执仍是 7500。把示例的重放分支改成返回当前余额，第九项检查就会失败。

</details>

[Map 教程](https://dev.java/learn/api/collections-and-streams/collections-framework/maps/) 重点读 get 与 put。进程退出后内存表会丢失。重启、并发、双边记账和数据库事务留到后续项目验证。

## DAY5　金额相同，编号可能不同

两笔独立申请 R1 和 R2 都是 2500，美分数相同无法证明重放。把渠道的 T02 复制行与这两笔作对照，向同伴解释为什么直接对金额做 DISTINCT 会漏算。再到 [SQL 练习第 4–7 题](../sql/README.md)验证连接行数。
