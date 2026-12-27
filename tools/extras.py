"""Hand repairs, short summaries of rules the extraction missed, the Bastogne player aid and the Stalingrad Pocket II tables. Read by fixups.py."""
# (game, rule number, title, summary). Shown with a note that it is a summary, not the printed text.
EXTRA = [
 ("ARD", "4.2", "2nd Panzer Rubber Boats", "On Turns 1 and 2, 2nd Panzer Division infantry with a Mechanized MA can cross the Our away from a bridge. They must start the phase adjacent to the river and pay all their MP to cross."),
 ("DOD", "2.4a", "Naval units do not move", "Naval units stay where they are placed. They may not move."),
 ("DOD", "2.4d", "Naval spotting", "Any activated Allied unit can spot for naval barrages."),
 ("DOD", "2.8", "Barrage Breakthrough", "If barrages empty a hex, adjacent units may 'attack' it in the Combat Phase without a roll and advance into it, up to three units."),
 ("HOC", "4.0b", "Set up and first move", "The Syrian player sets up second and moves first."),
 ("OPM", "1.1d", "ECM limits", "ECMs cannot be used on artillery or tanks."),
 ("OPM", "1.7d", "Artillery out of supply", "Out of Supply artillery cannot barrage."),
 ("OPM", "1.7e", "Artillery defense", "Artillery units have a Defense Strength of 1."),
 ("OPM", "1.8b", "Replacements and supply", "Out of Supply units cannot take Replacements."),
 ("OPM", "5.0a", "Turn order", "The German player turn is first."),
 ("OPM", "5.0b", "Set up order", "The Allied player sets up first."),
 ("ROM", "1.2b", "Depleted HQs out of supply", "An Out of Supply HQ cannot be replenished."),
 ("ROM", "5.0a", "Turn order", "The German player turn is first."),
 ("ROM", "5.0b", "Set up order", "The Allied player sets up first."),
 ("YK", "4.0a", "Set up order", "The Israeli player sets up first."),
]

