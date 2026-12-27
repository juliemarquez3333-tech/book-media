exec(open('lib.py').read().split('def nxt')[0])
CN='016'
OUT='../drafts/WCF-016_The_Lantern_Crossing_'
VER='v3'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')

def ferry(x,y,s=1):
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+='<path d="M-70 0 h140 l-12 18 h-116z" fill="#7A161E" stroke="#3a0a0e" stroke-width="2"/>'+r(-56,-22,112,22,'#f3ead9','stroke="#3a0a0e" stroke-width="2"')+r(-16,-40,32,18,'#f3ead9','stroke="#3a0a0e" stroke-width="2"')
    g+=r(-4,-58,8,18,'#3a0a0e')+'<circle cx="0" cy="-62" r="7" fill="#ffd75e" stroke="#3a0a0e" stroke-width="2"/>'
    return g+'</g>'
def plan():
    W,H=684,270;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f4f1ea','stroke="#cdbb9f"')
    s+=t(14,18,'LARKSPUR CABLE FERRY · WEST AND EAST LANDINGS · not to scale',10.5,'#2b211c','PM','start')
    s+=r(250,26,190,206,'#bcd3df')+lab(345,40,'RIVER LARKSPUR',9,'#2b4a5a')
    s+='<path d="M250 130 H440" stroke="#333" stroke-width="2" stroke-dasharray="6 4"/>'+lab(345,124,'ferry cable · 8 min crossing',8.5,'#2b4a5a')+ferry(300,152,.38)
    # west
    s+=r(14,30,110,40,'#fff','stroke="#6b5c52" stroke-width="2"')+t(69,48,'TERMINAL OFFICE',9.5)+lab(69,61,'camera',8,'#6b5c52')
    s+=r(130,30,110,40,'#fff','stroke="#6b5c52" stroke-width="2"')+t(185,48,'TICKET BOOTH',9.5)+lab(185,61,'camera',8,'#6b5c52')
    s+=r(14,150,110,40,'#fff','stroke="#6b5c52" stroke-width="2"')+t(69,168,'STAFF GATE',9.5)+lab(69,181,'badge in and out',8,'#6b5c52')
    s+=r(14,196,110,32,'#fff','stroke="#6b5c52" stroke-width="2"')+t(69,215,'CAR PARK · camera',9)
    s+=r(130,110,120,40,'#fff','stroke="#6b5c52" stroke-width="2"')+t(190,128,'WEST BERTH',9.5)+lab(190,141,'control box',8,'#6b5c52')
    s+=r(176,176,74,40,'#fde2e0','stroke="#7A161E" stroke-width="3"')+t(213,192,'INSPECTION',8.5,'#7A161E')+t(213,205,'PLATFORM',8.5,'#7A161E')
    s+=r(14,80,110,62,'#e9e3d6','stroke="#6b5c52"')+lab(69,106,'WEST PIER',9,'#6b5c52')+lab(69,120,'inside the gate',8,'#6b5c52')
    # east
    s+=r(440,110,110,40,'#fff','stroke="#6b5c52" stroke-width="2"')+t(495,128,'EAST RAMP',9.5)+lab(495,141,'vehicle camera',8,'#6b5c52')
    s+=r(560,96,110,68,'#fff','stroke="#6b5c52" stroke-width="2"')+t(615,118,'EAST LANDING',9.5)+lab(615,132,'unstaffed at night',8,'#6b5c52')+lab(615,146,'ramp-light pole',8,'#6b5c52')
    s+='<path d="M69 236 V252 H615 V164" stroke="#8d7b6c" stroke-width="3" fill="none" stroke-dasharray="2 5"/>'+lab(345,264,'ROAD VIA KETTLE BRIDGE · fastest drive 15 min each way',9,'#6b5c52')
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#16222c','rx="6"')
    s+=r(0,190,560,110,'#1f3442')+''.join(f'<path d="M{20+i*60} {215+(i%3)*22} q15 -6 30 0" stroke="#3d6178" stroke-width="2" fill="none"/>' for i in range(9))
    s+='<path d="M0 178 H560" stroke="#8a9aa6" stroke-width="2"/>'+ferry(300,190,1.1)
    s+='<circle cx="300" cy="122" r="30" fill="#ffd75e" opacity=".18"/>'
    s+='<g transform="rotate(-4 120 70)">'+r(40,30,170,96,'#fffdf6','stroke="#a08a40" stroke-width="2"')+t(125,50,'CROSSING LOG',12,'#6b5520')+t(60,72,'Trip 1  6:50',11,'#2b211c','PM','start')+t(60,92,'Trip 2  7:22',11,'#2b211c','PM','start')+t(60,112,'Trip 3  7:54',11,'#2b211c','PM','start')+'</g>'
    s+='<g transform="rotate(5 460 60)">'+r(390,30,140,56,'#111','stroke="#d9b45a" stroke-width="2" rx="4"')+t(460,52,'ENGINE MIN',9,'#d9b45a')+t(460,76,'52342',20,'#ffd75e')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE LANTERN<br><span style="color:#c8202a">CROSSING</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The crossing log shows three trips.<br>The ferry machinery recorded only two.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE FERRY"),("5 CASE FILES","A TO E"),("3 TRIPS","OR WERE THERE?"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A handwritten log. A machine that keeps its own count.<br>Add up the minutes, time the roads, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Wesley Kingdon','Relief operator','#f0cba8','#6a4a2a','short','Ran the ferry that evening and kept the crossing log. Shortlisted to become terminal master next year.'),
