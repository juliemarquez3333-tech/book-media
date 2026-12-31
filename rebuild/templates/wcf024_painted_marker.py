exec(open('lib.py').read().split('def nxt')[0])
CN='024'
OUT='../drafts/WCF-024_The_Painted_Marker_'
VER='v3'
TI='The Painted Marker'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
OR='#e8742a'

def post(x,y,s=1,strip=True):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+=r(-6,-150,12,150,'#f4f1ea','stroke="#555" stroke-width="1.5"')
    if strip: g+=r(-6,-18,12,18,'#8a4b22','stroke="#555" stroke-width="1.5"')+''.join(f'<circle cx="{-3+(i*5)%9}" cy="{-15+i*4}" r="1.2" fill="#5a2e12"/>' for i in range(4))
    g+=r(-6,-150,12,8,'#e8e4dc','stroke="#555" stroke-width="1.5"')
    for i,(cx,w) in enumerate([(-34,26),(-10,30),(18,26),(-22,24),(6,26),(-4,22)]):
        cy=-2 if i<3 else -12
        if i>=3: cy=-10
        g+=f'<ellipse cx="{cx+(i>2)*4}" cy="{cy}" rx="{w/2}" ry="9" fill="#b9a383" stroke="#6b5530" stroke-width="1.5"/>'
    return g+'</g>'
def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#f0c98e','rx="6"')
    s+='<path d="M0 170 L80 120 L130 140 L200 90 L260 130 L330 110 L420 150 L470 120 L560 160 V300 H0z" fill="#c98a4b"/>'+r(0,210,560,90,'#e2b27a')
    s+='<path d="M60 250 L280 190 L500 250" stroke="#7A161E" stroke-width="2.5" stroke-dasharray="7 6" fill="none"/>'
    for x in (60,500): s+=r(x-10,232,20,30,'#9a9a92','stroke="#444" stroke-width="2"')+r(x-14,228,28,6,'#777')
    s+=lab(60,280,'P-1',12)+lab(500,280,'P-2',12)
    s+=post(280,206,0.85,False)+r(274.9,94,10.2,24,OR,'opacity=".0"')
    s+='<g transform="rotate(7 455 70)">'+r(390,34,140,70,'#f3ead9','rx="6" stroke="#c8202a" stroke-width="3"')+t(460,60,'MARKER M-7',11,'#7A161E')+t(460,92,'MOVED',30,'#2b211c','BS')+'</g>'
    return s+'</svg>'
S_=0.36;X0=46;Y0=20
def P_(E,N): return X0+E*S_,Y0+(800-N)*S_
def mapsvg():
    W,H=360,340;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f7f1e6','stroke="#cdbb9f"')
    for e in range(0,700,100):
        x,_=P_(e,0);s+=f'<line x1="{x}" y1="{Y0}" x2="{x}" y2="{Y0+288}" stroke="#d9ccb6" stroke-width="1"/>'+lab(x,Y0+300,str(e),8,'#6b5c52')
    for n in range(0,900,100):
        _,y=P_(0,n);s+=f'<line x1="{X0}" y1="{y}" x2="{X0+216}" y2="{y}" stroke="#d9ccb6" stroke-width="1"/>'+lab(X0-6,y+3,str(n),8,'#6b5c52','end')
    x1,y1=P_(340,470);x2,y2=P_(600,330)
    s+=f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}" fill="#c98a4b" opacity=".45" stroke="#8a5a2a" stroke-dasharray="4 3"/>'+lab((x1+x2)/2+8,y1-4,'NORTH CUT',8,'#6b3a12')
    for nm,E,N in (('M-6',420,760),('M-8',420,40)):
        x,y=P_(E,N);s+=f'<circle cx="{x}" cy="{y}" r="4.5" fill="#fff" stroke="#7A161E" stroke-width="2"/>'+lab(x+8,y+4,nm,9.5,'#7A161E','start')
    for nm,E,N in (('P-1',0,0),('P-2',0,800)):
        x,y=P_(E,N);s+=r(x-5,y-5,10,10,'#2b211c')+lab(x+9,y+(-6 if N==0 else -4),nm,10,'#2b211c','start')
    s+=lab(X0+108,Y0+318,'East (m) →',8.5,'#6b5c52')+f'<text x="12" y="{Y0+150}" font-size="8.5" font-family="PM" fill="#6b5c52" transform="rotate(-90 12 {Y0+150})" text-anchor="middle">North (m) →</text>'
    s+=lab(X0+250,Y0+190,'Redmesa',8.5,'#6b5c52','start')+lab(X0+250,Y0+202,'quarry',8.5,'#6b5c52','start')+lab(X0+250,Y0+214,'lease',8.5,'#6b5c52','start')
    return s+'</svg>'