_AFB_HW = "Starting on Turn 6, the German player rolls one die to determine if the Hitler Withdrawal occurs."
OVERRIDE = {
 # (chunk, (text or regex to replace, replacement))
 "cut": [
  ("GAZ:1.0d", (r"\n\s*Pre-Turn\n.*$", "")),
  ("K44:1.1", (r"\n\s*Sequence of Play\n.*$", "")),
  ("SP2:1.2", (r"\n\s*Soviet Movement and Reserve.*$", "")),
  ("YK:1.1", (r"\n\s*❑ Egyptian Pre-Game.*$", "")),
  ("GAZ:4.0e", (r"\n1\)\s*The Fall of Bir.*$", "")),
  ("CRU:2.0a", (r"The Rommel Leader counter does not.*$", "")),
  ("CRU:1.13", (r"^\s*Entrenchments.*?(?=Because the)", "")),
  ("AFB:1.8a", (r"• Each Air Strike rolls for the target hex independently.*$", "")),
  ("AFB:2.1", (r"^.*?(?=Starting on Turn 6)", "")),
 ],
 "title": {"CRU:1.13": "The Entrenchments: Bardia and Tobruk"},
 "split": [("YK:3.2", "The GHQ reserve represents", "YK:3.3", "The GHQ Reserve")],
 "merge": [("CRU:2.0c~2", "CRU:2.0c")],
 "set": {
  "BAS:1.2": ("Scale", "Each turn is one day. Each hex is approximately 400 meters. Ground units represent platoons and companies with battalions for some artillery units."),
  "BAS:1.3": ("Multiple Terrain Types", """Some hexes have more than one terrain type within them. In those cases, use only one. Terrain effects are not cumulative except that the Run terrain type is in addition to the main type of terrain of the hex.

For movement, use the type with the highest MP cost, and remember that roads, trails, and railroads negate other terrain features for units using them. For combat, use the type which most benefits the defender."""),
  "BAS:1.4": ("Runs", "Runs are a hex terrain feature that add one to the Movement Point cost of their hex. Roads, trails, and railroads negate runs in the same way as they negate streams. Runs have no effect on combat. Ignore runs in village hexes."),
  "CRU:1.2": ("Stacking", "Up to 3 units (not steps) can stack in a hex. Nationality differences within a side do not matter."),
  "CRU:2.0": ("Victory", "This Victory Point system is used in every scenario. If the scenario is slanted toward one side or another (because of earlier events outside the player’s control), a handicap VP award will be made to even it out. Award the handicap as free VPs to the side listed."),
  "CRU:3.0": ("Rommel", "The Rommel Leader counter does not count for stacking, has no combat value, cannot be taken as a step loss (he never dies), he is never DG, and never Out of Supply. Rommel affects all Axis units in the same manner—Italian or German."),
  "ROM:1.5": ("Stacking", """Each unit has a Stacking Point value according to its size. Stacking Point values never change because of losses or other issues.
• Division: 3 Stacking Points
• American Infantry Brigade: 1.5 Stacking Points
• All other Combat units or HQs: 1 Stacking Point
• Game markers: 0 Stacking Points

The Stacking Limit is 4 Stacking Points per hex. Enforce the Stacking Limit at the end of the Movement, Combat and Exploitation Phases and at the moment of an overrun. Eliminate the owning player's choice of excess found at those times. Temporary overstacking is allowed at other times.

MULTIPLE TERRAIN TYPES IN A HEX
If a hex has more than one terrain-type, all are cumulative for defense. For movement (except when moving along a road) pick the single terrain type with the highest MP cost."""),
  "BAS:1.8": ("Disorganized Units (DG)", "Units can become DG because of barrage fires or when they overstack as a result of a retreat. They attack, barrage, defend and move at 1/2 strength. DG units lose any Exploit Capability or ZOC they might have had. DG units cannot Road March. Otherwise, they behave normally."),
  "AFB:1.7": ("Disorganized Units (DG)", """Units can become DG because of Air Strikes or as a result of an overstack at the end of a retreat. DG units suffer the following penalties:
• Their attack, defense and movement ratings are halved.
• They lose Exploit Capability.
• They have no ZOC.

DG markers are removed from friendly stacks during a player’s DG Removal Phase."""),
  "AFB:1.9": ("Air Strikes", "Each player may be allowed to roll one or two dice, the number rolled determines the total number of Air Strikes he is allowed in his coming turn. Each Air Strike can only be used once and in one location (given the ability in 1.9b). Air Strikes have an Air Strike Rating on their counter. An Air Strike can only be used once in a Game Turn; the Germans can use them in either their Movement and Exploitation Phases; the Soviets can only do so in their Movement Phase. Unused Air Strikes cannot be saved from turn to turn. A given target hex can be hit by any number of Air Strikes (see also 1.9b), but all must be identified before resolving the first of them against it. A given hex can be hit by Air Strikes no more than once per phase."),
  "AFB:1.9a": ("Procedure", """Resolve Air Strikes as follows:
• Roll one die for each Air Strike vs. each target hex. Modify this roll for terrain. If the modified roll is less than or equal to the Air Strike’s Rating, all units in the target hex are DG. Additional DGs have no greater effect on a target but could generate Step Losses if there are additional Kill Rolls.
• Each Air Strike rolls for the target hex independently. Do not add their ratings together.
• If a roll successfully creates a DG (or would have if the hex has already obtained a DG result), roll one die as a Kill Roll against each unit in the hex. On a 5 or 6, take one step loss against that unit. There is no effect on a roll of 1-4. Roll for each unit in the hex separately for every successful DG result made in a given Air Strike."""),
  "AFB:1.10": ("Garrison Units", """Each player can create one or more Garrison units (up to the limit in the counter mix’s 10 Garrison units per side) in his Movement Phase. To do so, merely eliminate one step of any non-Garrison unit in the desired hex and place a 2-step 0-2-0 Garrison unit in that hex in exchange. A given unit can produce more than one Garrison unit at once, at the cost of one step for each. If a unit gives up its last step in this process, place it in the player’s Rebuild Cup. Note a unit can eliminate a step and produce a Garrison unit anywhere in its movement and can continue to move after doing so.

The unit providing a step to create a Garrison unit in its hex can move before or after doing so normally and the Garrison unit created also applies any DG or OOS marking of the parent unit.

Garrison units can be created in EZOCs and in hexes that cannot currently Trace Supply.

Garrison units cannot move or attack. If attacked they defend and are allowed to Retreat normally, but cannot be rebuilt using Repls. Destroyed Garrison units are again available to the player for detachment.

These units are designed to allow the player to detach strength from his combat units to hold VP or other key hexes without having to leave real combat units (which can take on Repls to go back to full strength) to do this work."""),
  "NA:3.3": ("Supply Units", """Supply Units represent the accumulations of physical supplies as well operational planning. They are used to conduct Activations, step in to allow Supply Trace (3.2) and create Forts (3.7) & Minefields (3.8).

The Turn Record Track list the number of Supply Units arriving as Reinforcements each turn under the heading Supply.

Supply Units only move during an Activation by tracing to an Expended Supply Unit (including itself) or during an Admin Movement Phase. Exception: If stacked with Rommel, Supply Units can move in an Exploitation Phase.

Supply Units do not count for stacking, have no Combat Strength and cannot be attacked. Supply Units retreat with their stacks normally. Supply Units are unaffected by DGs or Step Loss results in any Air Strike or Barrage.

If an enemy Combat Unit enters a Supply Unit’s hex (meaning there is no friendly Combat Unit in the hex), Capture is not possible, instead roll one die for each Supply Unit:
• 1-3: Eliminate the Supply Unit.
• 4-6: Put the Supply Unit in any friendly Combat Unit’s hex which can Trace Supply. If this is not possible, eliminate it."""),
  "NA:3.4": ("Unit Rebuild", """Units which are destroyed (and can be rebuilt) are placed in a Rebuild Cup. There are three Rebuild Cups: The CW player has one, while the Axis player has one for his Italian units and another for German and Luftwaffe Units. Use any available cup or mug for this purpose.

The Turn Record Track gives the players Rebuild Points (divided exactly like the cups). Each Rebuild Point allows one random draw from the cup of the same type OR to recover TWO units to Full-strength from Reduced-strength. Up to 20 Rebuilt Points of each type can be saved for future use.

Place a drawn unit (at Full-strength) in any hex containing a friendly Supply Unit in Trace Supply.

Units wanting to recover to Full-strength must be in Trace Supply at that moment and that Trace Supply cannot involve an Oasis.

Do not mix the Tripoli Cup (2.3e) with any Rebuild Cup."""),
  "AFB:2.0": ("German Special Rules", "See 2.1 for the Hitler Withdrawal."),
 },
 "errata": """What MMP's SCS errata sheets change in the series rules, condensed. The rule text in this desk is v1.8, which already folds most of this in.

From v1.6:
• 11.0: the last sentence is deleted.
• 7.2d: clarified. A unit attacks once per Combat Phase and a hex is attacked once per Combat Phase.

From v1.7:
• Fog of War: a player may look at the top unit of an enemy stack only.
• 4.0a: the owner picks which excess units die. An overrun that would overstack is simply redone.
• 7.0: one combat is an attack on one hex.
• 8.0a and 8.0b: cross-references corrected.
• 11.0: exploitation movement is optional.
• Combat results are carried out from left to right.""",
}

