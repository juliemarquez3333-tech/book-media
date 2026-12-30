exec(open('lib.py').read().split('def nxt')[0])
CN='022'
OUT='../cases/WCF-022_The_Silent_Apiary_'
VER='v4'
TI='The Silent Apiary'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')

def hive(x,y,s=1,c='#e8c45a'):
    return f'<g transform="translate({x} {y}) scale({s})">'+r(-14,-4,28,6,'#6b4a2a')+r(-12,2,24,10,c,'stroke="#5a4320"')+r(-12,12,24,10,c,'stroke="#5a4320"')+r(-14,22,28,3,'#5a4320')+r(-3,19,6,2,'#2b211c')+'</g>'
def plan():
    W,H=684,330;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#eef0e6','stroke="#cdbb9f"')
    s+=t(14,18,'BLUE WILLOW APIARY · YARD PLAN · not to scale',10.5,'#2b211c','PM','start')
    for k,row in enumerate('ABCD'):
        y=60+k*58;s+=lab(30,y+16,f'ROW {row}',10,'#7A161E','start')+''.join(hive(100+i*42,y) for i in range(6))
    s+=lab(205,300,'24 monitored hives (6 per row)',8.5,'#6b5c52')
    s+=r(370,150,110,70,'#cbb79a','stroke="#2b211c" stroke-width="2"')+t(425,180,'SP-1',13)+lab(425,196,'smoker prep house',8)+r(368,170,4,26,'#7A161E')+lab(425,142,'door (red) on left wall',8,'#7A161E')
    s+=r(510,40,150,70,'#f3ead9','stroke="#2b211c" stroke-width="2"')+t(585,70,'QUEEN ROOM',12)+lab(585,88,'incubator',8.5)
    s+=r(510,130,150,70,'#f3ead9','stroke="#2b211c" stroke-width="2"')+t(585,160,'HONEY HOUSE',12)+lab(585,178,'bottler',8.5)
    s+=r(510,220,150,64,'#f3ead9','stroke="#2b211c" stroke-width="2"')+t(585,248,'FARMHOUSE',12)+lab(585,266,'office + radio base',8.5)
    s+=r(370,40,110,60,'#d6d9d0','stroke="#777" stroke-dasharray="5 4"')+lab(425,68,'TRUCK PARK',10)+lab(425,84,'(open ground)',8)
    s+=r(390,296,70,18,'#7A161E')+lab(425,309,'gate',8.5,'#fff')
    s+='<path d="M60 40 l-8 14 M120 30 l-8 14 M300 34 l-8 14 M500 300 l-8 14 M640 304 l-8 14" stroke="#8fa3b0" stroke-width="1.5"/>'
    return s+'</svg>'
def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#1d2622','rx="6"')
    for i in range(40): s+=f'<path d="M{(i*53)%560} {(i*37)%260} l-7 14" stroke="#7f95a0" stroke-width="1.4"/>'
    s+=r(0,240,560,60,'#2c3a2f')
    for i in range(5): s+=hive(60+i*48,232,1.5)
    s+=r(340,150,150,95,'#a8916e','stroke="#e8dcc4" stroke-width="2"')+'<path d="M330 152 L415 110 L500 152z" fill="#5a4320"/>'+r(395,190,36,55,'#3b2c1c')+t(415,140,'SP-1',14,'#f3ead9','PM')
    s+='<path d="M470 112 q-14 -26 6 -44 q20 -18 2 -48 M486 116 q10 -30 -6 -52" stroke="#c8c8c0" stroke-width="7" fill="none" opacity=".55" stroke-linecap="round"/>'
    s+='<g transform="rotate(-8 150 110)">'+r(60,60,190,90,'#f3ead9','rx="6" stroke="#c8202a" stroke-width="3"')+t(155,88,'RADIO · 6:47 P.M.',11,'#7A161E')+t(155,120,'“SWARM!”',30,'#2b211c','BS')+t(155,140,'“thousands of them”',10,'#6b5c52')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE SILENT<br><span style="color:#c8202a">APIARY</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The witness described a swarm.<br>Every monitored hive remained silent.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE APIARY"),("5 CASE FILES","A TO E"),("24 HIVES","ALL MONITORED"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A cold, wet evening and a house full of smoke.<br>Read the hives, weigh the fuel, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Gareth Venn','Apiary manager','#e8b896','#6b4a2a','beard','Runs the hives day to day and is married to the owner. He raised the alarm.'),
