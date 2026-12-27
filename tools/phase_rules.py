"""Which rules belong to each phase of each game's turn. attach() is called by fixups.py and stores the ids in every phase as "rules".
A phase always gets the rules its own steps cite. On top of that its name picks topics (TOPIC), and each topic is a list of rule families
per game (GAME) and in the series rules (SERIES). "1.11" means 1.11 and 1.11a, b...; "=1.11" that rule alone; "@Axis" that side only."""
import re

# phase name -> topics. T terrain and K stacking ride along with movement and combat.
TOPIC = [(r"marker removal|Supply roll|Remove |allocation|Potential|Cease|determination|DG removal|Supply Head|expended|release check|Commit", ""),
         (r": barrage$", "B"), (r"^Exploitation & Air", "XMB"), (r"^Exploitation", "XMT"), (r"^Israeli Exploitation", "XMT"),
         (r"Road March", "H"), (r"Replacement & Reinforcement", "RPK"), (r"Movement & Reinforcement|Movement and Reserve", "MTKR"),
         (r"Movement & (Barrage|Air Strikes)", "MTKB"), (r"Reaction: movement|Reaction Movement|Movement", "MTK"),
         (r"Barrage|Bombardment|Ground Strikes", "B"), (r"Combat", "CT"), (r"Tank Step Replacement|Replacement|Refit|Rebuild", "P"),
         (r"Reinforcement", "RP"), (r"Reaction$", "MTK"), (r"^Supply( |$)|^(German|US) Supply|Supply Trace", "S"), (r"Turn marker", "Z")]
ALSO = [(r"DG|Clean.?Up", "D"), (r"Air (Point|Strike|Activit|Unit reset)|Air Superiority|Air unit", "A"), (r"Weather", "W")]

SERIES = {"M": "3. 2.0 =2.1 =2.1a =2.1b =2.1g =2.1h 6.", "K": "4.", "R": "5.", "C": "7. 8. 9. 10. =2.1c =2.1d =2.1e",
          "X": "11. 6. =2.1b", "S": "12. =2.1f", "Z": "=1.0 13."}

