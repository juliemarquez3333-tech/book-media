exec(open('lib.py').read().split('def nxt')[0])
CN='011'
OUT='../drafts/WCF-011_The_False_Hem_'
VER='v3'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
BLUE='#2a5aa8';GREEN='#2f8f4e'

def plan():
    W,H=684,270;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#fbf6ee','stroke="#cdbb9f"')
    s+=t(14,18,'LARKSPUR COSTUME ATELIER · SECOND FLOOR · not to scale',10.5,'#2b211c','PM','start')
    s+=r(14,118,656,40,'#efe6d2','stroke="#6b5c52"')+lab(380,143,'CORRIDOR',10,'#6b5c52')
    s+=r(14,118,50,40,'#ddd2bd','stroke="#6b5c52"')+lab(39,142,'STAIRS',8.5)+f'<circle cx="70" cy="124" r="5" fill="#c8202a"/>'+lab(78,112,'CAMERA (stairs only)',8,'#c8202a','start')
    top=[(14,'ARCHIVE','scanner'),(178,'DIRECTOR’S OFFICE','camera'),(342,'THREAD CABINET','badge log'),(506,'WORKROOM 1','camera')]
    bot=[(14,'FRONT DESK','camera'),(178,'FITTING ROOM','camera'),(342,'PREP ROOM','no camera'),(506,'WORKROOM 3','keypad door')]
    for x,n,sub in top: s+=r(x,30,164,88,'#fff','stroke="#6b5c52" stroke-width="2"')+t(x+82,70,n,11.5)+lab(x+82,86,sub,8.5,'#6b5c52')
    for x,n,sub in bot:
        hot=n=='WORKROOM 3'
        s+=r(x,158,164,96,'#fde2e0' if hot else '#fff',f'stroke="{"#7A161E" if hot else "#6b5c52"}" stroke-width="{3 if hot else 2}"')+t(x+82,200,n,11.5,'#7A161E' if hot else '#2b211c')+lab(x+82,216,sub,8.5,'#6b5c52')
    s+=r(560,226,56,20,'#fff','stroke="#7A161E"')+lab(588,240,'platform',8,'#7A161E')
    s+=r(574,152,24,10,'#7A161E')
    return s+'</svg>'

def hem(state):
    W,H=320,150;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f6efe4','stroke="#cdbb9f"')
    s+=r(10,30,300,70,'#efe2f0','stroke="#8a7a9a"')+r(10,100,300,18,'#e3d2e6','stroke="#8a7a9a"')+lab(160,22,'HEM, BACK SEAM · magnified',8.5,'#6b5c52')
    for k in range(25):
        x=16+k*12
        if state=='close' or not(118<x<214): s+=f'<path d="M{x} 96 l6 10" stroke="{BLUE}" stroke-width="2.2"/>'
        else: s+=f'<path d="M{x} 96 l2 3 M{x+4} 103 l2 3" stroke="{BLUE}" stroke-width="2.2"/>'
    if state!='close':
        s+=r(130,44,72,26,'#f7f0d0','stroke="#a08a40"')+lab(166,61,'RIBBON',8,'#6b5520')
        for k in range(8):
            x=122+k*12; s+=f'<path d="M{x} 92 l7 14" stroke="{GREEN}" stroke-width="2.4"/>'
        s+=f'<path d="M134 46 l-6 -8 M198 46 l6 -8 M134 68 l-6 8 M198 68 l6 8" stroke="{GREEN}" stroke-width="2.4"/>'
        s+=lab(160,136,'green over cut blue, before the section was reopened',8.5,GREEN)
    else: s+=lab(160,136,'blue closing stitches, unbroken',8.5,BLUE)
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#2a1f2b','rx="6"')
    s+='<path d="M240 30 q40 -14 80 0 l-6 40 q36 70 74 200 h-216 q38 -130 74 -200z" fill="#e8dff0" stroke="#b8a8c8" stroke-width="3"/>'
    s+='<path d="M172 270 h216" stroke="#9e8db5" stroke-width="10"/>'+''.join(f'<path d="M{178+k*14} 262 l6 14" stroke="{GREEN if 7<k<12 else BLUE}" stroke-width="2.4"/>' for k in range(15))
    s+='<g transform="rotate(-8 450 120)">'+r(410,90,90,40,'#f7f0d0','stroke="#a08a40" stroke-width="2"')+t(455,108,'MADE FOR',9,'#6b5520')+t(455,123,'???  1931',11,'#6b5520')+'</g>'
    s+=r(40,180,50,70,'#f2ead8','rx="6"')+r(40,206,50,8,GREEN)+r(34,174,62,10,'#c9a46b','rx="3"')+r(34,246,62,10,'#c9a46b','rx="3"')+t(65,276,'6:40 P.M.',10,'#f2ead8')
    s+='<path d="M96 200 C170 160 200 250 260 230" stroke="'+GREEN+'" stroke-width="2" fill="none"/>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE FALSE<br><span style="color:#c8202a">HEM</span></div><div style="font:italic 21px Lora;margin-bottom:28px">A sealed costume hem contains<br>a thread that arrived too late.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE ATELIER"),("5 CASE FILES","A TO E"),("4 GREEN SPOOLS","MEASURE EVERY ONE"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A ribbon that says 1931. Stitches that say otherwise.<br>Follow the thread, count the metres, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Agathe Linley','Deputy conservator','#f0cba8','#6a4a2a','bun','Orla’s deputy for fourteen years. Spent the evening re-sewing bodice hooks in the prep room, next door to Workroom 3.'),