BASTOGNE_AID = """Player aid by Einar Magerøy (v1.2, 2010), condensed. Where it differs from the rulebook, the rulebook wins.

US PLAYER TURN (skip on Turn 1)
• Reinforcements
• Road March
• US Barrage (air only)
• Movement
• Combat
• Exploitation

GERMAN PLAYER TURN
• Reinforcements (remove KG units as the Order of Arrival says)
• Road March (skip on Turn 1)
• Movement
• DG Removal (both sides)
• US Barrage (air and artillery)
• German Barrage
• Combat
• Exploitation (skip on Turn 1)

STACKING (1.6)
• Limit 2 steps. Destroy the excess at the end of the friendly Movement Phase.
• A stack overstacked by a retreat becomes DG, and all its units can still defend.

ZOC (SCS 2.0)
• Only units with a printed Attack Strength of 1 or more have one. Barrage and defense-only units do not.
• Friendly units do not negate EZOCs.

DG (1.8)
• Attack, barrage, defend and move at half. No exploit capability, no ZOC, no Road March.

REINFORCEMENTS
• US artillery ammo roll, US Air Strike roll (one die is the number of strikes).
• Team SNAFU roll after Turn 1, arriving at entry hex I. No roll if a German unit is in that hex.
• Relief Spearhead roll from Turn 8, arriving at entry hex G.

ROAD MARCH (1.12)
• On road, railroad or trail hexes only, never adjacent to an enemy unit, no stacking at the end.
• 3 Road March points per unit. One point moves any distance along one road type until the unit has to stop.
• Stop at a change of road type, or after passing one friendly unit or stack. No passing two in a row.

BARRAGE
• A friendly unit must be adjacent to the target to spot. One barrage per unit per turn.
• A hex can take several barrages, but name them all before rolling. Artillery in an EZOC must target an adjacent hex.
• Each unit rolls one die on its own, modified for terrain. At or under its barrage rating the hex is DG.
• Then one die per DG result: yellow artillery and air kill a step on 4-6, 88mm guns on 5-6, other artillery on 6.
• An Air Strike is a rating of 4 with unlimited range and no ammo cost. Yellow artillery spends ammo.

COMBAT AND EXPLOITATION
• Normal rounding for odds. First step lost is the strongest unit; everyone takes one before anyone takes two.
• Lose one step per EZOC hex retreated into. Retreat hexes can be traded for steps.
• Exploit-capable units may advance as far as the original retreat result, ignoring EZOCs.
• In Exploitation, DG units and units that start in an EZOC cannot move."""

