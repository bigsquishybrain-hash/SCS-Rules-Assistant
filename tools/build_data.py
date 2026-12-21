#!/usr/bin/env python3
"""Build data/scs-data.json for the SCS Rules Assistant from text extracted with `pdftotext` (no -layout).
usage: build_data.py <txt_dir> <out.json>"""
import re, sys, json, os
TXT = sys.argv[1]; OUT = sys.argv[2]
VERSION = "2026.12.21.1"
def rd(n):
    p = os.path.join(TXT, n + ".txt")
    if not os.path.exists(p): return ""
    t = open(p, encoding="utf8", errors="replace").read()
    t = t.replace("\u00ad", "").replace("\f", "\n").replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("ﬃ", "ffi")
    return t
# id, name, year, rules doc, extra docs, errata docs, scenario spec
# scenario spec: ("major", N) numbered subsections of N.0, or ("scen", None) lines "Scenario k: name"
GAMES = [
 ("AFB","Autumn for Barbarossa",2017,"AFB_Rules",["AFB_DesignerNotes"],["AFB_Errata"],("single","5.0")),
 ("AF2","Afrika II",2006,"Afrika2rules",[],["afrikaerrata"],("major",8)),
 ("ARD","Ardennes II",2023,"ARD2_Rules",["ARD2_Tables"],["ARD2_Errata"],("major",7)),
 ("BAS","Bastogne",1998,"BastogneRules",[],["bastogneerrata"],("major",5)),
 ("CRU","Crusader",1997,"Crusader",[],["crusadererrata"],("scen",None)),
 ("DOD","Day of Days",2015,"DOD_Rules_v1.02",["DOD_TEC_2015","DOD_Turn_Detail"],["doderrata"],("major",5)),
 ("FJ","Fallschirmjaeger",2025,"FJR2026_Rules",["fj_notes"],["fjerrata"],("major",5)),
 ("GAZ","Gazala",1999,"Gazala",[],["gazalaerrata"],("paren",None)),
 ("HOC","Heights of Courage",2013,"HOC_Rules",[],["hocerrata"],("major",4)),
 ("IC","Iron Curtain",2020,"IC_Rules",["IC_Tables"],["IC_errata"],("major",10)),
 ("INS","It Never Snows",2012,"INS_Rules_v1.1",["INS_Additional_Scenarios","INS_TEC_v3"],["itneversnowserrata"],("major",5)),
 ("K44","Karelia '44",2011,"Karelia44_Rules",["K44_Campaign","K44_Scenario2","K44_Scenario3"],["kareliaerrata"],("scen",None)),
 ("NA","North Africa",2021,"NA_Rules",["NA_CampaignSetupCards","NA_ScenarioSetupCards"],["NA_errata"],("major",5)),
 ("OPM","Operation Michael",2000,"OpMichael_Rules",["OpMichael_notes"],["OpMichael_errata"],("major",6)),
 ("PB","Panzer Battles",2016,"PB_Rules",[],["pberrata"],("major",2)),
 ("ROM","Rock of the Marne",2008,"RoMRules",[],["rockofthemarneerrata"],("major",[6,7])),
 ("ROS","Rostov '41",2020,"Rostov_Rules",[],["Rostov_Errata"],("major",2)),
 ("SP2","Stalingrad Pocket II",1996,"Stalingrad_Pocket_II",[],["stalingradpocket2errata"],("scen",None)),
 ("YK","Yom Kippur",1995,"YomKippur",[],["yomkippurerrata"],("major",4)),
 ("RTB","Race to the Bulge",2023,"SCS_Exclusive_Rules",[],[],("anchors",["Scholbach Schwerpunkt","Scouts Out!","Brawling","They shall be known by their deeds alone","Strike","Strike–Counter Strike"])),
]
HEAD = re.compile(r"^(\d{1,2}\.\d{1,2}[a-z]?)\.?\s+([A-Z“‘\"'(][^\n]{1,90})$")
MAJOR = re.compile(r"^(\d{1,2}\.0)\.?\s+([A-Z][^\n]{1,80})$")
def sections(text, doc, minlen=1):
    """split into (ref,title,body,line) chunks on numbered headings"""
    lines = text.split("\n"); out = []; cur = None
    for i, ln in enumerate(lines):
        s = ln.strip()
        m = MAJOR.match(s) or HEAD.match(s)
        if m and not re.search(r"\.{4,}", s) and not re.search(r"\s\d+$", s[-4:]) :
            if cur: out.append(cur)
            cur = {"ref": m.group(1), "title": m.group(2).strip(), "lines": [], "line": i}
        elif cur is not None: cur["lines"].append(ln)
    if cur: out.append(cur)
    res = []
    for c in out:
        body = re.sub(r"\n{3,}", "\n\n", "\n".join(c["lines"]).strip())
        body = re.sub(r"[ \t]+", " ", body)
        res.append({"ref": c["ref"], "title": c["title"], "body": body, "line": c["line"]})
    return res
