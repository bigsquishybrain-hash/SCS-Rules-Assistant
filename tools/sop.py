"""Turn sequences for every SCS game, one entry per phase. Read by fixups.py.
p(name, steps, conditions): steps are (text, rule) pairs. "S 3.0" is a series rule, "1.11b" a rule of the game itself.
Conditions: t0/t1 first and last turn the phase exists, skip = turns without it, on = {switch: value} it needs, opt = only sometimes used."""
def p(name, steps=(), **c): return dict(n=name, do=[list(s) for s in steps], **c)
def b(name, phases, side=None, **c): return dict(name=name, side=side, ph=phases, **c)

# ---- series steps, reused wherever a game does not say otherwise
MOVE = [("Move units one at a time or as stacks, paying terrain costs.", "S 3.0"),
        ("Entering an EZOC costs +2 MP. EZOC to EZOC is allowed.", "S 2.1a"),
        ("Overrun: 2 MP, target hex must cost 2 MP or less without roads, and the stack cannot have started the phase in an EZOC.", "S 6.0"),
        ("Check stacking at the end of the phase.", "S 4.0a")]
REINF_IN = ("Place reinforcements at their entry hexes. They may overstack until the end of the phase.", "S 5.0")
COMBAT = [("Announce one attack at a time. Each unit attacks once, each hex is attacked once.", "S 7.2d"),
          ("Apply terrain and supply to each unit, total, then work out the odds with normal rounding (5:2 is 3:1).", "S 7.4"),
          ("Roll on the CRT. First step lost is the strongest unit; everyone takes one before anyone takes two.", "S 8.0a"),
          ("Retreat, losing one step per EZOC hex entered, or trade hexes for steps.", "S 9.2"),
          ("Advance after combat. Only exploit-capable units may go past the first hex.", "S 10.0")]
EXPL = [("Exploit-capable units move up to full MA and may overrun.", "S 11.0"),
        ("Units starting the phase in an EZOC cannot move.", "S 11.0b")]
SUP = [("Trace supply for each unit, free of enemy units and EZOCs (friendly units negate EZOCs for this only).", "S 12.1a"),
       ("Mark units that fail Out of Supply; remove the marker from units that now trace.", "S 12.0")]
def mv(*x): return list(x) + MOVE
def rmv(*x): return [REINF_IN] + list(x) + MOVE
def cb(*x): return list(x) + COMBAT
def ex(*x): return EXPL + list(x)
def su(*x): return SUP + list(x)
def ADV(*x): return p("Turn marker advance", list(x) + [("Advance the Turn marker, or end the game after the last turn.", "S 1.0")])

SOP = {}
SOP["SERIES"] = dict(ref="S 1.0", note="The generic series sequence. Each game bends it, so the game's own sequence always wins.", blocks=[
  b("First player turn", [p("Movement", rmv()), p("Combat", cb()), p("Exploitation", ex()), p("Supply", su())], "First player"),
  b("Second player turn", [p("Movement", rmv()), p("Combat", cb()), p("Exploitation", ex()), p("Supply", su())], "Second player"),
  b("Turn end", [ADV()])])

def afb(s, air_ex):
    o = "German" if s == "German" else "Soviet"
    return b(o + " player turn", [
      p("Reinforcements", [("Place reinforcements from the Order of Arrival.", "S 5.0"), ("Roll for Air Strikes as the Order of Arrival says.", "1.9"), ("Take Replacements.", "1.11")]
        + ([("Make the Hitler Withdrawal roll here and carry out its effects (errata).", "2.1")] if s == "German" else [])),
      p("Movement & Air Strikes", mv(("Resolve Air Strikes; name all strikes on a hex before rolling. A hex can be struck once per phase.", "1.9a"), ("Create Garrison units if wanted, one step each.", "1.10"))
        + ([] if air_ex else [("Remove unused Air Strikes. The Soviets cannot use them later.", "1.9")])),
      p("Combat", cb()),
      p("Exploitation & Air Strikes" if air_ex else "Exploitation", ex() + ([("Air Strikes may be used here too. Then remove any left over.", "1.9")] if air_ex else [("No Soviet Air Strikes in this phase.", "1.9")])),
      p("Supply", su(("Out of Supply units cannot attack, defend at half and lose their ZOC.", "1.8a"))),
      p(o + " DG removal", [("Remove DG markers from " + o + " stacks.", "1.7")])], o)
SOP["AFB"] = dict(ref="1.1", blocks=[afb("German", True), afb("Soviet", False), b("Turn end", [ADV()])])

def af2(ax):
    o = "Axis" if ax else "Commonwealth"
    return b(o + " player turn", [
      p("Initialization", [("Reset the Air Point marker from the map's chart.", "3.2"), ("Reset the Truck marker.", "5.4a")]
        + ([("Roll for available Coastal Shipping.", "5.4c")] if ax else [("Coastal Shipping equals the total capacity of your ports, Alexandria excluded.", "5.4d")])
        + [("Roll for each port you control to set its capacity this turn.", "1.9")]),
      p("Reinforcement", ([("Place new units in the Tripoli Box.", "4.1")] if ax else [("Determine new SPs from the Supply Chart.", "5.1"), ("Place new units in the Alexandria Box or Restriction Box.", "4.1")])
        + [("Remove units due to withdraw.", "4.3"), ("Roll on the Variable Reinforcement Table and apply it.", "4.1"), ("Spend Replacements.", "4.2a")]
        + ([("Roll two dice for Rommel if he is on the map: 4 or less, he is off sick and returns next turn.", "6.2e")] if ax else [("Roll two dice for O'Connor: 3 or less, he is captured and gone for good.", "7.1a")])),
      p("Movement", mv(("Move SPs with Trucks and Coastal Shipping.", "5.4a"))),
      p("Combat", cb(("Air Points shift odds one column each. The defender commits first.", "3.2b"))),
      p("Exploitation", ex()),
      p("Supply", [("Consolidate units.", "2.8"), ("Expend SPs to supply units.", "5.1a"), ("Mark units without supply Out of Supply.", "5.2"), ("Apply attrition step losses to Out of Supply units.", "5.2")])], o)
