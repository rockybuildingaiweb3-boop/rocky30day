# D10–13 · 环境、接口与权限

先在解压目录中创建独立环境。Windows PowerShell 用第一行，macOS / Linux 用第二行，两者选一。

```text
py -3 -m venv .venv
python3 -m venv .venv
```

Windows 可直接用 `.\.venv\Scripts\python.exe` 作为下方的 python，macOS / Linux 可用 `.venv/bin/python`。无需更改电脑的脚本执行策略。D10 装 pandas，D11 再装后端依赖。

```text
python -m pip install pandas
python -m pip install "fastapi[standard]" "pydantic>=2" httpx
python -m uvicorn api_demo:app --host 127.0.0.1 --port 8000
```

浏览器打开 http://127.0.0.1:8000/docs ，依次选择 POST /echo、Try it out、Execute。测试 {"question":"你好"}、{"question":" "}、{}。记下响应。按 Ctrl+C 停服务。把自己的接口写进 app.py，后面将命令中的 api_demo:app 换成 app:app。

## D12 · 先接数据库，再接模型

在 app.py 写一个函数，输入固定格式的月份，输出该月已支付订单数。只允许 2026-01、2026-02、2026-03。接入 GET /metrics，再扩展为第 8 题的两个计数。响应含月份、分子、分母、比率和口径。用如下片段理解绑定参数。只向客户端返回汇总数字。

```python
from contextlib import closing
from lab import connect

def paid_count(month):
    if month not in {"2026-01", "2026-02", "2026-03"}:
        raise ValueError("Unsupported month")
    with closing(connect()) as db:
        return db.execute(
            "SELECT COUNT(*) FROM orders WHERE status='paid' AND substr(ordered_at,1,7)=?",
            (month,),
        ).fetchone()[0]
```

让 FastAPI 用 Literal 或请求模型拒绝非法月份。第 13 天起，除健康探针之外，所有业务接口都要验证身份。可以用 fastapi.security.APIKeyHeader 读取 X-Lab-Key，配合 Depends 注入服务端验证出的身份。演练时在本地设置两个不同的随机环境变量 OPS_KEY、FINANCE_KEY，服务端用 secrets.compare_digest 比较。缺失或相同的配置应拒绝访问。请求 JSON 里的 role 永远不能决定身份。只有 finance 可以读取财务制度。令牌、原文和原始请求头不入日志，测试用临时假值。

```python
# 示例仅针对 api_demo，改为你自己的应用后请扩展断言
from fastapi.testclient import TestClient
from api_demo import app

client = TestClient(app)
assert client.get("/health").status_code == 200
assert client.post("/echo", json={"question": " "}).status_code == 422
```

写入 tests/test_api.py 时放到 unittest.TestCase 的 test_ 方法里。为业务接口分别测试未认证 401、无权 403、输入不合法 422 和正常 200。这里的静态身份仅供本地练习。真实服务还需正式身份系统、权限复核、密钥轮换、隔离和审计。
