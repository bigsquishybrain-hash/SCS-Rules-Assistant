"""Repairs on top of build_data.py and curate.py. Usage: python3 tools/fixups.py data/scs-data.json
Rebuilds each game's sequence of play (sop.py), restores scrambled series rules (series.py), splits rules that were swallowed by the
rule before them, puts set-up lines back into their scenarios, and reflows the text. Safe to run twice."""
import json, re, sys
sys.dont_write_bytecode = True
from sop import SOP
from phase_rules import attach, options, NAMES, WATCH
from series import SERIES, TITLES
from extras import EXTRA, TABLES, BASTOGNE_AID, OVERRIDE, CHARTS, RATING
f = sys.argv[1]; d = json.load(open(f, encoding="utf8"))
if d.get("fixed"): sys.exit("already fixed; rebuild from build_data.py first")
JUNK = re.compile(r"^(Multi-Man Publishing.*|.*403 Headquarters Drive.*|© ?\d{4}.*|\d{4} Multi-Man.*|.*All Rights Reserved\.?|l Rights Reserved|The Gamers, Inc\.?|Page \d+|\d+/\d+/\d+ \d+:\d+.*|.*\.indd \d*|.*, SCS #\d+\w*|Yom Kippur SCS #4|Gazala SCS #6|Stalingrad Pocket II SCS #1a|Standard Combat Series|STANDARD COMBAT SERIES:.*)$")
def clean(b): return re.sub(r"\n{3,}", "\n\n", "\n".join(l for l in b.replace("\f", "\n").split("\n") if not JUNK.match(l.strip()))).strip()
def num(c): return c["ref"].split(" ")[-1]
C = d["chunks"]
for c in C: c["body"] = clean(c.get("body") or "")

# 1. set-up lines that were read as rules ("45.16 (Schwerin): 5-7-8 Inf Div") go back to the chunk they were cut from
out = []
for c in C:
    r = num(c); m = re.match(r"^(\d+)\.(\d\d)$", r)
    if c["layer"] == "mod" and m and out and out[-1].get("mod") == c["mod"] and (c["title"].startswith("(") or not (int(m[1]) < 6 and m[2][0] in "12" and int(m[2]) < 20)):
        out[-1]["body"] += "\n" + r + " " + c["title"] + "\n" + c["body"]
    else: out.append(c)
C = out

# 2. rules swallowed by the previous one
def key(r): m = re.match(r"(\d+)\.(\d+)([a-z]?)$", r); return (int(m[1]), int(m[2]), m[3])
def new(gid, r, title, body, like=None, **k):
    return dict({"id": gid + ":" + r, "ref": gid + " " + r, "sec": r.split(".")[0] + ".0", "title": title, "layer": "mod", "mod": [gid], "doc": like["doc"] if like else "", "body": body}, **k)
have = {}
for c in C:
    if c.get("mod"): have.setdefault(c["mod"][0], set()).add(num(c))
SKIP = {("ROM", "6.14"), ("ROM", "7.13"), ("ROS", "2.10")}
i = 0
while i < len(C):
    c = C[i]; r = num(c)
    if c.get("mod") and c["layer"] in ("mod", "scen") and re.match(r"\d+\.\d+[a-z]?$", r):
        g = c["mod"][0]; ls = c["body"].split("\n")
        for j, l in enumerate(ls):
            m = re.match(r"^(\d{1,2}\.\d{1,2}[a-z]?)\.?\s*(\D.*|\d\w.*)?$", l.strip())
            if not m or m[1] in have[g] or (g, m[1]) in SKIP or (m[2] or "").startswith(":"): continue
            q, k = key(m[1]), key(r)
            if q[0] != k[0] or q <= k or q[1] > 20: continue
            rest = ls[j + 1:]; t = (m[2] or "").strip()
            while rest and not rest[0].strip(): rest.pop(0)
            if not t and rest: t = rest.pop(0).strip()
            n = new(g, m[1], t, "\n".join(rest).strip(), c)
            if c["layer"] == "scen":
                n["layer"] = "scen"; n["sec"] = "SC" + m[1].split(".")[1]
            C.insert(i + 1, n); have[g].add(m[1]); c["body"] = "\n".join(ls[:j]).strip(); break
    i += 1