SOP["AF2"] = dict(ref="1.1", note="The Axis turn is always first. If the scenario starts with the Commonwealth, skip the Axis turn on that first turn. The player moving second sets up first.", blocks=[af2(True), af2(False), b("Turn end", [ADV()])])

HALF = ("Half Reconciliation: two or more Half markers in a hex become one Full. For a single one roll a die: 1-3 remove it, 4-6 make it Full.", "3.5")
BMR = lambda: p("Barrage marker removal", [("Remove your own Barrage markers.", "3.5")])
SOP["ARD"] = dict(ref="2.1", note="No normal ZOCs in this game: ZOC Bonds and adjacency costs replace them. The phasing player does everything in his own turn except the US Barrage in the German turn.", blocks=[
  b("Pre-turn", [p("Weather determination", [("From 23 December, the US player rolls one die each turn for Freeze.", "2.2")]),
    p("Air Strike availability", [("US player rolls on the Air Strike Table in the column for the weather. No German Air Strikes.", "2.2")]),
    p("Air Supply allocation", [("US player may turn Air Strikes into Air Supply markers.", "3.7")]),
    p("Reinforcement placement", [("Place reinforcements for the turn.", "2.2")]),
    p("Barrage & DG marker removal", [("Remove both sides' Barrage markers.", "2.2"), ("Remove DG markers only from stacks that are in supply, not overstacked, not in an active Traffic Jam and not breaking Divisional Integrity.", "3.4")])]),
  b("German player turn", [BMR(), p("Movement & Barrage", [("Move units, with Overruns. Only Mechanized MA units can Overrun.", "3.3"), ("Barrage with artillery that has not moved this phase.", "3.5"), HALF]),
    p("US Barrage", [("US artillery and Air Strikes barrage.", "3.5"), HALF], by="US"),
    p("Combat", [("Resolve attacks with the retreat-or-hold process.", "3.2")]),
    p("Exploitation", [("Exploit-capable units move and Overrun, unless DG or adjacent to an enemy at the start.", "3.3")], t0=2),
    p("German Supply", [("Trace supply: 5 hexes to a road that leads off a friendly edge.", "3.7"), ("Units still Out of Supply become DG.", "3.4")])], "German"),
  b("US player turn", [BMR(), p("Movement & Barrage", [("Move units, with Overruns.", "3.1"), ("Barrage with artillery that has not moved, and with Air Strikes.", "3.5"), HALF]),
    p("Combat", [("Resolve attacks with the retreat-or-hold process.", "3.2")]),
    p("Exploitation", [("Exploit-capable units move and Overrun, unless DG or adjacent to an enemy at the start.", "3.3")]),
    p("US Supply", [("Trace supply, or use an Air Supply marker.", "3.7"), ("Units still Out of Supply become DG.", "3.4")])], "US"),
  b("Turn end", [ADV()])])

RM = [("Three Road March Points per unit. Each one runs any distance along a single road type until the unit stops.", "1.12b"),
      ("Never next to an enemy unit, never DG, and no stacking at the end.", "1.12a")]
BAR = ("Name every barrage on a hex before rolling any. Each rolls alone, 1d6 against its rating, for DG, then a Kill Roll.", "1.11a")
SOP["BAS"] = dict(ref="1.1", note="No supply in this game, so there is no Supply Phase. Turn 1 has no US player turn, no German Road March and no German Exploitation.", blocks=[
  b("US player turn", [
    p("Reinforcements", [("Place units due from the Order of Arrival. They may overstack until the end of your next Movement Phase.", "1.6"), ("Roll 1d6 for Air Strikes if the Order of Arrival allows it.", "3.3"), ("Roll for Artillery Ammo if called for and add it to the track.", "1.11b"),
      ("Roll on the Team SNAFU Table, unless Entry Hex I holds a German unit.", "3.4"), ("Late in the game, roll for the Relief Spearhead as the Order of Arrival calls for it.", "3.5")]),
    p("Road March", RM),
    p("US Barrage (Air only)", [("Air Strikes only: rating 4, no spotter, no range limit, no ammo.", "3.3"), BAR]),
    p("Movement", mv(("Only exploit-capable units can overrun.", "1.7"))),
    p("Combat", cb(("Artillery cannot attack here and has no ZOC. DG units attack and defend at half.", "1.11c"))),
    p("Exploitation", ex(("DG units cannot exploit.", "1.8")))], "US", t0=2),
  b("German player turn", [
    p("Reinforcements", [("Place units due from the Order of Arrival.", "1.6"), ("Remove the formations the Order of Arrival withdraws and add their VPs.", "2.2")]),
    p("Road March", RM, t0=2),
    p("Movement", mv(("Only exploit-capable units can overrun.", "1.7"))),
    p("DG removal", [("Remove DG markers from all units, both sides.", "1.1")], by="Both"),
    p("US Barrage (Air & Artillery)", [("US artillery and any Air Strikes left. Artillery needs a friendly unit next to the target.", "1.10"), BAR, ("Each Yellow artillery barrage costs one Ammo Point.", "1.11b")], by="US"),
    p("German Barrage", [("Each artillery unit fires once per turn. 88s kill on 5-6, Yellow artillery on 4-6, the rest on 6.", "1.11a"), ("Each Yellow artillery barrage costs one Ammo Point. The Germans never get more.", "1.11b")]),
    p("Combat", cb()),
    p("Exploitation", ex(("DG units cannot exploit.", "1.8")), t0=2)], "German"),
  b("Turn end", [ADV()])])

