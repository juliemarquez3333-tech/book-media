exec(open('lib.py').read().split('def nxt')[0])
CN='017'
OUT='../drafts/WCF-017_The_Blue_Thread_'
VER='v4'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')

def rugbody():
    g=r(6,4,188,122,'#7A161E','stroke="#3a0a0e" stroke-width="1.5"')+r(16,13,168,104,'#d9b45a')+r(20,17,160,96,'#24406e')
    g+=''.join(f'<path d="M{6} {10+i*8} h-5 M194 {10+i*8} h5" stroke="#cbbf9f" stroke-width="1.4"/>' for i in range(15))
    g+='<path d="M100 36 L140 66 L100 96 L60 66z" fill="#f3ead9" stroke="#7A161E" stroke-width="2"/><path d="M100 50 L119 66 L100 82 L81 66z" fill="#7A161E"/><circle cx="100" cy="66" r="5" fill="#d9b45a"/>'
    g+=r(76,20,48,15,'#f3ead9','stroke="#7A161E" stroke-width="1"')+t(100,31.5,'1891',11,'#3a0a0e','PM')
    # kestrel, bottom-left of the field, facing right
    g+='<g transform="translate(44 100)"><path d="M-12 2 L-20 -2 L-20 6z" fill="#c96a12"/><ellipse cx="0" cy="0" rx="12" ry="6" fill="#c96a12" stroke="#3a0a0e" stroke-width="1"/><circle cx="11" cy="-5" r="4.5" fill="#c96a12" stroke="#3a0a0e" stroke-width="1"/><path d="M15 -6 L20 -4 L15 -3z" fill="#f3ead9"/><path d="M-4 -2 q4 -9 12 -6" stroke="#3a0a0e" stroke-width="1" fill="none"/></g>'
    for x,y in ((40,30),(160,30),(160,100)): g+=f'<path d="M{x} {y-6} L{x+6} {y} L{x} {y+6} L{x-6} {y}z" fill="#d9b45a" opacity=".85"/>'
    return g
def rug(mir,cap,sub,W=204):
    b=rugbody()
    if mir: b=f'<g transform="translate(200 0) scale(-1 1)">{b}</g>'
    return f'<div style="width:{W}px"><svg width="{W}" height="{W*130//200}" viewBox="0 0 200 130" style="border:5px solid #fff;outline:1px solid #b9a894;box-shadow:0 2px 6px #0003">{r(0,0,200,130,"#e6e1d6")}{b}</svg><div style="font:700 10px/1.3 PM;color:#7A161E;margin-top:6px">{cap}</div><div style="font-size:12px;line-height:1.3">{sub}</div></div>'

