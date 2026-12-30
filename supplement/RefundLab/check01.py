"""Run after your change. No third-party packages needed."""
from day01 import orders, paid_total

cases = [
    ("original", orders, 2300),
    ("empty", [], 0),
    ("cancelled only", [orders[1]], 0),
    ("changed price", [dict(orders[0], amount_cents=107)], 107),
    ("another cancelled order", orders + [dict(orders[1], id=5)], 2300),
]
bad = 0
for name, rows, expected in cases:
    got = paid_total(rows)
    if got != expected:
        bad += 1
        print(f"FAIL {name}: expected {expected}, got {got}")
    else:
        print("PASS", name)
print(f"{len(cases)-bad}/{len(cases)} passed")
raise SystemExit(int(bad > 0))