def cru(o): return b(o + " player turn", [
    p("Movement", rmv(("At the start of your turn you may declare Emergency Reinforcements (1 VP a group). They arrive next turn.", "1.12a"), ("Change artillery modes before spending any MPs.", "1.10a")) + ([("Move Rommel.", "3.0a")] if o == "Axis" else [])),
    p("Barrage", [("Artillery within 4 hexes and Air Units barrage on the Barrage Table.", "1.10b"), ("Losses come from any unit in the stack. Survivors go DG.", "1.10f")]),
    p("Combat", cb(("Each Air Unit spent shifts the odds.", "1.11a"))),
    p("Supply", [("Supply comes before Exploitation here. Trace to a supplied HQ or a supply source.", "1.8"), ("Out of Supply: attack, defence and movement halved, no barrages.", "1.8g")]),
    p("Exploitation", ex(*([("Units stacked with Rommel can always use this phase.", "3.0d")] if o == "Axis" else []))),
    p("DG marker removal", [("Remove DG markers from your own units.", "1.9b")])], o)
SOP["CRU"] = dict(ref="1.0d", blocks=[b("Pre-turn", [p("Air Point determination", [("Each side rolls one die, modified for the turn, for Air Units.", "1.11")])]), cru("Allied"), cru("Axis"), b("Turn end", [ADV()])])

DGR = "Remove DG markers from all units, both sides, unless they are overstacked."
SOP["DOD"] = dict(ref="1.1", note="Turns 1 to 4 are June 6th and run differently. The steps change with the turn number, following the game's Play Sequence by Turn sheet. There is no German player turn on Turns 1 and 2.", blocks=[
  b("Joint Command", [p("Joint Command", [("Allies first, then Germans: spend all Command Points to activate formations. Unspent points are lost.", "1.14b")])], t0=5),
  b("Allied player turn", [
    p("Weather & Air Strikes", [("Roll one die for weather (-3 on Turns 17 to 22). It sets the dice for Air Strikes, rolled once for the US and once for the CW.", "1.12")], t0=4),
    p("Reinforcements", [("Place reinforcements. Naval units arrive on Turn 2.", "1.1"), ("Turn 4: place dispersed US airborne units that survived Turn 1.", "2.1b")], t0=2),
    p("Air Drops", [("Turn 1: roll dispersal for each US airborne and glider unit.", "2.1b"), ("Turns 5 and 7: roll for US stragglers.", "2.1f")], turns=[1, 4, 5, 7]),
    p("Preliminary Bombardment", [("Roll for the Air Strikes on each map, then use all naval units, against Strongpoints and immobile units only.", "2.3a")], turns=[1]),
    p("Landings", [("Land the units scheduled this turn. Waves 1 and 2 land at random within the beach.", "2.3b"), ("Turn 2: Pointe-du-Hoc roll.", "2.3f")]),
    p("German Barrage", [("Germans fire before the Allies move on these turns.", "1.10a")], t1=2, by="German"),
    p("Road March", [("Any distance along connected roads and trails, no stacking.", "1.13b")], t0=3),
    p("Movement", mv(("Turns 1 and 2: Allied units move one hex.", "2.3c"), ("Turns 1 to 4: airborne units stay within 5 hexes of their DZ. The Merderet restriction applies.", "2.1d"))),
    p("DG removal", [(DGR, "1.7")], t0=3, by="Both"),
    p("Allied Barrage", [("Artillery, naval units and Air Strikes. No more than two Air Strikes per hex.", "1.11")]),
    p("German Barrage", [("German artillery fires, spotted, one barrage per unit.", "1.10a")], t0=3, by="German"),
    p("Combat", cb(("Airborne units do not fight on Turns 1 and 2.", "2.1d"))),
    p("Exploitation", ex(), t0=3),
    p("Supply", su(("Out of Supply units cannot attack, overrun or barrage.", "1.8")), t0=3)], "Allied"),
  b("German player turn", [
    p("Reinforcements", [("Place reinforcements, or shift their Entry Area by delaying them.", "3.2")]),
    p("Road March", [("Any distance along connected roads and trails. On Turn 3, not on Map A.", "1.13d")]),
    p("Movement", mv()), p("Combat", cb()), p("Exploitation", ex()), p("Supply", su(("Out of Supply units cannot attack, overrun or barrage.", "1.8")))], "German", t0=3),
  b("Turn end", [ADV()])])

