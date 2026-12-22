exec(open('lib.py').read().split('def nxt')[0])
import math
CN='008'
OUT='../drafts/WCF-008_The_Borrowed_Negative_'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
def note(txt,w=520,rot=-1.4,bg='#fdf3b8',fs=23,pad='16px 24px',m='12px auto'):
    return f'<div style="margin:{m};width:{w}px;background:{bg};box-shadow:0 6px 14px #0003;transform:rotate({rot}deg);padding:{pad};font:700 {fs}px/1.32 CV;color:#1f2f57">{txt}</div>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
def clock(cx,cy,R,h,m):
    a=math.radians(m*6);b=math.radians(((h%12)+m/60)*30)
    s=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff" stroke="#222" stroke-width="{R/7:.2f}"/>'+''.join(f'<path d="M{cx+math.sin(math.radians(k*30))*R*.78:.1f} {cy-math.cos(math.radians(k*30))*R*.78:.1f} L{cx+math.sin(math.radians(k*30))*R*.92:.1f} {cy-math.cos(math.radians(k*30))*R*.92:.1f}" stroke="#222" stroke-width="{R/14:.2f}"/>' for k in range(12))
    s+=f'<path d="M{cx} {cy} L{cx+math.sin(b)*R*.5:.1f} {cy-math.cos(b)*R*.5:.1f}" stroke="#111" stroke-width="{R/6:.2f}" stroke-linecap="round"/><path d="M{cx} {cy} L{cx+math.sin(a)*R*.8:.1f} {cy-math.cos(a)*R*.8:.1f}" stroke="#111" stroke-width="{R/10:.2f}" stroke-linecap="round"/>'
    return s
def shot(x,y,w,h,mon,hh,mm):
    k=w/100
    s=r(x,y,w,h,'#ece6da')+r(x,y+h*.78,w,h*.22,'#cfc6b4')
    px,py,pw,ph=x+22*k,y+8*k,40*k,52*k
    s+=r(px,py,pw,ph,'#8a6a3a','stroke="#5a4020" stroke-width="%.1f"'%(2*k))+r(px+4*k,py+4*k,pw-8*k,ph-8*k,'#d8cfb8')
    s+=f'<ellipse cx="{px+pw/2}" cy="{py+19*k}" rx="{6*k}" ry="{7.5*k}" fill="#e3b58f"/><path d="M{px+pw/2-6*k} {py+17*k} q{6*k} {-12*k} {12*k} 0 v{-2*k} q{-6*k} {-8*k} {-12*k} 0z" fill="#3a2418"/>'
    s+=f'<path d="M{px+8*k} {py+ph-4*k} q{0} {-18*k} {pw/2-8*k} {-20*k} q{pw/2-8*k} {2*k} {pw/2-8*k} {20*k}z" fill="#2f7a4a"/>'
    if mon: s+=r(px+pw/2-9*k,py+ph+2*k,18*k,5*k,'#c9a63a','stroke="#7a5f14" stroke-width="%.1f"'%(.8*k))
    else: s+=r(px-3*k,py+ph-12*k,7*k,12*k,'#c8202a','stroke="#6a0c12" stroke-width="%.1f"'%(.8*k))
    s+=clock(x+84*k,y+16*k,11*k,hh,mm)
    return s
def contact():
    W=684;s=f'<svg width="{W}" height="236" viewBox="0 0 {W} 236">'+r(0,0,W,236,'#141110')
    for n in range(1,13):
        row,c=divmod(n-1,6);x=10+c*112;y=26+row*104
        mon=n==7;roll,fr=('K38',12+n) if mon else ('K41',n)
        s+=r(x-3,y-18,106,98,'#2a2524')+shot(x,y,100,74,mon,2,(n-1)*5)
        s+=t(x+1,y-6,f'{roll} {fr}',6.5,'#a8955c','PM','start','')+''.join(r(x+40+q*14,y-14,7,6,'#141110') for q in range(4))+''.join(r(x+q*14+4,y+77,7,6,'#141110') for q in range(7))
    s+=t(W/2,231,'CONTACT SHEET · ROLL K-41 · “WOMAN IN A GREEN SHAWL” · CONDITION RECORD · TUE 17 NOV',9.5,'#d9d0c0','PM','middle','')
    return s+'</svg>'
