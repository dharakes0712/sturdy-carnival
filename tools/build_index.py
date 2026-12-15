"""Checks every feed file and rewrites feed/index.json. Run before each push:  python3 tools/build_index.py
A file's `rev` number goes up when its content changes, which tells the app to download it again."""
import json, os, glob, hashlib, sys, datetime
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
feed = os.path.join(root, "feed"); idx_path = os.path.join(feed, "index.json")
old = {f["id"]: f for f in json.load(open(idx_path, encoding="utf-8")).get("files", [])} if os.path.exists(idx_path) else {}
def bad(q):
    s = lambda x: isinstance(x, str) and x.strip()
    if not s(q.get("id")): return "no id"
    if q.get("s") not in ("G", "M", "T") or not s(q.get("u")): return "bad section or unit"
    if not s(q.get("q")): return "no question"
    o = q.get("o")
    if not (isinstance(o, list) and len(o) == 4 and all(s(x) for x in o) and len(set(o)) == 4): return "needs 4 different options"
    if q.get("a") not in (0, 1, 2, 3): return "bad answer"
    if "oe" in q and not (isinstance(q["oe"], list) and len(q["oe"]) == 4 and all(s(x) for x in q["oe"])): return "bad English options"
    if q.get("src") == "CA" and not (s(q.get("ref")) and s(q.get("d"))): return "current-affairs question needs ref and d"
    return None
files, ids, errors = [], {}, 0
for p in sorted(glob.glob(os.path.join(feed, "*.json"))):
    name = os.path.basename(p)
    if name == "index.json": continue
    raw = open(p, "rb").read(); data = json.loads(raw.decode("utf-8"))
    for q in data["questions"]:
        why = bad(q) or ("duplicate id, also in " + ids[q["id"]] if q["id"] in ids else None)
        if why: errors += 1; print("ERROR", name, q.get("id"), why)
        ids[q.get("id")] = name
    h = hashlib.sha256(raw).hexdigest()[:16]; o = old.get(data["id"])
    rev = o["rev"] if o and o.get("hash") == h else (o["rev"] + 1 if o else 1)
    files.append({"id": data["id"], "path": name, "kind": data.get("kind", ""), "date": data.get("date", ""), "n": len(data["questions"]), "rev": rev, "hash": h})
if errors: sys.exit("fix the errors above; index.json was not changed")
json.dump({"v": 1, "updated": datetime.date.today().isoformat(), "files": files}, open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("index.json:", len(files), "files,", sum(f["n"] for f in files), "questions")
