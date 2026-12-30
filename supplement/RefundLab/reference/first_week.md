# 先试写，再用这些片段检查思路

## D01

```python
def paid_total(rows):
    total = 0
    for row in rows:
        if row["status"] == "paid":
            total += row["amount_cents"]
    return total
```

总额为 2300 美分，第一笔金额改成 1500 后是 2600。想一想，如果把 return 缩进循环会怎样？D02 想要笔数时，每次只加 1。

## D03 与 D04

```python
import csv

def read_clean(path):
    good, bad, seen = [], [], set()
    with open(path, encoding="utf-8", newline="") as f:
        for line, row in enumerate(csv.DictReader(f), start=2):
            try:
                key = int(row["order_id"])
                cents = int(row["amount_cents"])
                if key in seen or cents < 0 or row["status"] not in ("paid", "cancelled"):
                    raise ValueError("duplicate, negative or invalid status")
            except (ValueError, TypeError) as exc:
                bad.append((line, type(exc).__name__))
                continue
            seen.add(key)
            good.append({"id": key, "amount_cents": cents, "status": row["status"]})
    return good, bad
```

先用 mini.csv 写一个没有错误处理的版本，再加入 dirty.csv 的验证规则。以第一条合法记录为准，0 美分允许通过。good 有 4 条，bad 有 5 条。加练时把 bad 改成具体的原因代码，便于定位。文件级别缺列应明确报错，不要静默吞掉全部异常。

## D05

```text
git init
git status
git add day01.py check01.py tests .gitignore
git commit -m "Count paid orders only and test boundaries"
git switch -c feature/clean-input
python -m unittest discover -s tests -v
git diff
```

实际提交时加入自己写的文件。在第一次提交前，若 Git 提醒缺少身份，可按提示在本仓库设置自己的 user.name 和 user.email。完成分支改动后先提交，再切回 git init 时的分支，用 `git merge feature/clean-input` 合并。检查 `git log --oneline`。
