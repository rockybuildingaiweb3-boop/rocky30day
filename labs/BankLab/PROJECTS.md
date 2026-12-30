# 从 B 到 C 再到 A

这是一个虚构的银行运营场景。所有金额为单一模拟币种的整数美分，全程仅使用练习数据。没有连接任何真实的银行或支付平台。原先的退款练习可以当补充题，无需同时跑两份计划。

## B · 只在本地运行的转账与对账

1. Java 里从扣款函数开始，到 Account、TransferService、TransferResult 三个职责。先处理同币种小金额、无手续费。拒绝负数、零、自转、未知账户及余额不足。检查接收方加法也不能溢出。
2. 单笔请求记录请求人、请求编号、两个账户、金额与状态。数据库把请求人和请求编号组成唯一键。对重放，先验权，再校验与原请求的业务字段完全相同。不要仅凭请求编号就给出他人结果。
3. 在一个数据库事务内完成合法转账与成对流水，按固定顺序锁账户并在锁内重查余额。不要把 Spring 的代理方法自调用当作已验证的事务，必须用实际数据库进行失败注入测试。
4. 例如 A 初始 10000，B 初始 3000。转 2500 后是 7500 和 5500。重复调用结果不变，合计一直为 13000。每个测试重新准备数据，不共享上次运行的余额。
5. 练习请求可以是 POST /transfers，内容为 {"requestId":"req-01","from":"A","to":"B","amountCents":2500}。身份由受信认证结果确定。分别写接口、业务层与数据库测试。只用模拟身份时明确说明，服务仅绑定本机。
6. 对账样本在 seed.sql，与业务服务表互相独立。为展示跨模块集成，可将自己的 D06 对账结果转换成与 C 一致的字段，再写从对账结果到分析层的测试。不要把两份样本直接按编号拼接。

## C · 对账数据分析

C/operations.csv 有 1200 个虚构请求，每个请求只占一行。request_id 是编号，request_day 是请求日，channel 是渠道，amount_cents 是涉及金额，result 为 ok 或四类异常。只要 result 不等于 ok 就算一次异常。异常金额不等于财务损失。这里有意使用独立的较大样本，不能声称它是项目 B 实际运行产生的流量。

从文件夹根目录新建虚拟环境，安装 pandas。先用标准库跑以下片段，再自行用 pandas 和 PostgreSQL 复核。Windows 先尝试 py -3，macOS / Linux 使用 python3。DB 导入使用本地工具的 CSV 导入，留意第一行是表头。

```python
import csv
from collections import Counter

total, bad = Counter(), Counter()
with open("C/operations.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        key = (row["request_day"][:7], row["channel"])
        total[key] += 1
        if row["result"] != "ok":
            bad[key] += 1
for key in sorted(total):
    print(key, bad[key], total[key], bad[key] / total[key])
```

交付一个小表供 A 使用，限定列 month, channel, requests, exceptions。Python API 重新计算 exceptions / requests，分母为 0 时返回空值。月份和渠道须在允许范围。只授权查汇总，拒绝请求客户明细。

## A · 中英双语问答

A/policies.json 每条有 id、role、lang、title、body。B01–B08 有两种语言版本，R01–R02 的两种文本都限 reviewer。ops 只能看 all，reviewer 可看 all 与 reviewer，其他身份看不到资料。先在后端确定身份，过滤后再召回。不得把受限文本发给无权访问者或交给其模型上下文。

A/dev.json 为开发题，A/holdout.json 留到 D26。每套 8 道有依据题、2 道无依据题、2 道越权题。只向业务函数提供 question 和服务端身份，gold 只用于事后评分。英文提问不要光比对英文资料，还可让系统在中文材料里查找，作为跨语言加练。每道记录用户角色、语言、候选编号、回答、引用、耗时、错误和模型版本。

- 本地模型可选 [Ollama](https://docs.ollama.com/quickstart)。能运行时再下载与本机资源相符的模型，未运行时只用固定样本验证接口。
- 先实现 search_policy 和 lookup_summary 两个只读工具。模型只能提出调用，后端检查权限、参数及调用次数。禁止执行任意 SQL。申请需要人工复核时，只生成草稿。
- 回答中即使引用编号合法，仍要核查论断与制度是否一致。记录拒绝原因，超时明确返回降级状态。
- 固定样本可先用 {"status":"answer","answer":"四个工作小时内首次响应","citations":["B07"]}。再把时间改为四个自然日，观察为什么来源编号校验抓不到事实错误。
- 如果没有足够时间，把 A 缩成能查制度、有引用、无资料时能拒答的一条流程。没有真实生成步骤时，在简历中写成双语搜索原型。
