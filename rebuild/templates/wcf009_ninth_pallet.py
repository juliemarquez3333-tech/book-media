exec(open('lib.py').read().split('def nxt')[0])
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
def note(txt,w=520,rot=-1.4,bg='#fdf3b8',fs=23,pad='16px 24px',m='12px auto'):
    return f'<div style="margin:{m};width:{w}px;background:{bg};box-shadow:0 6px 14px #0003;transform:rotate({rot}deg);padding:{pad};font:700 {fs}px/1.32 CV;color:#1f2f57">{txt}</div>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
def clock(cx,cy,R,h,m):
    a=math.radians(m*6);b=math.radians(((h%12)+m/60)*30)
    s=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff" stroke="#222" stroke-width="{R/7:.2f}"/>'+''.join(f'<path d="M{cx+math.sin(math.radians(k*30))*R*.78:.1f} {cy-math.cos(math.radians(k*30))*R*.78:.1f} L{cx+math.sin(math.radians(k*30))*R*.92:.1f} {cy-math.cos(math.radians(k*30))*R*.92:.1f}" stroke="#222" stroke-width="{R/14:.2f}"/>' for k in range(12))
    s+=f'<path d="M{cx} {cy} L{cx+math.sin(b)*R*.5:.1f} {cy-math.cos(b)*R*.5:.1f}" stroke="#111" stroke-width="{R/6:.2f}" stroke-linecap="round"/><path d="M{cx} {cy} L{cx+math.sin(a)*R*.8:.1f} {cy-math.cos(a)*R*.8:.1f}" stroke="#111" stroke-width="{R/10:.2f}" stroke-linecap="round"/>'
CN='009'
OUT='../drafts/WCF-009_The_Ninth_Pallet_'
def stack(x,y,top='#e8dcc4',lab=True,s=1):
    g=f'<g transform="translate({x} {y}) scale({s})">'+r(-6,150,172,12,'#a5743f','stroke="#6b4a22"')+''.join(r(-2+k*42,162,24,8,'#a5743f') for k in range(4))
    for L in range(5):
        for c in range(4):
            g+=r(c*40,120-L*30,40,30,top if L==4 else '#e8dcc4','stroke="#8a7a62" stroke-width="1.5"')
        if lab: g+=t(-14,140-L*30,f'L{L+1}',10,'#6b5c52','PM','end','')
    return g+'</g>'
def plan():
    W,H=684,300;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#fbf6ee','stroke="#cdbb9f"')
    s+=t(14,18,'NORTHLINE COLD CHAIN · NIGHT FLOOR · not to scale',10.5,'#2b211c','PM','start')
    s+=r(14,30,130,80,'#e3eef5','stroke="#6b5c52" stroke-width="2"')+t(79,66,'FREEZER 1',12)+t(79,82,'probe station',8.5,'#6b5c52','PM','middle','')
    s+=r(14,190,130,90,'#e3eef5','stroke="#6b5c52" stroke-width="2"')+t(79,230,'FREEZER 4',12)+t(79,246,'brine blocks only',8.5,'#6b5c52','PM','middle','')
    s+=r(540,30,130,80,'#fff','stroke="#6b5c52" stroke-width="2"')+t(605,66,'DOCK OFFICE',12)+t(605,82,'camera',8.5,'#6b5c52','PM','middle','')
    s+=r(540,190,130,90,'#fff','stroke="#6b5c52" stroke-width="2"')+t(605,230,'BAY 2',12)+t(605,246,'truck loading',8.5,'#6b5c52','PM','middle','')
    s+=r(300,30,150,50,'#fff','stroke="#6b5c52" stroke-width="2"')+t(375,60,'AISLE 30',12)
    for i in range(9):
        x=170+i*38;s+=r(x,110,30,80,'#f1e9da' if i<8 else '#fde2e0','stroke="#6b5c52" stroke-width="1.5"')+t(x+15,155,str(i+1),12,'#c8202a' if i==8 else '#2b211c','BS')
    s+=t(323,104,'STAGING LANES 1 TO 9 · each with a floor scale',8.5,'#6b5c52','PM','middle','')
    s+=r(170,206,44,22,'#fff','stroke="#2b211c"')+t(192,221,'T-2',10)+t(192,240,'shared terminal + printer',7.5,'#6b5c52','PM','start','').replace('x="192"','x="170"')
    s+=f'<circle cx="530" cy="150" r="6" fill="#c8202a"/>'+t(530,138,'POST C',9.5,'#c8202a')
    s+=r(484,214,40,30,'none','stroke="#2a5aa8" stroke-width="2.5" stroke-dasharray="5 3"')+t(504,258,'BOX B',9.5,'#2a5aa8')
    s+='<path d="M494 150 q40 0 50 40" stroke="#555" stroke-width="2" fill="none" stroke-dasharray="3 3" marker-end="url(#ar)"/><defs><marker id="ar" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8z" fill="#555"/></marker></defs>'
    s+=t(556,124,'approved turn',8.5,'#555','PM','start','')
    return s+'</svg>'
