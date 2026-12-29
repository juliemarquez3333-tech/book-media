exec(open('lib.py').read().split('def nxt')[0])
CN='019'
OUT='../cases/WCF-019_The_Vanishing_Lot_'
VER='v4'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')

def box(x,y,w,h,name,sub,hl=False):
    return r(x,y,w,h,'#fde2e0' if hl else '#fff',f'stroke="{"#7A161E" if hl else "#6b5c52"}" stroke-width="2"')+t(x+w/2,y+h/2-2,name,9.5,'#7A161E' if hl else '#2b211c')+lab(x+w/2,y+h/2+12,sub,7.5,'#6b5c52')

def plan():
    W,H=684,300;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f4f1ea','stroke="#cdbb9f"')
    s+=t(14,18,'MERIDIAN CITY IMPOUND AND AUCTION YARD · not to scale',10.5,'#2b211c','PM','start')
    cx,cy=342,160
    spokes=[(96,62),(588,62),(600,160),(588,258),(342,272),(96,258)]
    s+=''.join(f'<path d="M{cx} {cy} L{x} {y}" stroke="#b9ad9a" stroke-width="16" stroke-linecap="round"/>' for x,y in spokes)
    s+=box(30,40,132,44,'ROW V','impounded cars · V-1 to V-20')
    s+=box(520,36,136,52,'BAY E','evidence vehicles · covered',True)
    s+=box(532,138,136,44,'ROW C','cars for collection')
    s+=box(520,236,136,44,'AUCTION LANE','auction office · camera')
    s+=box(276,250,132,40,'WASH BAY','camera')
    s+=box(30,236,132,44,'SITE GATE','camera · pass log')
    s+=r(272,126,140,68,'#fff','stroke="#2b211c" stroke-width="2.5"')+t(342,148,'TUG BAY',10)+lab(342,162,'charger for tug T-1',7.5,'#6b5c52')+t(342,180,'YARD OFFICE',9)+lab(342,191,'no camera',7.5,'#6b5c52')
    s+=lab(342,112,'every lane starts at the tug bay',8,'#6b5c52')
    return s+'</svg>'

