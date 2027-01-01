"""Replay three isolated synthetic calls against SecondLook.java with Java 21."""
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
STEPS = [
    ("pair A C", "ASK v1 A+C", 1, "-"),
    ("stop", "INTERRUPTED", 2, "-"),
    ("pair C A", "ASK v3 C+A", 3, "-"),
    ("yes 1", "STALE", 3, "-"),
    ("yes 3", "FILED C+A", 3, "C+A"),
    ("yes 3", "ALREADY_FILED", 3, "C+A"),
    ("reset", None, 0, "-"),
    ("pair A C", "ASK v1 A+C", 1, "-"),
    ("pair A X", "UNKNOWN", 2, "-"),
    ("yes 1", "STALE", 2, "-"),
    ("yes 2", "NOT_READY", 2, "-"),
    ("reset", None, 0, "-"),
    ("pair A C", "ASK v1 A+C", 1, "-"),
    ("stop", "INTERRUPTED", 2, "-"),
    ("pair C A", "ASK v3 C+A", 3, "-"),
    ("no 3", "NO_CONSENT", 4, "-"),
    ("yes 3", "STALE", 4, "-"),
]


def main():
    data = (HERE / "day03-replay.txt").read_text(encoding="utf-8")
    if data.splitlines() != [row[0] for row in STEPS] + ["exit"]:
        raise SystemExit("Replay commands differ from the DAY3 cases")
    run = subprocess.run(["java", "SecondLook.java", "play"], cwd=HERE, input=data,
                         text=True, stdout=subprocess.PIPE, check=True)
    lines = iter(run.stdout.splitlines())
    next(lines, None)  # command help
    for i, (command, reply, version, pair) in enumerate(STEPS, 1):
        status = f"v{version} | reviews={int(pair != '-')} | pair={pair}"
        expected = [reply, status] if reply else [status]
        actual = [next(lines, None) for _ in expected]
        if actual != expected:
            raise SystemExit(f"FAIL {i} {command}: expected {expected}, got {actual}")
        print(f"PASS {i:02} | {command} | {reply or 'RESET'} | {status}")
    if next(lines, None) is not None:
        raise SystemExit("Unexpected trailing output")
    print("17/17 steps incl. two resets | 3 simulated calls | final counts 1, 0, 0")


if __name__ == "__main__":
    main()