def _x(s): return [c.strip() for c in s.split("|")]
_SRC = "Checked against the Stalingrad Pocket II player aid."
_R = [str(n) for n in range(2, 13)]
TABLES = {"SP2": [
 {"id": "crt", "kind": "crt", "name": "Combat Table", "src": _SRC, "rowLabel": "2 dice", "rows": _R,
  "cols": _x("1:3|1:2|1:1|2:1-3:1|4:1-5:1|6:1-7:1|8:1-9:1|10:1-11:1|12:1+"), "lo": [-3, -2, 1, 2, 4, 6, 8, 10, 12],
  "cells": [_x(r) for r in ["A2r1|A2r1|A2r1|A2|A2|A2|A2D1|A1D1|A1D1", "A2r1|A2|A2|A2|A2|NR|NR|D1|D1", "A2|A2|A2|A2|NR|D1|D1|D1|D1", "A2|A2|A1|NR|NR|D1|D1|D1|D2r1", "A2|A1|NR|NR|D1|D1|D2r1|D2r1|D3r2",
   "A1|NR|NR|NR|D1|D1|D2r2|D2r2|D3r3", "NR|NR|NR|D1|D1|D2r2|D2r2|D3r3|D3r4", "NR|NR|NR|D1|D2r2|D2r2|D3r3|D3r4|D4r4", "NR|NR|D1|D2r2|D2r2|D3r3|D3r4|D4r4|D4r5", "NR|D1|D1|D3r3|D3r3|D3r4|D4r4|D4r5|D5r5", "D1|D2r2|D2r2|D3r4|D3r4|D4r4|D4r5|D5r5|D6r5"]],
  "note": "A attacker, D defender, number = steps lost, r = hexes retreated, NR no result."},
 {"id": "barrage", "kind": "barrage", "name": "Barrage Table", "src": _SRC, "rowLabel": "2 dice", "rows": _R,
  "cols": _x("1|2-3|4-5|6-8|9-12|13-17|18-23|24+"), "lo": [1, 2, 4, 6, 9, 13, 18, 24],
  "cells": [_x(r) for r in ["-|-|-|-|-|-|-|-", "-|-|-|-|-|-|-|-", "-|-|-|-|-|-|-|-", "-|-|-|-|-|-|-|DG", "-|-|-|-|-|-|DG|DG", "-|-|-|-|-|DG|DG|DG", "-|-|-|-|DG|DG|DG|1", "-|-|-|DG|DG|1|1|1", "-|-|DG|DG|1|1|1|1", "-|DG|DG|1|1|1|1|2", "DG|1|1|1|1|1|2|2"]],
  "strength": "Artillery and Air Points", "shifts": [["Target is not Open or Minor Village (left 1)", 1], ["No friendly unit next to the target (left 2)", 2]], "note": "Total artillery and Air Points. Shift left 1 if the target is anything but Open or Minor Village, and left 2 if no friendly unit is adjacent to it. A number means the hex is DG and loses that many steps."},
 {"id": "weather", "kind": "ref", "name": "Weather Table", "src": _SRC, "rowLabel": "Turns", "rows": ["1-4", "5-8", "9-12", "13-16"], "cols": ["Clear", "Fog", "Light Snow", "Heavy Snow"],
  "cells": [["2-8", "9-10", "11", "12+"], ["2-7", "8-9", "10-11", "12+"], ["2-7", "8-9", "10", "11+"], ["2-6", "7-8", "9-10", "11+"]],
  "note": "Two dice, +1 if the weather is now Light Snow, +2 if Heavy Snow. Air Point roll modifiers, German / Soviet: Clear +1 / 0, Fog 0 / +1, Light Snow -3 / -2, Heavy Snow -4 / -3."},
 {"id": "tec", "kind": "ref", "name": "Terrain Effects Chart", "src": _SRC, "rowLabel": "Terrain", "cols": ["MP", "Combat"],
  "rows": ["Open", "Woods", "Hills", "Swamp", "Primary Road", "Secondary Road", "Railroad", "Major City", "Minor City", "Village", "Minor Village", "Volga River", "Major River", "Medium River", "Minor River", "Lake Hexside", "Bridge or Pontoon"],
  "cells": [["1", "none"], ["2", "D x2"], ["2", "D x2"], ["4", "D x3"], ["1/3", "none"], ["1/2", "none"], ["1", "none"], ["other", "D x4"], ["other", "D x3"], ["other", "D x2"], ["other", "shift left 1"], ["P", "P (at a bridge A x1/4)"], ["P", "P (at a bridge A x1/3)"], ["+5", "A x1/3 (at a bridge x1/2)"], ["+2", "A x1/2 (at a bridge x1)"], ["P", "P"], ["negates river", "see the river"]],
  "note": "P = prohibited. other = cost of the other terrain in the hex. A x and D x multiply attack or defense strength."},
]}

