exec(open('lib.py').read().split('def nxt')[0])
CN='026'
OUT='../drafts/WCF-026_The_Missing_Spool_'
VER='v2'
TI='The Missing Spool'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
RED='#a3243a'
def spool(x,y,s=1,full=1.0,tag=None,c=RED):
    # upright spool, base centre at (x,y)
    w=40*s;h=56*s;fl=6*s;body=(w-10*s)*full+10*s
    g=r(x-w/2-4*s,y-fl,w+8*s,fl,'#8a7a6a','rx="2"')+r(x-w/2-4*s,y-h,w+8*s,fl,'#8a7a6a','rx="2"')
    g+=r(x-5*s,y-h+fl,10*s,h-2*fl,'#e8dcc6','stroke="#6b5c52" stroke-width="1"')
    if full>0: g+=r(x-body/2,y-h+fl,body,h-2*fl,c,'stroke="#5a1020" stroke-width="1"')+''.join(f'<line x1="{x-body/2}" y1="{y-h+fl+k*6*s}" x2="{x+body/2}" y2="{y-h+fl+k*6*s+3*s}" stroke="#ffffff33" stroke-width="1"/>' for k in range(1,int((h-2*fl)/(6*s))))
    if tag: g+=r(x+w/2-2*s,y-h+14*s,20*s,14*s,'#fffdf6','stroke="#555" stroke-width="1"')+t(x+w/2+8*s,y-h+25*s,tag,11*s,'#2b211c')
    return g
def winder_plan():
    W,H=684,236;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f7f1e6','stroke="#cdbb9f"')
    s+=t(14,18,'WINDING ROOM · WINDER W-3 · how a spool is made',10,'#2b211c','PM','start')
    # magazine
    s+=r(24,48,92,120,'#e9e2d2','stroke="#2b211c" stroke-width="2"')+lab(70,42,'CORE MAGAZINE',9)
    for k,c in enumerate(['L-401','L-402','L-403','...','L-412']): s+=r(38,58+k*21,64,14,'#e8dcc6','stroke="#6b5c52"')+lab(70,69+k*21,c,8.5)
    s+=lab(70,182,'fed in loading order',8,'#6b5c52')
    s+='<path d="M120 110 h46" stroke="#2b211c" stroke-width="2" marker-end="url(#a)"/><defs><marker id="a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8z" fill="#2b211c"/></marker></defs>'
    # winder
    s+=r(172,52,140,116,'#d9d2c4','stroke="#2b211c" stroke-width="2"')+lab(242,46,'WINDER W-3',9)+spool(242,148,1.2,.7)
    s+=r(190,60,104,18,'#111')+t(242,73,'8 MIN / SPOOL',9,'#ffd75e')
    s+='<path d="M316 130 h46" stroke="#2b211c" stroke-width="2" marker-end="url(#a)"/>'
    # tray
    s+=r(366,132,92,36,'#e9e2d2','stroke="#2b211c" stroke-width="2"')+lab(412,126,'DOFF TRAY',9)+lab(412,182,'holds one spool',8,'#6b5c52')
    s+='<path d="M462 150 h40" stroke="#2b211c" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#a)"/>'+lab(482,142,'by hand',8,'#6b5c52')
    # bench
    s+=r(506,120,70,48,'#efe3cc','stroke="#2b211c" stroke-width="2"')+lab(541,114,'SCALE',9)+lab(541,182,'weigh + log',8,'#6b5c52')
    s+='<path d="M580 150 h24" stroke="#2b211c" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#a)"/>'
    s+=r(608,60,60,108,'#e9e2d2','stroke="#2b211c" stroke-width="2"')+lab(638,54,'RACK',9)+''.join(r(614,68+k*16,48,2,'#8a7a6a') for k in range(6))
    s+=lab(342,214,'A finished spool drops onto the tray and the winder starts the next one at once.',9,'#2b211c')
    s+=lab(342,228,'If the last spool is still on the tray when the next one finishes, the winder stops: TRAY FULL.',9,'#7A161E')
    return s+'</svg>'