def paint():
    s='<svg width="250" height="300" viewBox="0 0 250 300">'+r(0,0,250,300,'#f7f1e6','stroke="#cdbb9f"')
    s+=lab(125,18,'M-7 BASE · POLICE PHOTO, 4:30 P.M.',8.5)
    s+=r(110,30,20,190,'#f6f4ee','stroke="#555" stroke-width="1.5"')
    s+=r(110,220,20,30,'#8a4b22','stroke="#555" stroke-width="1.5"')+''.join(f'<circle cx="{114+(i*7)%13}" cy="{225+i*6}" r="1.6" fill="#5a2e12"/>' for i in range(4))
    s+=r(113,120,14,14,OR,'stroke="#555" stroke-width="1"')+'<path d="M113 120 l14 0 l0 14" fill="none" stroke="#bbb" stroke-width="1"/>'
    s+='<path d="M130 127 h20" stroke="#7A161E" stroke-width="1.5"/>'+lab(154,124,'scraped at 20 cm:',8.5,'#7A161E','start')+lab(154,135,'orange under white',8.5,'#7A161E','start')
    s+='<path d="M130 220 h20" stroke="#7A161E" stroke-width="1.5"/>'+lab(154,217,'both coats',8.5,'#7A161E','start')+lab(154,228,'end here',8.5,'#7A161E','start')
    s+='<path d="M130 237 h20" stroke="#7A161E" stroke-width="1.5"/>'+lab(154,244,'bare, rusted',8.5,'#7A161E','start')+lab(154,255,'steel: 9 cm',8.5,'#7A161E','start')
    for cx,cy,w in [(78,268,34),(112,272,36),(146,268,34),(94,256,30),(128,256,30)]: s+=f'<ellipse cx="{cx}" cy="{cy}" rx="{w/2}" ry="10" fill="#b9a383" stroke="#6b5530" stroke-width="1.5"/>'
    s+=lab(125,294,'top of the cairn stones',8.5,'#6b5c52')
    return s+'</svg>'