('Philomena Venn','Owner','#f2d2b6','#3a2a1c','bun','Owns Blue Willow. Amity’s audit decides whether the apiary keeps its breeding certificate.'),
('Ines Kowalczyk','Queen breeder','#c98f6a','#1a120c','long','Raises the breeding queens. Amity had questioned her lineage records.'),
('Rafe Tolliver','Seasonal hand','#f0cba8','#a0662a','short','Bottles honey and does the heavy work. Amity had reported him in March.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The smoke house</h1>
<p>Blue Willow Commercial Apiary breeds queen bees for other beekeepers. On the cold, wet evening of Thursday, April 23, 2026, breeding-stock auditor <b>Amity Grell</b> was found dead inside SP-1, the Smoker Preparation House, its door latched from outside and its smoke generator running. Gareth Venn had radioed that a swarm had driven her in there.</p>
<div class=n><b>What investigators know.</b> Amity was struck once on the back of the head inside SP-1. The injury did not come from a fall, and the smoke played no part in her death (File C). The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out who was in SP-1 with Amity, when, and why. Everything you need is in this file. A pencil helps.</p>'''))

dist=[('Truck park','1 minute'),('Row C','2 minutes'),('Farmhouse','3 minutes'),('Honey house','4 minutes'),('Queen room','5 minutes')]
P.append(page(3,f'''<div class=k>File A // The apiary</div><h2 style="margin:6px 0 6px">Four rows and four buildings</h2>
{plan()}
<div style="display:flex;gap:18px;margin-top:10px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Fastest walking time to SP-1</div>{tab(['From','Time, one way'],dist,['58%',None])}<p style="font-size:12.5px;margin-top:-4px">Fastest tested times, either direction, on that evening’s wet ground.</p></div>
<div style="flex:1.1;font-size:14px"><p><b>SP-1.</b> A small shed where smoke cartridges are stored and the wall-mounted smoke generator is tested. It has one door. The drop latch is on the outside and must be moved by hand from there; closing or slamming the door cannot engage it. With it down, the door cannot be opened from inside.</p>
<p><b>On site.</b> The gate was shut at 5:00 p.m. and not opened until the ambulance came at 7:05. Only Amity and the four suspects were inside.</p></div></div>
<p style="font-size:13.5px"><b>Master clock.</b> The hive monitors, the weather station, the SP-1 door sensor, the queen-room incubator, the honey bottler and its camera, the radio log, Amity’s audit tablet and the gate keep time from one clock.</p>'''))

wx=[('5:30','7.4','3.1'),('6:00','7.1','3.4'),('6:30','6.8','3.6'),('7:00','6.6','3.2'),('7:30','6.3','2.9')]
hv=[('C-1','38.6','38.6','38.6','0','none'),('C-2','41.2','41.2','41.1','0','none'),('C-3','44.9','44.9','44.9','0','none'),('C-4','40.3','40.3','40.2','0','none'),('C-5','36.8','36.8','36.8','0','none'),('C-6','39.5','39.5','39.5','0','none')]
P.append(page(4,f'''<div class=k>File B // The hives</div><h2 style="margin:6px 0 6px">What the hives recorded</h2>
<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Weather station · Apr 23</div>{tab(['Time','Air °C','Rain, mm/h'],wx)}<p style="font-size:13px;margin-top:-4px">Rain fell without a break from 3:40 p.m. to 9:10 p.m.</p></div>
<div style="flex:1">{doc('BLUE WILLOW HANDBOOK · PAGE 3','Honeybees stay in the hive in rain and below 10°C.<br><br>A swarm is about half a colony leaving at once. The hive scale drops by 1.5 to 3 kg within minutes, and the entrance counter records thousands of departures.')}</div></div>
<div class=k style="font-size:11px;margin:10px 0 2px">Hive monitors · Row C · Apr 23</div>
{tab(['Hive','Weight 6:00 (kg)','6:30','7:00','Departures 6:00 to 7:00','Lid opened'],hv,['60px',None,'70px','70px',None,'100px'])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('HOW THE MONITORS WORK','Each hive stands on a scale and has a counter at its entrance and a sensor on its lid that logs every opening. All 24 hives logged normally all evening.')}{doc('ALL 24 HIVES · 4:00 TO 8:00 P.M.','Departures: 0 at every hive.<br>Lid openings: none.<br>Largest weight change at any hive: 0.1 kg.')}</div>'''))

door=[('2:10','Opened'),('2:12','Closed'),('6:21','Opened'),('6:21','Closed'),('6:33','Opened'),('6:34','Closed'),('6:52','Opened')]
P.append(page(5,f'''<div class=k>File C // SP-1</div><h2 style="margin:6px 0 6px">The door and the generator</h2>
<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">SP-1 door sensor · every record, Apr 23</div>{tab(['Time','Door'],door,['80px',None])}</div>
<div style="flex:1.25">{doc('AMITY’S AUDIT TABLET · LAST ENTRY','<b>6:24 p.m.</b> “SP-1 fuel store. Checked cartridges 114, 115 and 116 from lot 26-04: 900 g each, seals intact.”')}
<div style="height:10px"></div>{doc('THE 2:10 VISIT','Rafe restocked the fuel store and latched the door behind him at 2:12. He says he did not go back.')}</div></div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE SMOKE GENERATOR','Fixed to the wall of SP-1. It burns one cartridge at a time, at 12 g a minute; it has no other setting. It starts only from the ignition button on the unit itself, with no timer or remote. A cartridge can be lit only once: its foil seal burns away, and it keeps burning until the generator is switched off. A sealed lot 26-04 cartridge weighs 900 g, casing included.')}{doc('WHEN SP-1 WAS OPENED','At 6:52 Philomena lifted the latch, which was down, and switched the generator off. Police weighed its cartridge at 7:40: <b>cartridge 115, 648 g</b>, seal burnt away.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MEDICAL EXAMINER','Amity died from a single blow to the back of the head, between 6:20 and 6:45. No smoke had reached her lungs: she was dead before the generator was lit. Her veil and gloves were folded in her bag.')}{doc('INSIDE SP-1','She lay by the fuel shelves. The generator is beside the door. Nobody else was inside when the door was opened.')}</div>'''))