def scene():
    W,H=684,262;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="border:7px solid #fff;outline:1px solid #b9a894;box-shadow:0 3px 8px #0003">'+r(0,0,W,H,'#e6e1d6')+r(0,196,W,66,'#b8bfc3')+r(0,196,W,3,'#8e979c')
    s+=r(8,8,262,22,'#111')+t(139,24,'POLICE PHOTO · 6:58 A.M. · W-3',12,'#ffd75e')
    # rack with 8 slots: 1-5 filled tagged, rest empty
    s+=r(20,56,236,140,'#cfc3ae','stroke="#5f5346" stroke-width="2"')+r(20,124,236,4,'#5f5346')+lab(138,50,'RACK',10)
    for i in range(8):
        x=44+(i%4)*56;y=122 if i<4 else 192
        if i<5: s+=spool(x,y,.9,1,str(i+1))
        else: s+=lab(x,y-22,'empty',8,'#6b5c52')
    # bench with scale + papers
    s+=r(284,150,130,46,'#a88f6c','stroke="#5f5346" stroke-width="2"')+r(300,132,56,18,'#ccd3d8','stroke="#5f6b73" stroke-width="1.5"')+t(328,145,'0.00',9,'#2b211c')
    s+=f'<g transform="rotate(-8 384 140)">{r(364,124,40,26,"#fffdf6","stroke=\'#777\'")}{"".join(r(368,129+q*5,30,1.5,"#999") for q in range(4))}</g>'+lab(349,214,'bench: scale empty,',8.5,'#2b211c')+lab(349,225,'agency timesheets, her log',8.5,'#2b211c')
    # tray with spool
    s+=r(440,160,84,36,'#d9d2c4','stroke="#2b211c" stroke-width="2"')+spool(482,160,.9,1)+lab(482,214,'TRAY: 1 spool,',8.5)+lab(482,225,'no tag',8.5)
    # winder stopped with full spool
    s+=r(540,60,130,136,'#c9c2b4','stroke="#2b211c" stroke-width="2"')+spool(605,180,1.1,1)+r(552,68,106,20,'#111')+t(605,82,'STOP · TRAY FULL',9,'#ff6b6b')
    s+=lab(605,214,'WINDER: 1 full',8.5)+lab(605,225,'spool, stopped',8.5)
    s+=lab(342,252,'No spool on the floor. Mabel lay between the bench and the tray.',9,'#2b211c')
    return s+'</svg>'
def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#efe6d4','rx="6"')
    for i in range(5): s+=spool(62+i*78,230,1.35,1,str(i+1))
    s+=r(448,140,76,90,'none','stroke="#7A161E" stroke-width="3" stroke-dasharray="8 6"')+t(486,194,'?',46,'#7A161E','BS')
    s+='<g transform="rotate(-6 440 60)">'+r(330,24,200,56,'#f3ead9','rx="6" stroke="#c8202a" stroke-width="3"')+t(430,46,'WINDER W-3 · BATCH B-118',11,'#7A161E')+t(430,72,'ONE SPOOL GONE',18,'#2b211c','BS')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE MISSING<br><span style="color:#c8202a">SPOOL</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The witness named a finished spool<br>that did not yet exist.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE MILL"),("5 CASE FILES","A TO E"),("8 SPOOLS","ONE MISSING"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A winder that keeps perfect time, a rack with a gap in it,<br>and four people with a story. Rebuild the morning, then accuse.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Neville Crane','Agency site supervisor','#f0cba8','#6b4a2a','short','Runs the night crew supplied to the mill by Crane Staffing. Brings in the agency timesheets every morning.'),