AA = ("The other side resolves AA fire on everything placed, before it takes effect.", "1.8")
SOP["FJ"] = dict(ref="1.0", note="No Supply Phase for either side on Turns 1 and 2. The Dutch player turn is skipped on Turn 15. This sequence was missing from the first extraction and was restored from MMP's posted rulebook.", blocks=[
  b("German player turn", [
    p("Unit Reorganization", [("Student may bring one Ad Hoc parachute company into play.", "1.10e")]),
    p("Air Activities", [("Roll for Air Barrages on the German Air Support Table and place them all.", "1.9a"), AA, ("Resolve the Air Barrages.", "1.9a")]),
    p("Seaplane, Paradrop & Air Landings", [("Turn 1 only: seaplane landings. They cost no Ju-52 Points and draw no AA.", "2.4a"), ("Paradrops, daytime only. From Turn 3 they scatter.", "2.5g"), AA, ("Air landings use the Air Landing Table.", "2.6a")]),
    p("AA Fired recovery", [("Recover AA Fired markers on Allied units.", "1.8")]),
    p("Movement", mv(("Finish or start engineer bridges.", "2.9b"))),
    p("Barrage", [("Each unit rolls separately against each target unit.", "1.7a")]),
    p("Combat", cb()), p("Exploitation", ex(("Troops that dropped this turn cannot exploit.", "2.5b"))),
    p("Supply", [("Trace to Air Supply Heads, or from Turn 10 by ground.", "2.7b")], t0=3),
    p("DG removal", [("Remove German DG markers.", "1.4")]),
    p("Air Supply Head removal", [("Night turns only: remove all Air Supply Heads.", "2.7c")], opt="night turns only")], "German"),
  b("Dutch player turn", [
    p("Ship withdrawal rolls", [("Roll for each ship. On a 1-2 it leaves for good.", "3.3c")], t0=3),
    p("Unit Reorganization", [("Winkelmann and Sponeck may reorganize.", "1.10c")]),
    p("Air Activities", [("Place Dutch Air Barrages. British ones are only available on Turn 7.", "3.8c"), AA, ("Resolve the Air Barrages.", "1.9a")]),
    p("AA Fired recovery", [("Recover AA Fired markers on German units.", "1.8")]),
    p("Movement", mv(("Turns 1 and 2: Allied units move at half MA. Ships move normally.", "3.1a"), ("Reposition ships.", "3.3b"), ("Start evacuations.", "3.7"))),
    p("Barrage", [("Regular barrages, plus standing barrages by artillery that did not move.", "1.7b")]),
    p("Combat", cb()), p("Exploitation", ex(("Turns 1 and 2: half MA here too.", "3.1a"))),
    p("Supply", su(("Turn 10: resolve De Twee Gezusters' cargo.", "3.4b")), t0=3),
    p("DG removal", [("Remove Allied DG markers.", "1.4")])], "Dutch", skip=[15]),
  b("Turn end", [ADV()])])

SOP["GAZ"] = dict(ref="1.0e", note="The two player turns are different on purpose. Supply comes before Exploitation.", blocks=[
  b("Pre-turn", [p("Air Point determination", [("Each side rolls one die, modified for the turn, for Air Units.", "1.11")], by="Both")]),
  b("Axis player turn", [
    p("Remove Axis Attack Supply markers", [("Take off any left from last turn.", "1.8j")]),
    p("Reinforcement Supply roll", [("Roll one die on the Axis Supply Table. New Supply Units arrive this turn.", "1.8l")]),
    p("Movement & Reinforcement", rmv(("Place Reserve markers before moving.", "1.15"), ("Change artillery modes before spending MPs.", "1.10a"), ("Overruns need Attack Supply.", "1.8j"), ("Turn 1: Axis units have double MA in this phase.", "1.16"), ("Move Rommel.", "3.0a"))),
    p("Barrage", [("Only Axis artillery in Attack Supply can fire. Air Units need no supply.", "1.10g")]),
    p("Allied Defensive Barrage", [("Any supplied Commonwealth artillery fires. No Attack Supply needed.", "1.10g")], by="Allied"),
    p("Combat", cb(("Only units in Attack Supply can attack.", "1.8j"))),
    p("Supply", [("Check trace supply to HQs.", "1.8a"), ("Units found Out of Supply again roll for attrition.", "1.8g")]),
    p("Allied Reaction Movement", [("Allied units released from Reserve move and may overrun.", "1.15")], by="Allied"),
    p("Exploitation", ex(("Reserves may be released here. Units with Rommel may exploit if not in an EZOC.", "3.0d"))),
    p("DG marker removal", [("Remove Axis DG markers.", "1.9b")])], "Axis"),
  b("Allied player turn", [
    p("Remove Allied Attack Supply markers", [("Take off any left from last turn.", "1.8j")]),
    p("Reinforcement Supply roll", [("Roll one die on the Allied Supply Table. New Supply Units arrive this turn.", "1.8l")]),
    p("Movement & Reinforcement", rmv(("Place Reserve markers before moving.", "1.15"), ("Change artillery modes before spending MPs.", "1.10a"), ("Overruns need Attack Supply.", "1.8j"))),
    p("Barrage", [("Commonwealth artillery needs Attack Supply in this phase.", "1.10g")]),
    p("Axis Reaction Barrage", [("Axis artillery in Attack Supply fires.", "1.10g")], by="Axis"),
    p("Axis Reaction Movement", [("Axis Reserves, and units with Rommel, move and may overrun.", "3.0d")], by="Axis"),
    p("Combat", cb(("Only units in Attack Supply can attack.", "1.8j"))),
    p("Supply", [("Check trace supply to HQs.", "1.8a"), ("Units found Out of Supply again roll for attrition.", "1.8g")]),
    p("Exploitation", ex(("Reserves may be released here.", "1.15"))),
    p("DG marker removal", [("Remove Allied DG markers.", "1.9b")])], "Allied"),
  b("Turn end", [ADV()])])