def bayE():
    s='<svg width="684" height="250" viewBox="0 0 684 250">'+r(0,0,684,250,'#f4f1ea','stroke="#cdbb9f"')
    s+=t(14,18,'BAY E · SCENE PLAN, SEEN FROM ABOVE · 7:40 P.M.',10.5,'#2b211c','PM','start')
    s+=r(14,176,656,62,'#d9d2c4')+lab(520,212,'SERVICE LANE FROM THE TUG BAY',9,'#6b5c52')
    s+=r(40,30,604,146,'#ebe5d8','stroke="#6b5c52" stroke-width="2"')+lab(560,46,'BAY E floor (dusty)',8.5,'#6b5c52')
    s+='<circle cx="250" cy="176" r="9" fill="#e0b400" stroke="#222" stroke-width="2"/><circle cx="350" cy="176" r="9" fill="#e0b400" stroke="#222" stroke-width="2"/>'
    s+='<path d="M259 194 h82" stroke="#7A161E" stroke-width="1.5"/><path d="M259 190 v8 M341 190 v8" stroke="#7A161E" stroke-width="1.5"/>'+t(300,210,'1.85 m',11,'#7A161E')
    s+=lab(300,228,'gap between bollards: the only way in',8,'#7A161E')
    s+=lab(136,44,'on wheel chocks, no battery',7.5,'#2b211c')
    s+=r(88,52,96,56,'#7f8f9b','rx="10" stroke="#2b211c" stroke-width="2"')+t(136,85,'E-214',11,'#fff')
    s+='<path d="M270 172 C 268 130, 232 100, 196 94" stroke="#8a7a62" stroke-width="3" stroke-dasharray="6 4" fill="none"/><path d="M330 172 C 328 110, 262 70, 196 66" stroke="#8a7a62" stroke-width="3" stroke-dasharray="6 4" fill="none"/>'
    s+=lab(380,107,'two tyre tracks in the dust,',8.5,'#2b211c','start')+lab(380,120,'1.10 m apart, smooth tread,',8.5,'#2b211c','start')+lab(380,133,'in and back out; near E-214 they',8.5,'#2b211c','start')+lab(380,146,'overlap: it backed 1 m, then',8.5,'#2b211c','start')+lab(380,159,'drove 1 m forward again',8.5,'#2b211c','start')+'<path d="M376 115 h-48" stroke="#2b211c"/>'
    s+=r(184,64,8,22,'#e0b400','stroke="#7a6000"')+'<path d="M186 88 L150 124" stroke="#2b211c"/>'+lab(60,136,'yellow rubber smear on E-214’s',8,'#2b211c','start')+lab(60,148,'rear, 34 to 41 cm up',8,'#2b211c','start')
    s+='<path d="M196 112 l10 10 M206 112 l-10 10" stroke="#c8202a" stroke-width="3"/>'+lab(211,121,'Dara',8.5,'#c8202a','start')
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#1c1a18','rx="6"')
    s+=r(30,40,500,220,'#2a2622','stroke="#5a5048" stroke-width="2"')+''.join(r(50+i*64,60,46,24,'#3a342e') for i in range(7))
    s+='<circle cx="232" cy="226" r="13" fill="#e0b400" stroke="#111" stroke-width="3"/><circle cx="328" cy="226" r="13" fill="#e0b400" stroke="#111" stroke-width="3"/>'
    s+=r(176,108,208,92,'#5a6670','rx="14" stroke="#9aa6ae" stroke-width="3" opacity=".55"')+t(280,160,'V-77',30,'#c8ccd0','BS')
    s+='<g transform="rotate(-9 452 120)">'+r(396,96,120,48,'#c8202a','rx="4"')+t(456,118,'MOVEMENT',13,'#fff','BS')+t(456,136,'SLIP',13,'#fff','BS')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE VANISHING<br><span style="color:#c8202a">LOT</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The paper log blames an SUV<br>that could not fit through the only approach.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE YARD"),("5 CASE FILES","A TO E"),("6 LANES","ONE HUB"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A yard where every car is tagged and every meter is counted.<br>Measure every gap, read every record, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Mattias Royce','Night yard supervisor','#f0cba8','#4a3424','beard','Runs the yard at night from the yard office beside the tug bay. Night supervisor since 2019.'),