from tables import G
_KEY = "A attacker, D defender, number = steps lost, r = hexes retreated, - = no effect."
# game: (name, source, extra note, options)
_CRT = {
 "AFB": ("rulebook page 8", ""),
 "AF2": ("rulebook page 16", "Shift one column for Rommel, each artillery unit, each Air Point, and one for Divisional Integrity and/or Combined Arms. The defender gets at most one shift and the attacker three; the net shift is never more than three."),
 "ARD": ("Ardennes II Tables page 1", "The defender must pick Hold or Retreat before you work out the odds. Retreat means 5 hexes, no roll, and the attacker may advance. Hold is mandatory if he is DG, under an enemy Barrage marker, in a City, or has Leg MA units."),
 "BAS": ("back of the Bastogne rulebook", ""),
 "DOD": ("rulebook page 52", ""),
 "FJ": ("rulebook page 16", "Overruns made only by Assault Units add 2 to the roll, which is where 13 and 14 come from. Ignore retreats for units in City hexes."),
 "HOC": ("rulebook page 16", ""),
 "INS": ("rulebook page 20", "The small d number is the Alternate Result, used in Cities: the defender loses only those steps, and you ignore his D and r results."),
 "K44": ("rulebook page 8", "Results in [brackets] cost a Finnish attacker one step less. Finns defending in a Defensive Line hex may cut a retreat by one. Soviet attacks below 2:1, before rounding, have no effect. In a Prepared Offensive that limit is lifted and Soviet attacks shift one column right."),
 "NA": ("rulebook page 28", ""),
 "OPM": ("rulebook page 24", "Halve a retreat that starts in a trench hex, rounding down. The book's note 1 is wrong: below 1:2 use the series rule (errata 7)."),
 "PB": ("rulebook page 12", "The 12 row is corrected: the book has the 1:2 and 1:1 results swapped (errata 1)."),
 "ROM": ("rulebook page 16", "Halve the retreat, rounding down, if the defender is in a Trench hex."),
 "ROS": ("rulebook page 8", ""),
 "YK": ("back of the Yom Kippur rulebook", "* means a Sagger loss may be required on Turns 1 to 3. See 3.6."),
}
def _lo(c):
    a, z = c.split("-")[0].rstrip("+").split(":"); return int(a) if z == "1" else -int(z)
