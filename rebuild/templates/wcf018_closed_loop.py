exec(open('lib.py').read().split('def nxt')[0])
CN='018'
OUT='../cases/WCF-018_The_Closed_Loop_'
VER='v4'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')

def plan():
    W,H=684,276;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f4f1ea','stroke="#cdbb9f"')
    s+=t(14,18,'BLUE CURRENT INDOOR AQUACULTURE FARM · GROW HALL AND SERVICE BLOCK · not to scale',10.5,'#2b211c','PM','start')
    s+=r(14,30,470,196,'#fff','stroke="#6b5c52" stroke-width="2"')+lab(249,44,'GROW HALL · no cameras',9,'#6b5c52')
    for i in range(8):
        x=26+i*57;hl=i==5
        s+=r(x,52,50,160,'#fde2e0' if hl else '#eef3f5',f'stroke="{"#7A161E" if hl else "#9db4bb"}" stroke-width="{3 if hl else 1.5}"')
        s+=f'<circle cx="{x+25}" cy="{96}" r="19" fill="#bcd3df" stroke="#2b4a5a" stroke-width="1.5"/>'+lab(x+25,100,f'T{i+1}',10,'#2b4a5a')
        s+=t(x+25,140,f'AISLE {i+1}',8.5,'#7A161E' if hl else '#2b211c')+lab(x+25,156,'C-12' if i<4 else 'C-14',8,'#6b5c52')+lab(x+25,170,'outlets',7.5,'#6b5c52')
    s+='<path d="M311 186 h50" stroke="#7A161E" stroke-width="3" stroke-dasharray="5 3"/>'+lab(336,204,'catwalk',8,'#7A161E')
    s+=r(494,30,176,56,'#fff','stroke="#6b5c52" stroke-width="2"')+t(582,54,'FARM OFFICE',9.5)+lab(582,70,'camera',8,'#6b5c52')
    s+=r(494,92,176,56,'#fff','stroke="#6b5c52" stroke-width="2"')+t(582,116,'FEED STORE',9.5)+lab(582,132,'badge reader · camera',8,'#6b5c52')
    s+=r(494,154,176,72,'#fff','stroke="#6b5c52" stroke-width="2"')+t(582,180,'PLANT ROOM',9.5)+lab(582,196,'water treatment',8,'#6b5c52')+lab(582,210,'no camera',8,'#6b5c52')
    s+='<path d="M484 60 h10 M484 120 h10 M484 190 h10" stroke="#2b211c" stroke-width="5"/>'
    s+=r(14,234,656,30,'#e9e3d6','stroke="#6b5c52"')+lab(342,253,'SITE FENCE · one gate for vehicles and people, with a camera and a pass log',9,'#6b5c52')
    return s+'</svg>'