F = {"tempoS": "Fast"}; FI = {"tempoI": "Fast"}
SOP["HOC"] = dict(ref="1.4", note="Turns 1 to 10 always use the Fast Tempo sequence. From Turn 11 each player picks Fast or Slow at the start of his own player turn. Slow skips phases but gives four Repl Points.",
  switches=[dict(id="tempoS", label="Syrian tempo", opts=["Fast", "Slow"], t0=11), dict(id="tempoI", label="Israeli tempo", opts=["Fast", "Slow"], t0=11)], blocks=[
  b("Pre-turn", [p("Air Points", [("Both sides set Air Points from the Turn Record Track.", "1.7b")], by="Both")]),
  b("Syrian player turn", [
    p("Artillery Recovery", [("Flip artillery that is in supply back to its active side.", "1.7b")]),
    p("Reinforcement", [("Place reinforcements.", "S 5.0"), ("Slow Tempo only: spend four Repl Points.", "1.9")]),
    p("Movement", mv(("Airmobile moves happen here only.", "1.10a"))),
    p("Supply (first)", su(("In Fast Tempo the Syrians check supply twice a turn.", "1.6h"))),
    p("Israeli Exploitation", [("Israeli exploit-capable units move and overrun under the usual rules.", "2.1")], by="Israeli"),
    p("Combat", cb(("Artillery and Air Points shift the odds, one column each.", "1.7")), on=F), p("Exploitation", ex(), on=F), p("Supply (second)", su(), on=F)], "Syrian"),
  b("Israeli player turn", [
    p("Artillery Recovery", [("Flip artillery that is in supply back to its active side.", "1.7b")]),
    p("Reinforcement", [("Place reinforcements.", "S 5.0"), ("Slow Tempo only: spend four Repl Points.", "1.9")]),
    p("Movement", mv(("Airmobile moves happen here only.", "1.10a"))),
    p("Combat", cb(("Artillery and Air Points shift the odds, one column each.", "1.7")), on=FI), p("Exploitation", ex(), on=FI), p("Supply", su())], "Israeli"),
  b("Turn end", [p("Cease-Fire", [("Roll two dice. At or above the turn's Cease-Fire value, the game ends.", "1.11a")], t0=8, by="Both"), ADV()])])

RU, WAR = {"ic": "Run Up"}, {"ic": "War"}
def icw(o): return b(o + " player turn", [
    p("Landings", [("Air Drops and Amphibious Landings by units in the Special Assets Box. No Air Drops in Soup.", "7.6a")]),
    p("Ground Strikes", [("Air units in your Strike Box hit enemy ground units.", "7.4")]),
    p("Movement", mv()), p("Combat", [("Roll losses for each attacking stack and each defending unit, then one retreat roll.", "7.2a"), ("The 1945 scenarios use the old-style 1945 CRT instead.", "4.3g"), ("Retreats and advances.", "7.2c")]),
    p("Exploitation", ex()), p("Reinforcements", [("Regular reinforcements arrive at the end of your turn and do nothing until next turn.", "5.3a")])], o, on=WAR)
def icr(o): return b(o + " Run Up turn", [
    p("Movement", [("Move one stack at a time. After each stack roll a die: on a 1 your movement ends.", "6.0f"), ("No ZOCs, no combat, no crossing into enemy land.", "6.0c")]),
    p("Reinforcements", [("Place Run Up reinforcements, regular and Special Asset.", "6.2b")])], o, on=RU)
SOP["IC"] = dict(ref="1.4", note="Two sequences. Use Run Up turns until the Tension Level reaches 5, then reset to Turn 1 and use War turns. A few scenarios change this, so read yours.",
  switches=[dict(id="ic", label="Turn type", opts=["Run Up", "War"])], blocks=[
  icr("WP"), icr("NATO"),
  b("Run Up turn end", [p("Tension Level change", [("Roll one die for the current Tension Level.", "6.1"), ("If it hits 5, skip the rest and go to War: set the Turn type above to War and the turn to 1.", "6.3")], by="Both"), ADV()], on=RU),
  b("Preparation", [p("Weather", [("Roll one die: Fair or Soup.", "3.2")], by="Both"), p("Air & Special Asset reinforcements", [("Place Air units and Special Assets now so they can be used this turn.", "2.3b")], by="Both")], on=WAR),
  b("Air War", [p("Air unit assignment", [("Both players assign in secret, at the same time.", "7.3b")], by="Both"), p("Air Superiority Level", [("NATO rolls two dice with the Air Superiority DRM.", "7.3d")], by="NATO"),
    p("Potential Loss check", [("Roll two dice for each assigned Air unit. Below the Potential Loss Value, it is at risk.", "7.3e")], by="Both"), p("Potential Loss resolution", [("Resolve every unit in the Potential Loss Box.", "7.3e")], by="Both"),
    p("Special Munitions release", [("WP first, then NATO: declare release, then resolve Nuclear and Chemical strikes.", "7.5a")], by="Both", opt="if needed")], on=WAR),
  icw("WP"), icw("NATO"),
  b("Turn end", [p("NATO Collapse check", [("WP rolls one die if the Berlin Trigger is met and it has at least one Victory Reason.", "8.2")], by="WP"), p("Chem marker removal", [("Remove Chemical markers.", "7.5e")], by="Both"), ADV()], on=WAR)])

def ins(o):
    al = o == "Allied"
    return b(o + " player turn", [
      p("Reinforcements", ([("Place reinforcements.", "S 5.0"), ("Roll two dice for Air Strikes, maximum 10.", "1.11")] if al else
        [("Place reinforcements, or shift their Entry Area by delaying them.", "3.3"), ("Roll for Artillery Ammo.", "1.8b"), ("Roll one die for Air Strikes, maximum 5.", "1.11")]))]
      + ([p("Air Drops", [("Place each unit on its DZ marker, scatter it, then roll for losses.", "2.1d"), ("Units that dropped can Road March 12 hexes at most.", "2.1e")], opt="Turn 1 and AM turns only")] if al else [])
      + [p("Road March", [("Any distance along a road, no stacking.", "1.12b")]),
      p("Barrage", [("Barrages come before movement here. Name every barrage on a hex before rolling.", "1.10a"), ("Then remove unused Air Strikes.", "1.11")]),
      p("Movement", mv(("The Terrain Effects Chart says which terrain can be overrun. Ignore the usual 2 MP limit.", "1.17")) + ([("Germans decide whether to blow Prepared Bridges as you reach them.", "3.2")] if al else [])),
      p("Combat", cb()), p("Exploitation", ex()), p("Supply", su(("Out of Supply units cannot attack, defend at half and lose their ZOC.", "1.8a"))),
      p(o + " DG removal", [("Remove DG markers from " + o + " stacks.", "1.7")])], o)