GAME = {
 "AFB": {"M": "1.6 =1.10 1.7", "T": "1.3", "K": "1.5", "B": "1.9", "C": "1.7 1.6 1.9", "X": "1.6 1.7", "S": "1.8", "D": "1.7", "R": "1.9 1.11 2.1@German 1.5", "Z": "4.0"},
 "AF2": {"M": "2.4 5.4 1.6 1.7@Axis 1.8 6.2@Axis 6.3@Axis 7.2@Commonwealth 7.3@Commonwealth", "T": "1.4 1.5", "K": "2.3", "C": "=3.0 3.1 3.2 3.3 3.4 5.1 2.5 2.6 6.2@Axis 7.4@Commonwealth",
         "X": "2.4 6.2@Axis", "S": "5.0 5.1 5.2 5.3 2.8", "R": "4.1 5.0 5.1 4.3 7.2@Commonwealth 7.1@Commonwealth 6.1@Axis", "P": "4.2", "Z": "8.1"},
 "ARD": {"M": "3.1 3.3 3.4 4.1 4.2 4.3 3.8", "T": "1.3", "B": "3.5 3.6", "C": "3.2 3.4 3.6 3.8", "X": "3.3 3.4", "S": "3.7 3.4", "D": "3.4", "R": "5.1 2.2", "Z": "6.0"},
 "BAS": {"M": "1.7 1.8 2.1@German 3.1@US 3.2@US", "T": "1.3 1.4", "K": "1.6", "B": "1.11 1.10 3.3@US 2.3@German", "C": "1.8 =1.11c 1.10 2.3@German", "X": "1.7 1.8", "D": "1.8", "H": "1.12", "R": "1.6 3.2@US", "Z": "4.0"},
 "CRU": {"M": "1.4 1.9 1.13 3.0@Axis", "K": "1.2", "B": "1.10 1.11", "C": "1.9 1.11 1.4 1.13 3.0@Axis", "X": "1.4a 1.9 3.0@Axis", "S": "1.8", "D": "1.9", "A": "1.11 1.12", "R": "1.12", "Z": "2.0"},
 "DOD": {"M": "1.6 1.7 1.14 2.7@Allied 2.9@Allied 2.5@Allied 3.3@German 3.4@German 2.6@Allied", "T": "1.3", "K": "1.5", "B": "1.10 1.9 1.11 2.4 2.8@Allied 3.1@German", "C": "1.7 1.10b 1.9 2.6@Allied 3.3 3.4@German",
         "X": "1.6 1.3c 1.7", "S": "1.8", "D": "1.7", "H": "1.13", "R": "3.2@German 1.5", "A": "1.11 1.14e", "W": "1.12", "Z": "4.0"},
 "FJ": {"M": "1.2 1.4 1.1 1.10b 1.10g 1.10h 2.2@German 2.9@German 3.1@Dutch 3.3 3.4@Dutch 3.5@Dutch 3.6@Dutch 3.7@Dutch 3.8@Dutch 3.9@Dutch 2.8@German", "K": "1.3", "B": "1.7 1.6 1.9 1.10a 3.1c@Dutch",
        "C": "1.4 1.7c 2.2@German 1.10a 1.10f 1.10j 1.1i 3.3a", "X": "1.4 2.2@German 1.1i", "S": "1.5 2.7@German 2.1a@German 3.2@Dutch 3.1b@Dutch", "D": "1.4", "A": "1.9 1.8 2.3@German 3.8c@Dutch", "Z": "4.0"},
 "GAZ": {"M": "1.4 1.9 1.13 1.14 1.15 3.0@Axis 3.1@Axis 4.0", "T": "1.0d", "K": "1.2", "B": "1.10 1.11", "C": "1.8j 1.8k 1.9 1.11 1.13 1.4 3.0@Axis", "X": "1.4a 1.15 1.9 3.0@Axis", "S": "1.8", "D": "1.9", "A": "1.11", "R": "1.12 1.8l", "Z": "2.0"},
 "HOC": {"M": "1.2 1.10 1.5 2.2 2.4@Israeli 3.1@Syrian 3.3@Syrian 3.4@Syrian", "T": "1.3", "K": "1.1", "C": "1.7 1.3c 1.5 2.2 2.3@Israeli", "X": "2.1@Israeli 1.5", "S": "1.6", "R": "5.0 3.1@Syrian 3.2@Syrian", "P": "1.8", "A": "1.7", "Z": "1.11"},
 "IC": {"M": "5.2 2.1c 2.1d 3.1f 3.1d 3.1i 7.1", "T": "3.1", "K": "5.1", "B": "7.4 7.2b", "C": "7.2 7.1 4.3 1.2c 1.2d", "X": "2.1c 3.1d 5.2", "S": "1.2d 4.3h", "R": "5.3 5.1b 6.2 2.1g", "A": "2.2 2.3 7.3", "W": "3.2", "Z": "8.0 8.2 8.3"},
 "INS": {"M": "1.17 1.6 1.7 1.14 1.15 1.16 2.2@Allied 2.3@Allied 2.4@Allied 3.2@German", "T": "1.3 1.13", "B": "1.10 1.9 1.8b 1.11 2.5@Allied 3.1@German", "C": "1.7 1.10b 1.9 2.4@Allied", "X": "1.6a 1.17 1.7", "S": "1.8", "D": "1.7", "H": "1.12", "R": "3.3@German 1.8b", "Z": "4.0"},
 "K44": {"M": "1.3 1.5a 2.2@Soviet 2.4@Soviet 2.7@Soviet 3.4@Finnish 3.3", "K": "1.1", "B": "1.6 1.7 2.5b@Soviet 3.4@Finnish", "C": "1.2 1.5a 1.7 2.5@Soviet 2.6@Soviet 2.7@Soviet 3.1@Finnish 3.3", "X": "1.8 1.5a 2.7@Soviet", "S": "1.4 2.2@Soviet", "D": "1.5",
         "A": "1.7 3.6", "R": "2.3@Soviet 2.2b@Soviet 3.2@Finnish 3.6@Finnish"},
 "NA": {"M": "3.1 3.3 3.6 3.7 3.8 1.4 4.1", "T": "1.3", "K": "1.1d", "B": "3.5 4.2", "C": "3.5 3.1 1.5 3.6 3.7 3.8 3.3", "X": "3.6 3.1", "S": "3.2 =1.1f", "D": "3.1", "R": "2.3", "P": "3.4 1.1e", "A": "2.6 3.5c"},
 "OPM": {"M": "1.1@Allied 1.9 2.1@Allied 1.2 3.1@German 3.2", "B": "1.7 3.2", "C": "1.5 4.1 4.2 1.6 1.9 2.1@Allied 3.1@German 3.2", "X": "1.9 2.1@Allied", "S": "1.4 1.2 4.1", "D": "1.9", "R": "1.2 1.4c", "P": "1.8"},
 "PB": {"M": "1.13 1.6 1.7", "T": "1.3", "K": "1.5", "B": "1.10 1.11", "C": "1.7 1.10b 1.10c 1.4", "X": "1.13 1.6 1.7", "S": "1.9", "D": "1.7", "H": "1.12", "R": "1.14"},
 "ROM": {"M": "1.1 2.2@Allied 3.1@German 3.2 1.8@Allied 1.6b@Allied", "K": "=1.5#stack", "C": "1.4 4.0a 1.9 =1.5#step 1.6 1.8 2.1@Allied 3.1@German 3.2 3.3", "X": "1.8@Allied 3.1@German 3.2 1.6c", "S": "1.3 1.2b", "R": "1.3c 1.1e", "P": "1.7 1.2 1.8 1.6e 4.0b@German"},
 "ROS": {"M": "1.2c =1.3b =1.3c 1.8", "T": "=1.3a", "K": "=1.2a", "B": "1.6", "C": "1.2b", "X": "=1.3b 1.2c", "S": "1.5", "R": "", "P": "1.7", "W": "1.8", "D": "1.6e"},
 "SP2": {"M": "1.4 1.7 1.9a 1.6c 1.12 2.2@Soviet 2.3@Soviet 3.1 3.3", "T": "1.5", "K": "1.2", "B": "1.10 1.11 2.1@Soviet 1.7", "C": "1.12 1.11 1.9a 1.4b", "X": "1.4a 1.7 1.9a", "S": "1.8 2.2@Soviet", "D": "1.9", "A": "1.11 3.2 1.6c", "R": "2.2@Soviet 3.1", "W": "1.6"},
 "YK": {"M": "1.4b 1.5 1.11 1.13 1.14 1.9a 1.10 2.1 3.4@Egyptian 3.5@Egyptian 3.1@Egyptian 3.3@Egyptian 3.8@Egyptian 2.4@Israeli", "K": "1.3", "B": "1.8 1.12 1.9a", "C": "1.12a 1.4a 1.4c 1.9a 1.13 2.1 3.6@Egyptian", "X": "1.4b 1.9a 1.13", "S": "1.6 1.7", "D": "1.9", "A": "1.12 1.10", "Z": "1.15"},
}
# phases no topic covers, or that need a family their steps only touch
PHASE = {
 "AF2": {"Initialization": "3.2 5.4 1.9 6.3@Axis"},
 "ARD": {"Air Supply allocation": "3.7 3.6", "Air Strike availability": "3.5", "Barrage marker removal": "3.5"},
 "BAS": {"US Barrage (Air only)": "=3.3"},
 "CRU": {"Movement": "=1.10a"},
 "DOD": {"Joint Command": "1.14 1.4", "Air Drops": "2.1 2.2", "Landings": "2.3 2.9", "Preliminary Bombardment": "2.3 2.4"},
 "FJ": {"Air Activities": "2.3 2.1b@German", "Unit Reorganization": "1.10", "Seaplane, Paradrop & Air Landings": "2.3 2.4 2.5 2.6 1.8 2.1", "Air Supply Head removal": "2.7", "AA Fired recovery": "1.8", "Ship withdrawal rolls": "3.3"},
 "GAZ": {"Reinforcement Supply roll": "1.8h 1.8m", "Remove Axis Attack Supply markers": "1.8k", "Remove Allied Attack Supply markers": "1.8k"},
 "HOC": {"Reinforcement": "1.9 1.8", "Movement": "1.9", "Combat": "1.9", "Artillery Recovery": "1.7", "Israeli Exploitation": "1.5"},
 "IC": {"Tension Level change": "6.1 6.0f 6.3", "Special Munitions release": "7.5", "Landings": "7.6", "NATO Collapse check": "8.1 8.2 8.3", "Chem marker removal": "7.5", "Air & Special Asset reinforcements": "2.3 5.3",
        "Potential Loss check": "7.3e 7.3b", "Potential Loss resolution": "7.3e 7.3b", "Air Superiority Level": "7.3"},
 "INS": {"Air Drops": "2.1 2.3"},
 "K44": {"The Boss's Patience": "2.1", "Prepared Offensive Prep marker": "2.6", "Prepared Offensive announcement": "2.6", "Prepared Offensive set-up": "2.6 2.7"},
 "NA": {"Movement": "3.5 4.2", "Admin Movement": "4.5", "Initiative & Inactive Turn declaration": "2.4", "Commit Supply Units": "2.7 3.3 4.3 4.4", "Remove expended Supply Units": "2.7 3.3", "Forts & Minefields": "3.7 3.8"},
 "OPM": {"HQ Replenishment": "1.3 1.2", "Break Down": "3.1", "Recombination": "3.1", "Repair broken-down tanks": "2.1"},
 "PB": {"Initiative": "1.8 1.15c", "Draw Activation Chit": "1.8 1.11 1.14 1.15"},
 "ROM": {"Refit": "1.2", "Exploitation & CAP placement": "1.6"},
 "SP2": {"Reserve marker removal": "1.7", "Weather determination": "1.6"},
 "YK": {"Bridging": "1.14 1.13 2.2@Israeli 2.4@Israeli 2.5@Israeli", "SAM Suppression allocation": "1.12 1.10", "Exploitation Reserve release check": "3.4", "Tank Recovery": "2.3", "Cease-fire check": "1.15", "Tank Step Replacement": "3.7"},
}
# RUN-UP turns in Iron Curtain are peacetime moves with their own rules
RUNUP = {"Tension Level change": "6.1 6.0f 6.3", "Movement": "6.0 5.2 5.1 3.1f 3.1g 3.1h", "Reinforcements": "6.2 5.3"}
# headings for families the books number without a parent rule
NAMES = {"AF2:5.4": "Trucks and shipping", "AFB:1.3": "Terrain", "CRU:1.0": "Notes", "DOD:1.3": "Terrain", "FJ:1.1": "Terrain and map", "FJ:1.9": "Air Barrages", "FJ:2.1": "Special German turns", "FJ:2.5": "Paradrops", "FJ:3.1": "Special Dutch turns",
 "FJ:3.5": "Carrying Capacity", "CRU:1.4": "Units", "GAZ:1.4": "Units", "CRU:1.10": "Artillery and Barrage", "GAZ:1.10": "Artillery and Barrage", "GAZ:1.8": "Supply", "GAZ:1.0": "Escarpments", "HOC:1.2": "Leg and Mech Movement", "HOC:1.3": "Terrain and ZOCs",
 "HOC:1.6": "Supply", "HOC:1.10": "Airmobile Movement", "HOC:2.3": "Force Zvika", "IC:1.2": "Changes to the series rules", "IC:2.1": "Units", "IC:2.2": "Air units", "IC:5.1": "Stacking", "IC:5.3": "Reinforcements", "IC:6.2": "Run Up reserves and reinforcements",
 "IC:7.3": "Air War", "IC:7.5": "Nukes and chemicals", "IC:7.6": "Air drops and amphibious landings", "DOD:1.6": "Units", "INS:1.6": "Units", "INS:1.8": "Supply and ammunition", "INS:1.15": "Bridging", "K44:1.4": "Supply", "K44:1.6": "Barrage", "K44:2.2": "Soviet HQs",
 "K44:2.4": "Soviet Armies", "K44:2.5": "Soviet attack limits", "K44:3.1": "Finnish units", "K44:3.2": "Finnish reinforcements", "K44:3.3": "Finnish Defensive Lines", "NA:1.1": "Units", "NA:1.3": "Map", "NA:2.4": "Initiative", "OPM:1.1": "ECMs", "OPM:1.2": "HQs",
 "OPM:1.3": "HQ Replenishment", "OPM:1.5": "Attack Supply", "OPM:1.7": "Artillery and Barrage", "OPM:3.2": "Gas", "PB:1.3": "Terrain", "ROM:1.1": "HQs", "ROM:1.2": "Depleted HQs", "ROM:1.8": "Tanks", "ROM:1.9": "Combat shifts", "ROM:2.2": "Division breakdown",
 "ROS:1.2": "Units and stacking", "ROS:1.3": "Terrain and overruns", "SP2:1.5": "Terrain", "SP2:1.6": "Weather", "YK:1.4": "Units", "YK:1.6": "Supply", "YK:1.8": "Artillery and Barrage", "YK:1.13": "The Suez Canal", "ROM:1.6": "Airplanes", "AFB:1.6": "Exploit-Capable Units", "AFB:1.8": "Supply",
 "S:2": "Zones of Control", "S:3": "Movement", "S:4": "Stacking", "S:5": "Reinforcements", "S:6": "Overruns", "S:7": "Combat", "S:8": "Step Losses", "S:9": "Retreats", "S:10": "Advance After Combat", "S:11": "Exploitation", "S:12": "Supply", "S:13": "Hex Control", "S:1": "Sequence of Play"}