NEG = re.compile(r"^(General|Maps?|First|Last|Set ?up|Victory|Length|Play|Game|Reinforce|This|The scenario|In this|Allied|German|Axis|US|Soviet|Israeli|Syrian|Egyptian|Special)\\b", re.I)
def cap(b, n=7000):
    return b if len(b) <= n else b[:n].rsplit("\n", 1)[0] + "\n[… continues in the PDF]"
chunks = []; mods = []; opts = []
def add(c): chunks.append(c)
# ---- series rules
ser = rd("SCS_Rules_v18_September_2015")
seen = set()
for s in sections(ser, "SCS_Rules_v18_September_2015"):
    if len(s["body"]) < 20: continue
    key = s["ref"]
    if key in seen: continue
    seen.add(key)
    add({"id": "S:" + s["ref"], "ref": s["ref"], "sec": s["ref"].split(".")[0] + ".0", "title": s["title"], "layer": "core", "doc": "SCS_Rules_v18_September_2015", "body": cap(s["body"])})
er = rd("SCS_Errata")
if er.strip(): add({"id": "S:errata", "ref": "SCS Errata", "sec": "Errata", "title": "Series rules errata", "layer": "notes", "doc": "SCS_Errata", "body": cap(re.sub(r"\n{3,}", "\n\n", er.strip()), 12000)})
# ---- games
for gid, name, year, rdoc, extra, errs, spec in GAMES:
    docs = [rdoc] + extra + errs
    m = {"id": gid, "name": name, "year": year, "docs": docs, "scenarios": []}
    t = rd(rdoc)
    ss = sections(t, rdoc)
    # scenario section range
    scen_refs = []
    if spec[0] == "major":
        majs = spec[1] if isinstance(spec[1], list) else [spec[1]]
        for mjn in majs:
            mj = str(mjn)
            starts = [i for i, s in enumerate(ss) if s["ref"] == mj + ".0"]
            idx0 = starts[0] if starts else None
            if idx0 is None: continue
            for s in ss[idx0 + 1:]:
                if s["title"].startswith("(") or re.search(r"\b(Inf|Bn|Bde|Div|Arty|Arm)\b", s["title"]) and re.search(r"\d", s["title"]): continue
                mm = re.match(r"^(\d+)\.(\d+)[a-z]?$", s["ref"])
                if not mm: continue
                if mm.group(1) != mj:
                    if s["ref"].endswith(".0") and int(mm.group(1)) > int(mj): break
                    continue
                if re.match(r"^\d+\.\d+[a-z]$", s["ref"]) or s["ref"].endswith(".0"): continue
                if len(mm.group(2)) > 1 and mm.group(2)[0] == "0": continue
                scen_refs.append(s)
    # emit rule chunks
    scen_ids = {id(s) for s in scen_refs}
    seenref = {}
    for s in ss:
        r = s["ref"]
        if id(s) in scen_ids:
            fl = s["body"].split("\n", 1)
            if fl[0] and len(fl[0]) < 48 and not re.search(r"[.:;]$|^[A-Z][A-Za-z ]+: ", fl[0]) and not re.match(r"^(First|Last|Length|Maps?|Play|Set|Game|US|German|Allied|Axis)\b", fl[0]):
                nw = len(fl[0].split())
                if (nw <= 3 or (len(s["title"].split()) <= 3 and nw <= 6)) and not re.search(r"[\d:.]", fl[0]) and not NEG.match(fl[0]):
                    s["title"] = (s["title"].rstrip(":") + " " + fl[0]).strip(); s["body"] = fl[1] if len(fl) > 1 else ""
        elif len(s["body"]) < 20: continue
        seenref[r] = seenref.get(r, 0) + 1
        cid = gid + ":" + r + ("~" + str(seenref[r]) if seenref[r] > 1 else "")
        if id(s) in scen_ids:
            sc = "SC" + (r.split(".")[0] + "_" if isinstance(spec[1], list) else "") + r.split(".")[1]
            add({"id": cid, "ref": gid + " " + r, "sec": sc, "title": s["title"], "layer": "scen", "mod": [gid], "doc": rdoc, "body": cap(s["body"], 14000)})
            m["scenarios"].append({"sec": sc, "title": s["title"]})
        else:
            add({"id": cid, "ref": gid + " " + r, "sec": r.split(".")[0] + ".0", "title": s["title"], "layer": "mod", "mod": [gid], "doc": rdoc, "body": cap(s["body"])})
    if spec[0] == "scen":
        # "Scenario k: name" blocks: take the last occurrence of each number
        lines = t.split("\n"); pos = {}
        for i, ln in enumerate(lines):
            mm = re.match(r"^\s*Scenario\s+(\d+)\s*[:.\-–]?\s*(.{0,70})$", ln)
            if mm: pos.setdefault(int(mm.group(1)), []).append((i, mm.group(2).strip()))
        picks = sorted((v[-1][0], k, v[-1][1]) for k, v in pos.items() if len(v) >= 1)
        picks = [p for p in picks]
        for j, (i, k, nm) in enumerate(picks):
            end = picks[j + 1][0] if j + 1 < len(picks) else min(len(lines), i + 400)
            body = re.sub(r"\n{3,}", "\n\n", "\n".join(lines[i + 1:end]).strip())
            # a heading continuation on the next line
            if len(nm.split()) <= 2 and i + 1 < len(lines) and lines[i + 1].strip() and len(lines[i + 1].split()) <= 6 and not re.search(r"[.:\d]", lines[i + 1]) and not NEG.match(lines[i + 1].strip()): nm = (nm + " " + lines[i + 1].strip()).strip()
            title = (nm or "").strip(" :-") or "Scenario %d" % k
            sc = "SC%d" % k
            add({"id": "%s:%s" % (gid, sc), "ref": "%s Scenario %d" % (gid, k), "sec": sc, "title": title, "layer": "scen", "mod": [gid], "doc": rdoc, "body": cap(body, 14000)})
            m["scenarios"].append({"sec": sc, "title": "Scenario %d: %s" % (k, title)})
    lines = t.split("\n")
    if spec[0] == "paren":
        picks = []
        for i, ln in enumerate(lines):
            mm = re.match(r"^(\d)\) ([A-Z].{2,60})$", ln.strip())
            if mm and any("General Information" in x or "First Turn" in x for x in lines[i + 1:i + 40]): picks.append((i, int(mm.group(1)), mm.group(2).strip(": ")))
        for j, (i, k, nm) in enumerate(picks):
            end = picks[j + 1][0] if j + 1 < len(picks) else min(len(lines), i + 500)
            body = re.sub(r"\n{3,}", "\n\n", "\n".join(lines[i + 1:end]).strip())
            add({"id": "%s:SC%d" % (gid, k), "ref": "%s Scenario %d" % (gid, k), "sec": "SC%d" % k, "title": nm, "layer": "scen", "mod": [gid], "doc": rdoc, "body": cap(body, 14000)})
            m["scenarios"].append({"sec": "SC%d" % k, "title": "Scenario %d: %s" % (k, nm)})
    if spec[0] == "anchors":
        picks = []
        for k, nm in enumerate(spec[1], 1):
            cands = [i for i, ln in enumerate(lines) if ln.strip().strip("“”\"") == nm]
            if cands: picks.append((cands[-1] if len(cands) > 1 else cands[0], k, nm))
        picks.sort()
        for j, (i, k, nm) in enumerate(picks):
            end = picks[j + 1][0] if j + 1 < len(picks) else min(len(lines), i + 400)
            body = re.sub(r"\n{3,}", "\n\n", "\n".join(lines[i + 1:end]).strip())
            add({"id": "%s:SC%d" % (gid, k), "ref": "%s Scenario %d" % (gid, k), "sec": "SC%d" % k, "title": nm, "layer": "scen", "mod": [gid], "doc": rdoc, "body": cap(body, 14000)})
            m["scenarios"].append({"sec": "SC%d" % k, "title": nm})
    if spec[0] == "single":
        for c in chunks:
            if c["id"] == gid + ":" + spec[1]:
                c["layer"] = "scen"; c["sec"] = "SC1"; c["title"] = "Campaign set up (" + c["title"] + ")"; m["scenarios"].append({"sec": "SC1", "title": c["title"]})
    # extra docs as notes / scenario cards
    for d in extra:
        tx = rd(d).strip()
        if tx: add({"id": gid + ":doc:" + d, "ref": gid + " " + d, "sec": d, "title": d.replace("_", " "), "layer": "notes" if "Notes" in d or "notes" in d else "chart", "mod": [gid], "doc": d, "body": cap(re.sub(r"\n{3,}", "\n\n", tx), 14000)})
    for d in errs:
        tx = rd(d).strip()
        if tx: add({"id": gid + ":err:" + d, "ref": gid + " errata", "sec": "Errata", "title": name + " errata", "layer": "errata", "mod": [gid], "doc": d, "body": cap(re.sub(r"\n{3,}", "\n\n", tx), 12000)})
    for sc in m["scenarios"]:
        sc["title"] = re.sub(r"\s+(This |In this |Use these|General Info|The Allies|The scenario|The Germans |The Soviets ).*$", "", sc["title"])
    for c in chunks:
        if c.get("mod") == [gid] and c["layer"] == "scen": c["title"] = re.sub(r"\s+(This |In this |Use these|General Info|The Allies|The scenario|The Germans |The Soviets ).*$", "", c["title"])
    seent = {}
    for sc in m["scenarios"]:
        seent[sc["title"]] = seent.get(sc["title"], 0) + 1
        if seent[sc["title"]] > 1: sc["title"] += " (%d)" % seent[sc["title"]]
    mods.append(m)
# optional rules: headings that start "Optional"/"Variant" within game chunks
for c in chunks:
    if c["layer"] == "mod" and re.search(r"\b(optional|variant)s?\b", c["title"], re.I) and c.get("mod"):
        opts.append({"id": c["id"], "mod": c["mod"][0], "ref": c["ref"], "label": c["title"], "chunk": c["id"]})
        c["layer"] = "mopt"; c["opt"] = c["id"]
data = {"version": VERSION, "system": "SCS", "mods": mods, "opts": opts, "chunks": chunks}
json.dump(data, open(OUT, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
print("games", len(mods), "chunks", len(chunks), "opts", len(opts), "bytes", os.path.getsize(OUT))
for m in mods: print(m["id"], m["name"], len(m["scenarios"]), "scen:", [s["title"][:28] for s in m["scenarios"]][:8])