('Philippa Hesketh','Archivist','#e8b896','#b0b0b0','long','Wrote that the gown was made for the soprano Amalia Rinaldi. Orla said there was no proof and had the claim cut from the catalogue.'),
('Yusuf Demir','Cutter','#a8714c','#1a120c','beard','Orla had told him his contract would not be renewed in January.'),
('Rafferty Cole','Dresser','#d9a57e','#c26a2a','short','Orla had reported him for lending an atelier costume to a friend’s show without permission.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The Swan Gown</h1>
<p>The Larkspur Costume Atelier restores stage costumes. Its most famous piece is the Swan Gown, worn on stage in 1931. On Thursday, December 10, 2026, master conservator <b>Orla Brannock</b> finished re-sewing its hem. At 8:05 p.m. the night porter found her dead in Workroom 3, at the foot of the gown’s platform. <b>The hem was cut open, and beside her lay a silk ribbon reading “Made for Signora Amalia Rinaldi, 1931.”</b></p>
<div class=n><b>What investigators know.</b> It was meant to look as if Orla had opened the hem herself, found the ribbon, and fallen. The medical examiner says she was pushed (File C). The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out when the ribbon really went into the hem, whose thread put it there, and who killed Orla. Everything you need is in this file. A pencil and a calculator help.</p>'''))

col=[('Morning','8:00 a.m.','white'),('Afternoon','1:00 p.m.','<b style="color:#2a5aa8">blue</b>'),('Evening','6:40 p.m.','<b style="color:#2f8f4e">green</b>')]
walk=[('Prep room','1 min'),('Workroom 1','2 min'),('Director’s office','2 min'),('Fitting room','3 min'),('Archive','4 min'),('Front desk','4 min')]
P.append(page(3,f'''<div class=k>File A // The atelier</div><h2 style="margin:6px 0 6px">One floor, one thread cabinet</h2>
{plan()}
<div style="display:flex;gap:20px;margin-top:12px"><div style="flex:1;font-size:14px"><p><b>Tracer thread.</b> Every spool the atelier uses carries a fine coloured tracer fibre, so any stitch can be dated. Each work session has its own colour, and the colours change every day; no other session this year used green. A session’s spools are sealed in the thread cabinet until its start time, and unused spools go back at the end of the session.</p>
<div class=k style="font-size:11px;margin-bottom:2px">Thursday, December 10</div>{tab(['Session','Spools released','Tracer'],col,[None,'120px','80px'])}
<p style="font-size:13px">Each spool holds <b>50.0 m</b> and is issued to one person by badge. Its number is printed on the core.</p></div>
<div style="flex:0 0 220px"><div class=k style="font-size:11px;margin-bottom:2px">Walk to Workroom 3</div>{tab(['From','Time'],walk,[None,'62px'])}<p style="font-size:12.5px;line-height:1.4">Fastest tested times. Same in both directions.</p></div></div>
<p style="font-size:13.5px"><b>Master clock.</b> The thread cabinet, door keypads, cameras and archive scanner all keep time from one clock.</p>'''))

P.append(page(4,f'''<div class=k>File B // The hem</div><h2 style="margin:6px 0 6px">Finished at 3:05 p.m.</h2>
{doc('CONDITION LOG · SWAN GOWN · O. BRANNOCK','1:15 p.m. Old hem stitching removed, full length. Hem lining checked inch by inch: <b>nothing inside</b>, no labels, no marks.<br>1:20 to 3:05 p.m. Hem re-sewn, full length, Thursday afternoon thread.<br>3:05 p.m. Hem closed and pressed. Photographed. Gown returned to platform.<br><i>Signed O.B.</i>')}
<div style="display:flex;gap:18px;margin-top:12px;align-items:flex-start"><div><div class=k style="font-size:11px;margin-bottom:2px">Sketch 1 · from Orla’s 3:05 photo</div>{hem('close')}</div><div><div class=k style="font-size:11px;margin-bottom:2px">Sketch 2 · lab reconstruction</div>{hem('open')}</div></div>
<div style="display:flex;gap:18px;margin-top:12px">{doc('WORKROOM 3 KEYPAD','The door closes and locks itself after every entry or exit, and its sensor shows it was never held or propped open that evening. Getting in needs a code. Every staff member has a personal code, and the log records whose code was used. Exits are not logged.<br>1:10 p.m. O. Brannock<br>6:52 p.m. O. Brannock<br>7:21 p.m. O. Brannock<br>8:05 p.m. Night porter')}{doc('PREP-ROOM CUPBOARD','Taped inside the door, in Orla’s writing: “Workroom 3 code, for fetching my garments: 4177” — signed O.B. All four suspects used the prep room every day.')}</div>
<div class=n style="margin-top:12px"><b>Note.</b> Orla left Workroom 3 at about 3:10 p.m. Nobody else entered it between 1:10 and 6:52 p.m.</div>'''))

P.append(page(5,f'''<div class=k>File C // The scene</div><h2 style="margin:6px 0 6px">What the lab found</h2>
<div style="display:flex;gap:18px">{doc('SCENE REPORT','Orla on the floor at the foot of the gown platform. A seam ripper in her right hand. The hem cut open along 30 cm at the back seam. The ribbon on the floor beside her. In her pocket, a typed note, unsigned: “Orla, I think something is sewn inside the Swan hem. Look tonight after your meeting. Don’t tell Imogen yet.”')}{doc('MEDICAL EXAMINER','Head injury from striking the steel edge of the platform. Fresh bruising on the front of both shoulders, the pattern of a hard two-handed shove. Death between 7:21 and 7:45 p.m.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('LAB REPORT · THREAD IN THE HEM','All along the hem: <b>blue</b> tracer thread, Orla’s closing stitches. In the 30 cm section: the blue stitches had been cut. Then <b>green</b> tracer thread was used to tack the ribbon to the hem lining and to sew the 30 cm section shut again. These green stitches run over and through the cut blue ones. Later the green was cut as well, and the section opened.<br><b>Green thread recovered: 0.4 m from the ribbon tacks, 1.2 m from the re-closed section. Total 1.6&nbsp;m.</b> No other thread.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE RIBBON','Old silk, faded, hand-lettered. Stitch holes along its edges hold only green fibres: it has never been sewn with anything else.')}{doc('TYPED NOTE','Printed on the prep-room printer at 4:52 p.m. The printer has no log-in. All four suspects were in the building at 4:52.')}</div>'''))

sp=[('G-1','P. Hesketh','50.0 m','none','0.0 m'),('G-2','Y. Demir','47.6 m','sleeve linings','2.4 m'),('G-3','A. Linley','46.4 m','bodice hooks','2.0 m'),('G-4','R. Cole','48.4 m','fringe repair','1.6 m')]
mv=[('Orla','Director’s office camera: in a meeting with director Imogen Tate, 6:30 to 7:15 p.m., never out of view. Imogen says she then walked Orla along the corridor and watched her go into Workroom 3, alone, at 7:21. Stairs camera: Imogen goes downstairs at 7:22.'),('Philippa','Archive scanner: 1930s programmes scanned one page at a time, placed by hand, a scan every 1 to 3 minutes from 6:45 to 7:05 p.m. Scanner jammed at 7:05 (repair ticket); scanning again every 1 to 3 minutes from 7:42 to 7:58. She says she waited in the café downstairs. Stairs camera: Philippa goes down at 7:07 and comes back up at 7:16. The café has no camera.'),('Yusuf','Workroom 1 camera: at the cutting table without a break, 6:45 to 7:55 p.m.'),('Rafferty','Fitting room camera: fitting an actor, 6:48 to 7:36. Front-desk camera: at the desk with the costume and the porter, 7:39 to 7:58.'),('Agathe','Prep room, sewing alone. No camera covers the prep room or the corridor outside it.')]
P.append(page(6,f'''<div class=k>File D // The evening</div><h2 style="margin:6px 0 6px">Four green spools</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
<p style="font-size:14px">At 6:40 p.m. the thread cabinet released four green spools, one to each suspect. Police seized all four at 9:30 p.m., each on its owner’s bench. The lab then measured the green thread actually sewn into each person’s evening work.</p>
{tab(['Spool','Issued to','Left on spool at 9:30 p.m.','Evening job','Green thread found in that job'],sp,['56px','100px','130px',None,'170px'])}
{doc('TIMED TEST BY INVESTIGATORS','A skilled conservator needed at least 25 minutes to sew 2.0 m of bodice hooks, and at least 18 minutes to open 30 cm of hem, tack in a ribbon and sew the section shut again.')}
<div class=k style="font-size:11px;margin:12px 0 2px">Where everyone was</div>{tab(['Person','Record'],mv,['90px',None])}'''))

st=[(0,"I was in the prep room all evening sewing hooks on the Giselle bodice. It ate thread: three point six metres of it. I never went into Workroom 3 after lunch."),
(1,"I was scanning programmes in the archive, apart from the half hour the scanner jammed. I’ve always said that gown was made for Rinaldi, and now the ribbon proves it, doesn’t it? But I didn’t put it there."),
(2,"Cutting table, Workroom 1, sleeve linings, all evening. Your camera will tell you."),
(3,"I had a fitting from ten to seven till about twenty-five to eight, then I took the costume along to the front desk and stayed there with the porter.")]
P.append(page(7,f'''<div class=k>File E // Behind the evening</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('LETTER · O. BRANNOCK TO THE BOARD · DEC 9','“When I retire in March I cannot recommend my deputy to succeed me. I have put forward an outside candidate. Please keep this between us until I have told her.”')}{doc('MESSAGE ON A. LINLEY’S PHONE · DEC 9','11:48 p.m., to her sister: “I saw the letter on her desk. Fourteen years. She promised me the atelier and she lied to my face.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MEMO · O. BRANNOCK · NOV 30','“There is no evidence that the Swan Gown was made for Rinaldi. Remove P. Hesketh’s claim from the catalogue.”')}{doc('LETTER · O. BRANNOCK TO Y. DEMIR · DEC 4','“I am sorry to say your contract will not be renewed in January.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('REPORT · O. BRANNOCK · NOV 26','“R. Cole lent costume 212 to an outside production without permission. A formal warning is recommended.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['A. Linley','P. Hesketh','Y. Demir','R. Cole']
grid='<table><tr><th>Suspect</th><th style="width:21%">Free to reach Workroom 3?</th><th style="width:21%">Master-clock record?</th><th style="width:21%">Thread adds up?</th><th style="width:21%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Orla Brannock?',1),('How do the tracer threads prove the ribbon was added later?',2),('Which spool supplied the ribbon and hem thread? Show your arithmetic.',2),('Who entered Workroom 3 at 6:52, and how can you rule out Orla?',2),('Why did the killer want Orla dead?',2)]
HT='<b>1.</b> When could anyone first have held a green thread?<br><b>2.</b> For each green spool, is all the missing thread in its owner’s work?<br><b>3.</b> Orla’s code opened the door twice before she died. Where was she the first time?'
def hint():
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':648,'height':70},device_scale_factor=4)
        g.set_content(f'<style>{F}body{{margin:0;background:#fff}}div{{transform:rotate(180deg);font:15px/22px Lora;color:#2b211c;height:68px;width:648px}}</style><div>{HT}</div>');g.wait_for_timeout(300)
        d=base64.b64encode(g.screenshot(clip={'x':0,'y':0,'width':648,'height':68})).decode();b.close();return d
HI=hint()
P.append(page(8,f'''<h1 style="margin-top:0">Accusation report</h1><p class=i>Fill in the grid first. Then commit to a name before you open the solution.</p>{grid}
{"".join(f'<div style="margin-top:10px;font:700 20px BS;word-spacing:3px"><span style="display:inline-block;background:#7A161E;color:#fff;border-radius:50%;width:26px;height:26px;text-align:center;line-height:26px;font-size:16px;margin-right:8px">{i+1}</span>{q}</div>'+"<div class=ln></div>"*k for i,(q,k) in enumerate(qs))}
<div style="margin-top:12px;border:2px dashed #b99;padding:10px 16px"><div class=k style="font-size:11px;margin-bottom:6px">Stuck? Turn the page upside down for three hints.</div><img src="data:image/png;base64,{HI}" alt="Hint 1: When could anyone first have held a green thread? Hint 2: For each green spool, is all the missing thread in its owner’s work? Hint 3: Orla’s code opened the door twice before she died. Where was she the first time?" style="display:block;width:100%"></div>
<p class=c style="margin-top:12px;font-size:14px"><b>Ready?</b> Your sealed solution comes by email in three days.</p>'''))
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">SOME THINGS<br><span style="color:#c8202a">RUN ON EMPTY</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 012</div><div style="font:700 58px/1 BS;margin:12px 0 14px">THE SPARE CYLINDER</div><div style="font:italic 20px/1.5 Lora">A fatal regulator failure.<br>The “full” cylinder was already spent.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The False Hem</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS AGATHE LINLEY</div>
<p>Agathe had been Orla’s deputy for fourteen years and believed the atelier would be hers. The night before, she read Orla’s letter to the board passing her over. She planted the ribbon, lured Orla to Workroom 3 with a typed note, and shoved her against the platform, leaving the scene to look like an excited late-night discovery that ended in a fall.</p><h2>How you could prove it</h2>
{stp(1,'The ribbon went in after 6:40 p.m.','<p>At 1:15 Orla found the hem lining empty; at 3:05 she closed it in blue. The ribbon was held by green, and the green crosses the cut blue stitches. Green stayed sealed until 6:40 p.m., so the “1931” ribbon went in that evening.</p>')}
{stp(2,'The thread came from spool G-3.','<p>The hem held 1.6 m of green. Yusuf’s 2.4 m and Rafferty’s 1.6 m are all in their own work, and Philippa used none. Agathe’s spool is 3.6 m short, but her bodice holds only 2.0 m: 3.6 − 2.0 = <b>1.6 m</b> missing, exactly what was in the hem. Her claim of “three point six metres” on the bodice is false.</p>')}
{stp(3,'The 6:52 entry was not Orla.','<p>Orla was on camera in Imogen Tate’s office from 6:30 to 7:15. Someone used her code, written inside the prep-room cupboard. Her own entry was the one at 7:21, which Imogen watched.</p>')}
{stp(4,'Everyone else was pinned down at 6:52.','<p>Yusuf was on the Workroom 1 camera 6:45 to 7:55. Rafferty was on camera in the fitting room, then at the front desk. Philippa was placing a page on the scanner every 1 to 3 minutes at 6:52. Agathe, alone in the prep room, is the only one who could have used Orla’s code then.</p>')}
{stp(5,'Only Agathe had the time.','<p>Alone in the prep room, 1 minute away and off camera, she had time for 25 minutes of hooks and 18 of hem work.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Philippa</b> is the one the ribbon helps, which is exactly why it made a good decoy. Her scanner jam left her free from 7:05 to 7:42, and the stairs camera shows she was back on this floor from 7:16, not in the café as she said: in time for the push. But the ribbon was sewn in green, and her spool G-1 was never touched. And the work began with the 6:52 entry, when she was placing a page every 1 to 3 minutes, 4 minutes from Workroom 3. After that the door logged no entry until 7:21, when Imogen watched Orla go in alone, and none again until 8:05.</p>
<p><b>Rafferty</b>’s spool is short by exactly 1.6 m, the same as the hem, but the lab found all 1.6 m in his fringe repair. He was also on camera, in the fitting room until 7:36 and at the front desk from 7:39. Fitting room to Workroom 3 and on to the front desk takes 3 + 4 = 7 minutes, more than the 3-minute gap, and no entry was logged then.</p>
<p><b>Yusuf</b> had a grievance, but his 2.4 m is all in the sleeve linings, and the Workroom 1 camera shows him at the cutting table all evening.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Dec 9, night','Agathe reads Orla’s letter to the board.'),('4:52 p.m.','She prints the unsigned note on the prep-room printer.'),('6:40 p.m.','She draws green spool G-3 from the thread cabinet.'),('6:52 p.m.','She enters Workroom 3 with Orla’s code, cuts 30 cm of the new hem, tacks the ribbon inside and sews it shut in green.'),('7:21 p.m.','Orla arrives after her meeting, as the note asked. Agathe is still inside, waiting.'),('7:21 to 7:45','Agathe shoves her against the platform edge, then cuts the hem open again, puts the seam ripper in Orla’s hand and lays the ribbon beside her.'),('Evening','She finishes the bodice hooks, and later claims they took 3.6 m of thread, to hide the 1.6 m that went into the hem.'),('8:05 p.m.','The night porter finds Orla.')],['120px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,'The False Hem: Case File 011'),(OUT+'solution_'+VER,S,'The False Hem: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
