exec(open('lib.py').read().split('def nxt')[0])
CN='020'
OUT='../drafts/WCF-020_The_Missing_Altitude_'
VER='v3'
TI='The Missing Altitude'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')

def mtn():
    W,H=684,300;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#eef2f4','stroke="#cdbb9f"')
    s+=t(14,18,'MOUNT CROWN · SIDE VIEW · not to scale',10.5,'#2b211c','PM','start')
    s+='<path d="M0 292 L120 254 C 200 236, 250 200, 330 166 C 400 144, 470 114, 580 60 L600 52 L684 120 L684 300 L0 300z" fill="#d7dde1" stroke="#7a8a94" stroke-width="2"/>'
    s+='<path d="M120 250 C 200 232, 250 196, 330 162 C 400 140, 470 110, 580 56" stroke="#7A161E" stroke-width="4" fill="none"/>'
    s+='<path d="M330 162 C 380 120, 470 70, 580 56" stroke="#2b4a5a" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/>'
    for x,y,n,a in [(120,250,'BASE','2,950 m'),(330,162,'SADDLE','3,610 m'),(580,56,'SUMMIT','4,190 m')]:
        s+=f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="#2b211c" stroke-width="2.5"/>'+t(x,y+26,n,11)+lab(x,y+40,a,9,'#6b5c52')
    s+=lab(222,236,'snowcat track',8.5,'#7A161E','start')+lab(150,286,'Base to Saddle: 40 min up, 30 min down',8.5,'#7A161E','start')
    s+=lab(452,138,'snowcat track',8.5,'#7A161E','start')+lab(410,236,'Saddle to Summit: 34 min up, 24 min down',8.5,'#7A161E','start')
    s+=lab(388,86,'foot path',8.5,'#2b4a5a','end')+lab(388,99,'2 h up, 1 h 20 down',8.5,'#2b4a5a','end')
    s+=lab(580,32,'hut and instrument rack',8,'#2b211c')
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#14202a','rx="6"')
    s+='<path d="M0 300 L120 240 L260 170 L330 150 L450 60 L480 52 L560 110 L560 300z" fill="#2b3e4c" stroke="#8a9aa6" stroke-width="2"/>'
    s+='<path d="M420 82 L450 60 L480 52 L520 82 L480 76 L450 86z" fill="#e8eef2"/>'
    for x,y in [(120,240),(300,160),(470,56)]: s+=f'<circle cx="{x}" cy="{y}" r="7" fill="#ffd75e"/>'
    s+='<g transform="rotate(-6 170 110)">'+r(70,60,200,104,'#f3ead9','rx="8" stroke="#c8202a" stroke-width="3"')+t(170,86,'CHECK-IN · 3:52 P.M.',11,'#7A161E')+t(170,122,'SUMMIT',32,'#2b211c','BS')+t(170,148,'“oxygen regulator acting up”',10,'#6b5c52')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE MISSING<br><span style="color:#c8202a">ALTITUDE</span></div><div style="font:italic 21px Lora;margin-bottom:28px">One last check-in from the Summit.<br>One snowcat on the mountain.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","THREE STATIONS"),("5 CASE FILES","A TO E"),("1 SNOWCAT","ONE TRACK"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A mountain where the air itself keeps records.<br>Read the pressure, time the snowcat, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Joren Maddox','Logistics technician','#e8b896','#5a3a22','beard','Drives the observatory’s only snowcat and looks after the huts. Lives at Base.'),