def _crt(key, name, src, note, floor=False, **k):
    cols, body = G[key]; rows = [l.split(" ", 1) for l in body.split("\n")]; cs = cols.split("|"); lo = [_lo(c) for c in cs]
    if floor: lo[0] = -99; cs[0] += " or less"
    return dict({"id": key.lower(), "kind": "crt", "name": name, "src": "From the " + src + ".", "rowLabel": "2 dice", "rows": [r[0] for r in rows], "cols": cs, "lo": lo,
      "cells": [[c.replace("\u2721", "*") for c in r[1].split("|")] for r in rows], "note": (note + " " if note else "") + _KEY}, **k)
for _g, (_s, _n) in _CRT.items(): TABLES[_g] = [_crt(_g, "Combat Results Table", _s, _n, _g == "K44")]
TABLES["IC"] = [
 {"id": "ic62", "kind": "crt", "name": "1962-1989 Combat Results Table", "src": "From Iron Curtain Tables page 1.", "rowLabel": "Odds", "byRow": 1,
  "rows": ["4:1 or more", "3:1", "2:1", "1:1", "Shift only", "1:2", "1:3", "1:4 or less"], "lo": [4, 3, 2, 1, None, -2, -3, -99],
  "cols": ["Attacker loss", "Defender loss", "No retreat", "1 hex", "2 hexes", "3 hexes"],
  "cells": [_x(r) for r in ["(1-3)|4-6|-|-|1|2-6", "1|4-6|-|-|1-2|3-6", "1-2|4-6|1|2|3-4|5-6", "1-3|5-6|1|2-3|4-5|6", "1-4|5-6|1-2|3-4|5|6", "1-4|6|1-3|4-5|6|-", "1-4|6|1-4|5-6|-|-", "1-4|6|1-5|6|-|-"]],
  "note": "One die for each roll. Shift one row down if Defender Terrain applies, once only. (1-3): on a 1, roll again; a second roll of 1-3 is a loss. No retreat roll if No Retreat Terrain applies."},
 _crt("IC45", "1945 Combat Results Table", "Iron Curtain Tables page 1", "Shift one column left if the defender has Terrain. r is always 3 hexes, ignored in No Retreat terrain. Use one roll modifier: +2 if the defender is Out of Supply and no attacking stack is, +1 if only some are, 0 if all are; -2 if the defender is in supply and any attacking stack is not.", era="194")]
TABLES["K44"].append({"id": "barrage", "kind": "barrage", "name": "Barrage Table", "src": "From the rulebook page 8.", "rowLabel": "2 dice", "strength": "Barrage Strength", "shifts": [],
  "rows": ["4 or less"] + _R[3:], "cols": _x("1-4|5-7|8-11|12-15|16+|Massive"), "lo": [1, 5, 8, 12, 16, None],
  "cells": [_x(r) for r in ["-|-|-|-|-|DG", "-|-|-|-|DG|DG", "-|-|-|DG|DG|DG", "-|-|DG|DG|DG|DG", "-|DG|DG|DG|DG|1", "-|DG|DG|DG|1|1", "DG|DG|DG|1|1|1", "DG|DG|1|1|1|2", "DG|1|1|2|2|2"]],
  "note": "Take 1 off the roll if the target is Finns in the VT or VKT Defensive Line. No other terrain effects."})
