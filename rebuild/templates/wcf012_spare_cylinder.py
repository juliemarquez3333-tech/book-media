exec(open('lib.py').read().split('def nxt')[0])
CN='012'
OUT='../drafts/WCF-012_The_Spare_Cylinder_'
VER='v3'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
GRN='#2f6f4e'

def cyl(x,y,collar,seal,stamp,tare,s=1,body=GRN):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+=r(-34,40,68,230,body,'rx="26" stroke="#1d3a2a" stroke-width="2"')+r(-34,40,68,40,'#f3f1ea','rx="26" stroke="#1d3a2a" stroke-width="2"')
    g+=r(-10,6,20,36,'#9aa3a8','stroke="#444" stroke-width="1.5"')+r(-18,0,36,10,'#7e878c','rx="3"')+r(10,14,18,8,'#9aa3a8','stroke="#444"')
    g+=f'<ellipse cx="0" cy="44" rx="30" ry="7" fill="#fff" stroke="#222" stroke-width="1.5"/>'
    g+=r(-30,38,60,16,'#fffbe8','stroke="#222" stroke-width="1.2" rx="3"')+''.join(r(-26+i*4,41,2 if i%3 else 1,8,'#222') for i in range(6))+t(12,50,collar,8,'#222')
    g+=f'<circle cx="-30" cy="58" r="5" fill="#c8202a" stroke="#511"/>'+t(-30,74,seal,7,'#7A161E')
    g+=t(0,94,stamp,9,'#3a3a3a','PM','middle','font-weight="700" opacity=".85"')+(t(0,105,'TARE '+tare,7.5,'#3a3a3a','PM','middle','opacity=".85"') if tare.strip() else '')
    return g+'</g>'