def plan():
    W,H=684,282;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f4f1ea','stroke="#cdbb9f"')
    s+=t(14,18,'HALCYON LOOM APPRAISAL STUDIO · GROUND FLOOR · not to scale',10.5,'#2b211c','PM','start')
    box=lambda x,y,w,h,a,b='',hl=False:r(x,y,w,h,'#fde2e0' if hl else '#fff',f'stroke="{"#7A161E" if hl else "#6b5c52"}" stroke-width="{3 if hl else 2}"')+t(x+w/2,y+h/2-(3 if b else -4),a,9.5,'#7A161E' if hl else '#2b211c')+(lab(x+w/2,y+h/2+11,b,8,'#6b5c52') if b else '')
    s+=box(14,32,130,56,'INTAKE HALL','camera')+box(14,94,130,56,'CLIENT LOUNGE','camera')+box(14,156,130,50,'DIRECTOR’S OFFICE','camera')
    s+=r(150,32,40,180,'#e9e3d6','stroke="#6b5c52"')+r(14,212,656,30,'#e9e3d6','stroke="#6b5c52"')+'<path d="M151 212 h38" stroke="#e9e3d6" stroke-width="3"/><text x="170" y="122" font-size="9" fill="#6b5c52" font-family="PM" text-anchor="middle" transform="rotate(-90 170 122)">FRONT CORRIDOR</text>'
    s+=lab(525,231,'FRONT CORRIDOR · one camera sees all of it',9,'#6b5c52')
    s+=box(196,32,150,70,'CONSERVATION ROOM','door badge reader')+box(196,108,150,40,'TEACHING STORE','opens only from conservation')+box(196,154,150,52,'VAULT B','bays B-1 to B-20 · bay log')
    s+=r(352,32,40,174,'#ece6d8','stroke="#6b5c52" stroke-dasharray="4 3"')+'<text x="372" y="120" font-size="9" fill="#6b5c52" font-family="PM" text-anchor="middle" transform="rotate(-90 372 120)">BACK CORRIDOR · NO CAMERA</text>'
    s+=box(398,32,130,70,'EVALUATION 1','')+box(398,108,130,98,'EVALUATION 2','where Lenora was found',True)
    s+=box(534,32,136,80,'LOADING DOOR','alarmed · not opened Dec 18')+box(534,118,136,88,'FRONT DOOR','badge or visitor log')
    d=lambda x1,y1,x2,y2:f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#2b211c" stroke-width="5"/>'
    s+=d(144,58,150,58)+d(144,122,150,122)+d(144,180,150,180)+d(190,64,196,64)+d(190,180,196,180)+d(346,64,352,64)+d(256,102,286,102)+d(392,64,398,64)+d(392,150,398,150)+d(358,206,386,206)+d(588,206,616,206)
    s+=lab(372,256,'end door',8,'#7A161E')+'<path d="M372 248 v-36" stroke="#7A161E" stroke-width="1" />'
    s+=lab(342,274,'Thick marks = doors. The back corridor links the conservation room, both evaluation rooms and its end door.',8.5,'#6b5c52')
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#efe4cf','rx="6"')
    s+=f'<g transform="translate(40 40) scale(1.6) rotate(-3 100 65)"><g transform="translate(200 0) scale(-1 1)">{rugbody()}</g></g>'
    s+='<path d="M210 150 C 300 140, 340 240, 470 200 S 520 120, 540 150" stroke="#2f5fbf" stroke-width="4" fill="none"/>'
    s+='<g transform="rotate(8 450 120)">'+r(395,60,130,70,'none','stroke="#c8202a" stroke-width="5"')+t(460,104,'NOT THIS RUG',19,'#c8202a','BS')+'</g>'
    s+='<circle cx="150" cy="210" r="44" fill="#ffffff55" stroke="#3a2a1a" stroke-width="7"/><path d="M182 242 L222 282" stroke="#3a2a1a" stroke-width="12" stroke-linecap="round"/>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE BLUE<br><span style="color:#c8202a">THREAD</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The intake rug was authentic.<br>The rug beside the evaluator was not.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE RUG"),("5 CASE FILES","A TO E"),("5 PICTURES","LOOK CLOSELY"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">An antique rug. A modern copy. A few hours in between.<br>Compare the pictures, follow the rug, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Odile Ferrand','Conservator','#f2d2b6','#5a3a22','bun','Cleaned the Kestrel Medallion on Friday afternoon. Received a written warning in March after a tapestry was damaged in her care.'),
