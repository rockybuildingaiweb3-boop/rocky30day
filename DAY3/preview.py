"""Portable reading exercise for DAY3. SQLite in memory, not a PostgreSQL test."""
from pathlib import Path
import sqlite3

here = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")
try:
    db.executescript((here.parent / "labs/BankLab/seed.sql").read_text(encoding="utf-8"))
    db.execute("PRAGMA query_only=ON")
    print("SQLite | in memory | sample rows only")
    query = ""
    for line in (here / "inspect.sql").read_text(encoding="utf-8").splitlines():
        query += line + "\n"
        if sqlite3.complete_statement(query):
            result = db.execute(query)
            print("\n" + " | ".join(col[0] for col in result.description))
            rows = result.fetchall()
            for row in rows:
                print(" | ".join(map(str, row)))
            print(f"({len(rows)} rows)")
            query = ""
    if query.strip():
        raise ValueError("Incomplete SQL statement")
finally:
    db.close()
