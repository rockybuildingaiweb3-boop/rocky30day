"""Reconcile the C sample independently with CSV counters and SQLite. No third-party packages."""
from collections import Counter
from contextlib import closing
import csv
from datetime import date
from pathlib import Path
import sqlite3

SAMPLE = Path(__file__).resolve().parents[2] / "labs/BankLab/C/operations.csv"
ALLOWED = {"ok", "duplicate", "book_only", "report_only", "mismatch"}

def read_rows(path):
    result, seen = [], set()
    with path.open(encoding="utf-8-sig", newline="") as f:
        for number, row in enumerate(csv.DictReader(f), 2):
            try:
                request = row["request_id"].strip()
                day = date.fromisoformat(row["request_day"])
                channel = row["channel"]
                amount = int(row["amount_cents"])
                status = row["result"]
                if not request or request in seen:
                    raise ValueError("missing or duplicate request ID")
                if channel not in {"web", "mobile", "branch"} or status not in ALLOWED:
                    raise ValueError("unknown channel or result")
                if amount <= 0:
                    raise ValueError("non-positive amount")
            except (AttributeError, KeyError, TypeError, ValueError) as exc:
                raise ValueError(f"line {number}: {exc}") from exc
            seen.add(request)
            result.append((day.strftime("%Y-%m"), channel, status, amount))
    return result

def counters(rows):
    counts, bad, cents = Counter(), Counter(), Counter()
    for month, channel, status, amount in rows:
        for key in [(month, channel), (month, "ALL")]:
            counts[key] += 1
            if status != "ok":
                bad[key] += 1
                cents[key] += amount
    return sorted([(*key, counts[key], bad[key], cents[key]) for key in counts])

def by_sql(rows):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE ops(month TEXT, channel TEXT, result TEXT, cents INTEGER)")
        db.executemany("INSERT INTO ops VALUES (?, ?, ?, ?)", rows)
        return db.execute("""
        WITH series AS (
          SELECT * FROM ops UNION ALL SELECT month, 'ALL', result, cents FROM ops
        )
        SELECT month, channel, COUNT(*),
               SUM(CASE WHEN result <> 'ok' THEN 1 ELSE 0 END),
               SUM(CASE WHEN result <> 'ok' THEN cents ELSE 0 END)
        FROM series GROUP BY month, channel ORDER BY month, channel
        """).fetchall()

def rate(bad, count):
    return f"{bad/count:.2%}" if count else "N/A"

if __name__ == "__main__":
    rows = read_rows(SAMPLE)
    summary = counters(rows)
    if not rows or summary != by_sql(rows):
        raise SystemExit("Missing sample or disagreement in counts, exceptions or amount")
    print("month   channel   requests   exceptions   rate   flagged_cents")
    for month, channel, count, bad, amount in summary:
        print(f"{month} {channel:8} {count:8} {bad:12} {rate(bad,count):>8} {amount:12}")
    print(f"CSV + SQLite agree | {len(rows)} requests | amounts are exposure, not loss")