# easy-to-forget series rules, shown with the phases of the same topic
WATCH = {
 "M": ["Several EZOCs on one hex still cost only +2 MP. [2.1g]", "A unit with any MA can always move one hex, but not into prohibitive terrain and not as an overrun. [3.1e]",
       "Roads never make an overrun cheaper: use the target hex's own cost, ignoring the EZOC. [6.0c, 6.1d]", "Units must start the phase stacked together to overrun together, and an overrun ends their movement. [6.0, 6.2a]"],
 "R": ["Entry can't be delayed. If the entry hexes are blocked, come in within 10 hexes along the map edge, or within 5 if the entry hex is on the map. [5.0, 5.0c]"],
 "C": ["Column shifts on very high odds start from the table's last column, not from the true odds. [7.4]", "Units with only a Barrage Strength, Supply Range or defense can't join an attack. [7.2e]",
       "Units that retreat into a hex still to be attacked don't help defend it, but they share its bad results. [7.2d]", "Retreating into an EZOC costs the stack one step per hex, and friendly units there don't cancel it. [9.0d]",
       "The advance uses the full printed retreat number, even if the defender paid some of it in steps. [10.0]"],
 "X": ["A unit that starts the phase in an EZOC can't move at all, not even one hex. [11.0b, 3.1e]", "One stack can overrun in Movement, attack in Combat and overrun again here. [6.1b]"],
 "S": ["Supply status sticks until the owner's next Supply Phase, whatever happens on the map. [12.1b]", "Friendly units cancel EZOCs in their hex for supply only. [2.1h]"]}

