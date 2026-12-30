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
    assert len(blocks)==6 and sum(b-a for a,b in blocks)==480, day
    assert all(a < b for a,b in blocks)
    assert all(this[1] <= nxt[0] for this,nxt in zip(blocks,blocks[1:])), day
    for a,b in re.findall(r"备赛提醒.*?(\d\d:\d\d)–(\d\d:\d\d)", lesson):
        assert any(x <= minutes(a) < minutes(b) <= y for x,y in blocks), (day,a,b)
    assert review.count("<!-- archive:start -->")==review.count("<!-- archive:end -->")==1
calendar = (root/"competitions"/"BankLab-Competitions.ics").read_text(encoding="utf-8")
assert calendar.count("BEGIN:VEVENT")==calendar.count("END:VEVENT")==28
assert len(set(re.findall(r"^UID:(.+)$", calendar, re.M)))==28
calendar_page = (root/"competitions"/"calendar.md").read_text(encoding="utf-8")
assert len(re.findall(r"^\| 202[67]-",calendar_page,re.M))==28
lab=root/'labs/BankLab'
with (lab/'C/operations.csv').open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
assert len(rows)==len({r['request_id'] for r in rows})==1200
for name, size in [('policies',20),('dev',12),('holdout',12)]:
    assert len(json.loads((lab/'A'/f'{name}.json').read_text(encoding="utf-8")))==size
print(f"OK: 30 days of 8 hours, 28 competition slots, 30 review pages, {links} internal links, 1200 sample records and 24 evaluation cases")