def plan():
    W,H=684,262;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#fbf6ee','stroke="#cdbb9f"')
    s+=t(14,18,'MERIDIAN MEDICAL GAS DEPOT · GROUND FLOOR · not to scale',10.5,'#2b211c','PM','start')
    s+=r(14,120,656,36,'#efe6d2','stroke="#6b5c52"')+lab(342,142,'CORRIDOR (no cameras)',10,'#6b5c52')
    top=[(14,'FILL ROOM','terminal · no camera'),(178,'STAGING AREA','seal dispenser · no camera'),(342,'TEST BAY 2','camera'),(506,'DIRECTOR’S OFFICE','phone log')]
    bot=[(14,'RETURNS CAGE','collar scanner'),(178,'LOCKERS',''),(342,'LOADING DOCK','camera'),(506,'CONFERENCE ROOM','camera')]
    for x,n,sub in top:
        hot=n=='STAGING AREA'
        s+=r(x,30,164,90,'#fde2e0' if hot else '#fff',f'stroke="{"#7A161E" if hot else "#6b5c52"}" stroke-width="{3 if hot else 2}"')+t(x+82,72,n,11.5,'#7A161E' if hot else '#2b211c')+lab(x+82,88,sub,8.5,'#6b5c52')
    for x,n,sub in bot: s+=r(x,156,164,90,'#fff','stroke="#6b5c52" stroke-width="2"')+t(x+82,198,n,11.5)+lab(x+82,214,sub,8.5,'#6b5c52')
    s+=r(206,96,108,16,'#fff','stroke="#7A161E"')+lab(260,108,'rack S1 · S2',8,'#7A161E')
    s+=r(398,96,52,16,'#fff','stroke="#2b211c"')+lab(424,108,'test stand',7.5)+r(460,94,4,24,'#7fa7c9')+lab(468,104,'glass',7,'#4a6a85','start')+lab(468,113,'screen',7,'#4a6a85','start')
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#1f2a26','rx="6"')
    s+=r(0,262,560,38,'#2c3a34')
    s+=cyl(200,10,'R-4471','','',' ',1.0)+cyl(360,10,'F-0912','','',' ',1.0)
    s+='<g transform="rotate(-6 470 70)">'+r(410,44,120,52,'#fffbe8','stroke="#a08a40" stroke-width="2"')+t(470,64,'RETURN · 7 BAR',10,'#6b5520')+t(470,84,'SPARE · FULL',10,'#6b5520')+'</g>'
    s+=t(90,140,'?',90,'#c8202a','BS')
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE SPARE<br><span style="color:#c8202a">CYLINDER</span></div><div style="font:italic 21px Lora;margin-bottom:28px">A fatal regulator failure.<br>The “full” cylinder was already spent.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE DEPOT"),("5 CASE FILES","A TO E"),("2 CYLINDERS","WEIGH BOTH"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A barcode says one thing. A scale says another.<br>Read the stamps, check the seals, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Petra Vasko','Fill-line supervisor','#e8c0a0','#4a2e1e','bun','Runs the fill room and filled the depot’s full cylinders before dawn that day. Lin had queried some of her department’s fill records.'),
('Gustav Achterberg','Quality inspector','#f0d0b0','#c9b48a','short','Signs off returned cylinders at intake. Lin’s draft report said he had signed checks he never did.'),
('Joaquin Reyes','Yard hand','#b07850','#1a120c','beard','Moves cylinders around the depot. Lin had reported him for driving a forklift through a walkway.'),
('Celia Brandt','Sales manager','#e6b896','#8a4a2a','long','Looks after the St. Brigid’s Hospital contract. Lin wanted it suspended until her audit was finished.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>Test Bay 2</h1>
<p>Meridian Medical Gas Depot fills, checks and delivers oxygen cylinders to hospitals. On Tuesday, December 15, 2026, at 10:03 a.m., safety inspector <b>Lin Torrance</b> fitted a test regulator to a cylinder in Test Bay 2 and opened the valve, in front of eight trainees. <b>The regulator burst apart and struck her. She died at the scene.</b></p>
<div class=n><b>What investigators know.</b> The test regulator was built only for nearly empty cylinders. The cylinder on the stand wore the barcode collar of a nearly empty hospital return, but the lab says it was close to full (File C). Someone arranged that. The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out which cylinder was really on the test stand, when and how it got there, who arranged it, and why. Everything you need is in this file. A pencil and a calculator help.</p>'''))

walk=[('Fill room','1 min'),('Test Bay 2','1 min'),('Director’s office','2 min'),('Loading dock','3 min'),('Conference room','3 min'),('Returns cage','4 min')]
P.append(page(3,f'''<div class=k>File A // The depot</div><h2 style="margin:6px 0 6px">How a cylinder is known</h2>
{plan()}
<div style="display:flex;gap:20px;margin-top:12px"><div style="flex:1;font-size:14px">
<p><b>Barcode collar.</b> A plastic ring on the neck with a barcode (for example R-4471). Every scan reads the collar, not the cylinder. Collar numbers for planned jobs are reserved the working day before; the cylinder gets its collar when it is processed. A collar can come off only by cutting its crimp seal, and putting a collar back on needs a new seal.</p>
<p><b>Crimp seals.</b> Each area has its own dispenser, which gives out numbered seals in order (the staging area’s are ST-numbers). The dispenser logs the time each seal is given out, but not who took it.</p>
<p><b>Stamped serial and tare.</b> Pressed into the steel shoulder when the cylinder was made: its serial (for example M-1735) and its empty weight, the <i>tare</i>. These never change.</p></div>
<div style="flex:0 0 210px"><div class=k style="font-size:11px;margin-bottom:2px">Walk to the staging rack</div>{tab(['From','Time'],walk,[None,'62px'])}<p style="font-size:12.5px;line-height:1.4">Fastest tested times. Same in both directions.</p></div></div>
<p style="font-size:13.5px"><b>Master clock.</b> Cameras, scanners, seal dispensers, the fill-room terminal, phones and e-mail all keep time from one clock.</p>'''))

bay=[('9:31','J. Reyes wheels in a cylinder wearing collar R-4471 and stands it on the test stand. Collar scanned into Test Bay 2. He leaves at 9:32.'),
('9:32 to 9:56','Nobody in the bay. The cylinder is in view the whole time.'),
('9:56','Lin Torrance enters. 9:58: the eight trainees sit down behind the glass screen.'),
('10:03','Lin fits the LP-20 test regulator and opens the valve. The regulator bursts. A trainee closes the cylinder valve 35 seconds later.')]
P.append(page(4,f'''<div class=k>File B // The demonstration</div><h2 style="margin:6px 0 6px">Ten o’clock, Test Bay 2</h2>
<div style="display:flex;gap:18px">{doc('DEMO SET-UP SHEET · POSTED ON THE STAGING BOARD · DEC 14','Regulator demonstration for new trainees. Tuesday 10:00, Test Bay 2.<br><b>Demonstrator: H. Lomax</b> (depot director).<br>Demo cylinder: hospital return R-4471, about 7 bar. LP-20 test regulator: <b>for returns only, never above 20 bar.</b><br>Training display: full spare F-0912 on staging rack S1, for the trainees’ cylinder-identification exercise after the demo.<br>J. Reyes to bring R-4471 into the bay at 9:30.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('PHONE LOG · DIRECTOR’S OFFICE','9:47 to 10:21 a.m. H. Lomax on a call with St. Brigid’s Hospital.')}{doc('E-MAIL · H. LOMAX TO L. TORRANCE · 9:50 A.M.','“St. Brigid’s are on the line about the contract and I can’t get away. Could you run the 10:00 demo for the trainees? The sheet is on the board.”<br>Reply, 9:51: “Will do.”')}</div>
<div class=k style="font-size:11px;margin:12px 0 2px">Test Bay 2 camera · fixed, covers the whole bay</div>{tab(['Time','What it shows'],bay,['90px',None])}
<div style="display:flex;gap:18px;margin-top:4px">{doc('MEDICAL EXAMINER','Struck on the head by the regulator body when it burst. Death at once, at 10:03 a.m.')}{doc('SCENE NOTE','The LP-20 was in normal working order before the demo (service tag, Dec 11). It failed because far more pressure reached it than it was built for.')}</div>'''))

lab2=[('On the test stand','R-4471','ST-62','M-2208','14.6 kg','17.3 kg','193 bar'),('On the staging rack','F-0912','ST-63','M-1735','13.9 kg','14.0 kg','7 bar')]
P.append(page(5,f'''<div class=k>File C // The lab</div><h2 style="margin:6px 0 6px">Two cylinders, weighed and read</h2><p class=i style="margin-bottom:6px">Both seized at 10:40 a.m. Nobody else had touched either one since 10:03.</p>
{tab(['Where found','Collar','Seal on collar','Stamped serial','Stamped tare','On the scale','Lab gauge'],lab2,['130px',None,None,None,None,None,None])}
{doc('LAB NOTE · READING A CYLINDER','The oxygen inside weighs: <b>scale weight minus stamped tare.</b> For these 10-litre cylinders a full fill, 200 bar, is <b>2.8 kg</b> of oxygen, and pressure goes up and down in step with it: 1.4 kg is about 100 bar, 0.1 kg about 7 bar. The cylinder on the stand lost a little gas in the 35 seconds before its valve was closed.')}
<h2 style="margin:16px 0 6px">The paper trail</h2>
<div style="display:flex;gap:18px">{doc('ST. BRIGID’S HOSPITAL · RETURN NOTE · DEC 14','Cylinder returned for refill. Collar R-4471. Shoulder stamp M-1735. Residual pressure 7 bar. Signed, ward stores.')}{doc('RETURNS CAGE · INTAKE LOG · DEC 15','7:10 a.m. Collar R-4471 scanned in. Shoulder stamp checked against the return note. Residual 7 bar. New seal RC-141 fitted. <i>G. Achterberg.</i>')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('FILL ROOM · FILL LOG · DEC 15','6:10 a.m. Shoulder stamp M-2208 filled to 200 bar. New collar F-0912 fitted, seal <span style=white-space:nowrap>FR-530</span>. Marked: spare, full. <i>P. Vasko.</i>')}{doc('STAGING RACK · SCAN LOG · DEC 15','8:31 a.m. F-0912 scanned onto rack S1.<br>8:32 a.m. R-4471 scanned onto rack S2.<br><i>Both brought from their rooms by J. Reyes.</i>')}</div>'''))

dis=[('ST-58','7:55 a.m.'),('ST-59','8:20 a.m.'),('ST-60, ST-61','8:41 a.m.'),('ST-62','9:12 a.m.'),('ST-63','9:13 a.m.'),('ST-64','11:05 a.m. (police test)')]
mv=[('Petra','Fill room, alone. No camera. Fill-room terminal: certificates entered at 9:04, 9:24 and 9:33 a.m.'),
('Gustav','Returns-cage scanner: auditing the cage, one collar scanned every 1 to 2 minutes, without a gap, from 9:00 to 9:26 a.m.'),
('Joaquin','Loading-dock camera: unloading a lorry by forklift, in view the whole time, 8:50 to 9:26 a.m. Then the 9:31 scan in Test Bay 2 (File B).'),
('Celia','Conference-room camera: on a video call with St. Brigid’s Hospital, never out of view, 9:00 to 9:40 a.m.')]
P.append(page(6,f'''<div class=k>File D // The morning</div><h2 style="margin:6px 0 6px">Seals and movements</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
<div style="display:flex;gap:20px"><div style="flex:0 0 250px"><div class=k style="font-size:11px;margin-bottom:2px">Staging-area seal dispenser</div>{tab(['Seal','Given out'],dis,['110px',None])}</div>
<div style="flex:1">{doc('TIMED TEST BY INVESTIGATORS','Cutting the seals on two collars, swapping the collars between two cylinders and crimping two new seals took a practised worker <b>at least 6 minutes</b>, start to finish. The collars are stiff; it cannot be done one-handed or while walking.')}
<div style="height:10px"></div>{doc('STAGING-AREA NOTE','Seals ST-58 to ST-61 are on four other cylinders that went out on the 9:00 lorry. No other seal was given out that morning. Nobody but J. Reyes scanned anything at the rack.')}</div></div>
<div class=k style="font-size:11px;margin:14px 0 2px">Where everyone was, 9:00 to 9:31 a.m.</div>{tab(['Person','Record'],mv,['90px',None])}'''))

st=[(0,"I was at the fill-room terminal entering cylinder certificates from nine until about half past. I never went into staging. I filled F-0912 myself at six, and it was full when it left my room."),
(1,"I spent the whole morning auditing the returns cage. I checked R-4471’s stamp against the hospital note myself at ten past seven. Lin had it in for me, but I didn’t touch her cylinder."),
(2,"The sheet said bring R-4471 in at half nine, so I did. I scanned it, put it on the stand and left. It looked like every other cylinder."),
(3,"I was on a call with St. Brigid’s from nine till twenty to ten. Yes, Lin’s audit was going to cost me that contract. That doesn’t make me a killer.")]
P.append(page(7,f'''<div class=k>File E // Behind the morning</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('DRAFT REPORT · L. TORRANCE · DEC 11','“Fourteen intake checks signed by G. Achterberg were never carried out. I recommend he is removed from intake duties.”')}{doc('MEMO · L. TORRANCE · DEC 7','“J. Reyes drove a loaded forklift through the marked walkway. Final written warning recommended.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('E-MAIL · L. TORRANCE TO THE BOARD · DEC 12','“I advise suspending the St. Brigid’s contract until my audit is complete.” Celia Brandt’s pay plan: 30% of her income is commission on that contract.')}{doc('LETTER · H. LOMAX TO THE LICENSING BOARD · DEC 9','“I have referred P. Vasko for skipping required valve tests. Hearing set for Friday, December 18. I will give evidence in person.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MESSAGE ON P. VASKO’S PHONE · DEC 9','10:14 p.m., to her brother: “Thirty-one years and Hector wants my licence. If he stands up on Friday, I lose everything.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['P. Vasko','G. Achterberg','J. Reyes','C. Brandt']
grid='<table><tr><th>Suspect</th><th style="width:20%">Free between 9:00 and 9:31?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Knew the cylinders?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Lin Torrance?',1),('Which cylinder was really on the test stand? Show your arithmetic.',2),('When was the deception carried out, and how do you know?',2),('Who had the chance, and how are the others ruled out?',2),('Who was the intended victim, and why was that person targeted?',2)]
HT='<b>1.</b> A collar can be moved. What on a cylinder can never be moved?<br><b>2.</b> Look up the seal numbers on both collars in the dispenser log.<br><b>3.</b> Who was supposed to open that valve at 10:00?'
def hint():
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':648,'height':70},device_scale_factor=4)
        g.set_content(f'<style>{F}body{{margin:0;background:#fff}}div{{transform:rotate(180deg);font:15px/22px Lora;color:#2b211c;height:68px;width:648px}}</style><div>{HT}</div>');g.wait_for_timeout(300)
        d=base64.b64encode(g.screenshot(clip={'x':0,'y':0,'width':648,'height':68})).decode();b.close();return d
HI=hint()
P.append(page(8,f'''<h1 style="margin-top:0">Accusation report</h1><p class=i>Fill in the grid first. Then commit to a name before you open the solution.</p>{grid}
{"".join(f'<div style="margin-top:10px;font:700 20px BS;word-spacing:3px"><span style="display:inline-block;background:#7A161E;color:#fff;border-radius:50%;width:26px;height:26px;text-align:center;line-height:26px;font-size:16px;margin-right:8px">{i+1}</span>{q}</div>'+"<div class=ln></div>"*k for i,(q,k) in enumerate(qs))}
<div style="margin-top:12px;border:2px dashed #b99;padding:10px 16px"><div class=k style="font-size:11px;margin-bottom:6px">Stuck? Turn the page upside down for three hints.</div><img src="data:image/png;base64,{HI}" alt="Hint 1: A collar can be moved. What on a cylinder can never be moved? Hint 2: Look up the seal numbers on both collars in the dispenser log. Hint 3: Who was supposed to open that valve at 10:00?" style="display:block;width:100%"></div>
<p class=c style="margin-top:12px;font-size:14px"><b>Ready?</b> Your sealed solution comes by email in three days.</p>'''))
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">EVERY SOUND<br><span style="color:#c8202a">HAS A RANGE</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 013</div><div style="font:700 58px/1 BS;margin:12px 0 14px">THE THIRD BELL</div><div style="font:italic 20px/1.5 Lora">A fatal fall.<br>A bell heard from a place it could not reach.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Spare Cylinder</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS PETRA VASKO</div>
<p>Lin Torrance was never the target. Petra swapped the collars so that the depot director, Hector Lomax, would open a full cylinder into a regulator built for near-empty ones, three days before he was due to give evidence that would cost her her licence. By the time Hector handed the demonstration to Lin at 9:50, the cylinder was already on the stand. The trap had been set for Hector.</p><h2>How you could prove it</h2>
{stp(1,'The stand held the full spare, M-2208.','<p>Its shoulder stamp is M-2208, the cylinder Petra filled at 6:10. 17.3 − 14.6 = <b>2.7 kg</b> of oxygen, nearly the 2.8 kg of a full fill, matching the 193 bar gauge. The cylinder left on the rack is M-1735, the hospital return: 14.0 − 13.9 = 0.1 kg, about 7 bar. The “full” spare was already spent. The two collars had been swapped.</p>')}
{stp(2,'The new seals were issued at 9:12 and 9:13.','<p>Both collars now carry staging seals ST-62 and ST-63, given out at the rack at 9:12 and 9:13, so whoever made the swap was at the rack then. It was finished by 9:31, when R-4471, already on M-2208, was scanned into the bay, and the bay camera rules out any change after that. The swap takes at least 6 minutes.</p>')}
{stp(3,'Only Petra was free.','<p>Gustav was scanning in the returns cage, 4 minutes away, every 1 to 2 minutes until 9:26. Joaquin was on the dock camera until 9:26. Celia was on camera until 9:40. Petra’s terminal shows nothing between 9:04 and 9:24, and the rack is 1 minute away.</p>')}
{stp(4,'She knew both cylinders.','<p>She filled M-2208 and collared it F-0912 herself. Her statement that F-0912 “was full when it left my room” is true, and it is why she knew which one to send into the bay.</p>')}
{stp(5,'The trap was set for Hector.','<p>The sheet named Hector as demonstrator. The swap was finished by 9:31; he handed over to Lin by e-mail at 9:50. Petra’s only dispute with Lin was a query about records. She had every reason to stop Hector before Friday.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Joaquin</b> carried the cylinder into the bay, so he looks like the one who did it. But he scanned it in by the collar, as the sheet told him, and the collar was already on the wrong cylinder: seals ST-62 and ST-63 were given out at 9:12 and 9:13, while the dock camera had him on the forklift. From 9:26 to 9:31 he had 5 minutes, 4 of them needed for the walk from the dock to the rack and on into the bay, and the swap takes at least 6.</p>
<p><b>Gustav</b> checked R-4471’s stamp at 7:10, and Lin’s report threatened his job. But the collar was still on M-1735 then, sealed RC-141, and his scans run every 1 to 2 minutes from 9:00 to 9:26, 4 minutes from the rack. He could not have been there at 9:12.</p>
<p><b>Celia</b> had the strongest money motive against Lin, but the conference-room camera has her on her call from 9:00 to 9:40. And nobody who wanted Lin dead could have known, before 9:31, that Lin would be the one to open the valve.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Dec 9','Hector refers Petra to the licensing board. Hearing set for Friday, Dec 18.'),('Dec 14','The set-up sheet goes up, with collar numbers reserved: Hector will open R-4471 into the LP-20 at 10:00.'),('6:10 a.m.','Petra fills M-2208 to 200 bar and collars it F-0912.'),('8:31 to 8:32','Joaquin puts both cylinders on the staging rack.'),('9:04 to 9:24','Petra leaves the fill-room terminal. At the rack she takes new seals ST-62 (9:12) and ST-63 (9:13), swaps the two collars and crimps them shut.'),('9:31','Joaquin wheels “R-4471”, really full M-2208, into Test Bay 2.'),('9:50','Hector is stuck on a call and asks Lin to run the demo.'),('10:03','Lin opens the valve. The regulator bursts.')],['120px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,'The Spare Cylinder: Case File 012'),(OUT+'solution_'+VER,S,'The Spare Cylinder: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
