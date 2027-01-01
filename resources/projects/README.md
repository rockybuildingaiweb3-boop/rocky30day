# 三个项目怎么练 · 从验收条件开始

[每日索引](../README.md) · [完整项目约定](../../labs/BankLab/PROJECTS.md) · [面试模拟](../interview.md)

## B　转账服务与前端 · DAY8–15、19

先从 [Spring Initializr](https://start.spring.io/) 生成 Maven、Java 21 的项目，选兼容的稳定版本。DAY8 先用 Spring Web 和 Validation。DAY10 接库时再添加 JDBC 和 PostgreSQL Driver，并使用独立的本地业务库。查看 [Web 服务示例](https://spring.io/guides/gs/rest-service/) 的控制器，先看请求路径如何映射到方法。第一天只返回固定合成数据。

[八个请求示例](api.http)给出这套课程建议采用的本地接口。服务由你实现。用支持 HTTP 文件的编辑器逐条发送，或将 JSON 放入自己的测试。示例假定使用相同的已授权模拟身份。若你的接口名称不同，先改本地请求文件。

| 日课 | 最小输入 | 观察与验收 |
|---|---|---|
| D08 | GET /health、/accounts/A、/accounts/X | 服务可用，A 返回 10000，未知账户返回 404 |
| D09 | 第一次 POST R1，再试金额 0 | 先看收据与双方余额，再确认无效请求没有写入 |
| D10 | 在本地独立库执行参数化更新 | 受影响行数为 1 才能继续。找不到账户时整笔失败 |
| D11 | [可回滚的临时表实验](rollback.sql) | 用一条全新的 PostgreSQL 连接完整执行，关闭连接清理临时表。实际服务还要在扣款后抛出测试异常并重新读库 |
| D12 | R1 原样再次提交、同号改为 2501 | 前者返回原结果，后者报冲突。重启后重做。并发挑战用 100 各扣 80 |
| D13 | 本人、其他身份、未登录 | 用各自的服务端身份测试，客户端改角色字段不能扩大范围。记录请求号、状态、耗时，不存真实身份 |
| D14 | 新终端从零重跑 | 对每条请求记录输入、预期、实际和重启后状态。权限或守恒失败先修复 |
| D15 | 只读展示四种对账差异 | 用 SQL 题 8 的输出，按类型过滤。加载中、加载失败、零条结果分别展示 |
| D19 | 同一笔请求在本机与容器重复验证 | 分别写下 Maven 测试、容器启动、远程 CI 的实测情况。只有配置文件时不能写运行通过 |

**为什么事务实验有两段？** 第一段在付款后停下，先看见 7500 / 3000，再回滚到 10000 / 3000 且没有孤立流水。第二段完整提交，变成 7500 / 5500，两条流水相加为 0。它演示固定输入，无法验证服务层的异常传播、锁顺序或并发请求。

**前端小题**　先把第 8 题输出转成数组。用 [TypeScript](https://www.typescriptlang.org/docs/handbook/typescript-in-5-minutes.html) 给 result 限定可选值，用 [React](https://react.dev/learn) 的列表与状态处理筛选。让展示组件只读 rows 和选中类型，先手动验证选择 duplicate 仅剩 T02，再练清空筛选。

```ts
type Kind = "book_only" | "report_only" | "duplicate" | "mismatch"
type Row = { transferId: string, result: Kind }
const visibleRows = (rows: Row[], selected: Kind | "all") =>
  rows.filter(row => selected === "all" || row.result === selected)
```

## C　报表与数据分析 · DAY16–18、28

先读 [1,200 条模拟请求](../../labs/BankLab/C/operations.csv) 的前五行。每条请求分配一个唯一 ID。月份取请求日期，异常标记看 result 是否为 ok，金额为美分。金额描述涉及规模，不能直接写成损失。

```powershell
py -3 resources/projects/metrics.py
```

[双重汇总样例](metrics.py)在读入时检查编号、日期、渠道、金额和状态，发现坏行就带行号停止。先用 Counter 算，再用内存 SQLite 独立聚合。每行 ALL 为月度小计，画图时不要再与其他三行相加。

<details>
<summary>自己算完再核对月度和分渠道结果</summary>

1 月为 15/600，即 2.50%。2 月为 27/600，即 4.50%。月度增加 2 个百分点。web 从 8/200 到 20/200，增加 12 笔。mobile 和 branch 各自的异常笔数没变。当前只能定位增量所在渠道，解释原因还要补上线记录、渠道批次、故障时段等证据。

</details>

**用 pandas 再验一次**　安装选做。用 `py -3 -m venv .venv` 建隔离环境，在 Windows 运行 `.\.venv\Scripts\python.exe -m pip install pandas`。将下方脚本保存在私人目录，用同一解释器从仓库根目录执行。[分组统计阅读](https://pandas.pydata.org/docs/getting_started/intro_tutorials/06_calculate_statistics.html)只看 groupby 与 agg。

```python
import pandas as pd

df = pd.read_csv("labs/BankLab/C/operations.csv", parse_dates=["request_day"])
assert df["request_id"].is_unique and not df.isna().any().any()
df["month"] = df["request_day"].dt.strftime("%Y-%m")
df["flag"] = df["result"].ne("ok")
g = df.groupby(["month", "channel"]).agg(
    requests=("request_id", "size"), exceptions=("flag", "sum")
)
print(g.assign(rate=g.exceptions/g.requests))
```

做看板时同屏展示请求数、异常数和异常率。筛选组合没有请求时显示“暂无样本”。给客户的三页提案依次写观察、证据和下一步验证。原数据没有曝光和留存字段，不能从中推断转化效果。

## A　双语 AI 助手 · DAY22–27

第一轮只做检索。先读[制度](../../labs/BankLab/A/policies.json)中 B07 的两种语言，再看[开发题](../../labs/BankLab/A/dev.json)怎样提问。

```powershell
py -3 resources/projects/retrieval.py
```

[检索示例](retrieval.py)用中文相邻双字和英文单词打分，标题匹配加权。先过滤可见范围，再排序，同一条款双语版本按 ID 合并。角色参数由练习程序模拟。真实服务要从可信身份获得角色。gold 只在返回候选之后用于计分。

1. **DAY22** 将角色换成未知身份，确认没有候选。ops 只能查普通条款，reviewer 可查复核条款。检查时既看最终回答也看进入模型的候选。
2. **DAY23** 每个有答案的问题保留前三个候选。8 个可回答问题中有多少个包含目标 ID？改一下问题的措辞后重测。要对比向量检索，保持题目、权限与 K 相同，并记录模型与耗时。
3. **DAY24** 对第 7 题试写 `{"status":"answer","sources":["B07"],"answer":"应在四个工作小时内首次响应。"}`。再故意把“首次响应”改成“解决”。编号仍正确，关键事实却错了。另测错误 JSON、无依据引用和超时。
4. **DAY25** 用固定输入练工具路由。只接受定义好的月份和渠道，服务端执行只读模板。试传未知工具、缺字段与重复申请，把需要人判断的动作保留为草稿。
5. **DAY26** 分开统计检索命中、正确拒答、正确拦截和事实一致性。仅从[当日课程](../../days/day-26/README.md)在版本冻结后进入留出集。此基线不读留出集，也不运行生成模型。
6. **DAY27** 用一页记录“入口 → 应用 → 模型与数据库”之间各自携带什么字段。模拟依赖超时，保留错误提示、降级行为和恢复后的第一次成功。真实部署另记。

**反例**　问汇率时，关键词 rate 也可能匹配“异常率”。这两者含义不同。即使有一个排序靠前的候选，仍需要检查它是否真的支持回答。