('Freya Okabe','Summit observer','#f2d2b6','#1a120c','bun','Runs the Summit instruments. Sera’s audit questioned a week of her November readings.'),
('Tova Iyer','Research scientist','#c98f6a','#2a1a10','long','Her new paper is built on the Summit record Sera was auditing.'),
('Clement Ruskin','Station manager','#f0cba8','#8a8a8a','short','Runs the observatory from Base. Its funding renewal depends on a clean audit.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The Summit rack</h1>
<p>Crown Summit Atmospheric Observatory measures the air at three stations on Mount Crown: Base, Saddle and Summit. On Sunday, December 27, 2026, climate-record auditor <b>Sera Nolin</b> went up the mountain to check the Summit instruments. At 4:38 p.m. she was found dead <b>beside the Summit instrument rack, her emergency oxygen bottle shut.</b> Her last check-in, labeled SUMMIT, had complained about her oxygen. It looked like an equipment failure at altitude.</p>
<div class=n><b>What investigators know.</b> Sera was killed, and her oxygen had nothing to do with it (File C). The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out where Sera was when she died, who was with her, and why. Everything you need is in this file. A pencil helps.</p>'''))

P.append(page(3,f'''<div class=k>File A // The mountain</div><h2 style="margin:6px 0 6px">Three stations, one snowcat</h2>
{mtn()}
<div style="font-size:14px;margin-top:10px">
<p><b>Getting about.</b> Snowcat SC-1 is the only vehicle on the mountain and the only way to carry anything heavy. Its track climbs from Base to Saddle and on to Summit. The times shown are the fastest it can drive each leg. Between Saddle and Summit there is also a foot path; it meets the track only at the two stations.</p>
<p><b>The huts.</b> Saddle has a small hut, a garage and the heritage store, where the observatory keeps its old instruments; none of them has a camera or a door log. The Summit hut has one door with a badge reader, and the instrument rack stands outside it, out of sight of the windows.</p></div>
<p style="font-size:13.5px"><b>Master clock.</b> The station barometers, the field tablets, the snowcat’s engine log, the Summit door reader and console, the Base camera and the radio log keep time from one clock.</p>'''))

bar=[('1:30','716','651','607'),('2:30','715','651','607'),('3:00','715','650','606'),('3:30','714','650','606'),('4:00','714','649','605'),('4:30','713','649','605')]
ck=[('1:31','T. Iyer','SADDLE','651','“Walking up the foot path.”'),('2:39','S. Nolin','BASE','715','“Leaving in SC-1 with J. Maddox.”'),('3:23','S. Nolin','SADDLE','650','“Short stop. The heritage store is unlocked and two of its cases are empty. Will ask.”'),('3:36','T. Iyer','SUMMIT','606','“At the top.”'),('3:52','S. Nolin','SUMMIT','649','“At the Summit rack. Oxygen regulator acting up. Next check-in 4:30.”')]
P.append(page(4,f'''<div class=k>File B // The air</div><h2 style="margin:6px 0 6px">What the barometers recorded</h2>
<div class=k style="font-size:11px;margin-bottom:2px">Station barometers · Dec 27 · air pressure in hPa</div>
{tab(['Time','Base','Saddle','Summit'],bar)}
<div class=k style="font-size:11px;margin:10px 0 2px">Field-tablet check-ins · Dec 27</div>
{tab(['Time','Tablet of','Place label','Pressure (hPa)','Note'],ck,['52px','80px','92px','104px',None])}
<div style="display:flex;gap:18px;margin-top:8px">{doc('FIELD TABLETS · HOW A CHECK-IN WORKS','The place label is picked by hand from a menu. The pressure is stamped automatically by the tablet’s own sensor, which agrees with the station barometers to within 1 hPa. Field tablets have no lock screen: anyone holding one can send a check-in.')}{doc('WHY IT MATTERS','Air pressure falls as you climb. On a still day like Dec 27, each station’s pressure stays within a few hPa all afternoon.')}</div>'''))

P.append(page(5,f'''<div class=k>File C // Sunday afternoon</div><h2 style="margin:6px 0 6px">The snowcat and the radio</h2>
<div class=k style="font-size:11px;margin-bottom:2px">Snowcat SC-1 engine log · Dec 27</div>
{tab(['Engine on','Engine off','Running','Note'],[('2:41','3:21','40 min','Started in the Base garage.'),('4:00','4:34','34 min',''),('After 4:34','','','Not started again that day.')],['100px','100px','90px',None])}
<p style="font-size:13.5px;margin-top:-2px">The snowcat cannot move with its engine off.</p>
<div class=k style="font-size:11px;margin:8px 0 2px">Radio log</div>
{tab(['Time','Record'],[('3:24 p.m.','S. Nolin to Base, voice: “At Saddle. Two heritage cases are empty. I’ll ask Joren before we go any higher.”'),('4:30 p.m.','C. Ruskin, Base: calls Sera for her 4:30 check-in. No answer.'),('4:31 p.m.','J. Maddox: “I’m still at Saddle. I’ll drive up and look for her.”'),('4:38 p.m.','J. Maddox: “Found her by the Summit rack. Her oxygen bottle is shut. She’s gone.”')],['100px',None])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('MEDICAL EXAMINER','Killed by a single blow to the back of the head, between 3:25 and 3:38 p.m. Her oxygen regulator works; the bottle valve had been closed by hand, and lack of oxygen played no part. The marks on her body show she lay on her side for at least 20 minutes after death and was then moved and laid on her back.')}{doc('SUMMIT RACK','Sera was found on her back in the snow by the rack. The snowcat parks 8 meters from the rack. The only tracks to the rack are boot prints from that parking place.')}</div>'''))

mv=[('Freya','Summit door reader: in at 1:58. Summit console: she enters a set of readings every 10 minutes from 2:00 to 4:30, the last at 4:30. The console is inside the hut.'),
('Tova','Tablet check-in at Saddle, 1:31: “Walking up the foot path.” Summit door reader: in at 3:36.'),
('Clement','Base camera: at the radio desk, in view without a break, 2:30 to 4:50.'),
('Joren','Drove SC-1. No camera or log covers Saddle.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
<div class=k style="font-size:11px;margin-bottom:2px">Sunday Dec 27, afternoon</div>{tab(['Person','Record'],mv,['100px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('SUMMIT DOOR READER · DEC 27','The reader logs badge-ins only. The door opens from inside with a push bar, so leaving is not logged.<br>1:58 F. Okabe in · 3:36 T. Iyer in · no other badge-ins that day.')}{doc('PEOPLE ON THE MOUNTAIN','Until the rescue team climbed up that evening, only four people were above Base on Dec 27: Sera, Joren, Freya and Tova. Freya and Tova had stayed on the mountain overnight. Clement stayed at Base.')}</div>'''))

