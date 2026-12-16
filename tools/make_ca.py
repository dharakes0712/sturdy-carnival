"""Turns a month's drafted current-affairs questions into a feed file.
    python3 tools/make_ca.py <drafts.json> <YYYY-MM> "<source name>"
Drafts: a JSON array of {d, q, qe, o[4], oe[4], x, xe} with the CORRECT option first.
The answer is moved to A/B/C/D in rotation. Bad drafts are reported and left out.
If feed/ca-YYYY-MM.json exists, its questions are kept and the new ones are added after them."""
import json, os, re, sys, datetime
src, month, ref = sys.argv[1], sys.argv[2], sys.argv[3]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(root, "feed", "ca-%s.json" % month)
old = json.load(open(path, encoding="utf-8"))["questions"] if os.path.exists(path) else []
norm = lambda s: re.sub(r"\W+", "", s.lower())
seen = {norm(q["qe"]) for q in old}
tamil = lambda s: bool(re.search(r"[஀-௿]", s))
def bad(q):
    s = lambda x: isinstance(x, str) and x.strip()
    if not all(s(q.get(k)) for k in ("d", "q", "qe", "x", "xe")): return "missing text"
    for k in ("o", "oe"):
        v = q.get(k)
        if not (isinstance(v, list) and len(v) == 4 and all(s(x) for x in v) and len({norm(x) or x for x in v}) == 4): return "needs 4 different options in " + k
    if not tamil(q["q"]): return "question is not in Tamil"
    if re.search(r"all of the above|none of the above", " ".join(q["oe"]).lower()): return "all/none of the above"
    if norm(q["qe"]) in seen: return "same question already present"
    return None
out, n0 = list(old), len(old)
for i, q in enumerate(json.load(open(src, encoding="utf-8"))):
    why = bad(q)
    if why: print("LEFT OUT #%d: %s | %s" % (i + 1, why, str(q.get("qe"))[:80])); continue
    seen.add(norm(q["qe"])); n = len(out) + 1; k = (n * 7 + 3) % 4; idx = [1, 2, 3]; idx.insert(k, 0)
    out.append({"id": "CA-%s-%02d" % (month.replace("-", ""), n), "s": "G", "u": "7", "t": "நடப்பு நிகழ்வுகள்", "te": "Current affairs",
                "q": q["q"].strip(), "qe": q["qe"].strip(), "o": [q["o"][j].strip() for j in idx], "oe": [q["oe"][j].strip() for j in idx], "a": k,
                "x": q["x"].strip(), "xe": q["xe"].strip(), "src": "CA", "ca": 1, "d": q["d"].strip(), "ref": ref})
json.dump({"id": "ca-" + month, "kind": "current-affairs", "date": datetime.date.today().isoformat(), "questions": out}, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ca-%s: %d kept + %d new = %d" % (month, n0, len(out) - n0, len(out)))