ID = {c["id"]: c for c in C}
assert len(ID) == len(C), "duplicate ids"

# 3. hand repairs
for i, (old, repl) in OVERRIDE["cut"]:
    assert old in ID[i]["body"] or re.search(old, ID[i]["body"], re.S), (i, old[:40])
    ID[i]["body"] = re.sub(old, lambda m: repl, ID[i]["body"], count=1, flags=re.S).strip()
for i, start, i2, t in OVERRIDE["split"]:
    c = ID[i]; k = c["body"].index(start); g, r = i2.split(":")
    n = new(g, r, t, c["body"][k:], c); c["body"] = c["body"][:k].strip(); C.insert(C.index(c) + 1, n); ID[i2] = n
for i, j in OVERRIDE["merge"]:
    ID[j]["body"] += "\n" + (ID[i]["title"] + " " + ID[i]["body"]).strip(); C.remove(ID.pop(i))
for i, (t, b) in OVERRIDE["set"].items():
    if i in ID: ID[i]["title"], ID[i]["body"], ID[i]["done"] = t, b, 1
    else:
        g, r = i.split(":"); src = next(c for c in C if c.get("mod") == [g] and c["layer"] == "mod")
        n = new(g, r, t, b, src, done=1); at = max([k for k, c in enumerate(C) if c.get("mod") == [g] and c["layer"] == "mod" and re.match(r"\d+\.\d+[a-z]?$", num(c)) and key(num(c)) < key(r)], default=C.index(src) - 1)
        C.insert(at + 1, n); ID[i] = n
for i, t in OVERRIDE["title"].items(): ID[i]["title"], ID[i]["body"], ID[i]["done"] = t, re.sub(r"(?<![:.])\n(?!•)", " ", ID[i]["body"]), 1
for g, r, t, b in EXTRA:
    i = g + ":" + r; src = next(c for c in C if c.get("mod") == [g] and c["layer"] == "mod")
    assert i not in ID, i
    n = new(g, r, t, b + "\n\n[Summary of the rule in MMP's posted rulebook. The first extraction missed it.]", src, done=1)
    at = max([k for k, c in enumerate(C) if c.get("mod") == [g] and c["layer"] == "mod" and re.match(r"\d+\.\d+[a-z]?$", num(c)) and key(num(c)) < key(r)], default=C.index(src) - 1)
    C.insert(at + 1, n); ID[i] = n

# 4. series rules
C = [c for c in C if c["id"] not in ("S:2.5", "S:errata")]
core = {num(c): c for c in C if c["layer"] == "core"}
for r, (t, b) in SERIES.items():
    if r not in core: core[r] = {"id": "S:" + r, "ref": r, "sec": r.split(".")[0] + ".0", "layer": "core", "doc": "SCS_Rules_v18_September_2015"}
    core[r].update(title=t, body=b, done=1)
for r, t in TITLES.items():
    c = core[r]; c["body"] = c["title"] + " " + c["body"]; c["title"] = t; c["body"] = re.sub(r"\s*\n\s*", " ", c["body"]).strip(); c["done"] = 1
core["1.0-fog"]["ref"] = "Fog of War"
def ck(c):
    r = c["id"][2:].split("-")[0]; return key(r) + (c["id"],)
C = sorted(core.values(), key=ck) + [c for c in C if c["layer"] != "core"]
C.append({"id": "S:errata", "ref": "SCS errata", "sec": "Errata", "title": "Series rules errata (summary)", "layer": "notes", "doc": "SCS_Errata", "done": 1, "body": OVERRIDE["errata"]})

# 5. reflow and proper titles for rules text
BUL = re.compile(r"^\s*([•❑o▪–-]\s|-[A-Z]|\d\)|[a-h]\)|[A-H]\)|\d\.\s)")
def reflow(b):
    ls = [l.strip() for l in b.split("\n")]; ln = sorted(len(l) for l in ls if l); w = ln[int(len(ln) * .75)] if ln else 0
    o = []
    for l in ls:
        if not l: o.append(""); continue
        prev = o[-1] if o else ""
        if BUL.match(l) or not prev or (reflow.last < .6 * w and re.search(r"[.:!?)”]$", prev)): o.append(l)
        else: o[-1] = prev + ("" if prev.endswith("-") and prev[-2:-1].islower() and l[:1].islower() and False else " ") + l
        reflow.last = len(l)
    # a blank line inside a sentence is a column or page break
    t = "\n".join(o); t = re.sub(r"([a-z,;])\n\n+([a-z])", r"\1 \2", t)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+", " ", t)).strip()