('Hamid Rostami','Yard hand','#b98060','#1a120c','short','Moves and washes cars. On the night shift since 2020. Drives the yard tug most evenings.'),
('Coralie Duval','Auction manager','#f2d2b6','#8a5a2a','long','Dara had pulled E-214 from Saturday’s sale and had already reported Coralie to the city once.'),
('Glenys Pardoe','Tow contractor','#e8b896','#9a9a9a','bun','Owns Pardoe Towing, which brings in most of the yard’s cars. Dara was checking her bills.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>Evidence Bay E</h1>
<p>Meridian City Impound and Auction Yard holds towed cars, sells the unclaimed ones and keeps police evidence vehicles under cover in Bay E. On Wednesday, December 23, 2026, at 7:26 p.m., evidence-release custodian <b>Dara Solis</b> was found dead <b>on the floor of Bay E, immediately behind Evidence Vehicle E-214.</b> A movement slip beside her said she had been moving impounded SUV <span style="white-space:nowrap">V-77</span> into the bay. It looked like a yard-vehicle accident.</p>
<div class=n><b>What investigators know.</b> Dara was struck by a slow-moving vehicle, and it was no accident (File C). The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out which vehicle really entered Bay E, when it went there, who was driving, and why. Everything you need is in this file. A pencil helps.</p>'''))

dist=[('Wash bay','120 m'),('Row V','150 m'),('Bay E','182 m'),('Row C','220 m'),('Site gate','260 m'),('Auction lane','300 m')]
P.append(page(3,f'''<div class=k>File A // The yard</div><h2 style="margin:6px 0 6px">Six lanes from one tug bay</h2>
{plan()}
<div style="display:flex;gap:18px;margin-top:8px"><div style="flex:1;font-size:14px">
<p><b>The lanes</b> run out from the tug bay like spokes, with no lanes joining them. A trip to two places therefore covers both round trips.</p>
<p><b>Yard tug T-1</b> is the only tug. It lives on its charger in the tug bay, beside the yard office, and anyone on staff can drive it. It has no key: a switch turns it on. Every tug trip runs to the end of a lane, where the cars stand, and back. Its odometer counts every meter driven, forward or in reverse.</p>
<p><b>The site fence</b> has one gate, for cars and people.</p></div>
<div style="flex:.8"><div class=k style="font-size:11px;margin-bottom:2px">Round trip from the tug bay</div>{tab(['To','Meters'],dist,[None,'90px'])}</div></div>
<p style="font-size:13.5px"><b>Master clock.</b> The tug’s controller, the vehicle tracker tags, Dara’s scanner, every camera, the site gate, the radio log and the yard-office printer keep time from one clock.</p>'''))

P.append(page(4,f'''<div class=k>File B // The scene</div><h2 style="margin:6px 0 6px">What was left in Bay E</h2>
{bayE()}
<div style="display:flex;gap:18px;margin-top:10px">{doc('INTAKE CARD · V-77 · TOWED IN MON DEC 21','2022 Halden Ridgeback SUV, black. Width 2.04 m with mirrors folded. Wheels 1.70 m apart, side to side. Front bumper black plastic, 52 to 68 cm above the ground. Parked Row V, space 12.')}{doc('YARD TUG T-1 · SPEC PLATE','Width 1.28 m. Wheels 1.10 m apart, side to side. Smooth solid tyres. Yellow rubber push bumper, 32 to 44 cm above the ground. Pushes cars that cannot drive.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MOVEMENT SLIP · FOUND ON THE FLOOR BESIDE DARA','Vehicle: V-77 · From: Row V-12 · To: Bay E<br>Driver: D. Solis · Time out: 6:40 p.m.<br>Reason: photographs under cover<br><span style="font-size:10.5px;color:#6b5c52">MCIY-F12 · printed 19:08 · yard office printer</span>')}{doc('TRACKER TAG · V-77 · DEC 23','Logs every ignition and every movement, plus a position ping every 10 minutes, 4:00 to 8:00 p.m. No ignition or movement events. Every ping: Row V, space 12.')}</div>'''))

P.append(page(5,f'''<div class=k>File C // Wednesday evening</div><h2 style="margin:6px 0 6px">The tug and the radio</h2>
<div class=k style="font-size:11px;margin-bottom:2px">Tug T-1 controller · every time it was switched on, Dec 23</div>
{tab(['On','Off','Odometer on','Odometer off','Work order'],[('5:40','5:51','48,021 m','48,321 m','WO-5512 · H. Rostami · move lot 88 to the auction lane'),('6:10','6:19','48,321 m','48,541 m','WO-5513 · M. Royce · battery check, car C-31, Row C'),('6:48','6:58','48,541 m','48,725 m','none'),('After 6:58','','','','Not switched on again until the police arrived')],['56px','56px','96px','104px',None])}
<div class=k style="font-size:11px;margin:10px 0 2px">Scanner, radio and printer</div>
{tab(['Time','Record'],[('4:50 p.m.','Dara pins a note on the yard-office hold board (File E).'),('6:46 p.m.','Dara’s scanner: tag of E-214 scanned in Bay E. Her last scan.'),('7:00 p.m.','Radio log, M. Royce: calls Dara for the seven o’clock check. No answer.'),('7:08 p.m.','Yard-office printer: form MCIY-F12, one copy.'),('7:26 p.m.','Radio log, C. Duval: “Dara’s hurt in Bay E. Get an ambulance.”')],['100px',None])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('MEDICAL EXAMINER','The vehicle struck her, backed off a little and drove forward again, crushing her against E-214’s rear. She died within minutes, between 6:40 and 7:15 p.m. The injuries are low on her legs.')}{doc('YARD RULE 7','Evidence vehicles never move under their own power. Only tug T-1 moves them, and only with a work order.')}</div>'''))

mv=[('Hamid','Wash-bay camera: washing auction cars, in view without a break, 6:02 to 7:15.'),
('Coralie','Auction-office camera: at her desk on a phone call with bidders, in view without a break, 6:30 to 7:22. Leaves the office at 7:22.'),
('Glenys','Site gate: drives her tow truck out at 6:20. Drives back in at 7:41.'),
('Mattias','No camera covers the yard office or the tug bay. His radio call at 7:00 does not say where he was.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
<div class=k style="font-size:11px;margin-bottom:2px">Wednesday Dec 23, evening</div>{tab(['Person','Record'],mv,['100px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('SITE GATE LOG · DEC 23, 5:00 TO 8:00 P.M.','6:20 G. Pardoe out (tow truck) · no other passes until 7:41 · 7:41 G. Pardoe in. Staff on site all evening: M. Royce, H. Rostami, C. Duval, D. Solis.')}{doc('WASH BAY AND AUCTION LANE','Lot 88 was in the auction lane by 5:51. The wash bay and the auction office are at the ends of their own lanes, away from Bay E.')}</div>'''))

