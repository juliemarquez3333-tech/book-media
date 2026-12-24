exec(open('lib.py').read().split('def nxt')[0])
CN='014'
OUT='../drafts/WCF-014_The_Greenhouse_Key_'
VER='v3'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
LEAF='#4f8a3c'

def plant(x,y,s=1,nums=True,dark=False):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+=r(-34,250,68,40,'#b5643a','rx="4" stroke="#6b3a1e" stroke-width="2"')+r(-40,244,80,12,'#c9774a','rx="3" stroke="#6b3a1e" stroke-width="2"')
    g+='<path d="M0 246 C-4 180 4 120 0 20" stroke="#3a6a2a" stroke-width="5" fill="none"/>'
    for k in range(8):
        yy=232-k*27; side=-1 if k%2==0 else 1; ln=58-k*3
        cx=side*ln/2; cy=yy-6
        g+=f'<g transform="rotate({-side*14} 0 {yy})"><ellipse cx="{cx}" cy="{cy}" rx="{ln/2}" ry="10" fill="{LEAF}" stroke="#2f5a22" stroke-width="1.5"/><path d="M0 {cy} H{side*ln*0.92}" stroke="#2f5a22" stroke-width="1"/>'
        if k<5:
            for j in range(4): g+=f'<circle cx="{side*(10+j*11)}" cy="{cy+(-4 if j%2 else 4)}" r="{3.2-j*0.3}" fill="#7a4a1a" opacity=".9"/>'
        g+='</g>'
        if nums: g+=t(side*(ln+12),yy-2,str(k+1),12,'#f3ead9' if dark else '#2b211c','PM')
    return g+'</g>'

