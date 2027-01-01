"""Check resource links, offline attachments and synthetic exercises. Python 3.10+."""
from base64 import b64decode
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return (ROOT / name).read_text(encoding="utf-8")

def events(name):
    data = (ROOT / name).read_bytes()
    assert data.endswith(b"\r\n") and max(map(len, data.split(b"\r\n"))) <= 75
    chunks = data.decode().replace("\r\n ", "").split("BEGIN:VEVENT")[1:]
    rows = []
    for item in chunks:
        body = item.partition("END:VEVENT")[0]
        row = dict(line.split(":",1) for line in body.splitlines() if ":" in line)
        rows.append(row)
    assert len(rows) == len({e["UID"] for e in rows})
    return rows

def when(value):
    return datetime.strptime(value, "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc).astimezone(
        timezone(-timedelta(hours=8)))

def verify_day(n, agenda):
    stem = f"DAY{n}/BankLab-Day0{n}"
    assert (ROOT / (stem + ".html")).is_file()
    expected = 0
    full = events(stem+".ics")
    last = None
    for row in full:
        start, end = when(row["DTSTART"]), when(row["DTEND"])
        assert start.date() == (datetime(2026,12,29) + timedelta(days=n)).date()
        assert start < end and (last is None or start >= last)
        last = end
        if row["CATEGORIES"] == "STUDY":
            expected += int((end-start).total_seconds()/60)
        if row["CATEGORIES"] == "PROJECT":
            old = agenda[row["UID"]]
            assert (start, end) == (when(old["DTSTART"]), when(old["DTEND"]))
    assert expected == 480
    assert len([e for e in full if e["CATEGORIES"]=="PROJECT"]) == 2
    study = events(stem+"-Study.ics")
    assert [(e["UID"],e["DTSTART"],e["DTEND"]) for e in study if e["CATEGORIES"]=="STUDY"] == [
        (e["UID"],e["DTSTART"],e["DTEND"]) for e in full if e["CATEGORIES"]=="STUDY"]
    assert all(e["CATEGORIES"] in {"STUDY","BREAK"} for e in study)

def embedded(day, prefix):
    payload = read(f"DAY{day}/BankLab-Day0{day}.html").split(prefix,1)[1]
    return json.JSONDecoder().raw_decode(payload)[0]

def compare(data, paths):
    assert set(data) == set(paths)
    for name, path in paths.items():
        assert b64decode(data[name],validate=True) == (ROOT / path).read_bytes(), path

def run(name, args, marker):
    output = subprocess.check_output([sys.executable,str(ROOT/name),*args], text=True, cwd=ROOT)
    assert marker in output, (name,output)

def main():
    index = read("resources/README.md")
    assert re.findall(r"^\| \[(\d\d)\]",index,re.M) == [f"{n:02}" for n in range(1,31)]
    for n in range(1,31):
        text = read(f"days/day-{n:02}/README.md")
        anchor = re.search(r"resources/README.md#(week[1-4])",text).group(1)
        assert f'id="{anchor}"' in index
    agenda = {e["UID"]:e for e in events("competitions/BankLab-Competitions.ics")}
    verify_day(2,agenda)
    verify_day(3,agenda)
    comp = "competitions/twilio-voice-ai/"
    day2 = {name:"DAY2/"+name for name in ("Day02.java","requests.csv","BankLab-Day02.ics","BankLab-Day02-Study.ics")}
    day2.update({f:comp+f for f in ("SecondLook.java","day02-replay.txt")})
    day2["reference"] = "DAY2/answer/Day02.java"
    compare(embedded(2,"const dataFiles="),day2)
    day3 = ["DAY3/"+name for name in ("BankLab-Day03.ics","BankLab-Day03-Study.ics","Day03.java",
            "cases.csv","inspect.sql","answer/Day03.java")] + ["labs/BankLab/seed.sql"]
    day3 += [comp+s for s in ("SecondLook.java","day03-replay.txt","check_day03.py")]
    compare(embedded(3,"const offlineFiles="),{p:p for p in day3})
    run("resources/sql/run.py",["--reference"],"10/10")
    run("resources/projects/metrics.py",[],"CSV + SQLite agree | 1200 requests")
    run("resources/projects/retrieval.py",[],"dev only | answerable Recall@3")
    print("OK: 30 resource routes, DAY2/3 calendars, 17 embedded downloads, 10 SQL exercises, metrics and dev retrieval")

if __name__ == "__main__":
    main()