st=[(0,"I took the tug once, at ten past six, to check C-31’s battery. From half six I was in the yard office on the night sheet. At about twenty to seven I saw Dara drive V-77 out of Row V towards Bay E. She wanted it under cover for photographs. At seven I called her for the check and got nothing."),
(1,"I took lot 88 to the auction lane at twenty to six and put the tug back on charge. After that I was washing cars until quarter past seven. I never went near Bay E tonight."),
(2,"I was on the phone with bidders from half six. At about twenty past seven I went to ask Dara why she had pulled E-214 from Saturday’s sale, and I found her."),
(3,"I towed V-77 in on Monday. It’s a big thing. I left at twenty past six for a breakdown on the ring road and came back at about twenty to eight.")]
P.append(page(7,f'''<div class=k>File E // Behind the hold</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('NOTE ON THE HOLD BOARD · D. SOLIS · DEC 23, 4:50 P.M.','“E-214 is off Saturday’s sale. Under the driver’s seat I found a yard gate fob, tag 31. E-214 was taken from this yard on the night of Oct 8, 2021 and found dumped the next day, after the Harlow Street hit-and-run. I’m taking the fob to the detectives at 9 a.m. tomorrow.”')}{doc('FOB REGISTER · TAG 31','Night-shift spare gate fob, kept in the night supervisor’s desk drawer. Reported lost Jan 2022, declaration signed M. Royce. Night staff in Oct 2021: M. Royce, H. Rostami.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('CITY COMPLAINT · D. SOLIS · DEC 14','“The auction manager sold two cars before their 30-day holds had ended.”')}{doc('BILLING REVIEW · D. SOLIS · DEC 18','“Pardoe Towing billed 11 tows in November with no gate record. Asking for her logs.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('ARCHIVED GATE RECORD · OCT 8, 2021','11:42 p.m. Vehicle exit: the car now held as E-214. Gate opened with staff fob 31. No release on record.')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['M. Royce','H. Rostami','C. Duval','G. Pardoe']
grid='<table><tr><th>Suspect</th><th style="width:20%">Free at the fatal time?</th><th style="width:20%">Master-clock record then?</th><th style="width:20%">Statement fits the records?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Dara Solis?',1),('Which vehicle struck her, and how do you know?',1),('When was that vehicle in Bay E? Show the numbers.',2),('How are the other three ruled out?',2),('Why did the killer want Dara dead, and whose statement is false?',2)]
HT='<b>1.</b> Compare V-77’s width with the bollard gap, then both vehicles with the tracks and the smear.<br><b>2.</b> Subtract the tug’s odometer readings. Which trip has no work order, and which lane is that distance?<br><b>3.</b> Check each suspect against the trip with no work order. When and where was the slip printed?'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">THE AIR<br><span style="color:#c8202a">GETS THINNER</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 020</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE MISSING ALTITUDE</div><div style="font:italic 20px/1.5 Lora">The check-in said Summit.<br>The pressure reading said Saddle.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Vanishing Lot</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS MATTIAS ROYCE</div>
<p>Dara had found fob 31, the spare from Mattias’s drawer that let E-214 out of the yard on the night of the 2021 Harlow Street hit-and-run, and was taking it to the detectives. At 6:48 Mattias drove tug T-1 from the tug bay beside his office into Bay E, crushed her against E-214 and drove back. Then he printed a movement slip that blamed V-77 and Dara herself.</p><h2>How you could prove it</h2>
{stp(1,'V-77 never entered Bay E.','<p>The only way in is the 1.85 m gap between the bollards, and V-77 is 2.04 m wide even with its mirrors folded. Its tracker logged no ignition and no movement, and every ping from 4:00 to 8:00 has it in Row V, space 12.</p>')}
{stp(2,'The tug did.','<p>The tracks are 1.10 m apart with a smooth tread: the tug’s wheels, not V-77’s (1.70 m). The yellow rubber at 34 to 41 cm matches the tug’s push bumper (32 to 44 cm); V-77’s bumper is black and higher. At 1.28 m wide, the tug fits through the gap.</p>')}
{stp(3,'It went there between 6:48 and 6:58.','<p>The three trips measure 300, 220 and 184 m. The first two match their work orders. The third has no work order. Bay E and back is 182 m, and the overlapping tracks add 1 m back and 1 m forward: 184. Any two lanes add up to at least 240. Dara scanned E-214 at 6:46, alive, just before; the tug was off at 6:58, so she did not drive it.</p>')}
{stp(4,'Only Mattias could have driven it.','<p>Hamid was on the wash-bay camera from 6:02 to 7:15, Coralie on the auction-office camera from 6:30 to 7:22, and Glenys was off site from 6:20 to 7:41. Mattias, in the yard office beside the tug bay, has no record. The 6:40 slip was printed there at 7:08, while the other three were on camera or off site.</p>')}
{stp(5,'His statement is false, and the fob is the motive.','<p>He says he watched Dara drive V-77 towards Bay E. Its tracker never moved, and it could not have fitted. Fob 31, which opened the gate for E-214 that night in 2021, lived in his desk drawer, and he signed the declaration that it was lost.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Hamid</b> drives the tug most evenings and was also on the night shift in 2021. But his only trip was the 5:40 auction-lane job (300 m), and from 6:02 to 7:15 he was on the wash-bay camera without a break.</p>
<p><b>Coralie</b> found Dara, and had reasons to resent her: E-214 and the city complaint. But she was on the auction-office camera from 6:30 to 7:22, which covers the 6:48 to 6:58 trip and the 7:08 slip.</p>
<p><b>Glenys</b> towed V-77 in and knew it well, and Dara was checking her bills. But the gate log has her off site from 6:20 to 7:41, and the gate is the only way in.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Oct 8, 2021','E-214 leaves the yard at night using fob 31 and is found dumped after the Harlow Street hit-and-run.'),('Dec 23, 4:50 p.m.','Dara pins her note about the fob on the hold board.'),('5:40 to 5:51','Hamid takes lot 88 to the auction lane with the tug (300 m).'),('6:10 to 6:19','Mattias’s Row C battery check (220 m).'),('6:46','Dara scans E-214 in Bay E.'),('6:48 to 6:58','Mattias drives the tug into Bay E, strikes Dara, backs 1 m, crushes her against <span style="white-space:nowrap">E-214</span> and drives back (184 m).'),('7:00','He calls her on the radio for the check, knowing she cannot answer.'),('7:08','He prints a slip saying Dara moved V-77 at 6:40, walks to Bay E and leaves it beside her.'),('7:26','Coralie finds Dara.')],['140px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
TI='The Vanishing Lot'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,TI+': Case File '+CN),(OUT+'solution_'+VER,S,TI+': Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)