reflow.last = 0
for c in C:
    if c.pop("done", 0) or c["layer"] not in ("mod", "mopt"): continue
    r = num(c); t, b = c["title"], c["body"]
    if re.search(r"[a-z]$", r):
        full = reflow(t + ("\n" if b else "") + b)
        m = re.match(r"^([^.\n]{2,70})[.:]\s+(?=\S)", full)
        first = re.sub(r"\s+", " ", re.split(r"(?<=[.!?])(?<! vs\.)(?<!e\.g\.)\s", full)[0])
        if m and len(m[1].split()) <= 9 and "[" not in m[1] and not m[1].endswith(" vs") and not re.search(r"\b(is|are|can|cannot|must|may|has|have|does|do|will|enters?|loses?)\b", m[1]): c["title"], c["body"] = m[1], full[m.end():]
        else: c["title"], c["body"] = (first if len(first) <= 80 else first[:76].rsplit(" ", 1)[0] + " …"), full
    else:
        ls = b.split("\n")
        while ls and ls[0].strip() and len(ls[0].split()) <= 3 and len(t) < 40 and re.match(r"^[A-Z&(“][^.:;]*$", ls[0].strip()) and not re.match(r"^(The|Each|If|When|Units?|Result)\b", ls[0].strip()) and (len(ls) < 2 or not ls[1].strip() or ls[1].strip()[0].isupper() or len(ls[0].split()) == 1):
            if t.endswith((")",)) and not t.endswith("&"): break
            t += " " + ls.pop(0).strip()
        # "Exploit" / "Units" / blank line: the heading ran over two lines
        if len(ls) > 2 and not ls[1].strip() and len(ls[0].split()) <= 5 and len(t.split()) <= 5 and not re.search(r"[.:;•❑\d]", ls[0]) and not t.endswith(")"): t += " " + ls.pop(0).strip()
        c["title"] = t; c["body"] = reflow("\n".join(ls))

# rules in number order within each game (the extraction followed the columns)
def pos(c): m = re.match(r"(\d+)\.(\d+)([a-z]?)(~\d)?$", num(c) if "~" not in c["id"] else c["id"].split(":")[1]); return (int(m[1]), int(m[2]), m[3], m[4] or "") if m else None
def order(L):
    ix = {}
    for k, c in enumerate(L):
        if c["layer"] in ("mod", "mopt") and pos(c): ix.setdefault(c["mod"][0], []).append(k)
    for g, ks in ix.items():
        for k, c in zip(ks, sorted((L[k] for k in ks), key=pos)): L[k] = c

# 6. sequence of play: one rule per game, written from sop.py, plus the structured copy the tracker uses
ID = {c["id"]: c for c in C}; bad = []
def text(s):
    o = [s["note"]] if s.get("note") else []
    for b in s["blocks"]:
        cond = []
        if b.get("t0"): cond.append("from Turn %d" % b["t0"])
        if b.get("skip"): cond.append("not on Turn " + ", ".join(map(str, b["skip"])))
        for k, v in (b.get("on") or {}).items(): cond.append(v + " turns" if k in ("ic", "turn") else v)
        o.append("\n" + b["name"].upper() + (" (" + "; ".join(cond) + ")" if cond else ""))
        for p in b["ph"]:
            cond = []
            if p.get("t0"): cond.append("from Turn %d" % p["t0"])
            if p.get("t1"): cond.append("to Turn %d" % p["t1"])
            if p.get("turns"): cond.append("Turn " + ", ".join(map(str, p["turns"])) + " only")
            if p.get("opt"): cond.append(p["opt"])
            cond += [{"Fast": "Fast Tempo only", "Yes": "Prepared Offensive only", "Not Mud": "not in Mud", "Full": "Full Activation only"}.get(v, v) for v in (p.get("on") or {}).values() if v != "Active"][:1]
            if p.get("alt"): cond.append("Full and Limited Activations")
            o.append("• " + p["n"] + (" (" + "; ".join(cond) + ")" if cond else ""))
        if b.get("loop"): o.append("Repeat this block until the block's end condition is met.")
    return "\n".join(o).strip()