('Opal Whitcombe','Dye chemist','#c99872','#1a120c','bun','Mixes every dye batch in the dye kitchen. Mabel had rejected two of her batches this month.'),
('Jasper Kilbride','Boiler engineer','#f2d2b6','#8a5a2a','beard','Keeps the steam boilers running. Mabel had reported him for a missed safety check.'),
('Saanvi Rao','Quality tester','#8d5a3b','#1a120c','long','Tests yarn strength in the quality lab. Mabel had turned down her transfer to sales.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The rack with a gap</h1>
<p>The Larkspur Textile Dye Mill dyes and winds yarn around the clock. On Tuesday, December 8, 2026, production manager <b>Mabel Ostrander</b> took over winder W-3 at the start of the early shift. At 6:47 a.m. the shift foreman, answering the winder’s stop alarm, found her dead on the winding-room floor. She had been killed by a single blow to the head.</p>
<div class=n><b>What investigators know.</b> The killer is one of the four people below and acted alone. One finished spool of yarn was gone from the winding room. It was found later that morning, hidden in a waste cage, with Mabel’s blood on its yarn.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> rebuild the winder’s morning, work out when Mabel died, test every story against the records, and find the motive. Everything you need is in this file.</p>'''))

walk=[('Finishing hall (and its waste cage)','3 minutes'),('Agency office','4 minutes'),('Quality lab','4 minutes'),('Canteen','4 minutes'),('Dye kitchen','5 minutes'),('Boiler house','6 minutes')]
P.append(page(3,f'''<div class=k>File A // The winder</div><h2 style="margin:6px 0 6px">Eight minutes a spool</h2>
{winder_plan()}
<div style="display:flex;gap:18px;margin-top:12px;align-items:flex-start"><div style="flex:1;font-size:14px"><p><b>The winder.</b> W-3 winds dyed yarn onto cores. Every spool takes exactly 8 minutes of winding and holds 2.00 kg. While the winder is paused, nothing winds.</p>
<p><b>The cores.</b> Every core has a serial number etched into it that can’t be removed. The cores go into the magazine in order and the winder takes them in that order, one per spool.</p>
<p><b>The routine.</b> When a spool drops onto the tray, the operator lifts it to the scale, writes its number and core on the log sheet, tags it and puts it on the rack.</p></div>
<div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Fastest walk from the winding room</div>{tab(['To','Time'],walk,['64%',None])}
<p style="font-size:13px"><b>Master clock.</b> The winder, the phones, the canteen turnstile and every machine log in the mill keep time from one clock. Times are a.m.</p></div></div>'''))

wlog=[('5:25','Magazine loaded: cores L-401 to L-412, in order (signed M. Ostrander)'),('5:30','START · batch B-118, madder red'),('5:47','PAUSE · yarn break'),('5:53','RESUME'),('6:40','STOP · TRAY FULL · alarm to the foreman’s office')]
sheet=[('1','L-401','2.00'),('2','L-402','2.01'),('3','L-403','1.99'),('4','L-404','2.00'),('5','L-405','2.00'),('6','',''),('7','','')]
P.append(page(4,f'''<div class=k>File B // The records</div><h2 style="margin:6px 0 6px">What the winder wrote down</h2>
<div class=k style="font-size:11px;margin-bottom:2px">W-3 control log · Dec 8</div>{tab(['Time','Event'],wlog,['70px',None])}
<p style="font-size:13px;margin-top:-4px">The control log records only starts, pauses, resumes and stops. It does not record when each spool finishes.</p>
<div style="display:flex;gap:18px;margin-top:8px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Mabel’s log sheet · W-3 · B-118</div>{tab(['Spool','Core','kg'],sheet)}<p style="font-size:12.5px;margin-top:-4px">In her handwriting. No times are written on the sheet.</p></div>
<div style="flex:1">{doc('YARN METER · W-3','Batch B-118, wound when the winder stopped: <b>16.00 kg</b>.')}<div style="height:10px"></div>{doc('THE FOREMAN','“The alarm went at 6:40. I was at the far end of the mill and got there at 6:47. The winder had stopped with a full spool on it and another on the tray. Mabel was on the floor. I touched nothing.”')}</div></div>'''))

found=[('Rack','5 spools, tagged 1 to 5','L-401, L-402, L-403, L-404, L-405'),('Doff tray','1 spool, no tag','L-407'),('Winder','1 full spool, stopped','L-408'),('Finishing-hall waste cage, 7:30','1 spool, no tag, her blood on the yarn','L-406')]
P.append(page(5,f'''<div class=k>File C // The scene</div><h2 style="margin:6px 0 6px">What the police found</h2>
{scene()}
<div class=k style="font-size:11px;margin:12px 0 2px">Every spool of batch B-118 · read from the etched cores</div>{tab(['Where','What','Core'],found,['190px','230px',None])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('MEDICAL EXAMINER','A single blow to the head; death within moments. Her blood is on the yarn of the waste-cage spool only. Time of death between 6:00 and 6:47.')}{doc('THE WASTE CAGE','An open cage of yarn waste in the finishing hall, on the way from the winding room to the canteen. Anyone can reach it. It is not watched.')}</div>'''))

mv=[('Neville','Desk phone in the agency office: call from 6:05:10 to 6:13:40. Canteen turnstile: 6:41:20. He says he did the finishing-hall headcount from about 6:15. No machine or clock in the finishing hall records who is there.'),
('Opal','Dye kitchen. The dye dispenser pours only while the chemist holds her thumb on its reader, and logs every pour: 6:11–6:14, 6:18–6:21, 6:26–6:29, 6:33–6:36, 6:40–6:43. Every pour is her thumbprint.'),
('Jasper','Boiler house. The blowdown valve on Boiler 2 opens only while its lever is held by hand, beside the boiler, and the boiler logs every opening: 6:13–6:16, 6:20–6:23, 6:28–6:31, 6:35–6:38, 6:43–6:46.'),
('Saanvi','Quality lab. Recorded video call with a customer, 6:12 to 6:44, from the lab’s fixed wall camera. She is at her bench, on screen, for the whole call.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times, Tuesday morning.</p>
{tab(['Person','Record'],mv,['90px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE FOREMAN’S ROUND','The foreman was at the far end of the mill, with the packing crew, from 6:00 until the alarm. Nobody else worked in or near the winding room that morning.')}{doc('THE TIMESHEETS','Crane Staffing’s night timesheets were found on Mabel’s bench, lying on top of her log sheet. Neville says he left them there.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE DOORS','The winding room has one door, onto the main corridor. The corridor joins every room listed in File A.')}{doc('MABEL’S HABIT','The foreman: “Mabel never left a spool on the tray. She logged every spool the minute it came off. She was proud of it.”')}</div>'''))

