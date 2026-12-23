exec(open('lib.py').read().split('def nxt')[0])
CN='010'
OUT='../drafts/WCF-010_The_Wrong_Tide_'
VER='v3'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
WATER='#cfe3ea';MUD='#d9cdb4'

def site():
    W,H=684,330;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,MUD,'stroke="#cdbb9f"')
    for k in range(40): s+=f'<path d="M{(k*53)%W} {(k*37)%H} q6 -6 12 0" stroke="#bfae8c" fill="none" stroke-width="1.2"/>'
    s+=t(14,20,'GRAYFEN SALT-MARSH PROJECT · SITE PLAN · not to scale',10.5,'#2b211c','PM','start')
    s+='<path d="M565 0 L602 0 C598 100 612 200 646 330 L604 330 C578 200 562 100 565 0z" fill="'+WATER+'" stroke="#8fb1bd" stroke-width="2"/>'+lab(600,250,'GRAYFEN CREEK',8.5,'#3d6b7a').replace('<text','<text transform="rotate(72 600 250)"')
    s+=r(14,40,140,190,'#efe6d2','stroke="#6b5c52" stroke-width="2"')+t(84,64,'FIELD STATION',12)+lab(84,78,'high ground',8.5,'#6b5c52')
    s+=r(30,92,54,40,'#fff','stroke="#2b211c"')+t(57,116,'OFFICE',9.5)+r(98,92,42,58,'#fff','stroke="#2b211c"')+t(119,118,'TOWER',9)+lab(119,132,'badge',8,'#6b5c52')+lab(119,142,'door',8,'#6b5c52')
    s+='<path d="M148 189 C250 222 400 222 494 182" stroke="#8fb1bd" stroke-width="15" fill="none"/>'+lab(320,236,'BOAT CHANNEL (kayak)',9,'#3d6b7a')
    s+=r(92,176,56,26,'#fff','stroke="#2b211c"')+t(120,193,'DOCK',9.5)+lab(120,214,'kayak rack',8,'#6b5c52')+lab(120,224,'+ launch',8,'#6b5c52')
    s+=f'<circle cx="154" cy="110" r="6" fill="#c8202a"/>'+lab(162,130,'GATE CAM',8.5,'#c8202a','start')
    s+='<path d="M154 110 H372" stroke="#6b4a22" stroke-width="9"/>'+lab(268,100,'BOARDWALK · deck 2.40 m',9,'#2b211c')
    s+=r(372,96,26,26,'#fff','stroke="#2b211c" stroke-width="2"')+t(385,90,'M-3',10)
    s+='<path d="M398 112 L494 162" stroke="#a5743f" stroke-width="7" stroke-dasharray="10 3"/>'+t(452,165,'M-4 WALKWAY',9,'#7A161E','PM','end')+lab(452,177,'deck 1.75 m',9,'#7A161E','end')
    s+=r(494,150,46,40,'#fff','stroke="#7A161E" stroke-width="3"')+t(517,175,'M-4',13,'#7A161E','BS')+lab(517,204,'platform + tide gauge',8,'#7A161E')+lab(517,214,'mudflat below: 0.90 m',8,'#7A161E')
    s+=r(612,30,64,40,'#fff','stroke="#2b211c" stroke-width="2"')+t(644,48,'SLUICE',9.5)+t(644,60,'HOUSE',9.5)
    s+='<path d="M540 160 C570 130 595 90 616 66" stroke="#2b211c" stroke-width="3" stroke-dasharray="2 5" fill="none"/>'+lab(616,104,'CREEK FORD',8.5,'#2b211c','start')+lab(616,114,'bed 1.00 m',8.5,'#2b211c','start')
    s+='<path d="M60 230 L196 298" stroke="#a5743f" stroke-width="5" stroke-dasharray="6 4"/>'+lab(150,262,'SPIT CAUSEWAY',8.5,'#2b211c','start')+lab(150,272,'crest 1.10 m',8.5,'#2b211c','start')
    s+=f'<ellipse cx="216" cy="306" rx="28" ry="12" fill="#c9bb98" stroke="#6b5c52"/>'+lab(216,309,'SPIT STAKE',8,'#2b211c')+lab(250,322,'mound 1.90 m',8,'#6b5c52','start')
    s+=lab(420,290,'open mudflat: soft, cannot be crossed on foot',8.5,'#6b5c52')
    return s+'</svg>'