('Thaddeus Brook','Studio director','#c98f6a','#2a1a10','beard','Lenora had told him she was leaving to open a rival studio and taking clients with her.'),
('Barnaby Quill','Owner’s agent','#f0cba8','#8a6a4a','short','Delivered the rug for its owner. Lenora’s last report on it had lowered its value and cost him a buyer.'),
('Henrietta Voss','Insurance adjuster','#a8714c','#1a120c','long','Works for Fairholt Mutual, the rug’s insurer. Lenora’s evidence in a 2025 claim dispute cost her a promotion.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>Evaluation Room 2</h1>
<p>The Kestrel Medallion is an antique wool rug, woven in 1891 and insured by Fairholt Mutual. On Friday, December 18, 2026, it came to Halcyon Loom Appraisal Studio to be cleaned and valued. At 6:40 p.m. senior textile evaluator <b>Lenora Vey</b> was found dead in Evaluation Room 2. <b>The rug on her table was not the Kestrel Medallion. It was a modern copy.</b></p>
<div class=n><b>What investigators know.</b> Lenora was struck on the head (File C). Nobody entered or left the building between 4:20 and 6:58 p.m. The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out where the copy came from, when and where the rugs were switched, and who killed Lenora, and why. Everything you need is in this file. A pencil helps.</p>'''))

P.append(page(3,f'''<div class=k>File A // The studio</div><h2 style="margin:6px 0 6px">One floor, one way in</h2>
{plan()}
<div style="font-size:14px;margin-top:10px">
<p><b>The conservation room</b> has one door to the front corridor, with a badge reader that logs everyone in and out. Its back door opens onto the back corridor. The teaching store opens only from inside the conservation room. Neither room has a security camera; the conservation worksheet camera only takes still photos when staff use it.</p><p><b>The back corridor</b> has no camera and its doors have no readers. Apart from the conservation room, the only way into it is its end door on the front corridor, in full view of the front-corridor camera.</p>
<p><b>Vault B.</b> Each bay has its own steel door. A bay opens only with a staff key card, and the bay log records every opening.</p>
<p><b>Ways in and out.</b> The front door logs every staff badge and every visitor. The loading door is alarmed and was not opened on December 18.</p></div>
<p style="font-size:13.5px"><b>Master clock.</b> The door readers, the vault bay log, every camera, the conservation worksheet camera, the heater controller and the studio phone system keep time from one clock.</p>'''))

pics=[(0,'1 · INTAKE PHOTO · 2:12 P.M.','Intake hall camera. Rug received from B. Quill.'),
(0,'2 · BEFORE CLEANING · 2:35 P.M.','Conservation worksheet camera, O. Ferrand.'),
(1,'3 · AFTER CLEANING · 4:05 P.M.','Conservation worksheet camera, O. Ferrand.'),
(1,'4 · SCENE PHOTO · 7:12 P.M.','Police. The rug on Lenora’s table.'),
(1,'5 · FAIRHOLT SCHEDULE, 2019','Plate 14, “Kestrel Medallion”.')]
P.append(page(4,f'''<div class=k>File B // The rug</div><h2 style="margin:6px 0 6px">Five pictures of “the Kestrel”</h2>
<p class=i style="margin-bottom:10px">All five were taken straight down, with the fringe running left and right. The kestrel is the small orange bird in the field.</p>
<div style="display:flex;gap:22px;justify-content:center">{''.join(rug(m,a,b) for m,a,b in pics[:3])}</div>
<div style="display:flex;gap:22px;justify-content:center;margin-top:14px">{''.join(rug(m,a,b) for m,a,b in pics[3:])}{doc('INTAKE RECORD · 2:12 P.M.','Kestrel Medallion, 1891. 240 × 160 cm. Wool warps, natural indigo blue.<br><b>Owner’s instruction: surface clean only, air dry. NO HEAT: old wool and dyes scorch and shrink.</b>')}</div>
<div style="display:flex;gap:18px;margin-top:14px">{doc('LAB NOTE · RUG FROM EVALUATION ROOM 2','Cotton warps. The blue is a modern synthetic dye that glows under ultraviolet light. Woven within the last five years. 240 × 160 cm.')}{doc('TEACHING STORE CARD · SLEEVE T-6','Training copy of the Kestrel Medallion. Woven 2024 by studio apprentices, copied from Plate 14 of the 2019 Fairholt schedule (studio library copy). Cotton warps, studio synthetic blue. 240 × 160 cm. Store keys: O. Ferrand, T. Brook, L. Vey.')}</div>'''))

P.append(page(5,f'''<div class=k>File C // Friday at the studio</div><h2 style="margin:6px 0 6px">Following the rug</h2>
{tab(['Time','Record'],[('2:12 p.m.','Intake hall camera: B. Quill hands over the rolled rug. Intake photo taken.'),('2:26 p.m.','Intake hall camera: O. Ferrand wheels the rolled rug out on a trolley, toward the conservation room.'),('4:10 p.m.','Vault bay log: <b>Bay B-17</b> opened with O. Ferrand’s card. Front-corridor camera: she pushes the trolley with a rolled rug into Vault B.'),('5:30 p.m.','Vault bay log: Bay B-17 opened with L. Vey’s card.'),('5:41 p.m.','Lenora’s tablet note, Evaluation Room 2: “This is NOT the rug we received. Blue glows under UV.”'),('5:44 p.m.','Studio phone: Evaluation 2 calls the director’s office. No answer.'),('5:46 p.m.','Studio phone: Evaluation 2 calls the conservation room. Answered; 38 seconds.'),('6:40 p.m.','T. Brook finds Lenora in Evaluation Room 2 and calls the police.')],['90px',None])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('BAY B-17 LOG · DEC 18, FULL DAY','Opened 4:10 p.m. (O. Ferrand) and 5:30 p.m. (L. Vey). No other openings.')}{doc('CONSERVATION ROOM DOOR · DEC 18','2:27 O. Ferrand in, with trolley · 3:50 T. Brook in · 3:54 T. Brook out · 4:08 O. Ferrand out, with trolley · 4:12 O. Ferrand in · 7:05 O. Ferrand out.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MEDICAL EXAMINER','Cause of death: a blow to the back of the head with the brass rug weight from her table. Death came after her last phone call ended at 5:47, and no later than 6:15.')}{doc('DRYING-FRAME HEATER · CONSERVATION ROOM','Controller log, Dec 18: OFF all day except HIGH, 3:02 to 3:38 p.m. It runs only with a textile clamped on the frame. Frame register, Dec 18: Kestrel Medallion only.')}</div>
<div class=n style="margin-top:12px"><b>Police note, 8:30 p.m.</b> Teaching store checked. Sleeve T-6 is on its shelf, rolled and tagged “T-6 training copy”.</div>'''))

mv=[('Thaddeus','Director’s-office camera and the recording of the board’s video call: on screen at his desk without a break, 5:30 to 6:25. His phone on silent shows the missed 5:44 call. Leaves the office 6:38.'),
('Barnaby','Front door: signed out 4:20. Car-park camera: drives away 4:22. Car-park camera: drives back in 6:58, after the studio phoned him at 6:45.'),
('Henrietta','Client-lounge camera: at the lounge table writing her report, in view without a break, 5:10 to 6:35.'),
('Odile','Conservation room door: in at 4:12, out at 7:05. No camera inside.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
<div class=k style="font-size:11px;margin-bottom:2px">Friday Dec 18, evening</div>{tab(['Person','Record'],mv,['100px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('FRONT DOOR LOG · DEC 18, 12:00 TO 7:15 P.M.','1:58 B. Quill in (visitor) · 2:40 H. Voss in (visitor) · 4:20 B. Quill out · 4:20 to 6:58 no passes · 6:58 B. Quill in · 7:02 police and paramedics in, admitted by T. Brook. Staff in since morning: O. Ferrand, T. Brook, L. Vey.')}{doc('CONSERVATION WORKSHEET · KESTREL MEDALLION','Signed O. Ferrand.<br>2:35 before photo · surface clean · air dry only, no heat · 4:05 after photo · 4:10 to Bay B-17.<br>3:52 intake form countersigned, T. Brook.')}</div>
<div class=n style="margin-top:12px"><b>Front-corridor camera, 5:00 to 6:40 p.m.</b> 5:31 L. Vey carries a rolled rug from Vault B through the back-corridor end door. Nobody else goes through that door until T. Brook at 6:39.</div>'''))