TABLES["OPM"].append({"id": "barrage", "kind": "barrage", "name": "Barrage Table", "src": "From the rulebook page 24.", "rowLabel": "1 die", "dice": 1, "strength": "Barrage Strength", "shifts": [["No spotter next to the target (left 1)", 1]],
  "rows": ["1", "2", "3", "4", "5", "6"], "cols": _x("<1|1-6|7-12|13-18|19-24|25+"), "lo": [0, 1, 7, 13, 19, 25],
  "cells": [_x(r) for r in ["-|-|-|-|-|DG", "-|-|-|-|DG|DG", "-|-|-|DG|DG|DG", "-|-|DG|DG|DG|DG", "-|DG|DG|DG|DG|1", "DG|DG|DG|DG|1|1"]],
  "note": "The <1 column is only reached by the spotter shift. Terrain does not matter here, only spotting (errata 8)."})

# pictures of the chart pages: (file, title, errata note). Made by build_charts.py
CHARTS = {
 "AFB": [("afb-8", "Terrain Effects, Combat Table, Air Strikes", "")],
 "AF2": [("af2-16", "Terrain Effects Chart and Combat Results Table", "Errata: terrain note (a) gives Ax1/3 for a River. The up and down entries are for Escarpments.")],
 "ARD": [("ard-1", "Combat Results Table", ""), ("ard-2", "Air Supply, DG, Barrage and Half Reconciliation", "")],
 "BAS": [("bas-16", "All tables: combat, terrain, artillery, ammo, SNAFU, VPs", "")],
 "DOD": [("dod-52", "Combat, terrain, barrage, Command Points, air drop", "Errata: in the Command Point Chart's bottom line, read 'day' as 'turn'."), ("dod-tec", "Terrain Effects Chart with map art", "")],
 "FJ": [("fj-1", "Terrain Effects, Sequence of Play, Air Support tables", ""), ("fj-2", "Combat, air landing, barrage, AA and paradrop tables", "")],
 "HOC": [("hoc-16", "Combat Table, Terrain Effects, 3rd Armored Division", "Errata: ignore the Overrun column and use the normal SCS limit.")],
 "IC": [("ic-1", "Combat Results Tables", ""), ("ic-2", "Terrain on movement, nuclear and chemical tables", ""), ("ic-50", "1945 combat and terrain", ""), ("ic-51", "1962-1989 combat and terrain", "")],
 "INS": [("ins-20", "Combat, terrain, artillery and kill rolls", "Errata: in the definition of P terrain, see note (a), not (b)."), ("ins-tec", "Terrain Effects Chart with map art", ""), ("ins-pa4", "Air Drop and Glider Points", ""), ("ins-pa2", "German set up and Order of Arrival", ""), ("ins-pa1", "German Order of Arrival, continued", ""), ("ins-pa3", "Allied Organizational Chart", "")],
 "K44": [("k44-8", "Combat, barrage, Air Points, reinforcements, Boss Points", "")],
 "NA": [("na-28", "Terrain Effects Chart and Combat Table", "Errata: the chart leaves out River. Rivers are prohibited to movement, and Ax1/3 if you attack along a Track.")],
 "OPM": [("opm-24", "Combat and Barrage Tables", "Errata: below 1:2 use series rule 7.4, not note 1."), ("opm-23", "Terrain Effects Chart", "")],
 "PB": [("pb-12", "Combat, terrain, artillery and kill rolls", "Errata: on a 12, read D1r1 at 1:2 and D1r2 at 1:1.")],
 "ROM": [("rom-16", "Combat, terrain, interception, bridge bombing", "Errata: the top Interception row is 3 or less, not 2 or less.")],
 "ROS": [("ros-8", "Terrain Effects, Combat Table, artillery", "")],
 "SP2": [("sp2-1", "Combat, barrage and weather tables, Sequence of Play", ""), ("sp2-2", "Terrain Effects Chart", "")],
 "YK": [("yk-16", "Combat Results Table and Terrain Effects Chart", "")],
}