def tankpic():
    s='<svg width="684" height="216" viewBox="0 0 684 216">'+r(0,0,684,216,'#f4f1ea','stroke="#cdbb9f"')
    s+=t(14,18,'WET AISLE 6 · TANK 6 AND ITS CONNECTIONS',10.5,'#2b211c','PM','start')
    s+='<path d="M40 50 h200 v130 h-200z" fill="#bcd3df" stroke="#2b4a5a" stroke-width="2.5"/>'+r(42,70,196,108,'#8fb5c8')+t(140,120,'TANK 6',16,'#1d3c4a')+lab(140,138,'42,000 L when full',9,'#1d3c4a')
    s+='<path d="M240 160 h70" stroke="#2b4a5a" stroke-width="8"/>'+r(310,140,84,40,'#fff','stroke="#2b211c" stroke-width="2"')+t(352,158,'P-6',11)+lab(352,172,'to filter loop',8)
    s+='<g transform="rotate(-8 420 140)">'+r(398,116,52,30,'#c8202a','rx="3"')+t(424,131,'LOCKED',8,'#fff')+t(424,141,'T. GREER',7,'#fff')+'</g>'
    s+='<path d="M140 180 v14 h300" stroke="#7a8a94" stroke-width="5" fill="none"/>'+lab(200,206,'drain valve',8,'#2b211c')
    s+=r(440,180,56,22,'#2f5fbf','rx="4" stroke="#1a2a5a" stroke-width="2"')+t(468,195,'PP-2',9,'#fff')
    s+='<path d="M496 192 C 540 192, 540 170, 580 172" stroke="#1d3c7a" stroke-width="4" fill="none" stroke-dasharray="1 0"/>'+'<circle cx="590" cy="174" r="10" fill="#555"/>'+lab(590,160,'floor drain',8)+lab(590,198,'to sewer',8)
    s+=r(510,56,84,40,'#fff','stroke="#2b211c" stroke-width="2"')+t(552,74,'WS-6',10)+lab(552,88,'outlet · C-14',7.5)+'<path d="M468 180 C 470 120, 500 100, 520 90" stroke="#222" stroke-width="2" fill="none"/>'
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#14232c','rx="6"')
    s+='<path d="M80 50 h220 v210 h-220z" fill="#1f3442" stroke="#8a9aa6" stroke-width="3"/>'+r(83,66,214,36,'#2f6a8a',' opacity=".25"')+r(83,102,214,155,'#2f6a8a')+''.join(f'<path d="M{90+i*40} 102 q10 -5 20 0" stroke="#7fb0c8" stroke-width="2" fill="none"/>' for i in range(5))
    s+='<path d="M300 66 h12 M300 102 h12" stroke="#d9b45a" stroke-width="2"/>'+t(318,70,'42,000 L',11,'#d9b45a','PM','start')+t(318,106,'36,120 L',11,'#ffd75e','PM','start')
    s+='<path d="M300 240 h80" stroke="#8a9aa6" stroke-width="10"/>'+r(380,214,80,52,'#2f5fbf','rx="6" stroke="#ffd75e" stroke-width="2"')+t(420,246,'PP-2',14,'#fff')
    s+='<g transform="rotate(-10 450 160)">'+r(380,130,140,56,'#c8202a','rx="4"')+t(450,156,'P-6 LOCKED',16,'#fff','BS')+t(450,176,'NO POWER',11,'#fff')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE CLOSED<br><span style="color:#c8202a">LOOP</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The normal pump was locked without power.<br>Nearly 6,000 liters still moved.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE TANK"),("5 CASE FILES","A TO E"),("5,880 LITERS","GONE"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A tank that kept its own levels. A circuit that kept its own meter.<br>Do the sums, find the minute the pump started, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Garrick Ashdown','Water-treatment operator','#f0cba8','#6a4a2a','short','Runs the plant room. Named on the farm’s permit as its certified water-treatment operator.'),
