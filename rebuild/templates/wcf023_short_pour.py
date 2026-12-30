exec(open('lib.py').read().split('def nxt')[0])
CN='023'
OUT='../drafts/WCF-023_The_Short_Pour_'
VER='v3'
TI='The Short Pour'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
AM='#b8741a'

def bottle(x,y,s=1,label=True):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+='<path d="M-10 -120 h20 v30 q26 14 26 44 v120 q0 10 -10 10 h-52 q-10 0 -10 -10 v-120 q0 -30 26 -44z" fill="#e9d8b8" stroke="#6b5530" stroke-width="2.5"/>'
    g+='<path d="M-30 -30 v100 q0 6 6 6 h48 q6 0 6 -6 v-100z" fill="'+AM+'" opacity=".85"/>'
    g+=r(-12,-136,24,18,'#8a5a2a','rx="3"')
    if label: g+=r(-30,0,60,48,'#f6efdc','stroke="#6b5530"')+t(0,18,'EMBER VALE',7.5,'#7A161E')+t(0,32,'B-14',12)+t(0,43,'BATCH 31',6.5,'#6b5c52')
    return g+'</g>'
def glass(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-18 -50 q-4 30 6 44 q6 8 12 8 q6 0 12 -8 q10 -14 6 -44z" fill="#fffdf6" stroke="#6b5530" stroke-width="2"/><path d="M-14 -20 q2 14 8 18 q6 2 12 0 q6 -4 8 -18z" fill="{AM}" opacity=".8"/><path d="M0 2 v26 M-14 30 h28" stroke="#6b5530" stroke-width="2.5"/></g>'
def scale():
    s='<svg width="300" height="300" viewBox="0 0 300 300">'+r(0,0,300,300,'#f7f1e6','stroke="#cdbb9f"')
    s+=bottle(150,170,1)+r(60,250,180,22,'#5f6b73','rx="4"')+r(110,276,80,18,'#111','rx="3"')+t(150,290,'1,203 g',14,'#ffd75e')
    s+=lab(150,22,'B-14 WITH ITS CORK ON THE EVIDENCE SCALE, 5:40 P.M.',8.5)
    return s+'</svg>'
def plan():
    W,H=684,300;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f7f1e6','stroke="#cdbb9f"')
    s+=t(14,18,'EMBER VALE DISTILLERY · SITE PLAN · not to scale',10.5,'#2b211c','PM','start')
    B=[(30,40,180,100,'STILL HOUSE','spirit safe'),(250,40,190,100,'BONDED WAREHOUSE','casks 109 to 112'),(480,40,180,100,'BOTTLING HALL','line + case store'),(30,170,180,100,'SHOP + TASTING BAR','till'),(250,170,190,100,'BLENDING LAB','hatch tray in corridor'),(480,170,180,100,'OFFICE','desk phone · key safe')]
    for x,y,w,h,n,sub in B: s+=r(x,y,w,h,'#efe3cc','stroke="#2b211c" stroke-width="2"')+t(x+w/2,y+44,n,12)+lab(x+w/2,y+62,sub,8.5,'#6b5c52')
    s+=r(250,150,430,12,'#e2d5bd')+lab(520,159,'covered corridor',7.5,'#6b5c52')
    s+=r(330,136,30,8,'#7A161E')+lab(400,159,'warehouse door',8,'#7A161E')
    return s+'</svg>'
def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#21160f','rx="6"')
    s+=r(0,232,560,68,'#3b2a1c')+bottle(190,190,1.05)+glass(330,226,1.5)
    s+='<g transform="rotate(-6 450 110)">'+r(380,70,150,80,'#f3ead9','rx="6" stroke="#c8202a" stroke-width="3"')+t(455,98,'B-14 WEIGHED',11,'#7A161E')+t(455,130,'FULL',30,'#2b211c','BS')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE SHORT<br><span style="color:#c8202a">POUR</span></div><div style="font:italic 21px Lora;margin-bottom:28px">One tasting glass was fatal.<br>The bottle blamed for the pour was still full.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE DISTILLERY"),("5 CASE FILES","A TO E"),("6 VESSELS","ONE GLASS"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A bottle on a desk, a glass on a tray, and a staged accident.<br>Weigh the bottle, follow the liquid, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Everett Sallow','Co-owner, finance','#f0cba8','#6b4a2a','short','Runs the money side of Ember Vale and signs its loans.'),
('Cyrus Mbeki','Stillman','#8a5a3c','#1a120c','beard','Runs the copper stills. Ottilie had been changing how he made his cuts.'),
('Halina Petrakis','Tours and shop','#f2d2b6','#3a2a1c','bun','Runs the visitor tours and the shop. Ottilie had turned down her move into blending.'),
('Dougal Fry','Warehouseman','#e8b896','#8a8a8a','short','Looks after the casks. Ottilie had questioned his November cask records.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The blending lab</h1>
<p>Ember Vale Craft Distillery makes whisky in a converted mill. On Friday, November 20, 2026, master blender <b>Ottilie Graves</b> drank from a tasting glass in her lab and collapsed at about 4:50 p.m. Bottle B-14 of the new Batch 31 stood open beside the glass, and both held the same toxic substance. It looked like a contaminated batch: a terrible accident on the bottling line.</p>
<div class=n><b>What investigators know.</b> It was no accident. Someone poisoned the glass, and also the bottle, to make it look as if she had poured from it. The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out where the liquid in the glass really came from, who fetched it, and why. Everything you need is in this file. A pencil helps.</p>'''))

dist=[('Office','2 minutes'),('Blending lab','2 minutes'),('Still house','3 minutes'),('Bottling hall','3 minutes'),('Shop','4 minutes')]
P.append(page(3,f'''<div class=k>File A // The distillery</div><h2 style="margin:6px 0 6px">Six rooms under one roof</h2>
{plan()}
<div style="display:flex;gap:18px;margin-top:10px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Fastest walking time to the warehouse door</div>{tab(['From','Time, one way'],dist,['58%',None])}</div>
<div style="flex:1.1;font-size:14px"><p><b>The warehouse.</b> The bonded warehouse holds the casks. It has one door; a sensor logs every time it opens. Its key hangs in the office key safe, whose code all four suspects know.</p>
<p><b>The hatch.</b> Samples for the blender are left on the hatch tray in the covered corridor outside her lab, which runs from the warehouse door past the lab to the office. Anyone passing can use it; there is no camera.</p></div></div>
<p style="font-size:13.5px"><b>Master clock.</b> The warehouse door sensor, the spirit safe, the shop till, the still-house camera, the office phone, the lab hatch and the evidence scale keep time from one clock. Times are p.m. unless marked.</p>'''))

lab_r=[('Liquid left in the glass (9 ml)','61.4%','Yes'),('Liquid in bottle B-14','46.0%','Yes')]
P.append(page(4,f'''<div class=k>File B // The bottle</div><h2 style="margin:6px 0 6px">Weighed and tested</h2>
<div style="display:flex;gap:20px;align-items:flex-start"><div style="flex:none">{scale()}</div>
<div style="flex:1;font-size:14px">{doc('BOTTLING LINE RECORD · B-14','Batch 31, 46.0% alcohol. Filled 2:15 p.m. Empty bottle and cork (tare, printed on the label): <b>548 g</b>. Filled weight: <b>1,203 g</b>. Cork pushed in, no seal.')}
<div style="height:10px"></div>{doc('BATCH 31 · WEIGHTS','700 ml of Batch 31 weighs 655 g.<br>One 25 ml tasting pour weighs 23 g.<br>Fill weights never vary by more than 1 g.')}</div></div>
<div class=k style="font-size:11px;margin:12px 0 2px">Police laboratory · Nov 21</div>{tab(['Sample','Alcohol strength','Toxic substance found?'],lab_r,[None,'150px','190px'])}
<p style="font-size:13px;margin-top:-4px">Police drew samples from every vessel on site. The liquid in the glass is a single spirit, not a mixture, and its chemical fingerprint matches one vessel only (File C). All other bottles, the bulk spirit and every cask tested negative for the substance. The amounts found change neither the weight nor the strength of a liquid by anything measurable. A glass under its paper tasting cover, as this one was, loses almost no strength in a few hours.</p>
<div style="display:flex;gap:18px;margin-top:8px">{doc('THE GLASS','A tulip tasting glass for a 25 ml pour, found by her right hand with 9 ml left, its paper cover beside it. Lab hatch log: opened from inside at 4:47 p.m. Lab instrument log: Ottilie loaded samples by hand at 3:50, 4:02, 4:14, 4:26 and 4:38.')}{doc('MEDICAL EXAMINER','Ottilie died within minutes of drinking from the glass, at about 4:50. Halina found her at 4:52.')}</div>'''))

ves=[('Cask 109','Warehouse','58.3%'),('Cask 110','Warehouse','59.8%'),('Cask 111','Warehouse','57.2%'),('Cask 112','Warehouse','61.4%'),('Spirit safe (new spirit)','Still house','68.5%'),('Batch 31 (tank and bottles)','Bottling hall','46.0%')]
door=[('7:31 a.m.','Opened'),('7:52 a.m.','Opened'),('3:10','Opened'),('3:25','Opened'),('4:06','Opened'),('4:13','Opened'),('4:58','Opened (police)')]
P.append(page(5,f'''<div class=k>File C // The vessels</div><h2 style="margin:6px 0 6px">Where the spirit was</h2>
<div style="display:flex;gap:18px;align-items:flex-start"><div style="flex:1.3"><div class=k style="font-size:11px;margin-bottom:2px">Every vessel of spirit on site · Nov 20</div>{tab(['Vessel','Where','Strength'],ves,[None,'100px','80px'])}<p style="font-size:13px;margin-top:-4px">No two vessels hold spirit of the same strength. The police laboratory matched the glass’s chemical fingerprint to the vessel with the same strength, and to no other. There were no open bottles or sample jars of cask spirit anywhere except as listed in Ottilie’s log.</p></div>
<div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Warehouse door sensor · Nov 20</div>{tab(['Time','Door'],door,['90px',None])}<p style="font-size:13px;margin-top:-4px">The door closes by itself after each passage. The morning seal check was the only group visit; each afternoon opening was one person passing once.</p></div></div>
<div style="display:flex;gap:18px;margin-top:6px">{doc('EXCISE SEAL CHECK · 7:31 TO 7:52 A.M.','D. Fry and the excise officer check every cask bung. Casks 109 to 112: excise seals intact. They leave together at 7:52.')}{doc('OTTILIE’S SAMPLE LOG · 3:10 TO 3:25','“Alone. Drew 100 ml each from 109, 110, 111 (seals broken and logged). Rinsed the sampling tube and hung it up. Left 3:25.” Three labeled jars on her lab shelf, 100 ml each. Nothing from 112.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('CORRIDOR WHITEBOARD · OTTILIE’S HAND, 3:40','“Need a 25 ml pour of Cask 112 on my hatch by 4:45, please. Whoever’s free. O.G.”')}{doc('POLICE, 4:58','The seal on Cask 112 is broken, and nobody is inside the warehouse. The brass sampling tube, the only tool for drawing from a cask, is hanging up wet with traces of the toxic substance inside. Since the casks themselves tested clean, the fatal pour was poisoned as it was drawn. No other cask seal has been broken since 7:52 a.m. apart from 109, 110 and 111.')}</div>'''))

mv=[('Everett','Office desk phone: call to the bank 4:00 to 4:04; call to the bank 4:16 to 4:31. Both from the handset on his desk.'),
('Cyrus','Spirit safe, still house: the collection valve turned by hand at 4:03, 4:07, 4:10 and 4:14. It cannot be turned from anywhere else, and the still-house camera takes a still at every turn: each shows Cyrus at the safe.'),
('Halina','Shop till, under her login: sales at 4:04, 4:08, 4:11 and 4:15. Four visitors from her 3:30 tour say she served them at the counter until about 4:25.'),
('Dougal','Case count in the bottling hall with the excise officer, 3:50 to 4:30. The count sheet is signed by both at 4:00, 4:10 and 4:20; the officer says Dougal never left the hall.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times, Friday afternoon.</p>
{tab(['Person','Record'],mv,['90px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('ON SITE','The gate was locked at 3:00 for the weekend release. Inside: Ottilie, the four suspects, the excise officer (with Dougal from 3:50) and four visitors (in the shop from 4:00).')}{doc('THE OFFICE','Everett works alone in the office. It has no camera. The key safe is on its wall.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE SPIRIT SAFE','A locked brass box on the still. While the still runs, the stillman turns its valve every few minutes to send the spirit to the right tank.')}{doc('AT 4:52','Halina, bringing the day’s takings to the office, saw the lab door open and found Ottilie. Everett called the ambulance at 4:53.')}</div>'''))

st=[(0,"I was at my desk all afternoon on the phone to the bank. I never went near the warehouse. Ottilie had been tasting the new batch all day; that bottle was right beside her glass. Something went wrong on the bottling line."),
(1,"I was on the still all afternoon. When it’s running you can’t leave the safe for more than a couple of minutes."),
(2,"After my half-past-three tour I was behind the shop counter until twenty-five past four. I found her when I took the takings over."),
(3,"I was counting cases with the excise officer from ten to four. I saw Ottilie’s note on the board, but I couldn’t leave the count.")]
P.append(page(7,f'''<div class=k>File E // Behind the release</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('KEY-PERSON POLICY · SUMMARY','Life insured: Ottilie Graves. Beneficiary: Ember Vale Distillery Ltd. Benefit $1,500,000, <b>doubled if the death is accidental</b>.')}{doc('BANK TO E. SALLOW · NOV 2','“Ember Vale’s loan of $2,100,000 is recalled unless repaid by January 31. If the company cannot pay, your personal guarantee will be enforced.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MEMO · O. GRAVES TO C. MBEKI','“From Monday I will set the cut points myself.”')}{doc('NOTE · O. GRAVES TO H. PETRAKIS','“I’m sorry. The blending job is going outside the company.”')}{doc('NOTE · O. GRAVES TO D. FRY','“Your November dip records for Cask 110 don’t add up. Let’s talk Monday.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['E. Sallow','C. Mbeki','H. Petrakis','D. Fry']
grid='<table><tr><th>Suspect</th><th style="width:20%">Where, 4:00 to 4:20?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Statement fits the records?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Ottilie Graves?',1),('Was the glass poured from bottle B-14? Show the numbers.',1),('Which vessel did the glass come from, and when was it drawn?',2),('How are the other three ruled out?',2),('What was the motive, and why stage an accident?',2)]
HT='<b>1.</b> Add the tare to the weight of 700 ml of Batch 31. What should B-14 weigh after one pour?<br><b>2.</b> Match the glass to a vessel by strength. When could that vessel have been opened?<br><b>3.</b> Line up every record against the warehouse door. Whose record has a hole in it?'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">THE NEXT MARKER<br><span style="color:#c8202a">HAS MOVED</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 024</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE PAINTED MARKER</div><div style="font:italic 20px/1.5 Lora">Two fixed stations proved<br>the boundary marker had been moved.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Short Pour</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS EVERETT SALLOW</div>
<p>Everett had personally guaranteed Ember Vale’s $2.1 million loan, and the bank was calling it in. Ottilie’s policy paid double for an accident. He fetched her Cask 112 pour between his calls to the bank, poisoned it, left it on her hatch, and poisoned B-14 to fake a bad batch.</p><h2>How you could prove it</h2>
{stp(1,'The glass was not poured from B-14.','<p>548 g of bottle and cork plus 655 g of spirit is 1,203 g: a full bottle. One 25 ml pour would leave 1,180 g. B-14, weighed with its cork, still read 1,203 g: no shortage at all. More decisively, the glass held 61.4% spirit and B-14 46.0%, and the lab found the glass held a single spirit from another vessel.</p>')}
{stp(2,'The glass came from Cask 112.','<p>Only Cask 112 holds 61.4% spirit. Its seal was intact at 7:52 a.m.; Ottilie drew only from 109 to 111 at 3:10 to 3:25 and rinsed the tube; the seal was broken by 4:58. The only other visit: 4:06 in, 4:13 out. The poison in the tube shows the pour was poisoned right there, by whoever drew it. It was not Ottilie: she loaded her lab instrument at 4:14, one minute after the 4:13 exit, and the walk takes two.</p>')}
{stp(3,'The others were elsewhere from 4:06 to 4:13.','<p>Cyrus was photographed at the spirit safe at 4:07 and 4:10, three minutes away. Halina rang up sales at 4:08 and 4:11, four minutes away, with visitors watching. Dougal co-signed the count with the excise officer at 4:10.</p>')}
{stp(4,'Everett’s record has a hole that fits exactly.','<p>His calls end at 4:04 and restart at 4:16. The office is two minutes from the warehouse: out at 4:04, in at 4:06, out at 4:13, past the hatch, and back on the phone at 4:16. </p>')}
{stp(5,'Why an accident.','<p>An ordinary death paid $1.5 million, $600,000 short of the $2.1 million loan. An accident paid $3 million: the debt cleared with $900,000 to spare. The poisoned bottle was meant to blame the bottling line.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Cyrus</b> was losing control of his cuts, and the spirit safe is his. But the glass held 61.4% spirit, not his 68.5%, and his valve turns at 4:07 and 4:10 keep him in the still house while the warehouse was occupied.</p>
<p><b>Halina</b> found the body and had been turned down for blending. But her till sales at 4:08 and 4:11, with four visitors watching, keep her in the shop.</p>
<p><b>Dougal</b> saw the note and handles the casks every day. But he signed the count sheet at 4:10 in the bottling hall, and the excise officer says he never left.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Nov 2','The bank recalls Ember Vale’s $2.1 million loan, which Everett guaranteed.'),('Nov 20, 2:15','Bottle B-14 is filled: 1,203 g.'),('3:10 to 3:25','Ottilie draws samples from Casks 109, 110 and 111. <span style=white-space:nowrap>B-14</span> was poisoned some time after 2:15, most likely now, while her lab was empty.'),('3:40','She asks on the whiteboard for a Cask 112 pour by 4:45.'),('4:04 to 4:06','Everett ends his first call, takes the warehouse key from his office key safe and walks over.'),('4:06 to 4:13','He draws a 25 ml pour from Cask 112 and poisons it.'),('4:13 to 4:16','He leaves the poisoned glass on her hatch and is back on the phone at 4:16.'),('4:47 to 4:50','Ottilie takes the glass in from the hatch and drinks.'),('4:52','Halina finds her.')],['140px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,TI+': Case File '+CN),(OUT+'solution_'+VER,S,TI+': Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