# barrages that roll one die against the firer's rating, then a second die to kill a step.
# types: (firer, kill on this or more, who picks the unit, is it an Air Strike); terr: (target hex, barrage modifier, Air Strike modifier, Kill Roll modifier)
def _rt(src, note, types, terr, **k): return dict(k, src=src, note=note, types=[list(t) for t in types], terr=[list(t) for t in terr])
_T, _F = "the owner", "the firer"
RATING = {
 "AFB": _rt("AFB:1.9a", "Air Strikes only. Roll the Kill Roll for each unit in the hex.", [("Air Strike", 5, _T, 1)], [("Other terrain", 0, 0, 0), ("City", 1, 1, 0), ("Heavy Woods", 1, 1, 0)], per="each unit in the hex"),
 "BAS": _rt("BAS:1.11a", "Name every barrage on a hex before you roll any.", [("Other artillery", 6, _T, 0), ("Yellow artillery", 4, _T, 0), ("Air Strike", 4, _T, 1), ("88mm guns", 5, _F, 0)], [("Other terrain", 0, 0, 0), ("Village", 1, 1, 0), ("Woods", -1, -1, 0)]),
 "DOD": _rt("DOD:1.10a", "An unmodified 1 is always a DG and an unmodified 6 always misses. Strongpoints take losses first and are never DG.", [("Other artillery", 6, _T, 0), ("Yellow artillery", 4, _T, 0), ("Air Strike", 4, _T, 1), ("88mm guns or Strongpoint", 5, _F, 0)],
   [("Other terrain", 0, 0, 0), ("Beach", -1, -1, 0), ("Heavy Bocage", 1, 1, -1), ("Woods", -1, 1, 0), ("Village", 1, 1, -1), ("City", 2, 2, -2)], one=1, six=1, single=1, over=1, overDG=1, na="Only one unit, and it has a Movement Allowance (Kill Roll -1)"),
 "FJ": _rt("FJ:1.7a", "Roll separately for each unit in the hex. A Ju-87b also hits every adjacent hex at rating 2, with no Kill Roll there.", [("Barrage or Air Barrage", 5, _T, 0)], [("Other terrain", 0, 0, 0), ("Woods", 1, 1, 0), ("Marsh", 1, 1, 0), ("Village", 1, 1, 0), ("City", 2, 2, 0), ("Full-Hex Bridge", -2, -2, 0)], unit=1),
 "INS": _rt("INS:1.10a", "A raw 1 is always a DG. Nothing modifies the Kill Roll.", [("Other artillery", 6, _T, 0), ("Yellow artillery", 4, _T, 0), ("Air Strike", 4, _T, 1), ("75mm or 88mm guns", 5, _F, 0)], [("Other terrain", 0, 0, 0), ("Woods", -1, 0, 0), ("Village or Fort", 1, 1, 0), ("City", 2, 2, 0)], one=1),
 "NA": _rt("NA:3.5a", "Artillery and Air Strikes work the same way.", [("Artillery or Air Strike", 5, _F, 0)], [("No Fort", 0, 0, 0), ("Fort or Fort marker", 1, 1, 0)]),
 "PB": _rt("PB:1.10a", "A raw 1 is always a DG. A barrage can never kill the last step in a hex.", [("Other artillery", 6, _T, 0), ("Yellow artillery", 4, _T, 0), ("Air Strike", 4, _T, 1), ("88mm guns", 5, _F, 0)], [("Other terrain", 0, 0, 0), ("Woods", -1, 0, 0), ("Village", 1, 1, 0), ("City", 2, 2, -1)], one=1, single=1, over=1, na="Only one unit in the hex (Kill Roll -1)"),
 "ROS": _rt("ROS:1.6e", "No Kill Roll here: a modified roll at least 2 below the rating also flips a full-strength two-step unit. A barrage never kills a unit's last step.", [("Artillery", 0, _T, 0), ("Air Strike", 0, _F, 1)], [("Other terrain", 0, 0, 0), ("City", 1, 1, 0)], under=2),
}
