"""Local practice. Python 3.10+ and SQLite 3.25+. No server or third-party package."""
import argparse
from contextlib import closing
from pathlib import Path
import re
import sqlite3

HERE = Path(__file__).resolve().parent
SEED = HERE.parents[1] / "labs/BankLab/seed.sql"
D1, D2, D3 = ("2026-01-01", "2026-01-02", "2026-01-03")
EXPECTED = {
    1: [("T01",2500),("T02",1800),("T03",4000),("T04",3500),("T06",1200)],
    2: [("posted",5,13000),("rejected",1,999)],
    3: [(D1,2,4300),(D2,2,7500)],
    4: [("T02",2)],
    5: [(5,13000,6,14800)],
    6: [("T04",)],
    7: [("T07",)],
    8: [("T02","duplicate"),("T03","mismatch"),("T04","book_only"),("T07","report_only")],
    9: [(D1,4300,None),(D2,7500,3200),(D3,1200,-6300)],
    10: [(D1,"T01",2500),(D2,"T03",4000),(D3,"T06",1200)]
}

def blocks(path):
    parts = re.split(r"^-- Q(\d\d)\s*$", path.read_text(encoding="utf-8-sig"), flags=re.M)
    if parts[1::2] != [f"{n:02}" for n in EXPECTED]:
        raise SystemExit("Keep all headings from -- Q01 to -- Q10 in order.")
    return {int(k):v.strip() for k,v in zip(parts[1::2],parts[2::2])}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("numbers", type=int, nargs="*", help="1 to 10, default all")
    group = p.add_mutually_exclusive_group()
    group.add_argument("--mine", type=Path, help="a copy of practice.sql")
    group.add_argument("--reference", action="store_true", help="show reference SQL and check rows")
    args = p.parse_args()
    source = args.mine or HERE / ("answers.sql" if args.reference else "practice.sql")
    queries = blocks(source)
    chosen = args.numbers or list(EXPECTED)
    if any(n not in EXPECTED for n in chosen):
        p.error("Question number must be between 1 and 10")
    if sqlite3.sqlite_version_info < (3,25):
        raise SystemExit("Please use SQLite 3.25 or newer for window functions.")
    count = 0
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(SEED.read_text(encoding="utf-8"))
        db.execute("PRAGMA query_only=ON")
        for n in chosen:
            sql = queries[n]
            print(f"Q{n:02}")
            if not re.sub(r"(?m)^\s*--.*$", "", sql).strip():
                print("  TODO | write one query in your practice file")
                continue
            if args.reference:
                print(sql)
            try:
                rows = db.execute(sql).fetchall()
            except sqlite3.Error as exc:
                print("  SQL ERROR |", exc)
                continue
            if rows == EXPECTED[n]:
                count += 1
                print("  PASS", rows)
            else:
                print("  actual  ", rows)
                print("  expected", EXPECTED[n])
    print(f"{count}/{len(chosen)} | SQLite in memory | compare values and row order")
    if count != len(chosen):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