SOP["INS"] = dict(ref="1.1", blocks=[ins("Allied"), ins("German"), b("Turn end", [ADV()])])

PO = {"po": "Yes"}
SOP["K44"] = dict(ref="1.1", note="Supply comes before Exploitation. The Finns have no separate Barrage Phase: they barrage while moving, in any order.", switches=[dict(id="po", label="Prepared Offensive this turn", opts=["No", "Yes"])], blocks=[
  b("Pre-turn", [p("The Boss's Patience", [("Roll one die. On a 1-3 the Soviets lose a Boss Point.", "2.1b")], by="Soviet"), p("Air Point determination", [("Each side rolls one die. The higher side keeps the difference.", "1.7")], by="Both")]),
  b("Soviet player turn", [
    p("Prepared Offensive Prep marker", [("Shift the marker one box right.", "2.6b")]),
    p("Prepared Offensive announcement", [("If the marker is in Ready, announce or hold. If you hold, go to Reinforcement.", "2.6b"), ("If you announce, use the switch above.", "2.6")]),
    p("Prepared Offensive set-up", [("Reduce the Prepared Offensive # marker and reset Prep to 3.", "2.6c"), ("Designate 2nd Wave units, none in an EZOC.", "2.7a"), ("Place the six Massive Barrage markers.", "2.6f")], on=PO),
    p("Reinforcement", [("Bring on up to 6 units.", "2.3")]),
    p("Barrage", [("One barrage per hex. On a Prepared Offensive turn, resolve the Massive Barrages instead.", "1.6b")]),
    p("Movement", mv()), p("Combat", cb(("Prepared Offensive: shift one column right. Otherwise the Low Odds Restriction applies.", "2.6d"))),
    p("Supply", su(("Out of Supply: all strengths and movement halved, no barrages.", "1.4c"))),
    p("Finnish Reaction", [("Any Finnish unit not in an EZOC can move, barrage and overrun.", "3.5")], by="Finnish"),
    p("Exploitation", ex(("2nd Wave units may use this phase too.", "1.8"))), p("Clean Up", [("Remove Soviet DG markers.", "1.5b")])], "Soviet"),
  b("Finnish player turn", [
    p("Reinforcement", [("Roll on the Finnish Reinforcement Table for the next group.", "3.2a")]),
    p("Movement", mv(("Artillery may barrage at any point in this phase, once per unit.", "3.4"))), p("Combat", cb()),
    p("Supply", su(("Out of Supply: all strengths and movement halved, no barrages.", "1.4c"))),
    p("Exploitation", ex(("Barrages are allowed here as well.", "3.4"))), p("Clean Up", [("Remove Finnish DG markers.", "1.5b")])], "Finnish"),
  b("Turn end", [ADV()])])

ACT, INA = {"turn": "Active"}, {"turn": "Inactive"}
def na(k): return {"turn": "Active", "act": k}
SOP["NA"] = dict(ref="2.1", note="No fixed player turns. In an Active turn the players alternate Activations until both pass in a row. Pick the kind of Activation, step through it, then use Another activation.",
  switches=[dict(id="turn", label="Turn type", opts=["Active", "Inactive"]), dict(id="act", label="Activation", opts=["Full", "Limited", "Reaction"], on=ACT)],
  tlabels=["%s %d" % (m, y) for y in (40, 41, 42) for m in "Jan Feb Mar Apr May June July Aug Sept Oct Nov Dec".split()][11:35], blocks=[
  b("Pre-turn", [p("Random Events", [("Campaigns only: each side rolls 11-66 on its table.", "2.2")], by="Both", opt="campaigns only"), p("Reinforcements", [("Arrivals, removals, exchanges, withdrawals and training.", "2.3")], by="Both"),
    p("Initiative & Inactive Turn declaration", [("Each side rolls two dice. High roll takes the initiative.", "2.4a"), ("Either player may declare an Inactive Turn, unless the other commits two Supply Units.", "2.4b")], by="Both")]),
  b("Inactive turn", [p("Admin Movement", [("Each side moves up to triple MA, staying out of EZOCs and in supply. Then Clean-Up.", "2.5")], by="Both")], on=INA),
  b("Air Strikes", [p("Air Strike determination", [("Roll the dice on the Turn Record Track, halve, round up. Maximum 8.", "2.6")], by="Both")], on=ACT),
  b("Activation", [
    p("Commit Supply Units", [("Full: mark TWO Supply Units to expend. Limited: mark ONE.", "2.7")], alt=[na("Full"), na("Limited")]),
    p("Movement", mv(("Move only units that trace to the expended Supply Units.", "3.3"), ("Reaction: no overruns, except Rommel's stack.", "3.6a"))),
    p("Combat", cb(("Barrages and Air Strikes: see what your Activation allows.", "3.5")), alt=[na("Full"), na("Limited")]),
    p("Exploitation", ex(("Supply Units stacked with Rommel can move.", "3.6a")), on=na("Full")),
    p("DG recovery", [("Remove DG markers from your own units.", "3.1")], alt=[na("Full"), na("Limited")]),
    p("Remove expended Supply Units", [("Take the expended Supply Units off the map.", "2.7")], alt=[na("Full"), na("Limited")])], "Active player", on=ACT, loop="Another activation"),
  b("Clean-Up", [p("DG recovery", [("Remove every DG marker, both sides.", "3.1")], by="Both"), p("Supply Trace", [("Stacks that cannot trace roll on the Surrender Table.", "3.2b")], by="Both"), p("Unit Rebuild", [("Rebuild units from the Rebuild Cup.", "3.4")], by="Both"),
    p("Forts & Minefields", [("Build Forts from Jan 1941.", "3.7"), ("Commonwealth builds Minefields from Jan 1942.", "3.8")], by="Both"), ADV()])])