cov='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#22272b','rx="6"')+r(0,250,560,50,'#3a4147')
cov+='<g transform="rotate(-9 280 250)">'+stack(190,80,'#e8dcc4',False,1.0)+r(186,74,168,158,'#dfeef7','opacity=".35"')+r(240,150,60,26,'#fff','stroke="#2b211c"')+t(270,169,'P-09',15,'#c8202a','BS')+'</g>'
cov+=r(410,40,120,56,'#111','rx="6"')+t(470,62,'LANE 9 SCALE',9,'#9fd8a5')+t(470,88,'??? kg',22,'#9fd8a5','PM')+'</svg>'
P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE 009</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE NINTH<br><span style="color:#c8202a">PALLET</span></div><div style="font:italic 21px Lora;margin-bottom:28px">A routine lift became fatal.<br>The pallet carried impossible weight.</div>{cov}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","NIGHT SHIFT"),("5 CASE FILES","A TO E"),("40 CASES","WEIGH EVERY ONE"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">Forty cases on the outside. Something else on the inside.<br>Read the scale, rebuild the stack, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']
crew=[('Marguerite Sandoval','Night shift lead','#e8b896','#3a2418','bun','Runs the floor. Dorian’s audit found her shift’s temperature logs filled in without readings; his report was due Friday.'),
('Kwame Adeyemi','Forklift operator','#7a4a32','#1a120c','short','Drove the lift that killed Dorian. Dorian had reported him twice for speeding; a third report would cost him his job.'),
('Ingrid Thorsby','Quality technician','#f0cba8','#c9a25a','long','Takes freezer temperature readings. Dorian’s audit listed her October probe readings as missing.'),
('Lyle Penhallow','Inventory clerk','#c98d64','#4a3020','beard','Counts stock across the building. Says he barely spoke to Dorian and was counting in Aisle 30 most of the evening.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>A lift gone wrong</h1>
<p>Northline Cold Chain stores and ships frozen food. On Wednesday, November 25, 2026, compliance auditor Dorian Reeve came in after hours to watch a routine forklift inspection. At 9:12 p.m., as the forklift lifted wrapped pallet P-09 from staging lane 9 and made its approved turn, the pallet slid off the forks and toppled. <b>It fell on Dorian, who was standing at Post C. He died at the scene.</b></p>
<div class=n><b>What investigators know.</b> The forklift’s own records show it followed the approved route at normal speed. P-09 had been changed on purpose before the lift. The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out what was done to P-09, when, and by whom, and how Dorian came to be standing in its path. Everything you need is in this file. A pencil and a calculator help.</p>'''))
walk=[('Freezer 4 → lane 9','1 min'),('Freezer 1 → lane 9 or T-2','4 min'),('Lane 9 → T-2','30 s'),('Dock office → lane 9','3 min'),('Aisle 30 → lane 9 or T-2','5 min'),('Lanes 1 to 3 → T-2','2 min')]
P.append(page(3,f'''<div class=k>File A // The floor</div><h2 style="margin:6px 0 6px">Nine lanes, two freezers</h2>
{plan()}
<div style="display:flex;gap:20px;margin-top:12px"><div style="flex:1;font-size:14px"><p><b>The pallets.</b> Every pallet in order 4471 is built the same way: <b>5 layers of 8 cases</b>, 40 cases in all, wrapped in film. Each case of frozen peas weighs <b>12 kg</b>. An empty pallet plus its wrap weighs <b>28 kg</b>.</p><p><b>Brine blocks.</b> The only other cases on the night floor are brine blocks, used for cold-room ballast. Each weighs <b>36 kg</b>, and they are kept only in Freezer 4.</p></div>
<div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Fastest tested walking times</div>{tab(['Route','Time'],walk,[None,'64px'])}<p style="font-size:12.5px;line-height:1.4">Same in both directions.</p></div></div>
<p style="font-size:13.5px"><b>Master clock.</b> The warehouse system runs the floor scales, freezer doors, hand scanners, forklift records, cameras and printers on one clock.</p>'''))
build=[(f'P-0{i}',f'8:0{i-1}' if i<10 else '',f'lane {i}','508 kg') for i in range(1,10)]
sc=[('8:10:00','508 kg','P-09 set down in lane 9'),('8:39:40','412 kg','Weight settles'),('8:44:50','700 kg','Weight settles'),('9:12:05','0 kg','P-09 lifted by forklift FL-3')]
P.append(page(4,f'''<div class=k>File B // Order 4471</div><h2 style="margin:6px 0 4px">Nine pallets, one scale log</h2>
<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Build record · weighed at the wrap station</div>{tab(['Pallet','Built','Staged','Weight'],build,['60px','60px','64px',None])}</div>
<div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Lane 9 floor scale</div>{tab(['Time','Reading','Note'],sc,['70px','70px',None])}<p style="font-size:12.5px;line-height:1.4">The scale records a weight once it has stayed steady for 60 seconds; the time shown is when that steady period began. A pallet being lifted off is recorded at once. Lanes 1 to 8 show no change between set-down and pickup.</p>
<div class=k style="font-size:11px;margin:6px 0 2px">How a pallet is built (side view)</div><svg width="300" height="190" viewBox="-30 -5 200 185">{stack(0,0)}</svg></div></div>
{doc('FORKLIFT FL-3 · LOAD SENSOR · 9:12:05','Load on forks: <b>700 kg</b>. Rated capacity: 1,200 kg. Lift height 15 cm. Turn begun 9:12:11 at walking pace. Load lost 9:12:13.')}'''))
P.append(page(5,f'''<div class=k>File C // The lift</div><h2 style="margin:6px 0 6px">What the crew found</h2>
<div style="display:flex;gap:18px">{doc('SCENE REPORT','P-09 burst on impact. Recovery crew counted <b>40 cases</b> in the wreck, many crushed beyond reading. The wrap had two layers: an inner film slit from top to bottom, and an outer film that was new. The original packing straps around the <b>bottom four layers</b> were intact and unbroken; only the top layer had been disturbed.')}{doc('BEHIND THE LANE 9 CURTAIN','Found stacked out of sight: <b>8 cases of frozen peas</b>, order 4471 labels, still cold, and a hand cart from Freezer 4. No other pallet in the order is short.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('SAFETY RECONSTRUCTION','Investigators repeated the turn with FL-3 and a matching 700 kg pallet. With the extra weight spread evenly, the load stayed put. With eight heavy cases in the top layer, the load shifted toward Post C and fell on the approved turn.')}{doc('MEDICAL EXAMINER','Crush injuries from the falling load. Death within minutes. No other injuries.')}</div>
<h2 style="margin:14px 0 4px">Where Dorian stood</h2>
<div style="display:flex;gap:18px">{doc('INSPECTION PLAN · EMAILED 4:15 P.M.','From M. Sandoval to D. Reeve.<br>“9:10 p.m. lift test, P-09, lane 9. Observer position: <b>Box B</b>, behind the turn.”')}{doc('SHEET IN DORIAN’S POCKET','Same plan, reprinted. One line changed:<br>“Observer position: <b>Post C</b>, for a closer view of the turn.”<br>Printer log: printed on <b>T-2</b> at <b>8:48:40 p.m.</b> T-2 has no log-in; anyone on the floor can use it.')}</div>
<p style="font-size:14px;margin-top:8px">Post C stands beside the lane 9 exit, on the outside of the turn. Box B is 6 m back, out of reach of any load on the turn.</p>'''))
mv=[('Marguerite','Dock office camera: at her desk on a video call with the day manager, 8:25 to 8:55 p.m., never out of view.'),('Kwame','FL-3 forklift record: seat occupied without a break 8:30 to 8:52, moving only between Bay 2 and lanes 1 to 3.'),('Ingrid','Probe log, Freezer 1: readings taken in person at 8:35:00, 8:38:10, 8:41:20, 8:44:30 and 8:47:40. Each reading needs the probe held in the freezer for 60 seconds.'),('Lyle','Hand scanner LP-2: eight scans in Freezer 4, 8:31:30 to 8:32:50, all “brine block 36 kg.” Next scan: 8:55:10 in Aisle 30. Battery at that scan: 84%. No faults logged.')]
fz=[('8:31:10','Freezer 4 door opens'),('8:33:20','Freezer 4 door closes'),('6:00 p.m.','Stock count: 120 brine blocks'),('10:30 p.m.','Stock count: 112 brine blocks. No issue or transfer recorded.')]
P.append(page(6,f'''<div class=k>File D // 8:30 to 8:55 p.m.</div><h2 style="margin:6px 0 6px">Where the suspects were</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
{tab(['Suspect','Record'],mv,['100px',None])}
<p style="font-size:13.5px;margin:6px 0 0"><b>Dorian Reeve</b> signed in at the front desk at 9:02 p.m.; he was not in the building before then.</p><div class=k style="font-size:11px;margin:10px 0 2px">Freezer 4 · door sensor and stock</div>{tab(['Time','Record'],fz,['100px',None])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('TIMED TEST BY INVESTIGATORS','Replacing the top layer of a wrapped pallet with 8 other cases, using a hand cart. Unwrapping and swapping the layer took a fit worker at least 7 minutes; rewrapping took 2 more.')}{doc('LANE 9 CAMERA','Out of service since Monday (ticket 318). No camera covers lanes 7 to 9, the curtain or <span style="white-space:nowrap">T-2</span>.')}</div>'''))
st=[(0,"I was on a call with the day manager from half eight until nearly nine. I wrote the plan with Box B in it. I didn’t change it, and I never told anyone to stand at Post C."),
(1,"I followed the route on the card, slow and steady. The pallet felt heavy on the lift, but under the limit. I didn’t see Dorian at Post C until it was too late."),
(2,"I was in Freezer 1 taking readings every three minutes. You can’t do those from anywhere else."),
(3,"I counted the brine blocks in Freezer 4 about half eight, then my scanner died, so I counted Aisle 30 by hand until about nine. Around five past nine Dorian asked if his sheet had printed. I took it off the T-2 tray and handed it to him.")]
P.append(page(7,f'''<div class=k>File E // Behind the shift</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('AUDIT DRAFT · D. REEVE','Night shift temperature logs, October: 31 entries in the same handwriting, no probe records to match. Shift lead M. Sandoval to respond by Friday.')}{doc('DISCIPLINE FILE · K. ADEYEMI','Speeding reports by D. Reeve: 12 Aug, 3 Oct. Note: “A third report means dismissal.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('AUDIT DRAFT, PAGE 2','Quality tech I. Thorsby: October Freezer 1 probe readings missing for 9 nights. She says the probe was faulty; the repair log agrees for 6 of the 9.')}{doc('HR NOTE · JULY','L. Penhallow asks not to be rostered on the same nights as D. Reeve. Reason given: “personal.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MESSAGE ON L. PENHALLOW’S PHONE · NOV 20','From Rosalind: “Lyle, our divorce is final. Dorian and I are getting married in the spring. Please stop calling him.”')}{doc('COMPLAINT · D. REEVE TO HR · NOV 23','“Lyle Penhallow has phoned me 14 times since Friday. I would like it to stop.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['M. Sandoval','K. Adeyemi','I. Thorsby','L. Penhallow']
grid='<table><tr><th>Suspect</th><th style="width:21%">Could reach lane 9?</th><th style="width:21%">Master-clock record?</th><th style="width:21%">Story holds?</th><th style="width:21%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Dorian Reeve?',1),('What was hidden in P-09, and how do the scale readings prove it?',2),('When was the pallet changed, and who had the opportunity?',2),('How was Dorian directed into the path of the falling load?',2),('Why did the killer want Dorian dead?',2)]
HT='<b>1.</b> Turn each change on the lane 9 scale into a number of cases.<br><b>2.</b> Only one place holds cases of that weight. Who was there, and when?<br><b>3.</b> Test every alibi against the minutes when P-09 was being changed.'
def hint():
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':648,'height':70},device_scale_factor=4)
        g.set_content(f'<style>{F}body{{margin:0;background:#fff}}div{{transform:rotate(180deg);font:15px/22px Lora;color:#2b211c;height:68px;width:648px}}</style><div>{HT}</div>');g.wait_for_timeout(300)
        d=base64.b64encode(g.screenshot(clip={'x':0,'y':0,'width':648,'height':68})).decode();b.close();return d
HI=hint()
P.append(page(8,f'''<h1 style="margin-top:0">Accusation report</h1><p class=i>Fill in the grid first. Then commit to a name before you open the solution.</p>{grid}
{"".join(f'<div style="margin-top:10px;font:700 20px BS;word-spacing:3px"><span style="display:inline-block;background:#7A161E;color:#fff;border-radius:50%;width:26px;height:26px;text-align:center;line-height:26px;font-size:16px;margin-right:8px">{i+1}</span>{q}</div>'+"<div class=ln></div>"*k for i,(q,k) in enumerate(qs))}
<div style="margin-top:12px;border:2px dashed #b99;padding:10px 16px"><div class=k style="font-size:11px;margin-bottom:6px">Stuck? Turn the page upside down for three hints.</div><img src="data:image/png;base64,{HI}" alt="Hint 1: Turn each change on the lane 9 scale into a number of cases. Hint 2: Only one place holds cases of that weight. Who was there, and when? Hint 3: Test every alibi against the minutes when P-09 was being changed." style="display:block;width:100%"></div>
<p class=c style="margin-top:12px;font-size:14px"><b>Ready?</b> Your sealed solution comes by email in three days.</p>'''))
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">THE WATER<br><span style="color:#c8202a">KEEPS RISING</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 010</div><div style="font:700 58px/1 BS;margin:12px 0 14px">THE WRONG TIDE</div><div style="font:italic 20px/1.5 Lora">A flooded-walkway story.<br>A tide that had not arrived.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')
def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-009 // Sealed solution</div><h1 style="margin-bottom:0">The Ninth Pallet</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS LYLE PENHALLOW</div>
<p>Lyle’s former wife, Rosalind, was planning to marry Dorian. Their divorce had just become final. Lyle swapped the top layer of P-09 for brine blocks, making the pallet dangerously top-heavy, then reprinted Dorian’s sheet so that he would stand at Post C, right where a sliding load would land.</p><h2>How you could prove it</h2>
{stp(1,'P-09 weighed 192 kg too much.','<p>40 cases × 12 kg + 28 kg = 508 kg, which is what every pallet weighed when built. At pickup P-09 weighed 700 kg.</p>')}
{stp(2,'The scale shows the hidden stack.','<p>At 8:39:40 the weight fell by 96 kg: eight 12 kg cases, one full layer. At 8:44:50 it rose by 288 kg: eight cases of 36 kg, and only brine blocks weigh 36 kg. The intact straps on the bottom four layers show the swap was the top layer. The 8 pea cases behind the curtain plus 40 in the wreck confirm it, and the reconstruction shows why it fell.</p>')}
{stp(3,'The brine blocks left Freezer 4 at 8:31 to 8:33.','<p>Freezer 4 opened 8:31:10 to 8:33:20, Lyle’s scanner read eight brine blocks inside it, and that night’s count fell from 120 to 112.</p>')}
{stp(4,'Only Lyle was free at lane 9.','<p>The work ran from about 8:34 to 8:47. Marguerite was on camera, Kwame in his forklift seat near Bay 2, and Ingrid back in Freezer 1, a 4-minute walk away, every three minutes. Lyle’s story fails: his “dead” scanner had 84% battery and no faults.</p>')}
{stp(5,'He put Dorian at Post C.','<p>The changed sheet printed at T-2 at 8:48:40, 30 seconds from lane 9. Marguerite and Kwame were on the record, Ingrid was 4 minutes away after her 8:47:40 reading, and Dorian hadn’t arrived. Lyle himself handed it to Dorian.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Kwame</b> drove the fatal lift, but his forklift record shows the approved route at walking pace, and from 8:30 to 8:52 he never left his seat or the Bay 2 and lanes 1 to 3 area.</p>
<p><b>Marguerite</b> wrote the plan and stood to lose most from Dorian’s audit, but she was on camera in the dock office from 8:25 to 8:55. Her plan put Dorian safely in Box B.</p>
<p><b>Ingrid</b> faced an awkward audit, but her five probe readings in Freezer 1, each needing her there for a full minute, leave no gap long enough to reach lane 9 and do 7 minutes of work.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('8:10','P-09 is staged in lane 9 at 508 kg.'),('8:31:10 to 8:33:20','Lyle loads eight brine blocks from Freezer 4, scanning them as a “count.”'),('8:34:20 to 8:44:50','At lane 9 he slits the wrap, takes off the top layer of peas and puts the brine blocks in its place.'),('8:45 to 8:47','He rewraps P-09 and hides the 8 pea cases behind the curtain.'),('8:48:40','At T-2 he reprints Dorian’s sheet with Post C.'),('8:55:10','He scans again in Aisle 30.'),('9:05','He hands Dorian the changed sheet.'),('9:12:13','On the approved turn the top-heavy load slides off and falls on Post C.')],['160px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_v3',P,'The Ninth Pallet: Case File 009'),(OUT+'solution_v3',S,'The Ninth Pallet: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
