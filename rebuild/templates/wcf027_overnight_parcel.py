exec(open('lib.py').read().split('def nxt')[0])
CN='027'
OUT='../drafts/WCF-027_The_Overnight_Parcel_'
VER='v2'
TI='The Overnight Parcel'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
CASE='#3f4b57';WOOD='#c9a46a'
def crate(x,y,after=False,stamp='',w=300):
    # top view of open crate; x,y top-left; width 300 height 190
    s=r(x,y,300,190,WOOD,'stroke="#6b4a22" stroke-width="3"')+r(x+10,y+10,280,170,'#efe6cf','stroke="#6b4a22" stroke-width="1.5"')
    for i in range(8):
        cx=x+52+(i%4)*50;cy=y+20+(i//4)*80
        s+=r(cx,cy,44,70,CASE,'rx="3" stroke="#1d242b" stroke-width="1.5"')+r(cx+14,cy+4,16,5,'#9aa5ad','rx="2"')+lab(cx+22,cy+44,f'C{i+1}',10,'#fff')
    for k,sx in enumerate((x+18,x+256)):
        if not after: s+=r(sx,y+20,26,150,CASE,'rx="3" stroke="#1d242b" stroke-width="1.5"')+lab(sx+13,y+99,f'S{k+1}',10,'#fff')
        else: s+=r(sx+2,y+56,22,78,'#8e979c','stroke="#4a5258" stroke-width="1.5"')+r(sx+2,y+20,22,36,'#f0e6d0','stroke="#c9b89a" stroke-dasharray="3 2"')+r(sx+2,y+134,22,36,'#f0e6d0','stroke="#c9b89a" stroke-dasharray="3 2"')
    return s
def photo(after):
    W,H=330,262;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="border:6px solid #fff;outline:1px solid #b9a894;box-shadow:0 3px 8px #0003">'+r(0,0,W,H,'#d8d4cc')
    s+=r(8,8,W-16,22,'#111')+t(W/2,24,('06:10 · DAY EXAMINERS' if after else '23:50 · R. ACHEBE')+' · CX-31',10.5,'#ffd75e')
    s+=crate(15,40,after)
    s+=lab(W/2,246,('8 cases + 2 steel blocks in the side slots' if after else '10 cases: C1 to C8, side cases S1, S2'),9.5,'#2b211c')
    return s+'</svg>'
def plan():
    W,H=684,250;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f7f1e6','stroke="#cdbb9f"')
    s+=t(14,18,'GREYHAVEN CARGO CUSTOMS SHED · night layout · not to scale',10,'#2b211c','PM','start')
    s+=r(20,32,420,200,'#ece4d3','stroke="#2b211c" stroke-width="2.5"')
    s+=r(36,48,120,88,'#e3d9c4','stroke="#2b211c" stroke-width="2"')+''.join(f'<line x1="{36+k*12}" y1="48" x2="{36+k*12}" y2="136" stroke="#8a7a6a" stroke-width="1"/>' for k in range(1,10))+r(56,72,80,50,'#f7f1e6','stroke="#8a7a6a"')+lab(96,86,'BONDED',10)+lab(96,99,'CAGE B-3',10)+lab(96,114,'crate CX-31',8.5,'#7A161E')
    s+=r(150,80,8,24,'#c8202a')+lab(96,150,'one door · key lock',8,'#6b5c52')
    s+=r(196,52,118,80,'#f3ead9','stroke="#2b211c" stroke-dasharray="5 3"')+lab(255,72,'BUILD-UP AREA',9)+r(228,84,54,36,WOOD,'stroke="#6b4a22"')+lab(255,106,'OX-7',9,'#2b211c')
    s+=r(36,164,120,56,'#e3d9c4','stroke="#2b211c" stroke-width="2"')+lab(96,190,'SUPERVISOR',9)+lab(96,202,'OFFICE',9)
    s+=r(196,164,118,56,'#e3d9c4','stroke="#2b211c" stroke-width="2"')+lab(255,186,'CUSTOMS',9)+lab(255,198,'OFFICE',9)+lab(255,212,'seal dispenser',8,'#7A161E')
    s+=r(336,48,88,172,'#e9e2d2','stroke="#2b211c" stroke-width="2"')+lab(380,120,'EXAM',9)+lab(380,132,'BAY',9)+lab(380,150,'scale',8,'#6b5c52')
    s+='<path d="M440 132 H520" stroke="#2b211c" stroke-width="2" stroke-dasharray="6 4"/><path d="M440 70 H520" stroke="#2b211c" stroke-width="2" stroke-dasharray="6 4"/>'
    s+=r(524,44,146,56,'#dfe6ea','stroke="#2b211c" stroke-width="2"')+lab(597,66,'APRON · STAND 9',9)+lab(597,80,'flight GH-417',8.5,'#6b5c52')+lab(597,92,'out 04:10',8.5,'#6b5c52')
    s+=r(524,112,146,48,'#dfe6ea','stroke="#2b211c" stroke-width="2"')+lab(597,132,'RAMP OFFICE',9)+lab(597,146,'fixed radio',8.5,'#6b5c52')
    s+=r(524,172,146,48,'#dfe6ea','stroke="#2b211c" stroke-width="2"')+lab(597,192,'MAIN GATE BOOTH',9)+lab(597,206,'barrier button',8.5,'#6b5c52')
    s+='<path d="M440 196 H520" stroke="#2b211c" stroke-width="2" stroke-dasharray="6 4"/>'
    return s+'</svg>'
def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#e9e4da','rx="6"')
    s+=r(150,60,260,160,WOOD,'stroke="#6b4a22" stroke-width="4"')+''.join(f'<line x1="150" y1="{60+k*32}" x2="410" y2="{60+k*32}" stroke="#a9834a" stroke-width="2"/>' for k in range(1,5))
    s+=r(190,114,180,52,'#f3ead9','stroke="#2b211c" stroke-width="2"')+t(280,136,'CX-31 · 10 PROCESSOR CASES',10,'#2b211c')+t(280,156,'GROSS 150.0 KG',12,'#7A161E')
    s+=r(130,220,300,26,'#5f6b73')+r(240,250,80,30,'#111')+t(280,271,'150.0',16,'#7f7')
    s+='<g transform="rotate(-8 90 80)">'+r(30,40,120,60,'#f3ead9','rx="6" stroke="#c8202a" stroke-width="3"')+t(90,62,'23:50',12,'#7A161E')+t(90,88,'150.0 KG',20,'#2b211c','BS')+'</g>'
    s+='<g transform="rotate(7 470 80)">'+r(410,40,120,60,'#f3ead9','rx="6" stroke="#c8202a" stroke-width="3"')+t(470,62,'06:10',12,'#7A161E')+t(470,88,'150.0 KG',20,'#2b211c','BS')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE OVERNIGHT<br><span style="color:#c8202a">PARCEL</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The crate’s weight never changed.<br>Its contents did.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE SHED"),("5 CASE FILES","A TO E"),("150.0 KG","WEIGHED TWICE"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A sealed crate, a numbered seal, and four people on the night shift.<br>Weigh everything, number everything, then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Lennox Tarrant','Night cargo supervisor','#f0cba8','#4a3220','beard','Runs the shed and its night crew. Keeps the cage key and the night rota.'),
('Bettina Kovac','Forklift driver','#f2d2b6','#b5651d','long','Moves every pallet and crate. Rosalie had reported her for speeding on the apron.'),
('Idris Penrose','Airline loadmaster','#8d5a3b','#1a120c','short','Plans and checks the loading of each outbound flight. Rosalie had fined his airline.'),
('Carys Madoc','Security officer','#f0cba8','#2a1a10','bun','Works the main gate booth. Rosalie had complained that she waved lorries through unchecked.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>Ten cases in, eight out</h1>
<p>Flight GH-882 landed at Greyhaven Airport at 23:20 on Tuesday, December 15, 2026, carrying crate CX-31: ten cases of computer processors. Night customs examiner <b>Rosalie Achebe</b> counted them, sealed the crate and locked it in bonded cage B-3. At 03:40 the night duty manager found her dead inside the cage, killed by a single blow to the head. At 06:10 the day examiners weighed CX-31. It weighed exactly what it had weighed at midnight, but two of the ten cases were gone.</p>
<div class=n><b>What investigators know.</b> The killer is one of the four people below and acted alone. The person who emptied the crate also killed Rosalie.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out what replaced the cases, where the cases went, when the crate was opened and by whom. Everything you need is in this file.</p>'''))

walk=[('Supervisor office','1 minute'),('Customs office','2 minutes'),('Stand 9 (GH-417)','8 minutes'),('Main gate booth','9 minutes')]
P.append(page(3,f'''<div class=k>File A // The shed</div><h2 style="margin:6px 0 6px">A cage, a crate, a seal</h2>
{plan()}
<div style="display:flex;gap:18px;margin-top:12px;align-items:flex-start"><div style="flex:1;font-size:14px"><p><b>Cage B-3.</b> One door with a key lock. The lock logs every opening and closing, but not who opened it.</p>
<p><b>Customs seals.</b> A numbered plastic seal threads through the crate lid. Once closed, it can only be removed by cutting it, and it can’t be used again. Each seal must be written in the seal register with its crate.</p>
<p><b>The dispenser.</b> Seals come from a dispenser in the customs office, always the next number in order. It works with the duty card, kept on the office desk.</p></div>
<div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Fastest walk to cage B-3</div>{tab(['From','Time'],walk,['60%',None])}
<p style="font-size:13px"><b>Master clock.</b> The cage lock, dispenser, door badges, radio logger, forklift, aircraft computer and gate barrier all keep time from one clock. Times are 24-hour.</p></div></div>'''))

wt=[('Crate shell (empty)','26.0 kg'),('Foam lining','4.0 kg'),('Each processor case (C1 to C8, S1, S2)','12.0 kg'),('CX-31 weighed at 23:50 (exam bay scale)','150.0 kg'),('CX-31 weighed at 06:10 (exam bay scale)','150.0 kg')]
ox=[('Crate shell (empty)','24.0 kg'),('13 steel tooling blocks, stamped HALVERN','12.0 kg each'),('01:50, build-up scale, strapped (outbound crates are not sealed)','180.0 kg'),('03:05, Stand 9 scale, before loading','180.0 kg')]
P.append(page(4,f'''<div class=k>File B // The crate</div><h2 style="margin:6px 0 8px">Before and after</h2>
<div style="display:flex;gap:10px;justify-content:space-between">{photo(False)}{photo(True)}</div>
<div style="display:flex;gap:18px;margin-top:12px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">CX-31 · inbound · GH-882</div>{tab(['Item','Weight'],wt,['66%',None])}</div>
<div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">OX-7 · outbound · GH-417</div>{tab(['Item','Weight'],ox,['58%',None])}<p style="font-size:12.5px;margin-top:-4px">OX-7 stood in the build-up area from 01:50 to 02:50, when Bettina’s forklift took it to Stand 9. GH-417 left at 04:10 for Westmark with OX-7 on board. There were no other HALVERN blocks, or other 12.0-kg blocks, in the shed.</p></div></div>'''))

disp=[('GX-4409','21:40'),('GX-4410','22:15'),('GX-4411','22:52'),('GX-4412','23:45'),('GX-4413','01:20')]
reg=[('GX-4409','CX-22','21:46'),('GX-4410','CX-25','22:20'),('GX-4411','(no entry)',''),('GX-4412','CX-31','23:58'),('GX-4413','CX-40','01:27')]
door=[('21:38 to 21:42','R. Achebe'),('22:13 to 22:17','R. Achebe'),('22:49 to 22:55','L. Tarrant'),('23:44 to 23:47','R. Achebe'),('01:19 to 01:23','R. Achebe')]
P.append(page(5,f'''<div class=k>File C // The seals</div><h2 style="margin:6px 0 6px">Numbers in order</h2>
<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Seal dispenser log</div>{tab(['Seal','Dispensed'],disp)}</div>
<div style="flex:1.3"><div class=k style="font-size:11px;margin-bottom:2px">Seal register · R. Achebe</div>{tab(['Seal','Crate','Applied'],reg)}</div></div>
<div style="display:flex;gap:18px;align-items:flex-start;margin-top:4px"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Customs office door · badge log</div>{tab(['In to out','Badge'],door)}<p style="font-size:12.5px;margin-top:-4px">The office has one door. Nobody else badged in between 21:00 and 03:40.</p></div>
<div style="flex:1">{doc('RADIO LOGGER · RAMP OFFICE','22:50 to 22:53, fixed radio in the ramp office: “Ramp office, Achebe. Still waiting on GH-882, it’s running late.”')}<div style="height:10px"></div>{doc('CX-31 AT 06:10','The seal on the lid was <b>GX-4411</b>, closed and uncut. Seal GX-4412 was never found. Both blocks are stamped HALVERN.')}</div></div>'''))

cage=[('00:04','Opened (Rosalie and Bettina put CX-31 inside)'),('00:07','Closed'),('02:24','Opened'),('02:41','Closed'),('03:44','Opened by the duty manager (he saw her through the mesh at 03:40). Police guarded it from 03:50 on.')]
rad=[('02:26','Rosalie (handset)','“Control, Rosalie. The light’s on in cage B-3 and nobody’s on my list for it. Going to look.”'),('02:31','Control','“Rosalie, all OK?” No answer.')]
mv=[('Lennox','Supervisor office PC: logged in at 02:02; next activity an e-mail sent at 02:49. He says he was at his desk doing the rota the whole time.'),
('Bettina','Stand 9, loading GH-417. The forklift runs only with a driver on its seat, on her key card: lifts at 02:18, 02:25, 02:31, 02:37, 02:44.'),
('Idris','Stand 9, at GH-417’s cargo door. Each lift is confirmed on the aircraft loading computer with his PIN, at the cargo door, in the same minute as the lift: 02:18, 02:25, 02:31, 02:37, 02:44. The PIN pad is up at the cargo door, 4 m above the forklift seat.'),
('Carys','Main gate booth. The barrier rises only from the button inside the booth, and each rise is logged with a lorry pass: 02:20, 02:27, 02:33, 02:39, 02:46.')]
P.append(page(6,f'''<div class=k>File D // The night</div><h2 style="margin:6px 0 6px">Where everyone was</h2>
<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Cage B-3 lock log</div>{tab(['Time','Event'],cage,['60px',None])}</div>
<div style="flex:1.4"><div class=k style="font-size:11px;margin-bottom:2px">Radio logger</div>{tab(['Time','From','Words'],rad,['52px','86px',None])}</div></div>
<div class=k style="font-size:11px;margin:4px 0 2px">Alibi records · master clock</div>{tab(['Person','Record'],mv,['80px',None])}
<div style="display:flex;gap:18px;margin-top:8px">{doc('MEDICAL EXAMINER','A single blow to the head; death within moments. She died in the cage, after her 02:26 call.')}{doc('THE CAGE KEY','Two keys: one on Lennox’s belt, one in the customs office key box, which Rosalie used. Both were in place at 03:40; the duty manager used the office key at 03:44.')}</div>'''))

st=[(0,"I was in my office doing the rota from two until the e-mail went. I popped into the customs office at ten to eleven to leave a copy of it. I never went near B-3."),
(1,"I was on the forklift at Stand 9 all night, loading GH-417 with Idris. I moved OX-7 out at ten to three."),
(2,"I was at the cargo door confirming every load Bettina brought up."),
(3,"I was in the gate booth. Every lorry goes through my button.")]
P.append(page(7,f'''<div class=k>File E // Behind the shift</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('IN ROSALIE’S BAG · WRITTEN 01:30','“To the Duty Chief. I took money to sign a crate through tonight without counting it. I counted it instead, and photographed it. At six I will tell you everything, and who paid me.” Unsent.')}{doc('R. ACHEBE · BANK','Cash deposit, Dec 14: $3,000.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('R. ACHEBE · THREE REPORTS','To the apron manager: “B. Kovac, 38 km/h on the apron.” To GH Airline: “Fine: $40,000, manifest errors (loadmaster I. Penrose).” To security: “C. Madoc waved through two lorries unchecked.”')}{doc('CX-31 · CONSIGNMENT NOTE','Ten processor cases, C1 to C8 and S1, S2, each $48,000. Consignee collects 07:00.')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['L. Tarrant','B. Kovac','I. Penrose','C. Madoc']
grid='<table><tr><th>Suspect</th><th style="width:20%">Where, 02:24 to 02:41?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Statement fits the records?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Rosalie Achebe?',1),('What replaced the two side cases, and where did the cases go? Show the weights.',2),('What does seal GX-4411 prove, and about whom?',1),('How are the other three ruled out?',2),('What was the motive?',1)]
HT='<b>1.</b> Add up CX-31 at 23:50 and at 06:10. Where else in the shed are there 12.0-kg steel blocks, and did that crate’s weight change?<br><b>2.</b> A seal can’t be reused. When was the seal found on the lid taken from the dispenser, before or after GH-882 landed? Who was in the office then?<br><b>3.</b> After 00:07, when was the cage open? Check every record against that window, and the keys.'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">YOUR NEXT CASE<br><span style="color:#c8202a">IS ALREADY SEALED</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 028</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE FIFTH ACCORD</div><div style="font:italic 20px/1.5 Lora">Five vials reached the scoring desk.<br>Only four came from the candidate.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Overnight Parcel</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS LENNOX TARRANT</div>
<p>Lennox had paid Rosalie to sign CX-31 through uncounted. He swapped two processor cases for two steel blocks of the same weight from the outbound crate OX-7, and resealed the lid with a seal he had taken before the flight even landed. Rosalie had counted the crate after all, and she caught him in the cage.</p><h2>How you could prove it</h2>
{stp(1,'A swap, weight for weight.','<p>At 23:50: 26.0 + 4.0 + 10 × 12.0 = 150.0 kg. At 06:10: 26.0 + 4.0 + 8 × 12.0 + 2 steel blocks = 150.0 kg, so each block weighs 12.0 kg. The only 12.0-kg HALVERN blocks in the shed were in OX-7, standing beside the cage. OX-7 still weighed 180.0 kg at 03:05, so it had gained 24.0 kg for the 24.0 kg it lost: the two side cases went into OX-7 and flew to Westmark at 04:10.</p>')}
{stp(2,'The crate was opened after midnight.','<p>Rosalie sealed CX-31 with GX-4412 at 23:58, after her count. A seal can only be removed by cutting it, yet at 06:10 the lid carried GX-4411, uncut. So the crate was opened, GX-4412 cut off, and the lid resealed. Before the duty manager’s 03:44 discovery, the cage was opened only once after 00:07: from 02:24 to 02:41, the same minutes in which Rosalie went to look and died. Her 02:26 call shows someone was already inside with the light on. Nobody entered the customs office after 01:23, so its key stayed in the box: the 02:24 opening used the key on Lennox’s belt.</p>')}
{stp(3,'The seal was taken before the flight landed.','<p>GX-4411 left the dispenser at 22:52, half an hour before GH-882 landed at 23:20, and never went into the register. At 22:52 Rosalie was on the fixed radio in the ramp office, and the only badge in the customs office was Lennox’s, 22:49 to 22:55. He took the seal in advance, planning the swap.</p>')}''','SEALED SOLUTION'),
page(2,f'''{stp(4,'The other three were far from the cage.','<p>Bettina and Idris were at Stand 9, 8 minutes away: every lift from 02:18 to 02:44 needed a driver on the forklift seat and his PIN at the cargo door, 4 m above, in the same minute, never more than 7 minutes apart. Carys raised the barrier from inside the gate booth, 9 minutes away, at least every 7 minutes from 02:20 to 02:46. Lennox’s office is 1 minute from the cage, and nothing records him between 02:02 and 02:49.</p>')}
{stp(5,'Why.','<p>To silence his accomplice. Rosalie had taken $3,000 to sign CX-31 through uncounted. Instead she counted and photographed it, and at six she would name the man who paid her. When she walked in on the swap, he killed her.</p>')}
<h2 style="margin-top:12px">If you accused someone else</h2>
<p><b>Bettina</b> had been reported and moved OX-7, but only at 02:50, after the cage was shut, and from 02:18 to 02:44 she was loading at Stand 9.</p>
<p><b>Idris</b> faced a $40,000 fine, but his PIN confirmed every lift at GH-417’s cargo door, in the same minute as the forklift lift.</p>
<p><b>Carys</b> had been reported, but only the button inside the gate booth raises the barrier, and it rose at least every 7 minutes from 02:20 to 02:46.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('22:52','Lennox takes seal GX-4411 from the customs office dispenser.'),('23:50 to 00:07','Rosalie counts ten cases, seals the crate with GX-4412 and locks it in B-3.'),('02:24','Lennox opens the cage, cuts GX-4412 and swaps S1 and S2 for two blocks from OX-7.'),('02:26 to 02:41','Rosalie walks in on him. He kills her, reseals the lid with GX-4411 and locks the cage.'),('02:50 to 04:10','OX-7, with the two cases inside, goes to Stand 9 and flies to Westmark.'),('06:10','CX-31 still weighs 150.0 kg.')],['150px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,TI+': Case File '+CN),(OUT+'solution_'+VER,S,TI+': Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