def plan():
    W,H=684,262;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f3f6ee','stroke="#cdbb9f"')
    s+=t(14,18,'ASTER VALE CROP RESEARCH CONSERVATORY · CHAMBER WING · not to scale',10.5,'#2b211c','PM','start')
    s+=r(14,120,656,36,'#e6ecdc','stroke="#6b5c52"')+lab(342,142,'CORRIDOR (no cameras)',10,'#6b5c52')
    top=[(14,'GROWTH CHAMBER G-1',''),(178,'GROWTH CHAMBER G-2',''),(342,'GROWTH CHAMBER G-3','door log · motion sensor'),(506,'CHAMBER ANNEX','G-3 controls · badge door')]
    bot=[(14,'SEED STORE','scanner · no camera'),(178,'MIXING LAB','camera'),(342,'DATA OFFICE','camera'),(506,'TO MAIN GATE','gate badge · car park camera')]
    for x,n,sub in top:
        hot='G-3' in n
        s+=r(x,30,164,90,'#fde2e0' if hot else '#fff',f'stroke="{"#7A161E" if hot else "#6b5c52"}" stroke-width="{3 if hot else 2}"')+t(x+82,72,n,11,'#7A161E' if hot else '#2b211c')+lab(x+82,88,sub,8.5,'#6b5c52')
    for x,n,sub in bot: s+=r(x,156,164,90,'#fff','stroke="#6b5c52" stroke-width="2"')+t(x+82,198,n,11)+lab(x+82,214,sub,8.5,'#6b5c52')
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#18251a','rx="6"')
    s+=''.join(r(40+i*96,0,3,300,'#2a3d2c') for i in range(6))+plant(280,6,1.0,False)
    s+='<g transform="rotate(-18 450 220)">'+'<circle cx="420" cy="220" r="22" fill="none" stroke="#d9b45a" stroke-width="7"/>'+r(440,215,80,10,'#d9b45a')+r(500,225,8,16,'#d9b45a')+r(484,225,8,12,'#d9b45a')+'</g>'
    s+=r(60,40,110,44,'#fffbe8','stroke="#a08a40" stroke-width="2" rx="3"')+t(115,58,'P-18',13,'#6b5520')+t(115,75,'BATCH DEC 13',9,'#6b5520')
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE GREENHOUSE<br><span style="color:#c8202a">KEY</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The plants were damaged<br>before the blamed treatment existed.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE CONSERVATORY"),("5 CASE FILES","A TO E"),("8 LEAVES","COUNT THEM"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A scorched bench. A treatment that came too late to cause it.<br>Date the damage, read the logs, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Delphine Coyle','Senior plant technician','#f0cba8','#8a5a3a','bun','Runs the seed store and the night checks. Liora had turned down her request for extra night-shift pay.'),
('Anand Kesavan','Treatment chemist','#a8714c','#1a120c','short','Mixed and applied the P-18 treatment. Liora had told him the P-18 programme would be cut in January.'),
('Saoirse Dunleavy','Data analyst','#f2d2b6','#b0502a','long','Liora had accused her in writing of rounding trial figures to make them look better.'),
('Tobias Grunewald','Facilities manager','#e0b090','#6a6a6a','beard','Liora was backing a plan to hand his whole department to an outside contractor.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>Growth Chamber G-3</h1>
<p>Aster Vale Crop Research Conservatory grows trial crops in sealed growth chambers. On Monday, December 14, 2026, at 9:40 p.m., the night porter found research director <b>Dr. Liora Mott</b> dead on the floor of Growth Chamber G-3. <b>Every plant on the bench around her was scorched, and her tablet held an angry message blaming the P-18 treatment.</b></p>
<div class=n><b>What investigators know.</b> Liora was struck from behind (File C). The scene was arranged to suggest she died in a row over a botched P-18 treatment. The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out when the plants were really damaged and by what, who was in G-3 with Liora, and who killed her, and why. Everything you need is in this file. A pencil helps.</p>'''))

walk=[('Chamber annex','1 min'),('Seed store','2 min'),('Mixing lab','3 min'),('Data office','4 min'),('Main gate','6 min')]
P.append(page(3,f'''<div class=k>File A // The chamber wing</div><h2 style="margin:6px 0 6px">A sealed room with one door</h2>
{plan()}
<div style="display:flex;gap:20px;margin-top:12px"><div style="flex:1;font-size:14px">
<p><b>The G-3 door.</b> Opening it from outside needs a staff badge, and the log records whose. Opening it from inside needs no badge: the log records only “opened from inside”. One badge opens the door once; anyone beside the badge holder can walk in with them.</p>
<p><b>The G-3 motion sensor</b> logs whether anything inside is moving, minute by minute. It cannot tell how many people.</p>
<p><b>The chamber annex</b> holds the G-3 control panel. Unlike G-3, it has a one-person gate: everyone entering must badge separately, and its occupancy record confirms the annex was empty immediately before each recorded badge entry.</p><p><b>The main gate</b> is the only way on or off the site, and every pass through it is badged.</p></div>
<div style="flex:0 0 210px"><div class=k style="font-size:11px;margin-bottom:2px">Walk to G-3</div>{tab(['From','Time'],walk,[None,'62px'])}<p style="font-size:12.5px;line-height:1.4">Fastest tested times. Same in both directions.</p></div></div>
<p style="font-size:13.5px"><b>Master clock.</b> Door logs, the motion sensor, the climate controller, cameras, the seed-store scanner and the staff tablets all keep time from one clock.</p>'''))

P.append(page(4,f'''<div class=k>File B // The plants</div><h2 style="margin:6px 0 6px">Reading a leaf</h2>
<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:0 0 250px;border:1px solid #cdbb9f;background:#fbf6ee"><svg width="250" height="300" viewBox="0 0 250 300">{plant(125,6,1.0)}</svg><div class=k style="font-size:10px;padding:0 8px 6px">Every plant on the G-3 bench · Dec 14, 9:40 p.m.</div></div>
<div style="flex:1">{doc('LEAF-GROWTH KEY · VARIETY AV-7 · POSTED IN EVERY CHAMBER','At G-3’s steady 24°C, an AV-7 plant opens <b>one new leaf every 2 days</b>, always at the top. The brief overrides logged this month did not change that schedule (checked against the chamber photographs). Leaves are numbered from the bottom: leaf 1 is the oldest.<br>Damage marks only leaves that are already open when it happens. A leaf that opens afterwards grows clean.')}
<div style="height:10px"></div>{doc('CHAMBER DIARY · G-3','<b>Dec 14, 8:00 a.m.</b> Leaf 8 opened on every plant this morning. All plants on schedule. Temperature steady at 24°C all month except where the override log shows otherwise. <i style=white-space:nowrap>D. Coyle.</i>')}
<div style="height:10px"></div>{doc('LAB NOTE · WHAT MARKS AN AV-7 LEAF','Brown scorch spots like these can come from P-18 applied too strong, or from heat above 42°C held for 20 minutes or more. Either way, every open leaf is marked within hours. Light, humidity and lower heat leave no marks.')}</div></div>
<div style="display:flex;gap:18px;margin-top:12px">{doc('P-18 BATCH RECORD','Batch P-18/41 mixed <b>Dec 13, 2:10 p.m.</b>, A. Kesavan. The first P-18 ever made at Aster Vale.<br>Only application: G-3 bench, <b>Dec 14, 5:30 p.m.</b>, A. Kesavan. Strength checked afterwards: correct.')}{doc('LAB REPORT · THE SCORCH','Leaves 1 to 5 on every plant: heavy scorch, all the same age. Leaves 6, 7 and 8: completely clean. Traces of P-18 on every leaf, at the correct strength.')}</div>'''))

g3=[('5:30 p.m.','Badge: A. Kesavan (P-18 application). Motion 5:30 to 5:48.'),('5:48 p.m.','Opened from inside. A. Kesavan signs the G-3 clearance sheet: chamber checked, empty. No motion 5:49 to 6:54.'),('6:55 p.m.','Badge: L. Mott. Motion 6:55 to 7:52.'),('7:52 p.m.','Opened from inside. No motion 7:53 to 9:39.'),('9:40 p.m.','Badge: night porter.')]
P.append(page(5,f'''<div class=k>File C // The scene</div><h2 style="margin:6px 0 6px">Monday night in G-3</h2>
<div class=k style="font-size:11px;margin-bottom:2px">G-3 door log and motion sensor · Dec 14</div>{tab(['Time','Record'],g3,['90px',None])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('SCENE REPORT','Liora face down beside the bench. A steel watering lance on the floor near her. Her tablet, unlocked (it has no passcode), on the bench. No one else in the chamber.')}{doc('MEDICAL EXAMINER','A single blow to the back of the head with a heavy object, from behind. Death between <b>7:05 and 7:40 p.m.</b>')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('UNSENT DRAFT ON LIORA’S TABLET · SAVED 7:48 P.M.','To: A. Kesavan. “Anand, your P-18 has scorched the whole G-3 bench. Two months of trial gone. I’m in the chamber now. Come and see what you’ve done.”')}</div>
<div class=n style="margin-top:12px"><b>Note.</b> Nobody else entered or left G-3 that evening. The tablet saves a draft only when someone presses save; automatic saving is off. This draft was created and first saved at 7:48 p.m. The tablet does not record who typed it.</div>'''))

ov=[('Dec 5, 10:20 a.m.','Lights forced on, 3 hours','T. Grunewald, 10:16 a.m.'),('Dec 7, 3:45 p.m.','Humidity up to 85%, 1 hour','S. Dunleavy, 3:41 p.m.'),('Dec 9, 1:12 a.m.','Temperature up to 48°C, 35 minutes','D. Coyle, 1:04 a.m.'),('Dec 12, 9:05 p.m.','Temperature up to 38°C, 40 minutes','A. Kesavan, 9:02 p.m.')]
mv=[('Delphine','Seed store, alone. No camera. Seed-store scanner: packets scanned every 1 to 3 minutes from 6:30 to 6:51 p.m., then none until 8:01 p.m., then steadily to 8:40 p.m.'),
('Anand','Mixing-lab camera: at his bench, in view without a break, 6:30 to 8:10 p.m.'),
('Saoirse','Data-office camera: presenting to a video seminar, in view without a break, 6:45 to 8:05 p.m.'),
('Tobias','Main gate: badged out 6:20 p.m.; car-park camera shows him drive away 6:22. Badged back in 8:31 p.m.')]
P.append(page(6,f'''<div class=k>File D // The logs</div><h2 style="margin:6px 0 6px">Overrides and alibis</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
<div class=k style="font-size:11px;margin-bottom:2px">G-3 climate override log, December 1 to 14 · with the annex door badge before each one</div>{tab(['Override started','Change','Annex badge'],ov,['140px',None,'190px'])}
<p style="font-size:13px">No other override of G-3 this month. Overrides can only be made at the annex panel. Only one badge entered the annex before each override, and none other in the hour around it.</p>
<div class=k style="font-size:11px;margin:12px 0 2px">Where everyone was, Monday Dec 14, 6:30 to 8:10 p.m.</div>{tab(['Person','Record'],mv,['90px',None])}'''))

st=[(0,"I was cataloguing seed from half six until twenty to nine without a break. I haven’t touched G-3’s controls in weeks."),
(1,"My P-18 was mixed and applied right. That bench was already damaged when I sprayed it. I kept quiet because I didn’t want the blame."),
(2,"I was presenting to a seminar from the data office all evening. Forty people watched me."),
(3,"I left at twenty past six for my daughter’s school concert. I came back at half eight for my keys.")]
P.append(page(7,f'''<div class=k>File E // Behind the trial</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('E-MAIL · L. MOTT TO A. KESAVAN · DEC 1','“The board has agreed: the P-18 programme ends in January.”')}{doc('MEMO · L. MOTT · NOV 24','“S. Dunleavy rounded the AV-7 yield figures up in three reports. A formal warning has been issued.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('BOARD PAPER · DEC 2','“Dr. Mott supports contracting out facilities. If agreed, T. Grunewald’s post would end in March.”')}{doc('NEWSPAPER · VALE COURIER · JUNE 2001','“Arkwright family farm loses organic status after pollen from a nearby crop trial is found in its fields. Trial lead Dr. L. Mott called the risk ‘negligible.’ The Arkwrights say they will have to sell.”<br><b>VALE COURIER · OCTOBER 2001</b><br>“The Arkwright farm was sold at auction on Saturday. Their daughter Delphine watched with her parents.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('STAFF FORM · D. COYLE · HIRED 2023','Name: Delphine Coyle. Previous surname: Arkwright. Place of birth: Aster Vale.')}{doc('E-MAIL · L. MOTT TO ALL CHAMBER STAFF · DEC 14, 6:32 P.M.','“I have found an unexplained G-3 override. I am checking the annex records tonight and reporting to the board tomorrow.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['D. Coyle','A. Kesavan','S. Dunleavy','T. Grunewald']
grid='<table><tr><th>Suspect</th><th style="width:20%">Free between 6:55 and 7:52?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Linked to the damage?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Dr. Liora Mott?',1),('When were the plants damaged, and what caused it? Show how you dated it.',2),('How do the door and staff records show who was in G-3 with Liora?',2),('What proves the message blaming Anand was staged?',2),('Why did the killer want Liora dead?',2)]
HT='<b>1.</b> Which leaves were already open at 5:30 p.m. on December 14? Were they marked?<br><b>2.</b> Count back 2 days a leaf from leaf 8. Then check the override log.<br><b>3.</b> One badge opened G-3 at 6:55. Who opened it at 7:52?'
def hint():
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':648,'height':70},device_scale_factor=4)
        g.set_content(f'<style>{F}body{{margin:0;background:#fff}}div{{transform:rotate(180deg);font:15px/22px Lora;color:#2b211c;height:68px;width:648px}}</style><div>{HT}</div>');g.wait_for_timeout(300)
        d=base64.b64encode(g.screenshot(clip={'x':0,'y':0,'width':648,'height':68})).decode();b.close();return d
