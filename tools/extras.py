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
  "ROM:1.5": ("Stacking", """• All other Combat units or HQs: 1 Stacking Point
• Game markers: 0 Stacking Points

The Stacking Limit is 4 Stacking Points per hex. Enforce the Stacking Limit at the end of the Movement, Combat and Exploitation Phases and at the moment of an overrun. Eliminate the owning player's choice of excess found at those times. Temporary overstacking is allowed at other times.

MULTIPLE TERRAIN TYPES IN A HEX
If a hex has more than one terrain-type, all are cumulative for defense. For movement (except when moving along a road) pick the single terrain type with the highest MP cost.

[The first line of the stacking list, the units worth more than 1 point, did not survive the text extraction. Check the printed book.]"""),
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
_SRC = "Transcribed in the SCS Opfor Desk from the Stalingrad Pocket II player aid. Not re-checked against the printed card."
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
  "note": "Total artillery and Air Points. Shift left 1 if the target is anything but Open or Minor Village, and left 2 if no friendly unit is adjacent to it. A number means the hex is DG and loses that many steps."},
 {"id": "weather", "kind": "ref", "name": "Weather Table", "src": _SRC, "rowLabel": "Turns", "rows": ["1-4", "5-8", "9-12", "13-16"], "cols": ["Clear", "Fog", "Light Snow", "Heavy Snow"],
  "cells": [["2-8", "9-10", "11", "12+"], ["2-7", "8-9", "10-11", "12+"], ["2-7", "8-9", "10", "11+"], ["2-6", "7-8", "9-10", "11+"]],
  "note": "Two dice, +1 if the weather is now Light Snow, +2 if Heavy Snow. Air Point roll modifiers, German / Soviet: Clear +1 / 0, Fog 0 / +1, Light Snow -3 / -2, Heavy Snow -4 / -3."},
 {"id": "tec", "kind": "ref", "name": "Terrain Effects Chart", "src": _SRC, "rowLabel": "Terrain", "cols": ["MP", "Combat"],
  "rows": ["Open", "Woods", "Hills", "Swamp", "Primary Road", "Secondary Road", "Railroad", "Major City", "Minor City", "Village", "Minor Village", "Volga River", "Major River", "Medium River", "Minor River", "Lake Hexside", "Bridge or Pontoon"],
  "cells": [["1", "none"], ["2", "D x2"], ["2", "D x2"], ["4", "D x3"], ["1/3", "none"], ["1/2", "none"], ["1", "none"], ["other", "D x4"], ["other", "D x3"], ["other", "D x2"], ["other", "shift left 1"], ["P", "P (at a bridge A x1/4)"], ["P", "P (at a bridge A x1/3)"], ["+5", "A x1/3 (at a bridge x1/2)"], ["+2", "A x1/2 (at a bridge x1)"], ["P", "P"], ["negates river", "see the river"]],
  "note": "P = prohibited. other = cost of the other terrain in the hex. A x and D x multiply attack or defense strength."},
]}