('Hugo Castell','Maintenance engineer','#a8714c','#1a120c','beard','Orrin’s safety report blamed his maintenance for a winch failure. A hearing was set for January.'),
('Marisol Quintero','Ticket clerk','#d9a37c','#2a1a10','long','Orrin had reported her for letting friends cross without tickets.'),
('Nell Sorensen','Terminal master','#f2d2b6','#c0a060','bun','Orrin had told the board she ignored his warnings about cable wear.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The West Landing platform</h1>
<p>The Larkspur cable ferry carries cars across the river between its West and East Landings. On Wednesday, December 16, 2026, at 7:58 p.m., senior operator <b>Orrin Lattimer</b> was found in the water below the West Landing inspection platform. <b>The platform’s safety cable had been released while he was on it.</b></p>
<div class=n><b>What investigators know.</b> Orrin did not release the cable himself (File C). The release was made at the West control box. The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out how many trips the ferry really made, where everyone was when the cable was released, and who killed Orrin, and why. Everything you need is in this file. A pencil helps.</p>'''))

P.append(page(3,f'''<div class=k>File A // The crossing</div><h2 style="margin:6px 0 6px">Two landings and a river</h2>
{plan()}
<div style="font-size:14px;margin-top:10px">
<p><b>The ferry</b> is based at West. Every trip on the log is a return trip: West to East and back. Its engine runs only while it is crossing, and every crossing, either way, runs the engine for exactly <b>8 minutes</b>.</p>
<p><b>The reset cycle.</b> Each time the ferry docks, its ramp runs one hydraulic reset cycle, and it cannot leave again for at least 7 minutes. The ferry counts its own reset cycles. <b>At East</b>, the automatic return system then starts the crossing back to West exactly <b>8 minutes after docking</b>; the operator cannot delay it.</p>
<p><b>The West pier.</b> The terminal office, ticket booth, berth, control box and platform are all inside the staff gate. From the car park and the road, the only way in or out is that gate, which logs every badge in and out. The platform cannot be seen from the office, which faces the car park.</p>
<p><b>The East ramp camera</b> records only when a vehicle is on the ramp. East Landing is unstaffed at night. The only road between the landings crosses Kettle Bridge: <b>15 minutes</b> each way, the fastest anyone has driven it.</p></div>
<p style="font-size:13.5px"><b>Master clock.</b> The control box, the staff gate, every camera, the ramp-light pole and the office radio log keep time from one clock.</p>'''))

lg=[('1','6:50','6:58','7:06','7:14','Out: H. Castell’s van. Back: 2 cars'),('2','7:22','7:30','7:38','7:46','No vehicles'),('3','7:54','8:02','8:10','8:18','Out: none. Back: H. Castell’s van')]
P.append(page(4,f'''<div class=k>File B // The ferry</div><h2 style="margin:6px 0 6px">What the operator wrote, what the ferry counted</h2>
<div class=k style="font-size:11px;margin-bottom:2px">Crossing log · Dec 16 · handwritten by W. Kingdon</div>{tab(['Trip','Leaves West','At East','Leaves East','Back at West','Vehicles'],lg,['50px','90px','80px','90px','100px',None])}
<p style="font-size:13px">The log is written by hand on the bridge of the ferry. It does not keep master-clock time and nothing checks it.</p>
<div style="display:flex;gap:18px;margin-top:8px">{doc('SHIFT HANDOVER SHEET · 6:45 P.M.','Signed H. Castell and W. Kingdon.<br>Ferry at West berth.<br>Engine minutes: <b>52,310</b><br>Reset cycles: <b>18,904</b>')}{doc('POLICE READING · 8:30 P.M.','Ferry at West berth, engine off since 8:18 (no crossing since).<br>Engine minutes: <b>52,342</b><br>Reset cycles: <b>18,908</b>')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('EAST RAMP CAMERA · CLIPS RECORDED DEC 16','<b>6:58 p.m.</b> A white van (H. Castell’s) drives off the ferry.<br><b>7:03 p.m.</b> Two cars drive onto the ferry.<br><b>8:07 p.m.</b> The white van drives onto the ferry.<br>No other clips.<br><b>WEST CAR-PARK CAMERA:</b> <b>7:16 p.m.</b> two cars drive off the ferry ramp and away.')}{doc('MAINTENANCE NOTE','The counters cannot be reset or wound back on board. They were last serviced in October and checked correct on December 17.')}</div>'''))

P.append(page(5,f'''<div class=k>File C // The platform</div><h2 style="margin:6px 0 6px">Wednesday night at West</h2>
{tab(['Time','Record'],[('7:30 p.m.','Office radio log: Orrin, “Starting the platform inspection.”'),('7:36 p.m.','West control box: <b>platform safety cable released</b>, with an operator key.'),('7:45 p.m.','Office radio log: Orrin misses his check-in. No answer to three calls.'),('7:47 p.m.','N. Sorensen leaves the office to look for him (office camera).'),('7:58 p.m.','N. Sorensen finds Orrin in the water below the platform and raises the alarm.')],['90px',None])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('CONTROL BOX · WEST BERTH','The safety cable release works only with an operator key turned in the box on the pier. Operator keys: O. Lattimer, W. Kingdon, H. Castell, N. Sorensen. Orrin’s key was in his zipped jacket pocket.')}{doc('MEDICAL EXAMINER','Cause of death: drowning, after a fall of about 5 metres into the river. The time of the fall matches the release at 7:36. He could not have released the cable from the platform: the box is 30 metres away.')}</div>
<div class=n style="margin-top:12px"><b>Note.</b> Nobody passed through the staff gate between 7:31 and 8:20 p.m. Orrin, Nell and Marisol had come in before 6:00.</div>'''))

mv=[('Wesley','On the ferry, by his own log. No camera on board.'),
('Hugo','East Landing, repairing the ramp lights. The ramp-light pole logs each test he runs: 7:12, 7:19, 7:27, 7:33, 7:41, 7:48 and 7:56 p.m.'),
('Marisol','Ticket-booth camera: in view without a break, 6:30 to 7:30. Staff gate: badged out 7:31. Car-park camera: drives away 7:33. No return.'),
('Nell','Terminal-office camera: at her desk on the radio, in view without a break, 7:00 to 7:47.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
<div class=k style="font-size:11px;margin-bottom:2px">Wednesday Dec 16, evening</div>{tab(['Person','Record'],mv,['90px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('RAMP-LIGHT POLE · EAST LANDING','Each test is started by pressing the button on the pole itself. It cannot be started from anywhere else.')}{doc('STAFF GATE LOG · DEC 16, 6:00 TO 8:20 P.M.','6:40 W. Kingdon in · 6:42 H. Castell in · 7:31 M. Quintero out · 7:31 to 8:20 no other passes.')}</div>'''))