HI=hint()
P.append(page(8,f'''<h1 style="margin-top:0">Accusation report</h1><p class=i>Fill in the grid first. Then commit to a name before you open the solution.</p>{grid}
{"".join(f'<div style="margin-top:10px;font:700 20px BS;word-spacing:3px"><span style="display:inline-block;background:#7A161E;color:#fff;border-radius:50%;width:26px;height:26px;text-align:center;line-height:26px;font-size:16px;margin-right:8px">{i+1}</span>{q}</div>'+"<div class=ln></div>"*k for i,(q,k) in enumerate(qs))}
<div style="margin-top:12px;border:2px dashed #b99;padding:10px 16px"><div class=k style="font-size:11px;margin-bottom:6px">Stuck? Turn the page upside down for three hints.</div><img src="data:image/png;base64,{HI}" alt="Hint 1: Which leaves were already open at 5:30 p.m. on December 14? Were they marked? Hint 2: Count back 2 days a leaf from leaf 8. Then check the override log. Hint 3: One badge opened G-3 at 6:55. Who opened it at 7:52?" style="display:block;width:100%"></div>
<p class=c style="margin-top:12px;font-size:14px"><b>Ready?</b> Your sealed solution comes by email in three days.</p>'''))
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">SOME BOOKS<br><span style="color:#c8202a">BALANCE TOO WELL</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 015</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE UNBALANCED LEDGER</div><div style="font:italic 20px/1.5 Lora">The books balance—but the missing cash<br>tells a different story.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Greenhouse Key</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS DELPHINE COYLE</div>
<p>Born Delphine Arkwright, she grew up on the farm that lost its organic status to Liora’s crop trial in 2001 and had to be sold. She ruined Liora’s G-3 trial with a heat override on December 9. At 6:32 p.m. on December 14, Liora told all chamber staff she was reviewing the annex records that night. Delphine killed her in G-3 and typed a draft that blamed Anand’s new P-18.</p><h2>How you could prove it</h2>
{stp(1,'P-18 did not do it.','<p>Leaf 8 opened on Dec 14, so leaves 6, 7 and 8 were all open at 5:30 p.m. when the P-18 went on. Anything that marked open leaves then would have marked them. They are clean, and the strength was correct.</p>')}
{stp(2,'The damage dates to Dec 8 to 10.','<p>Two days a leaf: leaf 7 opened Dec 12, leaf 6 Dec 10, leaf 5 Dec 8. Leaf 5 is scorched and leaf 6 is clean, so the damage came after leaf 5 opened on Dec 8 and before leaf 6 opened on Dec 10, days before the first <span style=white-space:nowrap>P-18</span> existed on Dec 13.</p>')}
{stp(3,'Only one override fits: 48°C on Dec 9.','<p>It is the only heat above 42°C in the log, and the only override in the window. Delphine’s badge was the only one into the annex, at 1:04 a.m. Her statement that she hadn’t touched G-3’s controls in weeks is false.</p>')}
{stp(4,'Someone walked in with Liora and out at 7:52.','<p>Only Liora’s badge opened the door at 6:55, into a chamber Anand had signed off as empty, and she was dead by 7:40. The draft was created and first saved at 7:48, after her death, and someone else opened the door from inside at 7:52. Anand, Saoirse and Tobias are on camera or off site from before 6:55 to after 7:52. Delphine’s scanner is silent from 6:51 to 8:01, and the seed store is 2 minutes away.</p>')}
{stp(5,'The motive is in the 2001 newspaper.','<p>Her staff form gives her previous surname, Arkwright, and the October clipping puts her, as the family’s daughter, at the farm’s sale.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Anand</b> is the one the draft blames, and he had learned his programme would end in January. But his P-18 was the right strength, it went on after the damage, and the mixing-lab camera has him at his bench from 6:30 to 8:10, 3 minutes from G-3. His Dec 12 override reached only 38°C, which leaves no marks.</p>
<p><b>Saoirse</b> had a written warning against her name, but she was on the data-office camera, presenting, from 6:45 to 8:05. Her Dec 7 humidity override leaves no marks and came before leaf 5 had opened.</p>
<p><b>Tobias</b> stood to lose his job, but he badged out at 6:20, the car-park camera saw him drive away at 6:22, and he did not badge back in until 8:31. His Dec 5 lighting override leaves no marks.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('2001','Liora’s crop trial costs the Arkwright farm its organic status. The family sells.'),('2023','Delphine, now Coyle, is hired at Aster Vale.'),('Dec 9, 1:04 a.m.','She badges into the annex alone. At 1:12 she starts a 48°C override for 35 minutes. Leaves 1 to 5 scorch.'),('Dec 13','Anand mixes the first P-18.'),('Dec 14, 5:30 p.m.','Anand applies P-18 to the already damaged bench. 6:32: Liora e-mails staff about the override.'),('6:51 to 6:55','Delphine leaves the seed store and walks into G-3 with Liora on Liora’s badge.'),('7:05 to 7:40','She strikes Liora from behind.'),('7:48','She creates and saves the draft blaming Anand on Liora’s tablet.'),('7:52','She opens the door from inside and leaves. 8:01: scanning again in the seed store.'),('9:40','The night porter finds Liora.')],['130px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,'The Greenhouse Key: Case File 014'),(OUT+'solution_'+VER,S,'The Greenhouse Key: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