P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE PAINTED<br><span style="color:#c8202a">MARKER</span></div><div style="font:italic 21px Lora;margin-bottom:28px">Two fixed stations proved<br>the boundary marker had been moved.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE SURVEY"),("5 CASE FILES","A TO E"),("2 PILLARS","ONE MARKER"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A steel post in a desert cairn, two coats of paint, and a fall that wasn’t.<br>Measure the marker, read the paint, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Thea Rawlings','Surveyor','#f2d2b6','#8a5a2a','long','Runs the GPS rover and keeps the boundary records for the survey.'),
('Ambrose Kettering','Photographer','#c99872','#2a1a10','beard','Photographs every find and every repair. Constance had dropped his photos from her book.'),
('Paloma Iturbe','Conservator','#d9a77e','#1a120c','bun','Repairs the kiva walls and keeps the markers painted. Constance was reporting her to the state office.'),
('Wade Holcomb','Ranger, east gate','#f0cba8','#6b6b6b','short','Watches the east gate, where quarry trucks come and go. Constance had complained about him.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The boundary line</h1>
<p>The Arroyo Crown Archaeological Survey maps a protected stretch of high desert. Its boundary is a line of twelve numbered steel posts, M-1 to M-12, each standing in a cairn of stones. On Tuesday, November 24, 2026, survey director <b>Dr. Constance Albee</b> was found dead at the foot of a low ledge beside marker M-7. It looked as if she had slipped while checking the marker.</p>
<div class=n><b>What investigators know.</b> She did not die from a fall. She was struck on the head and left below the ledge to look like an accident. Whoever killed her also moved marker M-7 that day. The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out where M-7 really stood, when and why it was moved, and who was at the marker when Constance died. Everything you need is in this file. A pencil and a calculator with a square-root key help.</p>'''))

dist=[('Marker M-6','5 minutes'),('East gate hut','15 minutes'),('Marker M-11','20 minutes'),('Crown Kiva','30 minutes'),('Survey camp','35 minutes')]
P.append(page(3,f'''<div class=k>File A // The ground</div><h2 style="margin:6px 0 6px">A line across the mesa</h2>
<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:none">{mapsvg()}</div>
<div style="flex:1;font-size:14px"><p><b>The survey grid.</b> Distances in metres, East and North from pillar P-1. The two fixed survey pillars never move: <b>P-1 at East 0, North 0</b> and <b>P-2 at East 0, North 800</b>. Markers M&#8209;6 and M&#8209;8 are shown; M&#8209;7 stands between them. Crown Kiva is off this map, 2 km to the west.</p>
<p><b>The rule.</b> The protected boundary runs in a straight line from each marker to the next. Everything west of the line is protected. East of it is the Redmesa quarry lease, where digging is allowed.</p>
<p><b>The north cut.</b> Redmesa’s newest gravel cut, shaded on the map. Its west edge is at East 340.</p></div></div>
<div style="display:flex;gap:18px;margin-top:8px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Fastest walking time to marker M-7</div>{tab(['From','Time, one way'],dist,['58%',None])}</div>
<div style="flex:1;font-size:13.5px"><p><b>No shortcuts.</b> The survey’s one ATV stayed parked at camp from 12:00 to 3:15 (its GPS log). The quarry trucks never leave the haul road east of the gate.</p><p><b>Master clock.</b> The survey base station, the radio logger, the rover, both survey cameras, the tablet and the gate register keep time from one clock. Times are p.m. unless marked.</p></div></div>'''))

cert=[('M-6','868.3 m','421.9 m'),('M-7','580.0 m','580.0 m'),('M-8','421.9 m','868.3 m')]
pol=[('M-6','868.3 m','421.9 m'),('M-7','500.0 m','500.0 m'),('M-8','421.9 m','868.3 m')]
P.append(page(4,f'''<div class=k>File B // The two fixed stations</div><h2 style="margin:6px 0 6px">Measured from the pillars</h2>
<p style="font-size:14px">Every marker’s place is fixed by its straight-line distance from the two pillars. The 2019 boundary certificate, signed by the state, records where the markers must stand. Police measured the posts again at 4:30 p.m. with a laser rangefinder, accurate to 0.1 m.</p>
<div style="display:flex;gap:18px"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">2019 boundary certificate</div>{tab(['Marker','From P-1','From P-2'],cert)}</div><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Police measurement · Nov 24, 4:30</div>{tab(['Post','From P-1','From P-2'],pol)}</div></div>
<div style="display:flex;gap:20px;align-items:flex-start;margin-top:4px"><div style="flex:none">{paint()}</div>
<div style="flex:1;display:flex;flex-direction:column;gap:10px">{doc('MARKER PAINT LOG · P. ITURBE','Apr 14: all twelve posts painted orange, brushed right down to the top of each cairn.<br>Nov 24: all twelve given a white top coat over the orange, again brushed right down to the cairn. M-6 at 11:10 a.m., M-7 at 11:20 a.m., M-8 at 11:30 a.m.<br>Survey tablet, 11:20 a.m.: photo of M-7 with the wet white coat brushed right down to its stones.')}
{doc('POLICE PAINT EXAMINATION · M-7','Scraped at 20 cm above the stones: steel, then orange, then white. The orange and the white both stop on the same line, 9 cm above the stones. Below that line the steel is bare and rusted, the way steel looks after years buried in a cairn. M-6 and M-8 are painted right down to their stones. On the straight line between M-6 and M-8, police found an empty post socket in a heap of freshly disturbed stones, flecked with fresh white paint.')}
{doc('THE CAIRN','One person can lift a post and build it a new cairn in about twenty minutes. The M-7 cairn stones are freshly turned.')}</div></div>'''))

rad=[('1:30','Constance','“Check-in. At M-5, walking south along the line.”'),('1:30','Thea','“Check-in. On the line with the rover.”'),('1:52','Constance','“Walking up to M-7 now. The line looks wrong.”'),('2:30','Thea','“Check-in. Still on the line.”'),('2:30','Constance','No answer. Called again at 2:35 and 2:45: no answer.')]
P.append(page(5,f'''<div class=k>File C // The last hour</div><h2 style="margin:6px 0 6px">What Constance left behind</h2>
<div class=k style="font-size:11px;margin-bottom:2px">Radio logger · Nov 24 (every call is recorded with its time)</div>{tab(['Time','Caller','Words'],rad,['70px','110px',None])}
<p style="font-size:13px;margin-top:-4px">Everyone working out on the boundary line must check in by radio at half past each hour. A radio call carries a voice, not a place.</p>
<div style="display:flex;gap:18px;margin-top:8px">{doc('HER NOTEBOOK · LAST ENTRY','“1:50. At M-6. Sighted along the line to M-8: M-7 stands well to the right of it, to the west. Going up to check. Inspector walks the line with us tomorrow.”')}
{doc('HER CAMERA · LAST FRAME','1:58 p.m. The M-7 post from four metres away, standing in a cairn of freshly turned stones. Nobody in the frame. No frames after 1:58.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MEDICAL EXAMINER','A single blow to the head. She died within a few minutes and was placed below the ledge afterwards. Her radio was found switched on and working.')}{doc('FOUND','3:20 p.m., by Wade Holcomb, who walked out from the gate hut after the missed calls. Body 6 m west of the M-7 post.')}</div>
<div class=n style="margin-top:12px">Investigators are sure of one thing: had Constance been alive at 2:30, she would have answered her check-in.</div>'''))

mv=[('Thea','Rover R-2 log under her login (File E). Radio check-ins at 1:30 and 2:30 (File C).'),
('Ambrose','Photographing Paloma’s repairs at Crown Kiva. His camera: frames at 1:56, 2:07, 2:19 and 2:31, each showing Paloma at work on the kiva wall.'),
('Paloma','Repairing the kiva wall. The survey tablet: her treatment photos at 2:00, 2:14 and 2:28, each with Ambrose in frame holding the scale bar.'),
('Wade','East gate register: every truck in or out is signed by its driver and countersigned by him in the hut, at 1:52, 2:03, 2:12, 2:21 and 2:31. Three drivers say he never left the hut.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times, Tuesday afternoon.</p>
{tab(['Person','Record'],mv,['90px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('ROVER R-2 · TWO MODES','<b>WALK:</b> the surveyor carries the rover on its pole and presses a button at each new point. Each point is a new position.<br><b>STATIC:</b> the rover stands on its tripod and logs its own position once a minute. It needs nobody beside it, but it starts and stops only when someone presses its button: it has no remote and no timer.')}{doc('ON THE MESA','Out on the mesa on Tuesday afternoon: Constance, the four suspects and the quarry drivers at the gate. Thea had rover R-2. No one else carried a rover.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE SURVEY CAMERAS','Ambrose’s camera and the tablet are both locked to the master clock. Every picture is stamped with its time and cannot be altered.')}{doc('THE KIVA','Crown Kiva is a ruin in a hollow. 2 km west of the line, reached only by the long path round the canyon. From it you cannot see the boundary line.')}</div>'''))