st=[(0,"Three return trips, all in the log. At 7:36 I was tied up at East on the second run, empty, waiting out the reset."),
(1,"I took my van over on the first run, worked on the East ramp lights all evening, and came back on the last run. I was up the pole with my back to the river most of the time."),
(2,"I closed the booth at half seven and drove home. I was out of the gate before anything happened."),
(3,"I was in the office on the radio until Orrin missed his 7:45 check. Then I went to look for him.")]
P.append(page(7,f'''<div class=k>File E // Behind the crossing</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('LARKSPUR COURIER · MARCH 2019','“Relief deckhand Wesley Kingdon has been awarded the Riverway Gallantry Medal for pulling two passengers from the flooded river during the February storm.”')}{doc('LETTER · O. LATTIMER TO THE MEDAL COMMITTEE · DEC 14','“The 2019 crew sheet shows W. Kingdon was not on duty that night. The rescue was made by deckhand Abel Strom, who died in 2021, and by me. I will bring the crew sheet to your January meeting and ask for the record to be corrected.”<br><span style="font:700 17px CV;color:#1d3c7a">Copy given to Wesley in person, Dec 15. O.L.</span>')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('BOARD NOTICE · DEC 1','“Shortlist for terminal master: W. Kingdon. The panel notes his 2019 Riverway Gallantry Medal.”')}{doc('SAFETY REPORT · O. LATTIMER · NOV 30','“The October winch failure followed missed maintenance (H. Castell). Hearing: January 12.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('INCIDENT NOTE · O. LATTIMER · DEC 3','“Ticket clerk M. Quintero let two friends cross without tickets on Nov 28.”')}{doc('E-MAIL · O. LATTIMER TO THE BOARD · DEC 9','“I warned the terminal master about cable wear in September and nothing was done.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['W. Kingdon','H. Castell','M. Quintero','N. Sorensen']
grid='<table><tr><th>Suspect</th><th style="width:20%">Could be on the pier at 7:36?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Operator key?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Orrin Lattimer?',1),('How many return trips did the ferry really make? Show the numbers.',2),('Which logged trip never happened, and how do you know?',2),('How are the other three ruled out at 7:36?',2),('Why did the killer want Orrin dead?',2)]
HT='<b>1.</b> What would three return trips add to each counter? Compare.<br><b>2.</b> The ferry stopped at West at 8:18. Use the 8-minute automatic return to work back: where was it at 7:36?<br><b>3.</b> Hugo was at East. How long would he need to reach the West pier and get back?'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">NOT EVERY THREAD<br><span style="color:#c8202a">IS ORIGINAL</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 017</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE BLUE THREAD</div><div style="font:italic 20px/1.5 Lora">The intake rug was authentic.<br>The rug beside the evaluator was not.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Lantern Crossing</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS WESLEY KINGDON</div>
<p>Wesley’s 2019 gallantry medal was for a rescue he never made, and it had put him on the shortlist for terminal master. Orrin was about to have the record corrected. On Wednesday Wesley left the ferry tied up at West, released the platform’s safety cable with his key while Orrin was on it, and logged a return trip that never happened.</p><h2>How you could prove it</h2>
{stp(1,'The ferry made two return trips, not three.','<p>Three return trips need 6 crossings of 8 minutes and 6 dockings: 48 engine minutes and 6 reset cycles. The counters rose by 32 minutes and 4 cycles: two return trips.</p>')}
{stp(2,'Trip 2 is the one that never happened.','<p>The East ramp camera shows Hugo’s van coming off at 6:58 and two cars boarding at 7:03 (trip 1), and the van boarding at 8:07 (trip 3). The counters leave room for only those two. Work back from the engine stopping at 8:18: the last crossing left East at 8:10, so it docked there at 8:02 (the automatic return is exactly 8 minutes) and left West at 7:54. Trip 1’s cars drove off at West at 7:16. Any visit to East in between would have forced a fifth crossing. So from 7:16 to 7:54 the ferry sat at the West berth, and so did its operator. His “tied up at East” at 7:36 is impossible.</p>')}
{stp(3,'He is the only key-holder on the pier without a record.','<p>He badged in at 6:40 and never out. Nobody else came through the gate from 7:31 to 8:20. Marisol had badged out at 7:31 and driven away at 7:33. Nell is on the office camera from 7:00 to 7:47.</p>')}
{stp(4,'Hugo could not get there and back.','<p>His tests on the East pole are never more than 8 minutes apart from 7:12 to 7:56. The road takes 15 minutes each way, and the ferry, his only other way over, stayed at West.</p>')}
{stp(5,'The motive is the medal.','<p>Orrin’s letter threatened to expose Wesley’s claim to the medal the board cited when it shortlisted him, and Orrin had handed him a copy on December 15.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Hugo</b> faced a hearing over Orrin’s report and holds an operator key. But he was on the East side from 6:58 to 8:07, pressing the button on the East pole every few minutes. A trip to the West pier and back takes at least 30 minutes by road, and there was no ferry.</p>
<p><b>Marisol</b> had been reported by Orrin, and she was the last person through the gate. But she has no operator key, she badged out at 7:31, five minutes before the release, and the car-park camera saw her drive away at 7:33.</p>
<p><b>Nell</b> holds a key and Orrin had complained about her to the board. But she is on the office camera without a break from 7:00 until she went to look for him at 7:47.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Feb 2019','Abel Strom and Orrin pull two passengers from the river. Wesley is not on duty, but the medal goes to him.'),('Dec 14 to 15','Orrin writes to the medal committee asking for the record to be corrected, and gives Wesley a copy.'),('Dec 16, 6:50 to 7:14','Trip 1. Hugo’s van goes over; two cars come back.'),('7:14 to 7:54','The ferry stays at the West berth. No crossing.'),('7:30','Orrin radios that he is starting the platform inspection.'),('7:36','Wesley turns his key in the control box and releases the safety cable.'),('7:54 to 8:18','Trip 3. Hugo’s van comes back. Wesley writes up trip 2 as an empty run.'),('7:58','Nell finds Orrin below the platform.')],['140px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,'The Lantern Crossing: Case File 016'),(OUT+'solution_'+VER,S,'The Lantern Crossing: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
