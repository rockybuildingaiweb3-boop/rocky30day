"""Local practice only. Run SQL that you wrote yourself on the bundled demo data."""
import csv
from pathlib import Path
import sqlite3
import sys

BASE = Path(__file__).resolve().parent
DB = BASE / "work" / "demo.db"
SCHEMA = {
    "customers": "customer_id INTEGER PRIMARY KEY, region TEXT, channel TEXT",
    "orders": """order_id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers,
    ordered_at TEXT, amount_cents INTEGER, status TEXT""",
    "refunds": """refund_id INTEGER PRIMARY KEY, order_id INTEGER REFERENCES orders,
    refunded_at TEXT, refund_cents INTEGER, status TEXT""",
}


def build():
    DB.parent.mkdir(exist_ok=True)
    if DB.exists():
        print("Demo already exists. To rebuild, rename work/demo.db first.")
        return
    tmp = sqlite3.connect(":memory:")
    tmp.execute("PRAGMA foreign_keys = ON")
    for table, schema in SCHEMA.items():
        tmp.execute(f"CREATE TABLE {table} ({schema})")
        with open(BASE / "data" / (table + ".csv"), encoding="utf-8", newline="") as f:
            reader = csv.reader(f)
            fields = next(reader)
            placeholders = ",".join("?" for _ in fields)
            tmp.executemany(f"INSERT INTO {table} VALUES ({placeholders})", reader)
        print(table, tmp.execute(f"SELECT count(*) FROM {table}").fetchone()[0])
    tmp.commit()
    with sqlite3.connect(DB) as dst:
        tmp.backup(dst)
    dst.close()
    tmp.close()


def connect():
    if not DB.exists():
        raise SystemExit("Run: python lab.py build")
    db = sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)
    db.execute("PRAGMA query_only = ON")
    return db


def query(file):
    db = connect()
    try:
        result = db.execute(file.read_text(encoding="utf-8-sig"))
        return [[c[0] for c in result.description]] + [
            ["" if v is None else str(v) for v in row] for row in result.fetchall()
        ]
    finally:
        db.close()


def check(number):
    if number not in range(1, 11):
        raise SystemExit("Choose 1 to 10.")
    name = f"q{number:02}"
    path = BASE / "sql" / (name + ".sql")
    if not any(s.strip() and not s.strip().startswith("--") for s in path.read_text(encoding="utf-8-sig").splitlines()):
        print(path.read_text(encoding="utf-8-sig"))
        raise SystemExit("Add one SELECT query to this file first.")
    got = query(path)
    with open(BASE / "reference" / (name + ".csv"), encoding="utf-8", newline="") as f:
        expected = list(csv.reader(f))
    for row in got[:12]:
        print(" | ".join(row))
    if got != expected:
        for i in range(max(len(expected), len(got))):
            if expected[i:i+1] != got[i:i+1]:
                print("First difference, line", i+1, "expected", expected[i:i+1], "got", got[i:i+1])
                break
        raise SystemExit("Check columns, sort order and values.")
    print("PASS", name, len(got)-1, "rows on demo data")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["build"]:
        build()
    elif len(args) == 2 and args[0] == "sql" and args[1].isdigit():
        check(int(args[1]))
    elif args == ["try"]:
        for row in query(BASE / "sql" / "scratch.sql")[:20]:
            print(" | ".join(row))
    else:
        print("Use: python lab.py build | python lab.py sql 1 | python lab.py try")