NEWREF = {"OPM": "1.0", "FJ": "1.0", "K44": "1.0", "ROM": "1.0"}
for g, s in SOP.items():
    if g == "SERIES": continue
    r = NEWREF.get(g, s["ref"]); s["ref"] = r; i = g + ":" + r
    if g == "IC": body = None
    else: body = text(s)
    if body:
        if i in ID: ID[i]["title"], ID[i]["body"] = "Sequence of Play", body
        else:
            k = next(k for k, c in enumerate(C) if c.get("mod") == [g]); n = new(g, r, "Sequence of Play", body, C[k]); C.insert(k, n); ID[i] = n
for g, s in SOP.items():
    for b in s["blocks"]:
        for p in b["ph"]:
            for st in p["do"]:
                i = "S:" + st[1][2:] if st[1].startswith("S ") else g + ":" + st[1]
                if i not in ID: bad.append(i)
                st[1] = i
    s["ref"] = "S:1.0" if g == "SERIES" else g + ":" + s["ref"]
if bad: sys.exit("rules cited by sop.py that do not exist: " + ", ".join(sorted(set(bad))))

# 7. player aid, tables, scenario turns
k = next(k for k, c in enumerate(C) if c["id"] == "BAS:err:bastogneerrata")
C.insert(k, {"id": "BAS:doc:sop_aid", "ref": "BAS aid", "sec": "Aid", "title": "Bastogne sequence and rules summary (Einar Magerøy, v1.2)", "layer": "chart", "mod": ["BAS"], "doc": "Bastogne Sequence of Play v.1.2, player aid by Einar Magerøy", "body": BASTOGNE_AID})
d["tables"] = TABLES; d["charts"] = {g: [{"f": a, "t": t, "n": n} for a, t, n in l] for g, l in CHARTS.items()}; d["sop"] = SOP
d["chunks"] = C; options(d); attach(SOP, C); d["fam"] = NAMES; d["watch"] = WATCH; d["rating"] = RATING
MON = SOP["NA"]["tlabels"]
for m in d["mods"]:
    ex = [c for c in C if c["layer"] == "scen" and c["mod"] == [m["id"]]]
    m["scenarios"] = [{"sec": c["sec"], "title": c["title"]} for c in ex]
    for s, c in zip(m["scenarios"], ex):
        b = re.sub(r"\s+", " ", c["body"])
        def turn(x):
            if m["id"] == "NA":
                q = re.match(r"(Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)\w* (4\d)", x)
                return next((k + 1 for k, l in enumerate(MON) if q and l[:3] == q[1][:3] and l[-2:] == q[2]), None)
            q = re.match(r"(?:Turn )?(\d+)\b", x) or re.match(r"German Player Turn (\d+)", x); return int(q[1]) if q else None
        a = re.search(r"(?:First|Start) Turn: (.{0,30})", b); z = re.search(r"(?:Last|End) Turn: (.{0,30})", b); n = re.search(r"(?:Game |Scenario |Turn )?Length: (\d+)(?!\.)(?! ?,)", b)
        fp = re.search(r"First Player(?: Turn)?: (\w+)", b)
        if a and turn(a[1]): s["first"] = turn(a[1])
        if z and turn(z[1]): s["last"] = turn(z[1])
        elif n and s.get("first"): s["last"] = s["first"] + int(n[1]) - 1
        if m["id"] == "DOD" and c["id"] == "DOD:5.14": s["fp"] = "German"
        elif fp and fp[1] in ("Axis", "Allied", "CW", "Commonwealth"): s["fp"] = {"CW": "Commonwealth"}.get(fp[1], fp[1])
        q = re.search(r"Initiative: (Soviet|German)", b)
        if q: s["init"] = q[1]
order(C); d["chunks"] = C; d["fixed"] = 1; d["version"] = "2026.12.27.3"
json.dump(d, open(f, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print(len(C), "chunks")