st=[(0,"Nobody but me handled the Kestrel from the moment I wheeled it in until I locked it in B-17. It was the same rug I received, I’d swear to it. After that I stayed in the conservation room on my paperwork until seven."),
(1,"I went into conservation for four minutes to sign the intake form. Odile was at the drying frame. From half five I was on the board call. I didn’t see Lenora’s call until it ended."),
(2,"I dropped the rug off, signed out and went home. The next I heard was the phone call at quarter to seven."),
(3,"I was in the lounge writing up my valuation notes the whole evening. I never went past the front corridor.")]
P.append(page(7,f'''<div class=k>File E // Behind the rug</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('WRITTEN WARNING · T. BROOK TO O. FERRAND · MARCH 9','“The Arden tapestry was damaged in your care. If another client piece is damaged, your employment will end and the studio will recover the loss from you.”')}{doc('E-MAIL · L. VEY TO T. BROOK · DEC 11','“I’m giving notice. I’m opening my own studio in March, and several clients have said they’ll come with me.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('E-MAIL · B. QUILL TO L. VEY · NOV 30','“Your 2023 report knocked a third off the price and my buyer walked. If this one does the same, I’m finished with this studio.”')}{doc('FAIRHOLT MUTUAL · STAFF NOTICE · 2025','“Following the Delacroix claim decision, H. Voss will not be promoted to senior adjuster this year.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['O. Ferrand','T. Brook','B. Quill','H. Voss']
grid='<table><tr><th>Suspect</th><th style="width:20%">Had the real rug alone?</th><th style="width:20%">Master-clock record 5:47 to 6:15?</th><th style="width:20%">Could reach Room 2 unseen?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Lenora Vey?',1),('Where did the copy on Lenora’s table come from? How do you know?',2),('When and where were the rugs switched? Which pictures prove it?',2),('How are the other three ruled out between 5:47 and 6:15?',2),('Why did the killer want Lenora dead?',2)]
HT='<b>1.</b> Look at the kestrel and the date in each picture. Which pictures match the intake photo, and which match Plate 14?<br><b>2.</b> Between which two pictures did the rug change, and where was it in that time?<br><b>3.</b> Read the heater log next to the owner’s instruction. Is sleeve T-6 really what its tag says?'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">SOME LOOPS<br><span style="color:#c8202a">NEVER CLOSE</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 018</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE CLOSED LOOP</div><div style="font:italic 20px/1.5 Lora">The normal pump was locked without power.<br>Nearly 6,000 liters still moved.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Blue Thread</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS ODILE FERRAND</div>
<p>Odile dried the Kestrel Medallion with the heater on HIGH against the owner’s “no heat” instruction. A second damaged client piece would have cost her job and the price of the rug. She hid the real rug in sleeve T-6 and sent the studio’s own training copy to the vault in its place. When Lenora saw that the rug was a copy, Odile came through the back corridor and killed her.</p><h2>How you could prove it</h2>
{stp(1,'The copy is the studio’s own training copy.','<p>In pictures 1 and 2 the kestrel is bottom left, facing right, and the date reads 1891. In pictures 3, 4 and 5 all of it is mirrored. Plate 14 was printed back to front, so a copy woven from it comes out mirrored. Training copy T-6 was woven from Plate 14, with cotton warps and synthetic blue, as the lab found.</p>')}
{stp(2,'The switch happened in conservation, 2:35 to 4:05.','<p>The 2:35 photo shows the real rug and the 4:05 photo shows the copy. Odile wheeled it in at 2:27 and out at 4:08. Both photographs were taken in conservation, and the teaching store opens only from that room. Bay B-17 opened only at 4:10 and 5:30, so nothing changed in the vault.</p>')}
{stp(3,'Odile was responsible for the rug throughout the cleaning.','<p>She signed the worksheet and took both photographs. Thaddeus came in for four minutes to countersign the intake form, but it was Odile who photographed the copy at 4:05 and swears it is the rug she received. Her own photographs prove her statement false.</p>')}
{stp(4,'She is the only one without a record from 5:47 to 6:15.','<p>Her door log shows only that she didn’t use the front door. Her back door opens onto the back corridor, with no camera, straight to Evaluation Room 2.</p>')}
{stp(5,'The motive is the heater.','<p>The heater ran on HIGH from 3:02 to 3:38, inside the switch window, while her worksheet says “no heat”. With a March warning on file, she hid the damage. After her 5:41 note, Lenora rang the conservation room at 5:46: Odile knew she had been found out.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Thaddeus</b> had a motive and a teaching-store key, and he was in the conservation room at 3:50. But his visit lasted four minutes, he countersigned the intake form at 3:52, and Odile herself photographed the copy at 4:05. From 5:30 to 6:25 he is on the office camera and the board-call recording without a break.</p>
<p><b>Barnaby</b> brought the rug and blamed Lenora for losing his buyer. But the rug was real when he handed it over at 2:12, he never had a key to the teaching store, and he left the building at 4:20 and did not return until 6:58.</p>
<p><b>Henrietta</b> works for the insurer whose schedule holds the mirrored Plate 14. But she has no studio key, and she is on the lounge camera without a break from 5:10 to 6:35.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('2:12','Barnaby hands over the real Kestrel Medallion. Intake photo.'),('2:27 to 2:35','Odile wheels it into the conservation room and takes the before photo.'),('3:02 to 3:38','She dries it on HIGH, against the owner’s instruction, and damages it.'),('3:38 to 4:05','She rolls the real rug into sleeve T-6 and puts training copy T-6 on the frame. She takes the after photo of the copy.'),('4:10','She locks the copy in Bay B-17.'),('5:30 to 5:46','Lenora collects it, sees it is the mirrored copy, tries the director, then rings the conservation room.'),('5:47 to 6:15','Odile goes through the back corridor and kills Lenora with the brass weight.'),('Next morning','Police unroll sleeve T-6 and find the real Kestrel Medallion with a scorched patch.')],['120px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,'The Blue Thread: Case File 017'),(OUT+'solution_'+VER,S,'The Blue Thread: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