st=[(0,"I drove Sera up from Base. We stopped at Saddle for a few minutes, then I took her on to the Summit and left her at the rack at about half three. I came straight back down to Saddle and worked on the snowcat’s tracks in the garage. At half four Clement couldn’t raise her, so I drove up and found her."),
(1,"I was at the console all afternoon. Tova came in at about twenty-five to four. You can’t see the rack from the hut, so I never saw Sera arrive. We went out when Joren radioed."),
(2,"I walked up the foot path from Saddle after lunch. Two hours, like always. The path doesn’t touch the snowcat track, so I saw nobody."),
(3,"I was at the radio desk at Base all afternoon. At half four I called Sera for her check-in and got nothing.")]
P.append(page(7,f'''<div class=k>File E // Behind the audit</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('HERITAGE STORE INVENTORY · DEC 28','Missing: 1957 barograph, serial 57-418; two 1960s psychrometers. Their two cases were found empty. Last full check: Dec 20.')}{doc('ONLINE AUCTION LISTING · DEC 22','“1957 mountain-observatory barograph, serial 57-418. Instrument only; original case unavailable.” Seller ships from Crown Base staff mailbox 14. Base mailboxes: 11 C. Ruskin · 12 F. Okabe · 13 T. Iyer · 14 J. Maddox.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('AUDIT DRAFT · S. NOLIN · DEC 26','“Summit readings for Nov 14 to 20 match Saddle’s to the decimal. Signed F. Okabe.”')}{doc('E-MAIL · S. NOLIN TO T. IYER · DEC 24','“Your paper uses the November Summit record. I will have to recommend it is withdrawn.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('FUNDING LETTER TO C. RUSKIN · DEC 1','“Renewal of the observatory’s grant depends on a clean record audit.”')}<div style="flex:1"></div></div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['J. Maddox','F. Okabe','T. Iyer','C. Ruskin']
grid='<table><tr><th>Suspect</th><th style="width:20%">Where, 3:25 to 3:38?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Statement fits the records?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Sera Nolin, and where was she killed?',1),('Where was the 3:52 check-in sent from?',1),('Where did the snowcat go on each run? Show the numbers.',2),('How are the other three ruled out?',2),('What was the motive, and how was the scene staged?',2)]
HT='<b>1.</b> Compare each check-in’s pressure with the barometers. Tova’s check-ins show what a tablet reads where.<br><b>2.</b> Match each engine run to a leg of the track. Where was the snowcat between 3:21 and 4:00?<br><b>3.</b> When did the last run start, and what does the radio log say about it? Who could be where Sera died?'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">NOT EVERY PAGE<br><span style="color:#c8202a">WAS PRINTED</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 021</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE LAST PROOF</div><div style="font:italic 20px/1.5 Lora">The mounted plate could not print<br>the owner’s twenty-eight-sheet packet.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Missing Altitude</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS JOREN MADDOX</div>
<p>Joren had been selling the observatory’s old instruments out of the Saddle heritage store. When the snowcat stopped at Saddle, Sera saw the empty cases and radioed that she would ask him about them. He killed her there, sent a SUMMIT check-in from her unlocked tablet, then drove her body up, laid her by the rack and shut her oxygen valve.</p><h2>How you could prove it</h2>
{stp(1,'The 3:52 check-in was sent from Saddle.','<p>It reads 649 hPa. At 3:30 and 4:00 the Saddle barometer read 650 and 649; the Summit read 606 and 605. Tablets read within 1 hPa of the barometers, as Tova’s check-ins (651, 606) and Sera’s 3:23 one (650) show. Only the hand-picked label says SUMMIT.</p>')}
{stp(2,'The snowcat sat at Saddle from 3:21 to 4:00.','<p>The first run lasted 40 minutes, exactly Base to Saddle; reaching the Summit from Base takes at least 74. The second run, 4:00 to 4:34, is exactly Saddle to Summit. Joren’s trip “up at half three and straight back down” needs 58 minutes of driving that the engine log does not have. On foot she could not have reached the Summit before about 5:23.</p>')}
{stp(3,'Sera died at Saddle and rode up dead.','<p>Her 3:24 voice call puts her alive at Saddle. She was dead by 3:38, so she could not have sent the 3:52 check-in, and the snowcat did not leave Saddle until 4:00. She lay on her side there for at least 20 minutes, then rode up dead and was carried the 8 meters to the rack.</p>')}
{stp(4,'Only Joren was at Saddle.','<p>Freya entered Summit readings every 10 minutes from 2:00 to 4:30. Tova’s tablet read 606 at the Summit when she badged in at 3:36; walking back down takes 1 h 20. Clement was on the Base camera. Only Joren was at Saddle.</p>')}
{stp(5,'His story and his radio call are false.','<p>At 4:31 he said he was “still at Saddle”, but the engine had been running since 4:00 and stopped at the Summit three minutes later. The stolen barograph was offered for sale from his mailbox, number 14.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Freya</b> was at the Summit with no camera, the hut door lets people out without a record, and Sera’s audit questioned her readings. But Sera never reached the Summit alive, and Freya’s console entries keep her in the Summit hut every 10 minutes from 2:00 to 4:30.</p>
<p><b>Tova</b> stood to lose her paper and was also at the Summit at 3:52. But she was on the foot path until 3:36, and from the Summit she could not get back to Saddle before 4:56, after the killing and after the snowcat had left.</p>
<p><b>Clement</b> needed a clean audit for the grant. But he was on the Base camera from 2:30 to 4:50, more than half an hour below Saddle.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Dec 20 to 22','Joren takes barograph 57-418 from the Saddle store and lists it from his mailbox. Two psychrometers are also found missing.'),('Dec 27, 2:41 to 3:21','He drives Sera from Base to Saddle.'),('3:23 to 3:24','Sera checks in from Saddle, notes the empty cases and radios Base.'),('3:25 to 3:38','Joren kills her at Saddle.'),('3:52','He sends a SUMMIT check-in from her tablet, still at Saddle (649 hPa).'),('4:00','He leaves Saddle with her body.'),('4:31','On the way up, he radios that he is “still at Saddle”.'),('4:34 to 4:38','At the Summit he carries her to the rack, lays her on her back and shuts her oxygen valve.'),('4:38','He reports finding her.')],['140px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,TI+': Case File '+CN),(OUT+'solution_'+VER,S,TI+': Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)