def opm(g):
    pre = [p("Replacement", [("Spend this turn's Replacement Points.", "1.8a")] )]
    pre += [p("Break Down", [("Break assault divisions into Sturmblocks.", "3.1a")])] if g else [p("Repair broken-down tanks", [("Tanks stacked with a supplied HQ are repaired.", "2.1e")])]
    return b(("German" if g else "Allied") + " player turn", pre + [
      p("HQ Replenishment", [("Roll for each supplied, Depleted HQ against the turn's Replenishment Number.", "1.3a")]),
      p("Barrage", [("Each artillery unit fires once. A hex takes one conventional barrage.", "1.7b")] + ([("Gas Barrages: no roll, they always work.", "3.2b")] if g else []) + [("Flip fired artillery back at the end of the phase.", "1.7a")]),
      p("Movement", mv() if g else [("Roll for Tank Break Down before anything moves.", "2.1c")] + rmv(("Place Exploit Capable Markers on infantry or HQs.", "1.1c"))),
      p("Combat", cb(("A Replenished HQ must supply the attack, or it goes in at half strength.", "1.5a"), ("HQs that supplied attacks become Depleted at the end of the phase.", "1.5b")) + ([("Then remove the Gas markers (errata).", "3.2c")] if g else [])),
      p("Exploitation", ex())]
      + ([p("Recombination", [("Rebuild divisions from Sturmblocks. This comes before Supply; the map has it wrong (errata).", "3.1b")])] if g else [])
      + [p("Supply", [("HQs trace supply, units trace to HQs.", "1.4"), ("Mark units Out of Supply.", "1.4a")]), p("Clean-Up", [("Remove your own DG markers.", "1.9b")])], "German" if g else "Allied")
SOP["OPM"] = dict(ref="1.0", note="The German player turn goes first. This sequence was missing from the first extraction and was restored from MMP's posted rulebook.", blocks=[opm(True), opm(False), b("Turn end", [ADV()])])

SOP["PB"] = dict(ref="1.1", note="Chit-pull game. Players alternate drawing chits, and only the units on the chit do anything. Repeat the Activation until every chit is drawn.", blocks=[
  b("Initiative", [p("Initiative", [("Both roll; reroll ties. The winner has Air Support this turn and draws first.", "1.8"), ("Put the four Activation Chits and one dummy per side in the cups.", "1.8")], by="Both")]),
  b("Activation", [p("Draw Activation Chit", [("Draw blind. On a dummy nothing happens and the other player draws.", "1.8"), ("The initiative player rolls 1d6 for Air Strikes for this chit.", "1.11"), ("11th Pz chit: roll to see how many 336th ID units join in.", "1.8a")]),
    p("Barrage", [("Up to three barrages per hex, one of them an Air Strike. Name them all before rolling.", "1.10"), ("Unused Air Strikes are lost.", "1.11")]), p("Road March", [("Activated, qualified units march.", "1.12")]),
    p("Movement", mv()), p("Combat", cb()), p("Exploitation", ex()), p("Supply", su(("Only activated units check. Out of Supply units cannot attack or barrage.", "1.9"))), p("DG removal", [("Remove DG from activated units only.", "1.7")])], "Activated units", loop="Draw another chit"),
  b("Turn end", [ADV(("Only when no Activation Chits are left.", "1.1"))])])

def rom(g): return b(("German" if g else "Allied") + " player turn", [
    p("Replacement & Reinforcement", [("Spend Replacement Points now or lose them.", "1.7d"), ("Place reinforcements. They are in supply.", "1.3c")]),
    p("Refit", [("Roll to Replenish each supplied, Depleted HQ.", "1.2a"), ("Repair tanks stacked with a supplied HQ.", "1.8e"), ("Bring in CAP airplanes, then roll to refit Flown airplanes.", "1.6e")]),
    p("Movement", mv(("Break down or reassemble divisions before they move.", "2.2a")) + ([("Stormtroopers pay +1 MP for an EZOC and overrun for free.", "3.1")] if g else [])),
    p("Combat", cb(("Follow the attack order: units and shifts, CAP interception, total shifts, odds, roll.", "1.9d"), ("HQs that gave Attack Supply become Depleted. Tanks that attacked break down.", "1.8c"))),
    p("Exploitation & CAP placement", ex() + ([("Stormtroopers next to a destroyed bridge may roll to repair it.", "3.2e")] if g else []) + [("Place CAP airplanes last, within range of an HQ.", "1.6c")]),
    p("Supply", su(("Out of Supply units move normally but cannot attack, and defend at half.", "1.3f")))], "German" if g else "Allied")
SOP["ROM"] = dict(ref="1.5", note="German player turn first, then the Allied player runs the same sequence.", blocks=[rom(True), rom(False), b("Turn end", [ADV()])])

