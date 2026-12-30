"""D14–D17. A reference keyword baseline, not a language model or complete RAG."""
from pathlib import Path
import csv
import re
import sys

BASE = Path(__file__).resolve().parent


def chunks(role):
    """role must come from a trusted server-side identity mapping."""
    if role not in {"ops", "finance"}:
        return []
    out = []
    for path in sorted((BASE / "policies").glob("*.md")):
        for section in path.read_text(encoding="utf-8").split("## "):
            if not section.strip():
                continue
            header, body = section.strip().split("\n", 1)
            code, audience, title = header.split(" | ")
            if audience in ("all", role):
                out.append(dict(id=code, title=title, text=body.strip(), file=path.name))
    return out


def pairs(text):
    s = re.sub(r"\W+", "", text.lower())
    return {s[i:i+2] for i in range(len(s)-1)}


def search(question, role):
    q = pairs(question)
    def score(doc):
        return len(q & pairs(doc["title"] + doc["text"]))
    rows = [doc for doc in chunks(role) if score(doc) > 0]
    return sorted(rows, key=lambda x: (-score(x), x["id"]))[:3]


def evaluate(retrieve, split="dev"):
    if split not in ("dev", "holdout"):
        raise ValueError(split)
    hits = n = 0
    with open(BASE / "eval" / (split + ".csv"), encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            gold = row["gold"]
            ids = [d["id"] for d in retrieve(row["question"], row["role"])[:3]]
            if set(ids) - {d["id"] for d in chunks(row["role"])}:
                raise ValueError("unauthorized document: " + row["id"])
            if gold not in ("denied", "unknown"):
                n += 1
                hits += int(gold in ids)
            print(row["id"], ids, "gold:", gold)
    print(f"{split} Hit@3 = {hits}/{n}. Review refusals and claims separately.")


if __name__ == "__main__":
    evaluate(search, (sys.argv[1:] or ["dev"])[0])
