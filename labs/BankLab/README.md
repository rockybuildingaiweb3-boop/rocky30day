# BankLab · 主线 B，转账与对账

从本仓库根目录进入 `labs/BankLab` 后操作。首次学习先打开 START.md 看逐步讲解，再打开 plan.html 选 D01。它可在浏览器中离线阅读、打卡和导出进度，外部资料需联网。浏览器可能限制本地存储，请定期导出。PDF 和 HTML 的勾选彼此独立。此包提供起步题和合成数据，服务端由你写。限本机模拟，不接真实资金、账户或银行接口。

## 第 1 天上午

1. 安装 [JDK 21](https://adoptium.net/temurin/releases/?version=21)，重新打开终端。在 Windows 文件资源管理器进入含 Day01.java 的文件夹，在地址栏输入 powershell 回车。macOS / Linux 在终端切换到相同目录。
2. 执行 `java -version` 查看版本，执行 `java Day01.java` 直接运行。第一次出现红色 FAIL 和 3/6 属于预期。找不到文件时先检查是否解压，以及 dir 或 ls 是否能列出 Day01.java。
3. 用纯文本编辑器打开 Day01.java。暂时只读 debit 这个方法。balance 是初始余额，amount 是拟扣款金额，long 在这里存整数美分，return 把计算结果交回去。check 中的 expected 是你应该得到的结果，actual 是实际算出的数字。
4. 先在纸上预测 10000 减去 -500 和 10000 减去 10001 的结果。什么情况下余额应该保持原值？把这个判断放在减法前面，保存后重复运行。不能改 expected，也不能把具体题目的金额写死。
5. 达到 6/6 后改用余额 900、金额 901 再测。思考为什么只观察余额无法分辨「拒绝了零金额」和「成功扣了零元」。D02 用独立的状态字段解决这个问题。

类比例子。出借图书前检查库存。

```java
if (requested <= 0 || requested > available) {
    return available;
}
return available - requested;
```

## 第 2–7 天

每日单独新建 Day02.java 等文件。可以复制 Day01 的类外壳，但要将 public class 的名字同步改成 Day02 等。先用三个简单返回值练习，再尝试用类表示一次处理结果。全部是内存模拟，重启不会保留数据。

每天收尾用 Git 提交自己写的改动。如果从本仓库克隆，不要在子目录里再次初始化 Git。用 `git status` 查看变化，`git add Day01.java` 后执行 `git commit -m "Reject invalid debit amounts"`。在提交前确认没有密码、环境文件或真实资料。不会 Git 时先按手册里的 Pro Git 第 2 章完成第一次提交。

## 第 3–6 天

在单独的空白 PostgreSQL 练习库中运行 seed.sql 一次。它只创建两张练习表，用于对账查询。先看 queries.md，独立查完再打开 reference/checks.md。D08 起为自己的转账服务另建表，勿直接拿对账练习表当业务表。

## 第 8–30 天

从 [Spring Initializr](https://start.spring.io/) 开始。选择 Maven、Java 21 和一个相容的稳定 Spring Boot 版本。依赖从 Spring Web、Validation、JDBC API 和 PostgreSQL Driver 开始。应用单独放到 service 目录。数据库账号只访问本地演练库，密码用环境变量，关闭真实外部服务。运行随项目附带的 Maven Wrapper，Windows 用 `.\mvnw.cmd test`，macOS / Linux 用 `./mvnw test`。请按你下载的项目说明调整。

优先在简单内存版上走通，再接库。若遇到安装困难，把报错最后几行和你运行的命令存下，不要贴密码。完整 Spring 项目、线上部署、React 应用和面试录音都是学习目标。

## 每日作业

写四行，用你自己的话回答。今天独立写了什么？哪个输入让它失败了？我用什么证明修好了？如果再给 30 分钟我会改哪里？然后用英语录 60 秒。

## 文件导航

- plan.html 为完整的 30 天 240 小时课表，links.md 为链接索引。
- Day01.java 用于第一天，seed.sql、queries.md 和 reference/checks.md 用于 SQL 对账。
- PROJECTS.md 写有项目边界、样本说明和代码片段。C 目录为第 16 天的数据，A 目录为第 22 天的语料。A/holdout.json 到第 26 天才打开。
- drills.md 有算法时段建议、自编测评题、英文追问。每日可按「日期 / 实际分钟 / 独立完成 / 失败原因 / 证据 / 明日重做」记录复盘。