def ros(o, first): return [p("Reinforcement", [("Place reinforcements, including rebuilt units due back.", "1.7")]),
    p("German Barrage", [("German artillery only. Each artillery unit fires once a turn.", "1.6a")], by="German"),
    p("Movement", mv(("No overruns in Mud.", "1.8"), ("German Air Strikes can interrupt at any point.", "1.6b"))),
    p("Barrage", [("Artillery of the player whose turn it is, plus Air Strikes. Name every barrage before rolling.", "1.6e")]),
    p("Combat", cb()), p("Exploitation", ex(), on={"wx": "Not Mud"}), p("Supply", su(("Out of Supply: attack, defence and movement halved.", "1.5"))), p("Clean Up", [("Remove used markers.", "1.1")])]
SOP["ROS"] = dict(ref="1.1", note="Initiative decides who goes first each turn. In Mud there is no Exploitation Phase.", switches=[dict(id="init", label="Initiative", opts=["German", "Soviet"]), dict(id="wx", label="Weather", opts=["Not Mud", "Mud"])], blocks=[
  b("Pre-turn", [p("Weather", [("On turns with a number in parentheses, roll one die for a change.", "1.8")], by="Both"), p("Initiative", [("Each side rolls one die, Germans +1 in Clear. A tie keeps last turn's order.", "1.1"), ("The winner gets Air Strikes equal to the difference, maximum 3.", "1.1")], by="Both")]),
  b("Initiative player turn", ros("", True), "@init"), b("Non-initiative player turn", ros("", False), "@other"), b("Turn end", [ADV()])])

DAM = [("Place Reserve markers on units that have not moved, are not DG and are not next to an enemy.", "1.7a"), ("Place Determined Action Markers.", "1.12a"), ("Change artillery modes before spending MPs.", "1.10a")]
def sp(o):
    s = o == "Soviet"
    B = p("Barrage", [("Artillery and Air Units barrage on the Barrage Table.", "1.10d")] + ([("Katyushas that fire leave and return five turns later.", "2.1")] if s else []))
    return b(o + " player turn", ([] if s else [p("Reserve marker removal", [("Remove the Axis Reserve markers still out.", "1.7c")])]) + [
      p("Movement and Reserve & DAM designation", rmv(*DAM))]
      + ([p("Axis Reaction: movement & overrun", [("Release Axis Reserves. They move and overrun as if exploit-capable.", "1.7e")], by="Axis"), p("Axis Reaction: barrage", [("Axis artillery barrages.", "1.10d")], by="Axis")] if s else [])
      + [B, p("Combat", cb(("Declare DAM use. Air Units shift the odds.", "1.12"))),
      p("Supply", [("Supply comes before Exploitation here. Trace to HQs.", "1.8b"), ("Units Out of Supply again suffer attrition.", "1.8f")]),
      p("Exploitation: movement & overrun", ex(("Release Reserves at the start. They count as exploit-capable.", "1.7d"))), p("Exploitation: barrage", [("Artillery able to act in this phase barrages.", "1.10d")])]
      + ([p("Reserve marker removal", [("Remove the Soviet Reserve markers still out.", "1.7c")])] if s else []) + [p("DG marker removal", [("Remove your own DG markers.", "1.9b")])], o)
SOP["SP2"] = dict(ref="1.3", note="This replaces the series sequence entirely. The Axis gets a Reaction Phase inside the Soviet turn; the Soviets get none.", blocks=[
  b("Pre-turn", [p("Weather determination", [("Roll two dice on the Weather Table.", "1.6a")], by="Both"), p("Air Point determination", [("Each side rolls one die, modified by weather, for Air Units.", "1.11")], by="Both")]), sp("Soviet"), sp("Axis"), b("Turn end", [ADV()])])

def yk(e): return b(("Egyptian" if e else "Israeli") + " player turn", ([p("Exploitation Reserve release check", [("Roll two dice. On 9 or more the reserve is released.", "3.4")], t0=2)] if e else []) + [
    p("Movement", rmv(("Destroy your own bridges before anything moves.", "1.14f"), ("Airmobile moves happen here only.", "1.11a"))),
    p("Barrage", [("Artillery fires to 4 hexes, rockets to 10.", "1.8a")]), p("Combat", cb(("Each Air Unit spent shifts the odds.", "1.12a"))),
    p("Supply", [("Supply comes before Exploitation here. Trace to HQs.", "1.6b"), ("Out of Supply: all strengths and movement halved.", "1.7")]),
    p("Bridging", [("Flip engineers to bridges or back.", "1.14a")]), p("Exploitation", ex())]
    + [p("Tank Step Replacement", [("Spend Tank Step Replacements on pure armor units.", "3.7")]) if e else p("Tank Recovery", [("Roll on the Tank Recovery Table and use the steps now.", "2.3")], t0=2)]
    + [p("Clean Up", [("Remove your own DG markers.", "1.9b")] + ([] if e else [("Clear the SAM Suppression Box.", "1.12c")]))], "Egyptian" if e else "Israeli")
SOP["YK"] = dict(ref="1.2", blocks=[
  b("Pre-turn", [p("Egyptian Pre-Game Barrage", [("Every Egyptian artillery unit can fire at any target in range. No Air Units.", "3.2")], turns=[1], by="Egyptian"), p("Air Unit reset", [("Set Air Units from the Turn Record Track.", "1.12")], by="Both"),
    p("SAM Suppression allocation", [("Put Air Units in the SAM Suppression Box and roll, even with none allocated.", "1.12c")], by="Israeli")]),
  yk(True), yk(False), b("Turn end", [p("Cease-fire check", [("Roll two dice. At or above the turn's number, the game ends.", "1.15")], by="Both"), ADV()])])