TIDE=[('4:30',0.70),('5:00',0.85),('5:30',1.00),('6:00',1.20),('6:30',1.40),('7:00',1.60),('7:30',1.80),('8:00',1.95)]
def chart():
    W,H=330,250;x0,y0,x1,y1=46,14,316,214
    X=lambda i:x0+i*(x1-x0)/7; Y=lambda v:y1-(v-0.5)/1.6*(y1-y0)
    s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#fffdf8','stroke="#cdbb9f"')
    for v in (0.5,1.0,1.5,2.0): s+=f'<path d="M{x0} {Y(v):.1f} H{x1}" stroke="#e2d6c2"/>'+lab(x0-6,Y(v)+3,f'{v:.1f}',9,'#6b5c52','end')
    s+=f'<path d="M{x0} {y0} V{y1} H{x1}" stroke="#2b211c" fill="none" stroke-width="1.5"/>'
    s+='<polyline points="'+' '.join(f'{X(i):.1f},{Y(v):.1f}' for i,(_,v) in enumerate(TIDE))+'" fill="none" stroke="#2a5aa8" stroke-width="2.5"/>'
    s+=''.join(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="3.5" fill="#2a5aa8"/>'+lab(X(i),y1+14,tm,8.5,'#2b211c') for i,(tm,v) in enumerate(TIDE))
    s+=lab(x1,y1+28,'master-clock time (p.m.)',8,'#6b5c52','end')+lab(14,y0+100,'metres',8,'#6b5c52').replace('<text','<text transform="rotate(-90 14 114)"')
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#1f2a33','rx="6"')
    s+=''.join(f'<circle cx="{(k*97)%540+10}" cy="{(k*41)%120+10}" r="1.2" fill="#e9e4d6" opacity=".7"/>' for k in range(30))
    s+=r(0,200,560,100,'#2f4a57')+''.join(f'<path d="M{k*40} {214+(k%3)*18} q10 -5 20 0 t20 0" stroke="#7aa3b3" fill="none" stroke-width="1.5"/>' for k in range(14))
    s+='<path d="M40 150 H250" stroke="#c9a46b" stroke-width="8"/>'+''.join(r(48+k*40,150,5,110,'#8a6a40') for k in range(6))
    s+=r(250,126,120,26,'#c9a46b')+''.join(r(256+k*50,150,6,110,'#8a6a40') for k in range(3))+'<path d="M250 126 v-22 h120 v22" stroke="#c9a46b" stroke-width="3" fill="none"/>'
    s+=r(400,70,16,190,'#f2ead8','stroke="#222"')+''.join(r(400,80+k*18,8 if k%2 else 16,2,'#222') for k in range(10))+t(408,62,'GAUGE',10,'#f2ead8')
    s+=r(436,96,104,56,'#111','rx="6"')+t(488,116,'WALKWAY DECK',8,'#9fd8a5')+t(488,142,'1.75 m',20,'#9fd8a5')
    s+=t(146,140,'M-4 WALKWAY',11,'#f2ead8')+t(310,118,'M-4',14,'#f2ead8','BS')
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE WRONG<br><span style="color:#c8202a">TIDE</span></div><div style="font:italic 21px Lora;margin-bottom:28px">A flooded-walkway story.<br>A tide that had not arrived.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE MARSH"),("5 CASE FILES","A TO E"),("8 TIDE READINGS","CHECK EVERY ONE"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">One witness claims he saw her fall. Four people had reasons to want her gone.<br>Read the tide, walk the routes, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Wendell Ashby','Project director','#e8b896','#5a4636','short','Runs Grayfen. Sable’s new data said his marsh restoration had failed, and she planned to send it to the funders.'),
('Maren Tully','Sluice keeper','#c98d64','#2a1a10','bun','Works the tide gates on the creek. Sable had reported her for opening them without permission.'),
('Theo Lindqvist','PhD student','#f0cba8','#c9a25a','short','Sable supervised his thesis. Last week she refused to sign off one of his chapters.'),
('Callum Ferris','Field technician','#d9a57e','#3a2418','beard','Keeps the station running. Sable’s cousin. Says he was up in the observation tower all evening.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>Lost below M-4</h1>
<p>The Grayfen Salt-Marsh Project studies a tidal marsh from a small field station. On Tuesday, December 8, 2026, hydrologist <b>Dr. Sable Kent</b> went out alone to service the tide gauge at monitoring platform M-4. At 6:42 p.m. Callum Ferris radioed that he had seen her slip from the flooded M-4 walkway into the water. <b>At 7:05 the search party found her drowned on the mudflat directly below the platform.</b></p>
<div class=n><b>What investigators know.</b> The medical examiner’s findings (File C) do not fit an accident. Only Sable and the four people below were on the marsh that evening; the site gate log confirms it. The killer is one of the four and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out whether the marsh could have looked the way the witness described, how the killer reached M-4 and got back, and who it was. Everything you need is in this file. A pencil and a calculator help.</p>'''))

hts=[('Boardwalk deck, station to M-3','2.40 m'),('Spit stake mound','1.90 m'),('<b>M-4 walkway deck</b>, M-3 to M-4','<b>1.75 m</b>'),('Spit causeway crest','1.10 m'),('Creek ford bed','1.00 m'),('Mudflat below M-4','0.90 m')]
rt=[('Station gate → M-4, boardwalk + M-4 walkway','14 min','always (passes the gate camera)'),('Station → spit stake, spit causeway','6 min','only while water is below 1.10 m'),('Sluice House → M-4, creek ford','10 min','only while water is below 1.00 m'),('Station dock → M-4, kayak','8 min','only while water is 1.30 m or higher'),('Tower → dock','1 min','always')]
P.append(page(3,f'''<div class=k>File A // The marsh</div><h2 style="margin:6px 0 6px">Every way to M-4</h2>
{site()}
<div style="display:flex;gap:18px;margin-top:10px"><div style="flex:0 0 240px"><div class=k style="font-size:11px;margin-bottom:2px">Survey heights</div>{tab(['Feature','Height'],hts,[None,'74px'])}</div>
<div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Routes · fastest tested times</div>{tab(['Route','Time','Usable'],rt,[None,'66px','160px'])}</div></div>
<p style="font-size:13px;margin-top:2px">All heights and water levels in this file are in metres above the same survey mark, so they can be compared directly. A surface is under water when the water level is higher than it. Times were tested in both directions; kayak times include launching and landing. No boats are kept at the Sluice House. Once the water covers the ford or the causeway, the flood tide runs fast over it and the mud beneath turns soft: nobody can cross either one under water.</p>'''))

tr=[(a,f'{v:.2f} m') for a,v in TIDE]
P.append(page(4,f'''<div class=k>File B // The tide</div><h2 style="margin:6px 0 6px">The gauge at M-4</h2>
<p>The tide gauge on the M-4 platform records the water level every 30 minutes on the master clock. On December 8 the tide was rising all evening, from low water at 4:10 p.m. to high water at 9:40 p.m.</p>
<div style="display:flex;gap:20px;align-items:flex-start"><div style="flex:0 0 250px">{tab(['Time (p.m.)','Water level'],tr,['110px',None])}</div><div>{chart()}</div></div>
<div class=n><b>Engineer’s note.</b> Between two readings the water rises steadily. To find the level at a time in between, share out the rise evenly: for example, at 5:15 the level was halfway between 0.85 m and 1.00 m, which is 0.925 m.</div>
<div style="display:flex;gap:18px;margin-top:6px">{doc('MASTER CLOCK','The tide gauge, radios, gate camera, tower door, dock rack, vest trackers, sluice panel and office computer all keep time from the station’s master clock.')}{doc('WEATHER LOG','Calm, light wind from the west, no swell. Dusk at 5:20 p.m.; clear sky, half moon. The station floodlight lights the boardwalk and M-4 walkway.')}</div>'''))

rl=[('6:05','Sable (M-4)','“Gauge intake cleared. Starting the download. Back before seven.”'),('6:20','Theo (spit stake)','“I’m stuck on the spit mound, the causeway’s covered. Can someone fetch me later?”'),('6:42','Callum (tower)','“Sable’s gone in off the M-4 walkway! She slipped, water was right over the boards!”'),('6:44','Wendell (office)','“On my way.”'),('6:50','Maren (Sluice House)','“I can’t get across, the ford’s deep. Tell me what you need.”')]
P.append(page(5,f'''<div class=k>File C // The scene</div><h2 style="margin:6px 0 6px">What the search found</h2>
<div style="display:flex;gap:18px">{doc('SCENE REPORT','The search party (Wendell Ashby, Callum Ferris) ran out along the boardwalk and reached M-4 at 6:58. Sable was found at 7:05 face down on the mudflat directly below the platform. Her clipboard and a torch were on the platform. Sable had not logged out of the M-4 terminal.')}{doc('MEDICAL EXAMINER','Drowned in shallow water. <b>Fresh bruising on both upper arms</b>, the pattern left by hands gripping hard. No other injuries. Death between about 6:15 and 6:45 p.m.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('M-4 TERMINAL LOG','6:04:10 log-in: S. Kent<br>6:22:30 gauge download complete<br>6:52:30 session closed: no activity for 30 min<br>Sable always logged out by hand; this is the only time-out on record.')}{doc('KAYAK K2','Back in the dock rack when police arrived. Hull and paddle wet; fresh grey mud on the bow. The mud matches the mudflat at the foot of the M-4 ladder.')}</div>
<div class=k style="font-size:11px;margin:12px 0 2px">Radio log · every call is recorded with the handset and its location</div>{tab(['Time','Caller','Message'],rl,['56px','150px',None])}'''))

mv=[('Wendell','Office computer: video call with the funders, 6:00 to 6:43 p.m., his webcam showing him at the desk throughout.'),('Maren','Sluice panel (Sluice House, key turned in person): gate opened 6:18:40, gate closed 6:33:05. Radio from the Sluice House at 6:50.'),('Theo','Vest tracker: at the spit stake without a break, 5:41 to 7:30 p.m. Picked up there at 7:30 by the station launch.'),('Callum','Vest tracker: at the tower 5:58; no signal 6:03 to 6:39; at the tower again 6:39. He says the battery died.')]
gate=[('4:30','Maren walks out along the boardwalk.'),('4:48','Sable walks out along the boardwalk.'),('4:48 to 6:44','Nobody else passes, either way.'),('6:44','Wendell and Callum run out along the boardwalk.'),('7:22','Wendell returns alone.')]
dock=[('6:15:20','Kayak K2 taken from the rack.'),('6:36:10','Kayak K2 put back.'),('7:24','Launch out (W. Ashby, to fetch Theo).'),('7:41','Launch back.')]
P.append(page(6,f'''<div class=k>File D // 6:00 to 6:45 p.m.</div><h2 style="margin:6px 0 6px">Where the suspects were</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
{tab(['Suspect','Record'],mv,['90px',None])}
<div style="display:flex;gap:18px"><div style="flex:1"><div class=k style="font-size:11px;margin:6px 0 2px">Gate camera · boardwalk entrance</div>{tab(['Time','Seen'],gate,['96px',None])}</div><div style="flex:1"><div class=k style="font-size:11px;margin:6px 0 2px">Dock rack sensor</div>{tab(['Time','Record'],dock,['70px',None])}</div></div>
<div style="display:flex;gap:18px;margin-top:4px">{doc('TOWER DOOR · BADGE LOG','5:58:20 badge in: C. Ferris<br>6:39:00 badge in: C. Ferris<br>No other entries 5:00 to 7:00 p.m.<br><i>The door locks itself when it shuts. The badge reader is on the outside only and records every entry. Anyone inside can walk out without a badge.</i>')}{doc('DOCK','The dock is out of view of the gate camera. The rack needs no badge. Kayak K1 was out of service all day (split hull).')}</div>'''))

st=[(0,"I was on the funders’ call from six until Callum shouted. We ran out along the boardwalk together. At M-4 we were shining torches down at the water, looking for her."),
(1,"I helped Sable clear the gauge intake at M-4, then crossed the ford to the Sluice House at a quarter past five, before the tide covered it. After that I was stuck on my side. I ran the gates at 6:18 and 6:33, as scheduled."),
(2,"I walked out along the spit causeway at 5:35 to read the stake. I misjudged the tide and got stranded on the mound, so I radioed in and waited for the launch."),
(3,"I was in the tower from six. At about twenty to seven I saw Sable on the M-4 walkway with water washing over the boards. She slipped and went in. I radioed straight away. My tracker’s battery died around six.")]
P.append(page(7,f'''<div class=k>File E // Behind the evening</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('EMAIL · S. KENT TO W. ASHBY · DEC 8, 3:10 P.M.','“The plots are drowning, Wendell. The restoration has failed. The data goes to the funders on Monday, whatever you say.”')}{doc('INCIDENT REPORT · S. KENT · DEC 1','“The sluice gates were opened without permission on 9 nights, flooding the study plots. I recommend the sluice keeper’s contract is not renewed.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('NOTE TO T. LINDQVIST · DEC 2','“Theo, your chapter 3 numbers match the 2019 survey to the last decimal. I can’t sign this until you show me your field sheets.”')}{doc('LETTER IN SABLE’S BAG · PRYCE &amp; ABBOT, SOLICITORS','“Estate of your late uncle, Edmund Kent: Grayfen Farm passes to you. Clause 7: if you die before the estate is settled, expected in January, the farm passes instead to Mr Kent’s nephew, Callum Ferris.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('LETTER IN C. FERRIS’S LOCKER · NOV 30','From Saltmere Homes: “We repeat our offer of $3.1 million for Grayfen Farm, should it ever come into your hands.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['W. Ashby','M. Tully','T. Lindqvist','C. Ferris']
grid='<table><tr><th>Suspect</th><th style="width:21%">Way to M-4 at 6:15 to 6:45?</th><th style="width:21%">Master-clock record?</th><th style="width:21%">Story fits the tide?</th><th style="width:21%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Sable Kent?',1),('Could the M-4 walkway have been flooded at 6:40? Show the numbers.',2),('How did the killer reach M-4 and get back without passing the gate camera?',2),('Which record shows the killer left the place they claim to have been?',2),('Why did the killer want Sable dead?',2)]
HT='<b>1.</b> Find the water level at the moment each person describes, and compare it with the heights.<br><b>2.</b> After 5:30 only one route to M-4 avoids the camera. When could it be used?<br><b>3.</b> Some records only show when a person arrived. What happened in between?'
def hint():
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':648,'height':70},device_scale_factor=4)
        g.set_content(f'<style>{F}body{{margin:0;background:#fff}}div{{transform:rotate(180deg);font:15px/22px Lora;color:#2b211c;height:68px;width:648px}}</style><div>{HT}</div>');g.wait_for_timeout(300)
        d=base64.b64encode(g.screenshot(clip={'x':0,'y':0,'width':648,'height':68})).decode();b.close();return d
HI=hint()
P.append(page(8,f'''<h1 style="margin-top:0">Accusation report</h1><p class=i>Fill in the grid first. Then commit to a name before you open the solution.</p>{grid}
{"".join(f'<div style="margin-top:10px;font:700 20px BS;word-spacing:3px"><span style="display:inline-block;background:#7A161E;color:#fff;border-radius:50%;width:26px;height:26px;text-align:center;line-height:26px;font-size:16px;margin-right:8px">{i+1}</span>{q}</div>'+"<div class=ln></div>"*k for i,(q,k) in enumerate(qs))}
<div style="margin-top:12px;border:2px dashed #b99;padding:10px 16px"><div class=k style="font-size:11px;margin-bottom:6px">Stuck? Turn the page upside down for three hints.</div><img src="data:image/png;base64,{HI}" alt="Hint 1: Find the water level at the moment each person describes, and compare it with the heights. Hint 2: After 5:30 only one route to M-4 avoids the camera. When could it be used? Hint 3: Some records only show when a person arrived. What happened in between?" style="display:block;width:100%"></div>
<p class=c style="margin-top:12px;font-size:14px"><b>Ready?</b> Your sealed solution comes by email in three days.</p>'''))
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">EVERY STITCH<br><span style="color:#c8202a">HAS A TIME</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 011</div><div style="font:700 58px/1 BS;margin:12px 0 14px">THE FALSE HEM</div><div style="font:italic 20px/1.5 Lora">A sealed costume hem contains<br>a thread that arrived too late.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Wrong Tide</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS CALLUM FERRIS</div>
<p>Sable stood between Callum and Grayfen Farm. Under their uncle’s will the farm passed to Callum only if Sable died before the estate was settled in January, and a developer had already offered him $3.1 million for it. He slipped out of the tower, took a kayak to M-4 and drowned her, then invented a fall from a “flooded” walkway to make it look like an accident.</p><h2>How you could prove it</h2>
{stp(1,'The walkway was dry at 6:40.','<p>The water rose from 1.40 m at 6:30 to 1.60 m at 7:00, so at 6:40 it stood at about 1.47 m. The M-4 walkway deck is 1.75 m: 28 cm above the water. It did not go under until about 7:22. Callum could not have seen water washing over the boards.</p>')}
{stp(2,'Her death was no accident.','<p>Fresh grip bruises on both upper arms show someone held her hard, and her terminal timed out for the first time on record, so her work was cut short. At 6:25 the water over the mudflat below the platform was about 47 cm deep.</p>')}
{stp(3,'The killer came by kayak.','<p>The gate camera saw no one on the boardwalk 4:48 to 6:44. The ford closed once the water passed 1.00 m at 5:30, and the spit causeway at 5:45. The kayak channel opened at 6:15 (1.30 m), and K2 left the rack at 6:15:20 and came back at 6:36:10, with M-4 mud on its bow: 8 minutes each way leaves time at the platform.</p>')}
{stp(4,'Everyone else was pinned down.','<p>Wendell was on webcam until 6:43. Maren turned the sluice key at 6:18:40 and 6:33:05, cut off since 5:30 with no boat. Theo’s tracker never left the spit stake. The launch did not move until 7:24.</p>')}
{stp(5,'Callum left the tower.','<p>The tower door needs a badge only to get in. Callum badged in at 5:58:20 and again at 6:39:00, so he had walked out in between, while his tracker was “dead.” His claim that he was in the tower from six is false.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Wendell</b> had the most to lose from Sable’s data, but his webcam shows him at the office desk from 6:00 to 6:43, and the only boat he took out left at 7:24, after she was dead.</p>
<p><b>Maren</b> was the last person known to be with Sable, and her ford story is true: she set out at 5:15 with the water at about 0.93 m and was across by 5:25, before it reached the 1.00 m ford bed. But after 5:30 the ford was under water, the Sluice House has no boat, and her key turns at 6:18:40 and 6:33:05 put her there.</p>
<p><b>Theo</b>’s story also fits the tide: at 5:35 the water was about 1.03 m, under the 1.10 m causeway crest. Ten minutes later the causeway was covered, and his tracker kept him on the spit mound until 7:30.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('4:48','Sable walks out to M-4 along the boardwalk.'),('5:58:20','Callum badges into the tower.'),('6:03','His tracker goes silent.'),('6:15:20','He takes kayak K2 from the dock, as soon as the channel holds 1.30 m.'),('About 6:23','He reaches M-4 just after Sable’s download finishes at 6:22:30, and drowns her in the shallow water below the platform.'),('6:36:10','He puts K2 back at the dock.'),('6:39:00','He badges back into the tower; the tracker comes back on.'),('6:42','He radios his story of a slip from a flooded walkway.')],['120px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,'The Wrong Tide: Case File 010'),(OUT+'solution_'+VER,S,'The Wrong Tide: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