('Dalia Mercer','Farm manager','#c98f6a','#1a120c','long','Her bonus is paid only if the farm passes its closed-loop certification this month.'),
('Ruben Salgado','Night technician','#a8714c','#1a120c','beard','Talia’s audit had found oxygen checks logged under his name while he was off site.'),
('Cornelius Fane','Investor','#f2d2b6','#c0a060','short','His funding round depends on the certificate. Talia had refused to sign it early.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>Wet Aisle 6</h1>
<p>Blue Current raises fish indoors in a closed loop: its water is filtered and reused, and none is meant to leave the farm. On Saturday, December 19, 2026, environmental systems auditor <b>Talia Greer</b> was checking that claim. At 6:37 p.m. she was found dead on the floor of Wet Aisle 6, below the catwalk, <b>beside a portable pump that someone had connected to Tank 6 and run into the floor drain.</b></p>
<div class=n><b>What investigators know.</b> Talia fell from the catwalk, and she did not fall by accident (File C). The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out when the portable pump was started and stopped, who could have been in Wet Aisle 6 at those times, and who killed Talia, and why. Everything you need is in this file. A pencil helps.</p>'''))

P.append(page(3,f'''<div class=k>File A // The farm</div><h2 style="margin:6px 0 6px">Eight aisles, one gate</h2>
{plan()}
<div style="font-size:14px;margin-top:10px">
<p><b>The grow hall</b> has no cameras. It has three doors: to the farm office, to the feed store and to the plant room. The office and the feed store have cameras; the plant room does not.</p>
<p><b>Power.</b> The wet-side outlets in aisles 1 to 4 are on circuit C-12; those in aisles 5 to 8 are on circuit C-14. Transfer pump P-6, which normally moves Tank 6’s water into the filter loop, has its own circuit, C-11.</p>
<p><b>The site gate</b> is the only way on or off the site, on foot or by car.</p></div>
<p style="font-size:13.5px"><b>Master clock.</b> The tank level sensors, the circuit meters, the lockout log, every camera, the feed-store reader, the site gate and the radio log keep time from one clock.</p>'''))

lv=[('4:30','42,000'),('5:00','42,000'),('5:30','42,000'),('6:00','40,560'),('6:30','36,960'),('7:00','36,120')]
ld=[('4:00 to 4:15','0.28'),('4:15 to 4:30','0.09'),('4:30 to 5:45','0.00 in every interval'),('5:45 to 6:00','0.22'),('6:00 to 6:15','0.28'),('6:15 to 6:30','0.28'),('6:30 to 6:45','0.13'),('6:45 to 7:00','0.00')]
P.append(page(4,f'''<div class=k>File B // The water</div><h2 style="margin:6px 0 6px">What the tank and the meter recorded</h2>
{tankpic()}
<div style="display:flex;gap:18px;margin-top:8px"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Tank 6 level sensor · Dec 19</div>{tab(['Reading','Liters'],lv,['80px',None])}</div><div style="flex:1.3"><div class=k style="font-size:11px;margin-bottom:2px">Circuit C-14 · load above normal</div>{tab(['15 minutes','kWh'],ld,['110px',None])}</div></div>
<div style="display:flex;gap:18px;margin-top:4px">{doc('PORTABLE PUMP PP-2 · SPEC PLATE','Moves 120 liters a minute. Draws 1.1 kW, which is 0.275 kWh for every 15 minutes it runs. Starts and stops only with the switch on the pump itself. No timer. Its motor controller counts starts but not their times: <b>2 starts</b> on Dec 19.')}{doc('LOCKOUT LOG · P-6 · CIRCUIT C-11','4:45 p.m. Locked out for the audit with T. Greer’s padlock. Her only key was in her pocket. Not unlocked again on Dec 19.')}</div>'''))

P.append(page(5,f'''<div class=k>File C // Saturday evening</div><h2 style="margin:6px 0 6px">The audit alarm</h2>
{tab(['Time','Record'],[('4:00 to 4:20','Work order: R. Salgado drains quarantine tub Q-5 in Aisle 5 with portable pump PP-2 (2,400 liters).'),('4:45 p.m.','Lockout log: P-6 locked out by T. Greer.'),('5:29 p.m.','Radio log, G. Ashdown: “Starting my half-five walk-through.”'),('5:38 p.m.','Radio log, G. Ashdown: “Walk-through done. Back in the plant room.”'),('6:00 p.m.','Talia’s audit tablet: <b>“Tank 6 down 1,440 L since 5:30 while P-6 is locked out.”</b>'),('6:02 p.m.','Radio log, Talia: “Tank 6 is dropping with its pump locked out. I’m going to Aisle 6.”'),('6:09 p.m.','Radio log, Talia: “Someone has put a portable pump on Tank 6’s drain, running into the floor drain. I’m leaving it as it is and going up on the catwalk to check the manual gauge against the sensor.”'),('6:30 p.m.','Radio log: D. Mercer calls Talia for the half-hour check. No answer.'),('6:37 p.m.','D. Mercer finds Talia in Wet Aisle 6, switches the pump off and radios for help.')],['100px',None])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('AUDIT ALARM SETTINGS · DEC 19, 9:10 A.M.','“Alert the auditor if any tank whose pump is locked out falls by more than 1,000 L between two readings.” Set up by T. Greer and G. Ashdown.<br><b>Audit procedure:</b> leave any equipment as found, and check the sensor against the tank’s manual gauge on the upper catwalk before recording the finding.')}{doc('MEDICAL EXAMINER','She fell 4 meters from the catwalk onto the concrete. The rail is chest-high and the marks on her back show she was pushed. Death came after her 6:09 call and no later than 6:20.')}</div>
<div class=n style="margin-top:12px"><b>Note.</b> PP-2 was the only portable pump on site. After the Q-5 job, Ruben left it in Aisle 5 and never put it in the tool store.</div>'''))

mv=[('Dalia','Farm-office camera: at her desk without a break, 5:20 to 6:31. Leaves for the grow hall at 6:31.'),
('Ruben','Feed-store reader: in 5:40, out 6:25. Feed-store camera: loading feed carts, in view without a break, 5:40 to 6:25.'),
('Cornelius','Site gate: drives out 4:31. Drives back in 6:24.'),
('Garrick','His own handwritten round sheet (below). The plant room has no camera.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times. The round sheet is handwritten.</p>
<div class=k style="font-size:11px;margin-bottom:2px">Saturday Dec 19, evening</div>{tab(['Person','Record'],mv,['100px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('ROUND SHEET · G. ASHDOWN · DEC 19','<span style="font:700 18px/1.35 CV;color:#1d3c7a">5:30 walk-through, aisles 1-8. PP-2 running on T6, assumed maintenance.<br>5:45 plant room, filters.<br>6:00 ozone check.<br>6:15 plant room.</span>')}{doc('SITE GATE LOG · DEC 19, 4:00 TO 7:00 P.M.','4:31 C. Fane out (car) · 4:31 to 6:24 no other passes · 6:24 C. Fane in (car). Staff on site all afternoon: G. Ashdown, D. Mercer, R. Salgado, T. Greer.')}</div>'''))