st=[(0,"I took the agency timesheets over to Mabel at 5:58. She was weighing spool five and writing L-405 on her sheet, as neat as ever. I was back at my desk for a call at 6:05. After that I was on the finishing-hall headcount until breakfast."),
(1,"I was pouring the indigo batch all morning. The dispenser won’t pour unless your thumb is on it."),
(2,"I was blowing down Boiler 2. You stand at the lever and hold it. I didn’t leave the boiler house."),
(3,"I was on a call with a customer in the lab from 6:12. They recorded the whole thing.")]
P.append(page(7,f'''<div class=k>File E // Behind the shift</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('M. OSTRANDER · YIELD CHECK · DEC 7','“Night winding: six machines, six operators. Crane Staffing bills us for fourteen winders a night. Eight names on its invoices have never badged into this mill.”')}{doc('COMPANY REGISTER','Crane Staffing Ltd. Director: Neville Crane. Only customer: Larkspur Textile Dye Mill.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MABEL’S DIARY · FRI DEC 11','“9:00. Finance director + N. Crane. Crane Staffing contract. Bring yield check and badge records.”')}{doc('M. OSTRANDER · THREE NOTES','To O. Whitcombe: “Batches 88 and 91 rejected: off shade.” To the safety officer: “J. Kilbride missed the Nov 30 boiler check.” To S. Rao: “Transfer to sales not approved.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['N. Crane','O. Whitcombe','J. Kilbride','S. Rao']
grid='<table><tr><th>Suspect</th><th style="width:20%">Where, 6:15 to 6:45?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Statement fits the records?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Mabel Ostrander?',1),('When did each spool come off the winder? Show the timetable.',2),('Which spool is missing, and what does it tell you about when she died?',1),('How are the other three ruled out?',2),('What was the motive?',1)]
HT='<b>1.</b> Start at 5:30 and add 8 minutes of winding per spool. The pause adds no yarn. Does spool 8 finish when the winder stopped?<br><b>2.</b> Which core is missing? The winder did not stop when spool 7 finished. So when was spool 6 lifted off the tray?<br><b>3.</b> Test every statement against your timetable, minute by minute.'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">YOUR NEXT CASE<br><span style="color:#c8202a">IS ALREADY PACKED</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 027</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE OVERNIGHT PARCEL</div><div style="font:italic 20px/1.5 Lora">The crate’s weight never changed.<br>Its contents did.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
TT=tab(['Spool','1','2','3','4','5','6','7','8'],[('Off the winder','5:38','5:46','6:00','6:08','6:16','6:24','6:32','6:40')])
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Missing Spool</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS NEVILLE CRANE</div>
<p>Mabel had found that Crane Staffing billed the mill for eight winders who did not exist, and she was taking it to the finance director on Friday. Neville killed her at the winder and carried off the bloodied spool. To explain the timesheets on her bench he described a visit at 5:58, and he named a spool that had not yet been wound.</p><h2>How you could prove it</h2>
{stp(1,'Rebuild the winder’s timetable.','<p>Eight minutes of winding per spool from 5:30, with nothing wound during the 5:47 to 5:53 pause, so spool 3 took 14 minutes:</p>'+TT+'<p style="margin-top:-4px">Spool 8 finishes at 6:40, exactly when the winder stopped, which confirms it.</p>')}
{stp(2,'The missing spool dates the death.','<p>The meter wound 16.00 kg, eight spools; seven were in the room. The missing core is <span style=white-space:nowrap>L-406</span>: spool 6, the bloodied spool in the waste cage. It came off at 6:24. The winder did not stop at 6:32, so someone had lifted it off the tray by then; but spool 7 then sat on the tray until the 6:40 stop, and spool 6 was never logged. Mabel, who logged every spool the minute it came off, was struck while handling spool 6, between 6:24 and 6:32.</p>')}
{stp(3,'The spool that did not exist.','<p>At 5:58 the winder had only just resumed after the yarn break. Spool 3 was still winding and only two spools were finished. Spool 5 dropped at 6:16. Neville saw Mabel weighing it, so he was in the winding room after 6:16, when he claims to have been on the finishing-hall headcount. Nothing records him between 6:13:40 and 6:41:20.</p>')}''','SEALED SOLUTION'),
page(2,f'''{stp(4,'The other three were held to their posts.','<p>Opal’s thumb was on the dye dispenser in bursts no more than 5 minutes apart from 6:11 to 6:43, and the winding room is 10 minutes there and back. Jasper held the Boiler 2 lever in bursts no more than 5 minutes apart from 6:13 to 6:46, with 12 minutes there and back. Saanvi was on camera in the quality lab from 6:12 to 6:44.</p>')}
{stp(5,'Why.','<p>To protect the ghost-worker contract. Crane Staffing, whose only customer was the mill, billed the mill for fourteen winders when six did the work. Friday’s meeting with the yield check and the badge records would have ended the contract and exposed the fraud.</p>')}
<h2 style="margin-top:12px">If you accused someone else</h2>
<p><b>Opal</b> had two batches rejected, but the dispenser logged her thumbprint at least every 5 minutes from 6:11 to 6:43: never long enough to reach the winding room and back.</p>
<p><b>Jasper</b> had been reported, but the Boiler 2 lever, held by hand at the boiler, logged him at least every 5 minutes from 6:13 to 6:46, 6 minutes away.</p>
<p><b>Saanvi</b> lost her transfer, but she was on a recorded call at her bench from 6:12 to 6:44.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Dec 7','Mabel’s yield check finds eight ghost winders on Crane Staffing’s invoices.'),('6:05 to 6:13','Neville’s call from the agency office.'),('About 6:17','He brings the timesheets to the winding room and sees spool 5 weighed and logged.'),('6:24 to 6:32','Spool 6 comes off. As Mabel lifts it, he strikes her.'),('By 6:37','He leaves with spool 6 and pushes it into the finishing-hall waste cage.'),('6:40','Spool 7 is still on the tray: TRAY FULL.'),('6:41:20','Neville goes through the canteen turnstile.')],['150px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,TI+': Case File '+CN),(OUT+'solution_'+VER,S,TI+': Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
