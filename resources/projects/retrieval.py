"""Bilingual lexical baseline for DAY22. No generation and no holdout access."""
import json
from pathlib import Path
import re

A = Path(__file__).resolve().parents[2] / "labs/BankLab/A"
STOP = set("the and with from this that what how can for are when why does same".split())

def visible(docs, role):
    roles = {"ops": {"all"}, "reviewer": {"all","reviewer"}}
    return [d for d in docs if d["role"] in roles.get(role, set())]

def tokens(text):
    words = {w.rstrip("s") for w in re.findall("[a-z]{3,}", text.lower()) if w not in STOP}
    for span in re.findall(r"[\u4e00-\u9fff]+", text):
        words.update(span[i:i+2] for i in range(len(span)-1))
    return words

def retrieve(docs, role, question):
    query = tokens(question)
    scores = {}
    for doc in visible(docs, role):
        score = 2*len(query & tokens(doc["title"])) + len(query & tokens(doc["body"]))
        if score:
            scores[doc["id"]] = max(scores.get(doc["id"], 0), score)
    return sorted(scores, key=lambda key: (-scores[key], key))[:3]

def main():
    docs = json.loads((A/"policies.json").read_text(encoding="utf-8"))
    dev = json.loads((A/"dev.json").read_text(encoding="utf-8"))
    issued = {d["id"] for d in visible(docs,"ops")}
    if issued != {f"B{i:02}" for i in range(1,9)} or visible(docs,"guest"):
        raise SystemExit("Unexpected document visibility")
    if "R01" not in retrieve(docs, "reviewer", "复核批次"):
        raise SystemExit("Expected reviewer scope missing")
    hit = count = 0
    for row in dev:
        ids = retrieve(docs, row["role"], row["question"])
        if row["role"] == "ops" and not set(ids).issubset(issued):
            raise SystemExit("Unexpected restricted candidate")
        gold = row["gold"]  # evaluator only, after retrieval
        if gold in {"unknown", "denied"}:
            label = "review abstention separately"
        else:
            count += 1
            hit += gold in ids
            label = "hit" if gold in ids else "miss"
        print(f"{row['case']:02} | {ids or '-'} | {label}")
    print(f"dev only | answerable Recall@3 {hit}/{count} | no answer or refusal scoring")

if __name__ == "__main__":
    main()
