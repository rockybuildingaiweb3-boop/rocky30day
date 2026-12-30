"""Check the study archive with Python 3.10+ and no external dependencies."""
from pathlib import Path
from datetime import date, timedelta
from urllib.parse import unquote
import re
import csv
import json

root = Path(__file__).resolve().parents[1]
links = 0
for p in root.rglob("*.md"):
    if any(part in {".git","node_modules",".venv","target"} for part in p.parts):
        continue
    content = p.read_text(encoding="utf-8")
    for s in re.findall(r"(?<!!)\[[^\]\n]*\]\(([^)\n]+)\)", content):
        if s.startswith(("http://","https://","#","mailto:")):
            continue
        path = (p.parent / unquote(s.split("#")[0])).resolve()
        assert path.is_relative_to(root) and path.exists(), (p, s)
        links += 1
for n in range(1,31):
    folder=root/"days"/f"day-{n:02}"
    day=(date(2026,12,30)+timedelta(days=n-1)).isoformat()
    lesson=(folder/"README.md").read_text(encoding="utf-8")
    review=(folder/"review.md").read_text(encoding="utf-8")
    assert day in lesson and day in review
    slots = re.findall(r"^\| (\d\d:\d\d)–(\d\d:\d\d) \|", lesson, re.M)
    def minutes(t):
        h, m = map(int, t.split(":"))
        assert 0 <= h < 24 and 0 <= m < 60
        return h * 60 + m
    blocks = [(minutes(a),minutes(b)) for a,b in slots]
    assert len(blocks)==(7 if n==1 else 6) and sum(b-a for a,b in blocks)==480, day
    assert all(a < b for a,b in blocks)
    assert all(this[1] <= nxt[0] for this,nxt in zip(blocks,blocks[1:])), day
    for a,b in re.findall(r"备赛提醒.*?(\d\d:\d\d)–(\d\d:\d\d)", lesson):
        assert any(x <= minutes(a) < minutes(b) <= y for x,y in blocks), (day,a,b)
    assert review.count("<!-- archive:start -->")==review.count("<!-- archive:end -->")==1
# The active calendar contains competition work and deadline markers only.
from collections import defaultdict
from datetime import datetime, timezone

comp=root/"competitions"
raw=(comp/"BankLab-Competitions.ics").read_bytes()
assert b"\r\n" in raw and max(map(len,raw.split(b"\r\n"))) <= 75
cal=raw.decode().replace("\r\n ","")
assert cal.count("BEGIN:VEVENT")==cal.count("END:VEVENT")
ids=set()
daily=defaultdict(list)
# All dates in this edition fall in Pacific standard time.
pt=timezone(timedelta(hours=-8))
def local(t):
    return datetime.strptime(t,"%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc).astimezone(pt)
for part in cal.split("BEGIN:VEVENT")[1:]:
    entry=dict(line.split(":",1) for line in part.split("END:VEVENT")[0].splitlines() if ":" in line)
    assert entry["UID"] not in ids
    ids.add(entry["UID"])
    start=local(entry["DTSTART"])
    if entry["CATEGORIES"]=="DEADLINE":
        assert entry["TRANSP"]=="TRANSPARENT"
        continue
    end=local(entry["DTEND"])
    assert entry["CATEGORIES"]=="PROJECT" and start.date()==end.date() and end>start
    daily[start.date().isoformat()].append((start.hour*60+start.minute,end.hour*60+end.minute))
page=(comp/"calendar.md").read_text(encoding="utf-8")
rows=re.findall(r"^\| (202[67]-\d\d-\d\d) \| (.+)$",page,re.M)
assert [d for d,_ in rows]==[(date(2026,12,30)+timedelta(i)).isoformat() for i in range(46)]
assert set(daily)=={d for d,_ in rows}
for i,(d,row) in enumerate(rows):
    periods=sorted(daily[d])
    assert sum(b-a for a,b in periods)==180,d
    assert all(u[1]<=v[0] for u,v in zip(periods,periods[1:])),d
    printed=[(minutes(a),minutes(b)) for a,b in re.findall(r"(\d\d:\d\d)–(\d\d:\d\d)",row)]
    assert all(any(s<=a<b<=t for s,t in printed) for a,b in periods),d
    assert sum(t-s for s,t in printed)==180,d
    if i<30:
        lesson=(root/"days"/f"day-{i+1:02}"/"README.md").read_text(encoding="utf-8")
        study=re.findall(r"^\| (\d\d:\d\d)–(\d\d:\d\d) \|",lesson,re.M)
        assert all(b<=minutes(x) or minutes(y)<=a for a,b in periods for x,y in study),d
# The Day 1 workbook and the competition calendar must agree on shared events.
day1=(root/"DAY1"/"BankLab-Day01.ics").read_text(encoding="utf-8")
def extract_events(data):
    return {r["UID"]:(r["DTSTART"],r.get("DTEND")) for part in data.split("BEGIN:VEVENT")[1:]
            if (r:=dict(line.split(":",1) for line in part.split("END:VEVENT")[0].splitlines() if ":" in line))
            and r.get("CATEGORIES") in {"竞赛","PROJECT"}}
shared=extract_events(day1)
current=extract_events(cal)
assert len(shared)==5 and all(current.get(k)==v for k,v in shared.items())
lab=root/'labs/BankLab'
with (lab/'C/operations.csv').open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows)==len({r['request_id'] for r in rows})==1200
for name, size in [('policies',20),('dev',12),('holdout',12)]:
    assert len(json.loads((lab/'A'/f'{name}.json').read_text(encoding="utf-8")))==size
print(f"OK: 30 days of 8 hours, 46 competition days / 138 hours, 30 review pages, {links} internal links, 1200 sample records and 24 evaluation cases")