# optional rules: option id -> label and the rules it switches on
OPTIONS = {
 "NA:4.1": ("Recon Screens", "4.1"), "NA:4.2": ("Air Strikes", "4.2"), "NA:4.3": ("Full Activations", "4.3"), "NA:4.4": ("Reaction Activations", "4.4"), "NA:4.5": ("Admin Activations", "4.5"),
 "OPM:4.1": ("Units tied to their own HQ", "4.1a 4.1b 4.1c"), "OPM:4.2": ("Field guns defend with Barrage Strength", "4.2a"), "OPM:4.3": ("British forward set-up", "4.3a"),
 "PB:1.15a": ("German Auftragstaktik", "1.15a"), "PB:1.15b": ("Command Coordination", "1.15b"), "PB:1.15c": ("Soviet Early Start", "1.15c"), "PB:1.15d": ("Better Soviet Command", "1.15d"),
 "PB:1.15e": ("Better German response", "1.15e"), "PB:1.15f": ("Slower Soviet response", "1.15f"), "ROM:4.0a": ("HQs supply any unit's attacks", "4.0a"), "ROM:4.0b": ("Ersatz Corps", "4.0b"),
 "GAZ:4.0": ("Desert Navigation", "4.0 4.0a 4.0b 4.0c 4.0d 4.0e"), "DOD:2.2": ("Free DZ Placement", "2.2 2.2a 2.2b"), "SP2:2.3": ("The 62nd Army", "2.3"), "YK:3.8": ("Schnell", "3.8"),
 "YK:4.1a": ("Historical Egyptian Placement", "4.1a"), "YK:4.1b": ("Exploitation Forces On-Line First", "4.1b"), "IC:9.1": ("Historical POMCUS", "9.1"), "AF2:6.3": ("Trento Truck Option", "6.3"),
 "AF2:7.1b": ("O'Connor: Early Game Safety Net", "7.1b"), "AF2:7.1c": ("O'Connor: Fair Playing Field", "7.1c"), "BAS:5.4a": ("2 Panzer Division Lends a Hand", "5.4a"), "BAS:5.4b": ("Troops from Field Dressing Stations", "5.4b"),
 "BAS:5.4c": ("Late Arrivals", "5.4c"), "BAS:5.4d": ("S-4s do business like always", "5.4d"), "BAS:5.4e": ("Free Deployment", "5.4e"), "BAS:5.4f": ("Ja, Wir haben deine Nutz hier!", "5.4f")}

