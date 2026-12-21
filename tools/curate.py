"""Hand fixes on top of build_data output. Usage: python3 tools/curate.py data/scs-data.json"""
import json,sys,re
f=sys.argv[1]; d=json.load(open(f))
C={c['id']:c for c in d['chunks']}
drop={'NA:5.%d'%i for i in range(1,10)}
ren={'NA:5.1~2':'Operation Brevity (15 May 1941)','NA:5.2~2':'Operation Battleaxe (15 Jun 1941)','NA:5.3~2':'Operation Crusader (19 Nov to 15 Dec 1941)',
'NA:5.4~2':'Gazala (26 May to 29 Jun 1942)','NA:5.5~2':'El Alamein: The First Battle (1 Jul 1942)','NA:5.6~2':'Operation Compass Campaign (8 Dec 1940)',
'NA:5.7~2':'The Race to the Wire: German Intervention Campaign (Apr 1941)','NA:5.8~2':'Operation Crusader Campaign (19 Nov 1941)','NA:5.9~2':'Gazala Campaign (26 May 1942)',
'BAS:5.2':'Battle for Longvilly, Mageret & Neffe: Small Scenario','GAZ:SC1':'The Fall of Bir Hacheim','GAZ:SC2':'The Battles of the Cauldron and Knightsbridge',
'HOC:4.1':'The Historical Battle for the Golan Heights (long version)',
'IC:10.1':'Hot Time in the Town of Berlin (1945 Western Allied Offensive)','IC:10.2':"Don't Fence Me In (1945 Soviet Offensive)",'IC:10.3':'If I Had a Hammer (1962 Soviet Offensive)',
'IC:10.4':'Bohemian Rhapsody (1975 Soviet Offensive)','IC:10.5':'Eye of the Tiger (1983 Soviet Offensive)','IC:10.6':"It's a Mistake (1983 NATO Offensive)",
'IC:10.7':'Everybody Wants to Rule the World (1989 Soviet Offensive)','IC:10.8':"We Didn't Start the Fire (1989 NATO Offensive)",
'SP2:SC1':'Scenario 1: The Northern Pincer','SP2:SC2':'Scenario 2: Operation Uranus','SP2:SC3':'Scenario 3: The Chir Battles','SP2:SC4':'Scenario 4: The Relief Operation'}
# leading fragments that were part of the title
strip={'BAS:5.2':r'^Neffe: Small Scenario\s*','GAZ:SC1':r'^Hacheim\s*','GAZ:SC2':r'^Cauldron and Knightsbridge\s*','HOC:4.1':r'^Golan Heights \(long version\)\s*',
'NA:5.2~2':r'^Battleaxe, 15 Jun 41\s*','NA:5.3~2':r'^Crusader, 19 Nov to 15 Dec 41\s*','SP2:SC1':r'^Northern Pincer\s*','SP2:SC2':r'^Uranus\s*','SP2:SC3':r'^Battles\s*','SP2:SC4':r'^Operation\s*'}
for k,r in strip.items():
    if k in C: C[k]['body']=re.sub(r,'',C[k]['body'],count=1)
for i in ('IC:10.1','IC:10.2','IC:10.3','IC:10.4','IC:10.5','IC:10.6','IC:10.7','IC:10.8'):
    c=C[i]; c['body']=re.sub(r'^(?:of Berlin|Fire)?[—-]?\s*(?:19\d\d (?:Western Allied|Soviet|NATO) Offensive)\s*','',c['body'],count=1)
for k,t in ren.items():
    if k in C: C[k]['title']=t
for k in ('AF2:8.1','AF2:8.2','BAS:5.4'):
    C[k]['layer']='mod'
d['chunks']=[c for c in d['chunks'] if c['id'] not in drop]
# rebuild each game's scenario list from remaining scen chunks
for m in d['mods']:
    sc=[c for c in d['chunks'] if c['layer']=='scen' and c['mod'][0]==m['id']]
    m['scenarios']=[{'sec':c['sec'],'title':c['title']} for c in sc]
json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print(len(d['chunks']),{m['id']:len(m['scenarios']) for m in d['mods']})