st=[(0,"I walked the aisles at half five and that pump was already running on Tank 6. I thought Ruben had left it going after his job. After that I was in the plant room on the filters and the ozone until I heard Dalia on the radio."),
(1,"I was at my desk until Talia missed the half-six check. I went out and checked the aisles from 1 up. I found her in 6 and switched the pump off."),
(2,"I used PP-2 on Q-5 at four and left it in Aisle 5, switched off. From twenty to six I was loading feed carts. I never went near Aisle 6."),
(3,"I left at half four for a meeting in town and came back at about twenty-five past six. By then it was over.")]
P.append(page(7,f'''<div class=k>File E // Behind the audit</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('STATE WATER OPERATOR BOARD TO T. GREER · DEC 18','“Certificate WTO-3-48817 was issued in 2011 to a Mr P. Ibarra, now retired. We hold no certificate in the name of Garrick Ashdown.”')}{doc('E-MAIL · T. GREER TO G. ASHDOWN · DEC 18','“Please bring your original operator certificate to the close-out meeting at 7 p.m. tomorrow.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('BONUS LETTER · D. MERCER','“Your annual bonus will be paid only if Blue Current passes closed-loop certification in December.”')}{doc('AUDIT FINDING · T. GREER · DEC 17','“Oxygen checks for Dec 12 at 2, 3 and 4 a.m. are signed R. Salgado. The gate log shows him off site.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('E-MAIL · C. FANE TO T. GREER · DEC 16','“If you won’t sign before the 21st, my investors walk.”')}{doc('PERMIT CONDITION 4','“A certified water-treatment operator must be on staff at all times.”<br>Certified operator on record: G. Ashdown, certificate WTO-3-48817.')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['G. Ashdown','D. Mercer','R. Salgado','C. Fane']
grid='<table><tr><th>Suspect</th><th style="width:20%">Could start the pump at the right minute?</th><th style="width:20%">Master-clock record 6:09 to 6:20?</th><th style="width:20%">Statement fits the water?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Talia Greer?',1),('When did PP-2 start and stop on Tank 6? Show the numbers.',2),('Which statement do the tank and the meter prove false?',2),('How are the other three ruled out?',2),('Why did the killer want Talia dead, and why start the pump?',2)]
HT='<b>1.</b> At 120 liters a minute, how many minutes of pumping does each drop in Tank 6 need?<br><b>2.</b> Split the C-14 meter into two jobs. Which load was Ruben’s, and which was Tank 6?<br><b>3.</b> What brought Talia to Aisle 6, and who set it up? Which statement does the tank disprove?'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">SOME TRACKS<br><span style="color:#c8202a">LEAD NOWHERE</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 019</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE VANISHING LOT</div><div style="font:italic 20px/1.5 Lora">The paper log blames an SUV<br>that could not fit through the only approach.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Closed Loop</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS GARRICK ASHDOWN</div>
<p>Garrick’s operator certificate was not his, and Talia was going to ask for the original at 7 p.m. He had set up the alarm with her: more than 1,000 liters lost between readings would send her to the tank. He started PP-2 on Tank 6 at 5:48, so the 6:00 reading showed 1,440 liters gone, and claimed it had run since 5:30 to point at Ruben. When she climbed the catwalk, he pushed her.</p><h2>How you could prove it</h2>
{stp(1,'PP-2 ran once on Tank 6, for 49 minutes.','<p>Tank 6 fell 1,440 + 3,600 + 840 = 5,880 liters, which is 49 minutes at 120 a minute. The meter agrees: 0.22, 0.28, 0.28 and 0.13 kWh from 5:45 to 6:45. The controller counted 2 starts that day, and Ruben’s Q-5 job was one of them, so the Tank 6 run was a single start with no break.</p>')}
{stp(2,'It started at 5:48 and stopped at 6:37.','<p>After 6:30 the tank lost 840 liters, 7 minutes, so the pump stopped at 6:37, when Dalia switched it off. 49 minutes back from 6:37 is 5:48, which fits the 12 minutes (1,440 liters, 0.22 kWh) before 6:00. P-6 was locked out the whole time.</p>')}
{stp(3,'Garrick’s statement is false.','<p>He says PP-2 was running on Tank 6 on his walk-through, which his own radio calls put between 5:29 and 5:38. The tank was steady at 42,000 from 4:30 to 5:30, and C-14 drew nothing extra from 4:30 to 5:45. The earlier load, from 4:00 to 4:20, was Ruben’s <span style="white-space:nowrap">Q-5</span> job.</p>')}
{stp(4,'He is the only one who could be in the grow hall at 5:48 and at 6:09 to 6:20.','<p>PP-2 starts only with its own switch, so someone stood in Aisle 6 at 5:48. Dalia was on the office camera, Ruben on the feed-store camera and Cornelius off site. Garrick has only his own round sheet, and the plant room opens straight into the hall with no camera.</p>')}
{stp(5,'The motive is the certificate.','<p>His certificate number was someone else’s, the permit needs a certified operator, and Talia wanted the original at 7 p.m.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Ruben</b> had used PP-2 and left it in Aisle 5, and Talia had found oxygen checks recorded under his name while he was off site. But his job ended at 4:20, the meter shows nothing more until 5:45, and from 5:40 to 6:25 he is on the feed-store camera without a break.</p>
<p><b>Dalia</b> found the body and switched the pump off, and her bonus hung on the audit. But she is on the office camera from 5:20 until 6:31, which covers both the start of the pump and the fatal fall.</p>
<p><b>Cornelius</b> wanted the certificate signed early. But the gate log has him off site from 4:31 to 6:24, and the gate is the only way in.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Dec 18','The board tells Talia that Garrick’s certificate number belongs to someone else. She asks him to bring the original.'),('Dec 19, 9:10 a.m.','Garrick and Talia set up the tank alarm.'),('4:00 to 4:20','Ruben drains Q-5 with PP-2 and leaves it in Aisle 5.'),('4:45','Talia locks out P-6.'),('5:48','Garrick hooks PP-2 to Tank 6’s drain, plugs it into WS-6 and starts it.'),('6:00 to 6:09','The alarm sends Talia to Aisle 6. She finds the pump and climbs the catwalk.'),('6:09 to 6:20','Garrick pushes her from the catwalk and returns to the plant room. His round sheet claims the pump was already running at 5:30.'),('6:37','Dalia finds Talia and switches PP-2 off.')],['140px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,'The Closed Loop: Case File 018'),(OUT+'solution_'+VER,S,'The Closed Loop: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