st=[(0,"I spent the whole afternoon walking the line between M-10 and M-12 with the rover, taking spot heights every few minutes. M-7 has stood where it is all season. If it’s off the line, a quarry grader knocked it months ago."),
(1,"From half past one I was at the kiva with Paloma, photographing her repairs. I never went near the line."),
(2,"I whitened all twelve markers this morning, then spent the afternoon on the kiva wall with Ambrose."),
(3,"I was in the gate hut signing trucks in and out. After she missed her calls I walked out and found her at twenty past three.")]
P.append(page(7,f'''<div class=k>File E // Behind the boundary</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('ROVER R-2 · LOG · T. RAWLINGS','12:10 to 1:00: WALK, 22 points, M-10 to M-11.<br>1:05 to 2:35: STATIC at M-11. 91 positions, one a minute, all within 1 cm.<br>2:40 to 3:10: WALK, 9 points.')}{doc('REDMESA PERMIT · CONDITION 4','“Any excavation west of the certified boundary will result in immediate revocation of this permit and referral of the site manager for criminal investigation.” Registered site manager: Lyndon Corrigan.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('STATE INSPECTION NOTICE · NOV 20','“The preliminary inspection on Nov 25 will walk the painted marker line on foot. Pillar measurements will be ordered only if an irregularity is reported.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('NOTE IN THEA’S TENT','In Lyndon Corrigan’s handwriting: “T, I can’t stop thinking about tomorrow’s inspection. Thank you for everything. I love you. L.”')}{doc('C. ALBEE TO THREE PEOPLE','To A. Kettering: “The book will use the archive photographs, not yours.” To P. Iturbe: “I am reporting your unapproved wall repairs.” To the ranger district: “W. Holcomb lets quarry trucks through after hours.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['T. Rawlings','A. Kettering','P. Iturbe','W. Holcomb']
grid='<table><tr><th>Suspect</th><th style="width:20%">Where, 1:58 to 2:30?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Statement fits the records?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Constance Albee?',1),('Where should M-7 stand, and where does it stand now? Show the numbers.',2),('When was M-7 moved, and what do the paint layers show?',1),('How are the other three ruled out?',2),('What did the moved marker hide, and why did the killer care?',2)]
HT='<b>1.</b> Both pillars are the same distance from M-7, so it sits at North 400. For each pair of distances, East = √(distance² − 400²).<br><b>2.</b> The paint stops where the cairn was when it was brushed on. What would the foot of the post look like if it had been moved before 11:20?<br><b>3.</b> Check each record in File D: does it show the person, or only something they had with them?'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">THE NEXT SOUND<br><span style="color:#c8202a">CARRIES FAR</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 025</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE ECHO CHAMBER</div><div style="font:italic 20px/1.5 Lora">The tunnel returned an echo<br>the killer could not explain.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Painted Marker</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS THEA RAWLINGS</div>
<p>Thea’s partner, quarry manager Lyndon Corrigan, had dug the north cut into protected ground. With the inspector due next day, she left her rover logging alone, moved M-7 west to put the cut outside the line, and killed Constance when she came to check.</p><h2>How you could prove it</h2>
{stp(1,'M-7 was moved 120 m west.','<p>Equal distances put M-7 at North 400. Certificate: 400² + 420² = 580², so East 420, in line with M-6 and M-8. Now: 400² + 300² = 500², East 300. The bent line skirts the north cut (edge East 340); the true line puts the cut 80 m inside protected ground.</p>')}
{stp(2,'It was moved after 11:20 a.m. that day.','<p>Both coats were brushed down to the cairn. Moved before 11:20, the white would reach the new stones, over bare steel. Instead orange and white stop together 9 cm up, and the empty socket flecked with fresh white paint sits on the true line: the post was lifted out of its old cairn after 11:20 and moved. Thea’s “all season” is false.</p>')}
{stp(3,'Three people are accounted for from 1:58 to 2:30.','<p>Constance’s last frame is 1:58 and she missed the 2:30 call. Ambrose and Paloma appear in each other’s kiva photos at gaps of 14 minutes at most, against a 60-minute round trip. Wade’s countersigns are never more than 11 minutes apart, against 30.</p>')}
{stp(4,'Thea’s alibi is a machine and a voice.','<p>She says she was walking the line taking points. The log shows STATIC 1:05 to 2:35: the rover stood alone at M-11. Radio calls carry no place. She had 90 minutes, with M-7 twenty minutes away; the rover stops only by hand, so she was back at M-11 by 2:35.</p>')}
{stp(5,'Why it mattered.','<p>Condition 4: digging west of the boundary meant losing the permit and a criminal referral for Lyndon. His note shows Thea was his partner, and the inspection was the next day. The inspection would walk the painted marker line, so a moved marker could pass.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Ambrose</b> had lost his book credit. But the tablet photographs him holding the scale bar at the kiva at 2:00, 2:14 and 2:28, thirty minutes from M-7.</p>
<p><b>Paloma</b> painted the markers and knew the posts well, and was about to be reported. But Ambrose’s frames show her at the kiva wall at 1:56, 2:07, 2:19 and 2:31. Her paint log is what dates the move.</p>
<p><b>Wade</b> was in trouble over the quarry trucks and found the body. But he countersigned trucks at 2:03, 2:12, 2:21 and 2:31, with drivers beside him, fifteen minutes from M-7 each way.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('11:20 a.m.','Paloma whitens M-7 in its true place, East 420, North 400.'),('1:05','Thea sets rover R-2 logging STATIC at M-11 and walks to M-7.'),('About 1:25 to 1:50','She lifts the post and builds a new cairn at East 300, 9 cm shallower.'),('1:30','She checks in by radio: “On the line with the rover.”'),('1:50 to 1:58','Constance sees M-7 off the line from M-6, walks up and photographs the fresh cairn.'),('1:58 to about 2:15','Thea kills her, leaves her below the ledge and heads back to M-11.'),('2:30','Thea checks in by radio on her way back.'),('2:35','At M-11, she stops the rover by hand.'),('3:20','Wade finds Constance.')],['150px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,TI+': Case File '+CN),(OUT+'solution_'+VER,S,TI+': Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