mv=[('Gareth','No record between 6:00 and his radio call at 6:47.'),
('Philomena','Queen-room incubator: she opened it at 6:18, 6:27, 6:35 and 6:43. Ines says Philomena never left the room.'),
('Ines','Queen-room incubator: she opened it at 6:23, 6:31 and 6:39. Philomena says Ines never left the room.'),
('Rafe','Honey bottler: a tray of jars started at 6:16, 6:23, 6:30, 6:37 and 6:44. Each tray is loaded by hand and started from the button on the machine, and the bottler’s camera takes a still at every start: each one shows Rafe at the button.')]
rad=[('6:47','G. Venn: “Swarm out of C-3 at twenty to seven, thousands of them. Amity ran into SP-1 to start the smoker. Now the door’s latched and it’s full of smoke!”'),('6:52','P. Venn: “At SP-1. Opening it.”'),('6:53','P. Venn: “She’s down. Generator’s off. Call an ambulance.”')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times, Thursday evening.</p>
{tab(['Person','Record'],mv,['100px',None])}
<div class=k style="font-size:11px;margin:10px 0 2px">Radio log</div>{tab(['Time','Record'],rad,['70px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('QUEEN ROOM','The incubator holds the queen cells and is opened every few minutes in turn while frames are checked. Its lock needs the opener’s badge and thumbprint together. The room has one door and no window onto the yard.')}{doc('HONEY HOUSE','The bottler fills one tray of 24 jars in about six minutes and then stops until the next tray is loaded and started.')}</div>'''))

st=[(0,"At twenty past six I walked Amity to SP-1 for her fuel check and left her at the door. I went on to Row C and opened C-2, C-3 and C-4 ready for her. At twenty to seven a swarm poured out of C-3. Amity came running, said she’d start the smoker, and went into SP-1. I ran to the truck for veils. When I got back the door was latched and smoke was pouring out. It must have dropped when the door slammed."),
(1,"Ines and I were in the queen room from six, taking turns at the incubator. When Gareth radioed I ran over and lifted the latch."),
(2,"Philomena and I checked frames in turn. Neither of us left the room until the radio call."),
(3,"I was bottling all evening. The machine stops after every tray, so you can’t walk away from it.")]
P.append(page(7,f'''<div class=k>File E // Behind the audit</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('LETTER · A. GRELL TO G. VENN · APRIL 20','“I saw you in Fallowmere on Saturday, with her and the two children who call you Dad. Tell Philomena before May 1, or I will. She is my cousin.”<br><i>Amity’s copy, noted: “Given to Gareth by hand, April 20. A.G.”</i>')}{doc('MARRIAGE AGREEMENT · 2014 · EXCERPT','“Blue Willow and its land are Philomena Venn’s alone. Gareth Venn’s post as manager ends if the marriage ends.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('BREEDERS’ ASSOCIATION TO P. VENN · APRIL 1','“Your breeding certificate will be renewed only if Ms Grell’s audit is clean.”')}{doc('AUDIT NOTE · A. GRELL · APRIL 22','“B-line lineage cards do not match the 2025 register. Ask I. Kowalczyk.”')}{doc('REPORT · A. GRELL · MARCH 9','“Seasonal hand R. Tolliver left four hives open overnight. Recommend his contract is not renewed.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['G. Venn','P. Venn','I. Kowalczyk','R. Tolliver']
grid='<table><tr><th>Suspect</th><th style="width:20%">Where, 6:20 to 6:35?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Statement fits the records?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Amity Grell, and when did the killer leave SP-1?',1),('Was there a swarm? Show the records.',1),('When was the smoke generator lit? Show the numbers.',2),('How are the other three ruled out?',2),('What was the motive, and how was the scene staged?',2)]
HT='<b>1.</b> Test the swarm against the weather, the handbook and the Row C monitors. Were any hives opened that evening?<br><b>2.</b> Weigh the fuel: when was the generator lit?<br><b>3.</b> Amity was dead before any smoke. So who lit the generator, and how and when did they get out?'
def hint():
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':648,'height':200},device_scale_factor=4)
        g.set_content(f'<style>{F}body{{margin:0;background:#fff}}div{{transform:rotate(180deg);font:15px/22px Lora;color:#2b211c;width:648px;padding:2px 0}}</style><div>{HT}</div>');g.wait_for_timeout(300)
        h=g.evaluate('document.querySelector("div").offsetHeight')
        d=base64.b64encode(g.screenshot(clip={'x':0,'y':0,'width':648,'height':h})).decode();b.close();return d
HI=hint()

P.append(page(8,f'''<h1 style="margin-top:0">Accusation report</h1><p class=i>Fill in the grid first. Then commit to a name before you open the solution.</p>{grid}
{"".join(f'<div style="margin-top:10px;font:700 20px BS;word-spacing:3px"><span style="display:inline-block;background:#7A161E;color:#fff;border-radius:50%;width:26px;height:26px;text-align:center;line-height:26px;font-size:16px;margin-right:8px">{i+1}</span>{q}</div>'+"<div class=ln></div>"*k for i,(q,k) in enumerate(qs))}
<div style="margin-top:12px;border:2px dashed #b99;padding:10px 16px"><div class=k style="font-size:11px;margin-bottom:6px">Stuck? Turn the page upside down for three hints.</div><img src="data:image/png;base64,{HI}" alt="{HT.replace('<b>','Hint ').replace('</b>','').replace('<br>',' ')}" style="display:block;width:100%"></div>
<p class=c style="margin-top:12px;font-size:14px"><b>Ready?</b> Your sealed solution comes by email in three days.</p>'''))
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">THE NEXT BOTTLE<br><span style="color:#c8202a">IS STILL FULL</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 023</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE SHORT POUR</div><div style="font:italic 20px/1.5 Lora">One tasting glass was fatal.<br>The bottle blamed for the pour was still full.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Silent Apiary</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS GARETH VENN</div>
<p>Amity had seen Gareth with his second family in Fallowmere and gave him until May 1 to tell Philomena, her cousin. If the marriage ended, he lost his place at Blue Willow. He went into SP-1 with her at 6:21, killed her after her 6:24 entry, lit the generator at 6:31, left during the 6:33 to 6:34 door opening and dropped the latch. At 6:47 he radioed a swarm that never happened.</p><h2>How you could prove it</h2>
{stp(1,'There was no swarm, and no hive was opened.','<p>It was 6.8°C and raining, and the handbook says bees stay in. A swarm would drop a hive’s scale by 1.5 kg or more and log thousands of departures; C-3 held at 44.9 kg with no departures. No lid opened anywhere, so Gareth never opened C-2, C-3 or C-4.</p>')}
{stp(2,'The generator was lit at 6:31.','<p>Amity weighed cartridge 115 at 900 g; it was 648 g at 7:40, so 252 g burned. At 12 g a minute that is 21 minutes, and it stopped at 6:52, so it was lit at 6:31. A cartridge can only be lit once, so it burned without a break from then: nine minutes before the “swarm”.</p>')}
{stp(3,'The killer lit it, then left between 6:33 and 6:34.','<p>No smoke reached Amity’s lungs, so she was dead before 6:31 and someone else pressed its ignition button inside SP-1. After 6:21 the door opened only once before 6:52, at 6:33, and the latch can only be dropped from outside. So the killer was in SP-1 at 6:31, walked out during the 6:33 to 6:34 opening and dropped the latch.</p>')}
{stp(4,'Only Gareth could be in SP-1 at 6:31.','<p>Ines opened the incubator (badge and thumbprint) at 6:31, five minutes away. Philomena opened it at 6:27 and 6:35: reaching SP-1 and back needs ten. Rafe’s camera still puts him at the bottler at 6:30, four minutes away. Gareth says he walked Amity to SP-1 at about 6:20, and nothing places him anywhere else.</p>')}
{stp(5,'His story is the staging.','<p>The swarm, her run into SP-1 at 6:40 (the door never opened then) and the latch that “dropped when the door slammed” are all invented.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Philomena</b> needed a clean audit, and she was the one who opened SP-1. But the incubator logged her badge and thumbprint at 6:27 and 6:35, too close together for the ten-minute round trip to SP-1, and Ines was with her.</p>
<p><b>Ines</b> had her lineage records questioned. But she opened the incubator at 6:31, the minute the generator was lit five minutes away, and Philomena was with her.</p>
<p><b>Rafe</b> had restocked SP-1 that afternoon and stood to lose his contract. But he latched it at 2:12, and the bottler’s camera shows him starting a tray at 6:30, four minutes from SP-1, and again at 6:37.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Sat, April 18','Amity sees Gareth in Fallowmere with his partner and their two children.'),('April 20','She writes: tell Philomena before May 1, or she will.'),('Apr 23, 6:21','Gareth goes into SP-1 with Amity.'),('6:24','Amity logs her fuel check.'),('6:24 to 6:31','He strikes her from behind.'),('6:31','He lights the smoke generator.'),('6:33 to 6:34','He leaves and drops the latch.'),('6:47','He radios that a swarm drove her into SP-1.'),('6:52','Philomena lifts the latch and switches the generator off.')],['140px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,TI+': Case File '+CN),(OUT+'solution_'+VER,S,TI+': Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
