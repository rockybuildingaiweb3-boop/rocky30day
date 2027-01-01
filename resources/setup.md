# 第一次打开仓库 · 用 Windows 跑通一笔模拟转账

[资料索引](README.md) · [DAY3](../DAY3/README.md) · [课程首页](../README.md)

先解压[整个仓库](https://github.com/rockybuildingaiweb3-boop/rocky30day/archive/refs/heads/main.zip)。打开能同时看见 `DAY1`、`DAY2`、`DAY3`、`labs` 和 `competitions` 的那层目录，在文件资源管理器地址栏输入 `powershell` 并按回车。下面每组命令都从这层目录开始。其他系统用终端，把 `py -3` 换成 `python3`。

## 先选今天要用的工具

| 使用时间 | 官方下载或教程 | 安装完怎样确认 |
|---|---|---|
| 读讲义、做互动题 | 浏览器打开 [DAY1](../DAY1/BankLab-Day01.html)、[DAY2](../DAY2/BankLab-Day02.html) 或 [DAY3](../DAY3/BankLab-Day03.html) 的本地文件 | 可切换练习并导出 Markdown。GitHub 显示源码时点 Download raw file |
| DAY1 起 · Java | [Temurin JDK 21](https://adoptium.net/temurin/releases/?version=21)，选择与系统架构相符的 JDK，Windows 可选 MSI | 新开终端，`java -version` 和 `javac -version` 显示 21。运行本仓库单文件使用 java 命令 |
| DAY1 起 · 版本管理 | [Git for Windows](https://git-scm.com/install/windows) · [Pro Git 中文版第 2 章](https://git-scm.com/book/zh/v2) | `git --version`。下载 ZIP 后仍可练习，查看提交历史需使用克隆版 |
| DAY3 起 · 数据库 | [PostgreSQL Windows](https://www.postgresql.org/download/windows/) · [其他平台](https://www.postgresql.org/download/) | pgAdmin 中连接本机。先在专用练习库执行 `SELECT current_database();` 核对库名 |
| DAY3 备用 · DAY16 主线 | [Python 3 Windows](https://www.python.org/downloads/windows/) · [中文 sqlite3 教程](https://docs.python.org/zh-cn/3/library/sqlite3.html) | `py -3 --version`，本仓库检查脚本使用 Python 3.10+。本页脚本只需标准库 |
| DAY8 起 · Java 服务 | [Spring Initializr](https://start.spring.io/) · [Spring Web](https://spring.io/guides/gs/rest-service/) | 在生成的项目中运行 `.\mvnw.cmd test`。第一次解析依赖通常需联网 |

## 三条可独立完成的路线

### A　今天只想先做题

双击 `DAY3/BankLab-Day03.html`。先写出从 80 美分依次扣除 81、80、0 的结果，再点「互动练习」。切到第 4 节逐行判断 12 个输入，第 8 节推进到第 4 个事件，观察左右两列是否都已经建单。导出的复盘是个人文件，放在仓库外即可。

### B　验证 Java 环境

```powershell
Get-Location
Get-ChildItem DAY3
java -version
java DAY3/Day03.java ids
java DAY3/answer/Day03.java ids
```

第一组有两条失败、输出 5/7，说明环境已足够运行练习。第二组为 7/7。若要保留原题，在本地另建工作目录。下面第一次操作即可，不会覆盖已有副本。

```powershell
New-Item -ItemType Directory -Force -Path private | Out-Null
if (-not (Test-Path private/Day03.java)) { Copy-Item DAY3/Day03.java private/Day03.java }
java private/Day03.java ids
```

`private/` 在仓库的忽略列表中。使用 ZIP 的同学不用配置 Git。想跟进后续课程，可在另一个空目录运行以下命令。克隆后先用 `git status` 查看工作区，复习时对照 `git diff`，不必公开推送自己的笔记。

```powershell
git clone https://github.com/rockybuildingaiweb3-boop/rocky30day.git
Set-Location rocky30day
git status
```

### C　检查样本和语音原型

```powershell
py -3 DAY3/preview.py
java competitions/twilio-voice-ai/SecondLook.java test
py -3 competitions/twilio-voice-ai/check_day03.py
```

期望依次看到两张表的「行数 / 不同编号」为 6/6 与 6/5、Java 的 18 项检查、三段模拟来电含两次重置共 17 步。没有 Python 时，可以照[讲义](../DAY3/lesson.md#s3)在 pgAdmin 读表，按[竞赛脚本](../competitions/twilio-voice-ai/day03.md#s8)逐行回放。

## 常见故障

| 看到的现象 | 先做这件事 |
|---|---|
| 找不到文件 | `Get-Location` 后检查是否还有一层同名文件夹，当前层应能看到 DAY3 |
| java 版本过低或缺少编译器 | `Get-Command java -All` 检查旧安装路径，切换到 JDK 21 后新开终端 |
| 找不到 py | 尝试 `python --version`。若是 Python 3.10+，将命令开头的 `py -3` 换成 `python` |
| psql 找不到或连不上 | 先用 pgAdmin 检查本机服务、角色、端口与库名。安装排错到点后转内存样本 |
| 表已存在 | 暂停再次导入，先核对当前库和行数。不要清空旧表。对账库与服务库使用不同名字 |
| 日历有重复 | 已有 46 天赛历时，DAY2、DAY3 只导入主课版。DAY1 全天版含 5 段竞赛，导入前先查看已有日程 |

交作业只需提供最小输入、预期、实际输出和修改思路。请把密码、个人令牌、原始通话与真实业务数据留在私有环境。