def single(mon,hh,mm,edge,lab,w=300):
    h=w*.74;s=f'<svg width="{w+8}" height="{h+30}" viewBox="0 0 {w+8} {h+30}">'+r(0,0,w+8,h+30,'#141110')+shot(4,22,w,h,mon,hh,mm)+t(8,15,edge,9,'#a8955c','PM','start','')+t(w+4,15,lab,10,'#d9d0c0','PM','end','')
    return s+'</svg>'
cov='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#2a1f1c','rx="6"')
cov+='<g transform="rotate(-4 250 150)">'+r(40,50,380,200,'#141110')+''.join(r(52+i*92,90,84,62,'#ece6da')+shot(52+i*92,90,84,62,False,2,20+i*5) for i in range(4))+''.join(r(52+i*92,170,84,62,'#ece6da')+shot(52+i*92,170,84,62,False,2,40+i*5) for i in range(4))+'</g>'
cov+='<g transform="rotate(-4 250 150)"><circle cx="246" cy="122" r="58" fill="none" stroke="#c8202a" stroke-width="9"/><path d="M288 164 L360 236" stroke="#c8202a" stroke-width="16" stroke-linecap="round"/></g></svg>'
P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE 008</div><div style="font:700 92px/.92 BS;margin:26px 0 24px">THE BORROWED<br><span style="color:#c8202a">NEGATIVE</span></div><div style="font:italic 21px Lora;margin-bottom:28px">An airtight alibi on film.<br>One frame comes from the wrong hour.</div>{cov}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","IN THE ARCHIVE"),("5 CASE FILES","A TO E"),("12 FRAMES","READ THE EDGES"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A camera doesn’t lie. The person printing the pictures might.<br>Study every frame, check every log, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']
crew=[('Anselm Brecht','Staff photographer','#f0cba8','#8a5a2a','short','Was photographing the portrait in the Camera Room all afternoon. Says his contact sheet proves he never left.'),
('Rupert Haldane','Archive director','#e8b896','#bbb','short','Signed off the portrait’s history in 1999. If Leona was right, he got it wrong in public.'),
('Mireille Okonjo','Conservator','#7a4a32','#1a120c','bun','Cares for the portrait. Leona turned down her promotion to head conservator last spring.'),
('Desmond Kray','Art dealer','#c98d64','#2a1d14','beard','Was arranging a private sale of the portrait, with a commission for himself, until Leona stepped in.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>A fall in Vault B</h1>
<p>The Calder Film Archive keeps photographs, film and a small collection of paintings. Its most valuable painting is a portrait, <i>Woman in a Green Shawl</i>. Chief archivist Leona Pell believed its history was false, and she meant to say so at Wednesday’s board meeting. On Tuesday, November 17, 2026, at 2:31 p.m., she fell down the steel stair in Vault B. <b>Bruises on her upper arms show she was shoved.</b> She died where she fell.</p>
<div class=n><b>What investigators know.</b> Four people in the building had reason to stop Leona. The killer acted alone. One of them has an alibi on film.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> find out where each suspect really was at 2:31, and whether the photographs say what they seem to say. Everything you need is in this file, and you don’t need to know anything about photography. A pencil helps.</p>'''))
walk=[('Camera Room → Vault B service door','4 min'),('Conservation lab → Vault B main door','3 min'),('Conference room → Vault B main door','2 min'),('Reading room → Vault B main door','1 min')]
P.append(page(3,f'''<div class=k>File A // The archive</div><h2 style="margin:6px 0 6px">Two ways into Vault B</h2>
<div style="display:flex;gap:20px"><div style="flex:1;font-size:14px"><p><b>The main door</b> opens from the reading room corridor and logs every badge.</p><p><b>The service door</b> opens from the Camera Room corridor in the annex. It has no badge reader and is unlocked in working hours.</p><p>The stair runs down from both doors to the vault floor.</p><p><b>Master clock.</b> Badge logs, cameras, phones, the darkroom machine and the negative store log all run on the building’s clock. The Camera Room wall clock is driven by the same system.</p></div>
<div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Fastest tested walking times</div>{tab(['Route','Time'],walk,[None,'70px'])}</div></div>
<h2 style="margin:10px 0 4px">The condition record</h2>
<p style="font-size:14px">Before the board meeting, the board asked for a condition record of the portrait on Monday and Tuesday afternoons: one photograph every five minutes from 2:00 to 2:55, with the wall clock in view. The copy camera in the Camera Room has no self-timer and no remote, so <b>every exposure needs someone standing at it.</b></p>
<p style="font-size:14px">Film is printed with its roll number and frame number along the edge, so they show on every print. The archive cuts negatives into single frames, each in its own sleeve, and a contact sheet is made by laying the frames on photo paper.</p>
<div style="display:flex;gap:18px">{doc('ROLL K-38 · MONDAY 16 NOV','Shot by A. Brecht. Frames 13 to 24: condition record, 2:00 to 2:55 p.m.')}{doc('ROLL K-41 · TUESDAY 17 NOV','Shot by A. Brecht. Frames 1 to 12: condition record, 2:00 to 2:55 p.m.')}</div>'''))
P.append(page(4,f'''<div class=k>File B // The alibi on film</div><h2 style="margin:6px 0 6px">Anselm’s contact sheet</h2>
<p style="font-size:14px">Anselm handed this sheet to police at 3:45 p.m. He says it shows he was at the copy camera every five minutes from 2:00 to 2:55.</p>
{contact()}
<div style="display:flex;gap:18px;margin-top:14px">{doc('DARKROOM MACHINE LOG · TUE','Roll K-41 developed 3:00 to 3:12 p.m. Operator: A. Brecht. Dried in the rapid dryer.<br>Contact print exposed: 3:30 p.m.')}{doc('NEGATIVE STORE','Every finished roll is kept in the negative store. Taking a roll out needs a signature, and the log is kept on the master clock.')}</div>'''))
lg=[('2:20:15','Vault B main door','Badge: L. Pell'),('2:22:05 to 2:26:30','Vault B phone','Call from Leona to board chair'),('2:31:10','Reading room camera','Pip and Desmond both look up at a crash'),('2:31:40','Reading room phone','Pip calls security'),('2:36:00','Vault B main door','Badge: security guard O. Fitch; Leona found at the foot of the stair')]
mv=[('Rupert','Conference room camera: on the board video call, seated, 2:00 to 2:45, never out of view.'),('Mireille','Lab door: badge in 2:18. Badge out 2:52. The lab has one door. Lab terminal: she entered humidity readings at 2:30:40.'),('Desmond','Reading room camera: at the long table with Pip, 2:10 to 2:50. Stays there with Pip until the guard arrives.'),('Anselm','Camera Room: no door log and no camera. His contact sheet is his only record.')]
P.append(page(5,f'''<div class=k>File C // 2:20 to 2:36 p.m.</div><h2 style="margin:6px 0 6px">Leona’s last fifteen minutes</h2>
<p class=i style="margin-bottom:6px">All times on this page are master-clock times.</p>
{tab(['Time','Source','Record'],lg,['130px','150px',None])}
{doc('NOTE OF THE 2:22 CALL · BOARD CHAIR','Leona: “I’ve had a message asking to meet me down here about the portrait. I’ll ring you after.” The board chair did not hear who sent it.')}
<h2 style="margin:12px 0 4px">File D // Where the suspects were</h2>
{tab(['Suspect','Record'],mv,['100px',None])}
<p style="font-size:14px">Pip Arno (intern) and the guard are not suspects: both are on camera away from the vault at 2:31.</p>'''))
ns=[('11:05 a.m.','K-29','R. Haldane','Annual report'),('1:40 p.m.','K-35','M. Okonjo','Varnish study'),('3:14 p.m.','K-38','A. Brecht','“Comparison prints”'),('3:41 p.m.','K-38 returned','A. Brecht',''),('3:44 p.m.','K-35 returned','M. Okonjo','')]
P.append(page(6,f'''<div class=k>File D, continued // Monday and the darkroom</div><h2 style="margin:6px 0 6px">Monday’s record and the negative store</h2>
<div style="display:flex;gap:18px;align-items:flex-start;margin-top:4px"><div style="flex:none">{single(True,2,0,'K38 13','MONDAY 2:00 P.M.',290)}<p class=i style="font-size:12.5px;margin:4px 0 0;width:298px">The first frame of Monday’s record, from the K-38 negatives, printed by police.</p></div>
<div style="flex:1">{doc('CONSERVATION LOG · M. OKONJO','<b>Mon 16 Nov</b>, 4:10 p.m. Portrait checked. Brass title plate secure.<br><br><b>Tue 17 Nov</b>, 1:50 p.m. Removed brass title plate for cleaning. Clipped red CONDITION tab to lower-left corner of frame until the board meets.<br><br><b>Tue 17 Nov</b>, 3:50 p.m. Plate and tab unchanged; checked with police.')}</div></div><div class=k style="font-size:11px;margin:12px 0 2px">Negative store log · Tuesday 17 November</div>{tab(['Time','Roll','Signed by','Reason'],ns,['100px','120px','120px',None])}
<h2 style="margin:12px 0 4px">File E // Leona’s case against the portrait</h2>
<div style="display:flex;gap:18px">{doc('DONATION AFFIDAVIT · 1987','“I bought <i>Woman in a Green Shawl</i> from the Lisle Gallery in 1971 and give it freely to the Calder Film Archive.” Signed: Margit Solberg.')}{doc('STOLEN ART REGISTER · 1979 ENTRY','<i>Woman in a Green Shawl</i>, taken from the Varga family home, Lake Orme, in 1969. Never recovered.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('LEONA’S DRAFT FOR THE BOARD','Lisle Gallery’s ledgers show no such sale. I will ask the board to return the portrait to the Varga family and to send the 1987 affidavit to the county prosecutor, since a false sworn statement is a crime.')}{doc('PROVENANCE SIGN-OFF · 1999','History of the portrait checked and approved. R. Haldane, Director.')}</div>'''))
st=[(0,"I took a frame every five minutes from two to five to three and never left the Camera Room. I developed the roll at three and printed the sheet straight after. I haven’t touched Monday’s roll since Monday."),(1,"I was on the board call from two until a quarter to three. I signed off that history in good faith. If it was wrong, I wanted to know."),(2,"I took the plate off and clipped on the tab before lunch ended, then I was in the lab from about twenty past two, logging readings. I never went near the vault."),(3,"I was in the reading room with the intern the whole time. We heard the crash together and she rang security. Yes, the sale was on hold. Sales come back.")]
P.append(page(7,f'''<div class=k>File E, continued // People and papers</div><h2 style="margin:6px 0 6px">The rest of the file</h2>
<div style="display:flex;gap:18px">{doc('PERSONNEL FORM · A. BRECHT','Staff photographer since 2015.<br>Next of kin: Margit Solberg (mother), Lake Orme.')}{doc('DEALER AGREEMENT · D. KRAY','Private sale of <i>Woman in a Green Shawl</i>, commission 8%. Halted 9 Nov “pending the chief archivist’s review.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('HR LETTER · APRIL','To M. Okonjo: the post of head conservator will not be filled this year, on the advice of the chief archivist.')}{doc('BOARD AGENDA · WED 18 NOV','Item 1: Chief archivist’s report on <i>Woman in a Green Shawl</i>. Item 2: Director’s 1999 sign-off, for review.')}</div>
<h2 style="margin:14px 0 4px">Four statements</h2><p class=i style="margin:0 0 8px">Taken that afternoon.</p>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:10px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))
names=['A. Brecht','R. Haldane','M. Okonjo','D. Kray']
grid='<table><tr><th>Suspect</th><th style="width:21%">Where at 2:31?</th><th style="width:21%">Proven by a master-clock record?</th><th style="width:21%">Story holds?</th><th style="width:21%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Leona Pell?',1),('Which frames on the contact sheet don’t belong to Tuesday, and how can you tell?',2),('How did those frames get onto the sheet, and when?',2),('Who could have reached Vault B at 2:31, and whose alibi falls apart?',2),('Why did the killer want Leona dead?',2)]
HT='<b>1.</b> Read the tiny print along the edge of every frame.<br><b>2.</b> Compare what is on the portrait in each frame with the conservator’s log.<br><b>3.</b> Check the negative store log against what the photographer told police.'
def hint():
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':648,'height':70},device_scale_factor=4)
        g.set_content(f'<style>{F}body{{margin:0;background:#fff}}div{{transform:rotate(180deg);font:15px/22px Lora;color:#2b211c;height:68px;width:648px}}</style><div>{HT}</div>');g.wait_for_timeout(300)
        d=base64.b64encode(g.screenshot(clip={'x':0,'y':0,'width':648,'height':68})).decode();b.close();return d
HI=hint()
P.append(page(8,f'''<h1 style="margin-top:0">Accusation report</h1><p class=i>Fill in the grid first. Then commit to a name before you open the solution.</p>{grid}
{"".join(f'<div style="margin-top:10px;font:700 20px BS;word-spacing:3px"><span style="display:inline-block;background:#7A161E;color:#fff;border-radius:50%;width:26px;height:26px;text-align:center;line-height:26px;font-size:16px;margin-right:8px">{i+1}</span>{q}</div>'+"<div class=ln></div>"*k for i,(q,k) in enumerate(qs))}
<div style="margin-top:12px;border:2px dashed #b99;padding:10px 16px"><div class=k style="font-size:11px;margin-bottom:6px">Stuck? Turn the page upside down for three hints.</div><img src="data:image/png;base64,{HI}" alt="Hint 1: Read the tiny print along the edge of every frame. Hint 2: Compare what is on the portrait in each frame with the conservator’s log. Hint 3: Check the negative store log against what the photographer told police." style="display:block;width:100%"></div>
<p class=c style="margin-top:12px;font-size:14px"><b>Ready?</b> Your sealed solution comes by email in three days.</p>'''))
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">THE NEXT LOAD<br><span style="color:#c8202a">IS ALREADY MOVING</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 009</div><div style="font:700 58px/1 BS;margin:12px 0 14px">THE NINTH PALLET</div><div style="font:italic 20px/1.5 Lora">A routine lift became fatal.<br>The pallet carried impossible weight.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')
def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-008 // Sealed solution</div><h1 style="margin-bottom:0">The Borrowed Negative</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS ANSELM BRECHT</div>
<p>Margit Solberg, who swore in 1987 that she had bought the portrait, is Anselm’s mother. Leona was about to show that the painting was stolen and send his mother’s sworn statement to the prosecutor. Leona had gone to Vault B to meet someone about the portrait. Anselm left the Camera Room by the service corridor, shoved her down the stair, and then filled the gap in his alibi with one frame from Monday.</p><h2>How you could prove it</h2>
{stp(1,'The 2:30 frame comes from Monday’s roll.','<p>Its edge reads K38 19. Every other frame on the sheet is K-41. Monday’s record started at frame 13 at 2:00, so frame 19 is Monday’s 2:30. The clock reads the right time, but on the wrong day.</p>')}
{stp(2,'The portrait agrees.','<p>Mireille removed the brass plate and clipped on the red tab at 1:50 on Tuesday. The 2:30 frame shows the plate and no tab, like Monday’s frame. Every real Tuesday frame shows the tab and no plate.</p>')}
{stp(3,'He borrowed the negative after developing.','<p>Anselm signed Monday’s K-38 out of the negative store at 3:14, after developing K-41 and before printing the sheet at 3:30. He told police he hadn’t touched Monday’s roll since Monday, and that he printed the sheet straight after developing.</p>')}
{stp(4,'His real alibi has a 10-minute hole.','<p>The real frames show him at the camera at 2:25 and 2:35. The service door is 4 minutes away. Leaving just after 2:25, he could be there by 2:30, shove Leona at 2:31:10 and be back at the camera before 2:36. Tight, but it fits.</p>')}
{stp(5,'Everyone else is on the master clock at 2:31.','<p>Rupert was on camera on the board call. Mireille was inside a one-door lab (in 2:18, out 2:52) and typed readings at 2:30:40 (her K-35 roll has nothing to do with the sheet). Desmond was on the reading room camera when the crash came.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Rupert</b> stood to be embarrassed at Wednesday’s board, but the conference room camera shows him on the board call, seated, at 2:31.</p>
<p><b>Mireille</b> resented Leona and handled the portrait that day. But she badged into the lab at 2:18 and didn’t badge out until 2:52; it has one door, and she typed readings there 30 seconds before the crash.</p>
<p><b>Desmond</b> lost a sale and a commission, but he was on the reading room camera beside Pip at the very moment of the crash.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Mon 2:00 to 2:55','Anselm shoots Monday’s record, roll K-38, frames 13 to 24.'),('Tue 1:50','Mireille removes the brass plate and clips on the red tab.'),('2:00 to 2:25','Anselm shoots K-41 frames 1 to 6. Leona gets a message to meet someone in Vault B.'),('2:20:15','Leona badges into Vault B.'),('About 2:25:30','To keep the frame numbers in step, Anselm must have fired frame 7 without the portrait in view. He leaves by the service corridor.'),('2:31:10','He shoves Leona down the Vault B stair and leaves the way he came.'),('2:35 to 2:55','Back at the camera just in time, he shoots frames 8 to 12.'),('3:14 to 3:41','He signs out K-38, prints the sheet with Monday’s 2:30 frame in place of his own useless frame 7, then returns K-38.')],['130px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_v2',P,'The Borrowed Negative: Case File 008'),(OUT+'solution_v2',S,'The Borrowed Negative: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
