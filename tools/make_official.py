"""Turns transcribed official papers (JSON parts) into feed files.
Usage: python3 tools/make_official.py <folder with one sub-folder per paper>
The answer is the tick printed in the official paper; where a final key is in official_keys.json it decides."""
import json, os, glob, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = sys.argv[1]
KEYS = {k: v.split() for k, v in json.load(open(os.path.join(root, "tools", "official_keys.json"), encoding="utf-8")).items() if k != "_note"}
PAPERS = {  # folder: (file id, paper name, year, id prefix, key year)
 "2019_gs": ("of-g4-2019-gs", "TNPSC Group 4", 2019, "OF-G4-2019-", "2019"), "2019_gt": ("of-g4-2019-tamil", "TNPSC Group 4", 2019, "OF-G4-2019-", "2019"),
 "2018_gs": ("of-g4-2018-gs", "TNPSC Group 4", 2018, "OF-G4-2018-", "2018"), "2018_gt": ("of-g4-2018-tamil", "TNPSC Group 4", 2018, "OF-G4-2018-", "2018"),
 "2016_gs": ("of-g4-2016-gs", "TNPSC Group 4", 2016, "OF-G4-2016-", "2016"), "2016_gt": ("of-g4-2016-tamil", "TNPSC Group 4", 2016, "OF-G4-2016-", "2016"),
 "2012_gk": ("of-g4-2012-gk", "TNPSC Group 4", 2012, "OF-G4-2012-GK-", None), "2012_gt": ("of-g4-2012-tamil", "TNPSC Group 4", 2012, "OF-G4-2012-GT-", None),
 "vao2016_gs": ("of-vao-2016-gs", "TNPSC VAO", 2016, "OF-VAO-2016-", None), "vao2016_gt": ("of-vao-2016-tamil", "TNPSC VAO", 2016, "OF-VAO-2016-", None),
}
UNITS = {"G": set("1234567"), "M": set("12"), "T": set("1234567")}
for folder, (fid, paper, year, prefix, ky) in PAPERS.items():
    parts = sorted(glob.glob(os.path.join(src, folder, "part-*.json")))
    if not parts: continue
    out, skipped, changed = [], [], []
    for p in parts:
        for r in json.load(open(p, encoding="utf-8")):
            n, s, u = r.get("n"), r.get("s"), str(r.get("u"))
            flag = r.get("flag") or ""
            q, o = (r.get("q_ta") or "").strip(), r.get("o_ta") or []
            qe, oe = (r.get("q_en") or "").strip(), r.get("o_en") or []
            a, note = r.get("a"), ""
            key = KEYS[ky][n - 1] if ky and 1 <= n <= 200 else "?"
            if key == "ALL": skipped.append((n, "final key gives marks to all")); continue
            if key != "?":
                ok = [("ABCD".index(c)) for c in key.split("/")]
                if a not in ok:
                    if len(ok) > 1: skipped.append((n, "tick not in final key " + key)); continue
                    changed.append((n, a, ok[0])); a = ok[0]; r["x_ta"] = r["x_en"] = ""
                    flag = flag.replace("unsure", "").replace("no-tick", "")
                if len(ok) > 1: note = " (The final key also accepts " + " or ".join("ABCD"[i] for i in ok if i != a) + ".)"
            if a not in (0, 1, 2, 3) or "figure" in flag or "no-tick" in flag or (flag and key == "?"): skipped.append((n, flag or "no answer")); continue
            if s == 'G' and u == '7': u = '0'   # old current affairs are out of date: keep them as past-paper questions only
            if s not in UNITS or u not in UNITS[s] | {'0'}: skipped.append((n, "unit " + u + " not in the Group 4 syllabus")); continue
            if not q: q, o = qe, oe
            if len(o) != 4 or len(set(o)) != 4 or not all(isinstance(x, str) and x.strip() for x in o): skipped.append((n, "options")); continue
            d = {"id": prefix + "%03d" % n, "s": s, "u": u, "t": r.get("topic_ta") or "", "te": r.get("topic_en") or "", "q": q, "o": o, "a": a,
                 "x": (r.get("x_ta") or "").strip(), "src": "OF", "y": year, "paper": paper, "ok": 1 if key != "?" else 0}
            if qe and len(oe) == 4 and all(isinstance(x, str) and x.strip() for x in oe) and qe != q:
                d["qe"], d["oe"] = qe, oe
                if (r.get("x_en") or "").strip(): d["xe"] = r["x_en"].strip() + note
            elif note: d["x"] = (d["x"] + note).strip()
            out.append(d)
    json.dump({"id": fid, "kind": "official-paper", "date": str(year), "questions": out}, open(os.path.join(root, "feed", fid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(fid, "kept", len(out), "skipped", len(skipped), skipped, "| answer changed by final key:", changed)