def options(d):
    """One switch per optional rule, instead of one for the heading above them all."""
    by = {c["id"]: c for c in d["chunks"]}; d["opts"] = []
    for c in d["chunks"]:
        if c["layer"] == "mopt": c["layer"] = "notes" if c["mod"] == ["IC"] else "mod"
    for i, (label, refs) in OPTIONS.items():
        g = i.split(":")[0]
        for r in refs.split(): by[g + ":" + r].update(layer="mopt", opt=i)
        d["opts"].append({"id": i, "mod": g, "ref": by[g + ":" + refs.split()[0]]["ref"], "label": label})

def attach(sop, chunks):
    by = {}
    for c in chunks:
        if c["layer"] in ("core", "mod", "mopt") and (c.get("body") or "").strip() and not (c["title"] == "Sequence of Play" and c["layer"] != "core"):
            by.setdefault("S" if c["layer"] == "core" else c["mod"][0], []).append((c["ref"].split(" ")[-1], c))
    bad = []
    def find(g, spec, side):
        out = []
        for w in spec.split():
            w, _, only = w.partition("@")
            if only and only != side: continue
            w, _, word = w.partition("#")
            if w[0] == "=": hit = [c for r, c in by[g] if r == w[1:]]
            elif w[-1] == ".": hit = [c for r, c in by[g] if r.startswith(w)]
            else: hit = [c for r, c in by[g] if re.fullmatch(re.escape(w) + "[a-z]?", r)]
            if word: hit = [c for c in hit if word in c["title"].lower() and (word != "step" or "loss" in c["title"].lower())]
            if not hit: bad.append(g + ":" + w)
            out += [c["id"] for c in hit]
        return out
    for g, s in sop.items():
        for b in s["blocks"]:
            for p in b["ph"]:
                n, side = p["n"], p.get("by") if p.get("by") not in (None, "Both") else b.get("side")
                t = next((v for r, v in TOPIC if re.search(r, n)), "") + "".join(v for r, v in ALSO if re.search(r, n))
                own, ser = [], []
                if g == "IC" and "Run Up" in b["name"]: own = find(g, RUNUP.get(n, "8.1" if n == "Turn marker advance" else ""), side)
                elif g != "SERIES":
                    own = find(g, PHASE.get(g, {}).get(n, ""), side)
                    for k in t: own += find(g, GAME[g].get(k, ""), side)
                for k in t: ser += find("S", SERIES.get(k, ""), side)
                p["t"] = t
                p["rules"] = list(dict.fromkeys(own + ser))
    if bad: raise SystemExit("phase_rules.py names rules that do not exist: " + ", ".join(sorted(set(bad))))
