exec(open('lib.py').read().split('def nxt')[0])
CN='021'
OUT='../drafts/WCF-021_The_Last_Proof_'
VER='v4'
TI='The Last Proof'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
GR='#2f6b3e'

def panel(x,y,w,h,num,inv):
    c=f'<g transform="rotate(180 {x+w/2} {y+h/2})">' if inv else '<g>'
    c+=r(x+10,y+12,w-20,16,GR)+lab(x+w/2,y+24,'HALVORSEN SEED CO.',8.5,'#fff')
    for i in range(3):
        c+=f'<circle cx="{x+30+i*((w-60)/2)}" cy="{y+62}" r="17" fill="none" stroke="{GR}" stroke-width="2.5"/>'+f'<path d="M{x+30+i*((w-60)/2)} {y+72} q-6 -12 0 -20 q6 8 0 20" fill="{GR}"/>'
    for j in range(4): c+=r(x+12,y+92+j*11,w-24-(j%2)*30,4,'#9fb3a4')
    c+=t(x+w/2,y+h-10,str(num),17,'#2b211c','PM')
    return c+'</g>'
def sheet(pages,W=300,H=330,label=True):
    s=f'<svg width="{W}" height="{H}" viewBox="0 0 300 330">'+r(4,4,292,322,'#f6efdc','stroke="#b9a37f" stroke-width="2"')
    pw,ph=134,150
    for k,(n,inv) in enumerate(pages):
        x=12+(k%2)*(pw+8);y=12+(k//2)*(ph+8)
        s+=r(x,y,pw,ph,'#fffaf0','stroke="#d8c8a6"')+panel(x,y,pw,ph,n,inv)
    return s+'</svg>'
PK=[(13,True),(4,True),(16,False),(1,False)]

def plan():
    W,H=684,330;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f7f1e6','stroke="#cdbb9f"')
    s+=t(14,18,'LANTERN ROW PRINTWORKS · GROUND FLOOR · not to scale',10.5,'#2b211c','PM','start')
    s+=r(20,30,644,286,'none','stroke="#2b211c" stroke-width="3"')
    s+=r(20,30,170,140,'#efe3cc','stroke="#2b211c" stroke-width="2"')+t(105,58,'PROOF ROOM',12)+r(55,80,100,56,'#cbbda4','stroke="#555"')+lab(105,112,'PRESS 1',10)+lab(105,152,'hand-fed proof press',8.5,'#6b5c52')
    s+=r(20,170,170,146,'#efe3cc','stroke="#2b211c" stroke-width="2"')+t(105,200,'FRONT OFFICE',12)+r(60,230,90,40,'#fff','stroke="#777"')+lab(105,254,'desk + computer',8.5)
    s+=r(190,30,330,286,'#f3ead9','stroke="#2b211c" stroke-width="2"')+t(355,52,'PRESS HALL',12)
    s+=r(250,90,210,120,'#a9b1b6','stroke="#333" stroke-width="2"')+lab(405,145,'PRESS 2',12,'#fff')+r(270,100,70,90,'none','stroke="#7A161E" stroke-width="2" stroke-dasharray="5 4"')+lab(305,206,'inside the guard',8,'#7A161E')
    s+=r(360,240,40,30,'#2b211c')+lab(380,284,'floor panel',8.5)+lab(380,296,'+ isolator',8.5)+lab(380,259,'P',10,'#ffd75e')
    s+=r(205,250,46,40,'#fff','stroke="#777"')+lab(228,302,'key cabinet',8)+r(470,250,40,50,'#d2c3a8','stroke="#777"')+lab(490,312,'stairs up',8)
    s+=r(520,30,144,286,'#efe3cc','stroke="#2b211c" stroke-width="2"')+t(592,58,'DOCK',12)+r(545,130,94,50,'#fff','stroke="#777"')+lab(592,160,'carton scale',8.5)+r(560,290,64,26,'#7A161E')+lab(592,307,'dock door',8,'#fff')
    s+=r(186,90,8,40,'#f7f1e6')+r(186,220,8,40,'#f7f1e6')+r(516,100,8,40,'#f7f1e6')
    s+=lab(355,236,'Plate room is upstairs, above the dock',8.5,'#6b5c52')
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#211613','rx="6"')
    for i in range(6): s+=f'<g transform="rotate({-7+i*2.2} 280 170)">'+r(150-i*3,60+i*4,260,190,'#f6efdc','stroke="#b9a37f"')+'</g>'
    s+='<g transform="rotate(4 280 160)">'+r(160,70,240,180,'#fffaf0','stroke="#b9a37f" stroke-width="2"')
    for k in range(4):
        x=172+(k%2)*114;y=82+(k//2)*82;s+=r(x,y,104,74,'none','stroke="#d8c8a6"')+r(x+8,y+8,88,9,GR)+''.join(r(x+8,y+28+j*9,70,4,'#9fb3a4') for j in range(4))
    s+='</g><g transform="rotate(-10 430 230)">'+r(370,200,140,56,'none','stroke="#c8202a" stroke-width="5"')+t(440,238,'28 PROOFS',26,'#c8202a','BS')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE LAST<br><span style="color:#c8202a">PROOF</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The mounted plate could not print<br>the owner’s twenty-eight-sheet packet.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE PRINTWORKS"),("5 CASE FILES","A TO E"),("28 SHEETS","ONE PACKET"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A press that started when it should have been dead.<br>Read the pages, count the sheets, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Silvan Hartigan','Owner','#f0cba8','#6b4a2a','short','Owns Lantern Row and does the proofing himself on Press 1, the old hand-fed proof press.'),
('Nikos Abernethy','Platemaker','#d9a27c','#1a120c','beard','Makes and stores the printing plates upstairs. Leda had told Silvan not to make him press-room manager.'),
('Marta Ocampo','Apprentice','#c98f6a','#2a1a10','long','In her fourth year. Leda was to mark her final assessment on Friday.'),
('Rosa Quennell','Bookkeeper','#f2d2b6','#8a8a8a','bun','Runs the office and the payroll. Leda had questioned how her overtime was paid.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>Press 2</h1>
<p>Lantern Row Independent Printworks is a small letterpress and offset shop. On the evening of Monday, January 4, 2027, senior press operator <b>Leda Corwin</b> shut down Press 2 and climbed inside its guard to service the rollers. At <b>7:31 p.m.</b> the press ran a service cycle with her inside, and she was killed. Nikos found her at 7:43.</p>
<div class=n><b>What investigators know.</b> Leda could not have started the cycle herself: it was started from the floor panel, six meters from where she was working (File C). The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out who stood at the Press 2 panel, and why. Everything you need is in this file. A pencil helps.</p>'''))

dist=[('Proof room (Press 1)','under 1 minute'),('Front office','2 minutes'),('Dock and carton scale','2 minutes'),('Plate room, upstairs','3 minutes')]
P.append(page(3,f'''<div class=k>File A // The printworks</div><h2 style="margin:6px 0 6px">One floor, one staircase</h2>
{plan()}
<div style="display:flex;gap:18px;margin-top:10px;align-items:flex-start"><div style="flex:1.1"><div class=k style="font-size:11px;margin-bottom:2px">Fastest walking time to the Press 2 floor panel</div>{tab(['From','Time, one way'],dist,['58%',None])}</div>
<div style="flex:1;font-size:14px"><p><b>Inside that evening.</b> The front door was locked at 5:00 p.m. and not opened again until the police arrived at 7:55. Apart from a courier who came and went through the dock (File D), only Leda and the four suspects were in the building.</p></div></div>
<p style="font-size:13.5px"><b>Master clock.</b> The Press 2 controller, the plate cabinet, the paper-store log, the plate processor, the dock scale, the office computer and both doors keep time from one clock. Press 1 is a 1960s hand-fed proof press: it has no counter and keeps no log.</p>'''))

plates=[('H-1','1, 4, 13, 16'),('H-2','2, 3, 14, 15'),('H-3','5, 8, 9, 12'),('H-4','6, 7, 10, 11')]
cab=[('5:35','H-1','Out','S. Hartigan'),('6:25','H-1','Returned','S. Hartigan'),('7:10','H-2','Out','S. Hartigan'),('7:52','H-2','Returned','S. Hartigan')]
P.append(page(4,f'''<div class=k>File B // The packet</div><h2 style="margin:6px 0 6px">Twenty-eight proofs</h2>
<div style="display:flex;gap:20px;align-items:flex-start"><div style="flex:none">{sheet(PK)}<div class=i style="font-size:12.5px;width:300px;margin-top:4px">Top sheet of the packet. The top two pages print head-down, as on every sheet of this job.</div></div>
<div style="flex:1;font-size:14px">{doc('LABEL ON THE PACKET, IN SILVAN’S HAND','“Halvorsen spring catalogue. 28 proofs, Press 1, plate H-2. Run 7:15 to 7:45 p.m. S.H.”')}
<p style="margin-top:10px">Found on the Press 1 delivery board at 7:55. Nikos, fetching Silvan at 7:44, saw plate H-2 mounted on Press 1; Silvan put it back in the cabinet at 7:52. All 28 sheets are identical and printed on one side only, in Halvorsen Green ink on Lantern Laid cream paper.</p>
<div class=k style="font-size:11px;margin:8px 0 2px">The job’s four plates</div>{tab(['Plate','Pages it prints'],plates,['70px',None])}
<p style="font-size:13px;margin-top:-4px">Press 1 holds one plate at a time. A plate always prints the same four pages. Nikos made the four plates on January 4 and first put them in the cabinet at 5:20 p.m.; no other copies exist.</p></div></div>
<div class=k style="font-size:11px;margin:6px 0 2px">Plate cabinet scanner · Jan 4 · all withdrawals and returns after 5:20 p.m.</div>{tab(['Time','Plate','Action','Badge'],cab,['70px','70px','110px',None])}'''))

paper=[('5:33 p.m.','S. Hartigan','30 sheets','To Press 1'),('7:08 p.m.','S. Hartigan','30 sheets','To Press 1')]
ctl=[('7:02','Power off at the isolator for service. Lockout tag: L. Corwin.'),('7:29','Power restored at the isolator.'),('7:31','Service cycle started from the floor panel with the override key.'),('7:31','Cycle stopped: obstruction inside the guard.')]
P.append(page(5,f'''<div class=k>File C // Paper, ink and Press 2</div><h2 style="margin:6px 0 6px">What the room was holding</h2>
<div class=k style="font-size:11px;margin-bottom:2px">Paper-store log · Lantern Laid cream · Jan 4</div>{tab(['Time','Taken by','Amount','Note'],paper,['110px',None,None,None])}<p style="font-size:13px;margin-top:-4px">No one else took Lantern Laid that day. It is used only for the Halvorsen job.</p>
<div style="display:flex;gap:18px">{doc('PROOF ROOM · COUNTED BY POLICE, 8:00 P.M.','On the Press 1 feed board: <b>30</b> clean, unprinted sheets of Lantern Laid.<br>On the delivery board: the packet, <b>28</b> printed sheets.<br>In the waste bin: <b>2</b> smeared sheets, the same four pages as the packet.<br>No other Lantern Laid anywhere in the building.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('INK TIN · HALVORSEN GREEN','“On uncoated stock such as Lantern Laid: dry to the touch 60 minutes after printing.”')}{doc('POLICE TEST, 7:55 P.M. TO 9:05 P.M.','At 7:55 all 28 packet sheets and both waste sheets were dry to the touch. Police then inked a sheet of Lantern Laid from the paper mill’s sample pack with the same ink at 8:00: it still smudged at 8:50 and was dry at 9:01.')}</div>
<div class=k style="font-size:11px;margin:12px 0 2px">Press 2 controller · Jan 4</div>{tab(['Time','Record'],ctl,['70px',None])}
<div style="display:flex;gap:18px;margin-top:6px">{doc('AT PRESS 2','The isolator switch is on the floor panel. Leda’s lockout padlock was found open in the scrap bin beside it; its key hangs on her toolbox at Press 2. The override key comes from the key cabinet in the press hall, which is never locked; it was still in the panel at 7:43.')}{doc('MEDICAL EXAMINER','Leda died at once, when the cycle began. From inside the guard she could not have reached the panel or the isolator.')}</div>'''))

mv=[('Silvan','Plate cabinet: H-2 out 7:10, returned 7:52. Paper store: 30 sheets at 7:08. Press 1 keeps no log.'),
('Nikos','Plate processor, plate room upstairs: a plate fed into the slot at 7:22, 7:25, 7:28, 7:30, 7:33, 7:36 and 7:39. The slot only takes a plate pushed in by hand.'),
('Marta','Dock scale: 24 cartons weighed one at a time under her badge from 7:20 to 7:38, never more than two minutes apart; entries include 7:28, 7:30 and 7:32. The courier’s statement: “She weighed every carton herself and never left the dock while I was there.”'),
('Rosa','Office computer: video call with Halvorsen’s buyer from 7:18 to 7:47. The call recording shows her at her desk throughout.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times, Monday evening.</p>
{tab(['Person','Record'],mv,['90px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('DOCK DOOR LOG','7:15 courier in · 7:42 courier out. No other use that evening.')}{doc('FRONT DOOR LOG','Locked 5:00 p.m. · opened 7:55 p.m. (police). Nikos called the emergency line at 7:44.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE COURIER','Collected 24 cartons of printed menus for a restaurant chain. He stayed at the dock the whole time, in Marta’s sight, and never entered the press hall.')}{doc('PLATE ROOM','Up one flight of stairs from the press hall, above the dock. The processor needs a plate fed into its slot by hand each time; Nikos was alone there.')}</div>'''))

st=[(0,"At ten past seven I took plate H-2 and fresh paper and ran the twenty-eight Halvorsen proofs on Press 1, straight through until a quarter to eight. Earlier, about half five, I tried plate H-1, but it was scratched, so I put it back. I never left the proof room. Press 1 is loud; I heard nothing until Nikos shouted."),
(1,"I was upstairs all evening putting plates through the processor, one every few minutes. At about twenty to eight I carried the finished ones down and found her."),
(2,"The courier came at quarter past seven and I weighed his cartons one at a time. I didn’t leave the dock until he drove off."),
(3,"I was on a video call with Halvorsen’s buyer in the front office from about quarter past seven until nearly ten to eight.")]
P.append(page(7,f'''<div class=k>File E // Behind the press</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('LEDA’S NOTEBOOK · MARCH 14, 2019','Sketch: “Register pins, version 3: offset twin pins with a spring-loaded center stop. Tested on Press 2 today. Holds within a hair over 500 sheets. L.C.”')}{doc('PATENT FILING · SEPTEMBER 2023','“Register-pin system for platen presses: offset twin pins with a spring-loaded center stop.” Inventor: Silvan Hartigan.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('KESSEL PRESS WORKS TO S. HARTIGAN · DEC 30','“We confirm the licence for your register-pin system. $210,000 is payable on signing, January 11.”')}{doc('E-MAIL · L. CORWIN TO S. HARTIGAN · JAN 3','“I’ve found my 2019 register-pin notebooks. My lawyer will have them on Wednesday. Don’t sign anything with Kessel until this is settled.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('NOTE · L. CORWIN TO S. HARTIGAN · DEC 28','“Don’t give Nikos the press-room job. He isn’t ready.”')}{doc('ASSESSMENT NOTICE · M. OCAMPO','Final apprenticeship assessment Friday. Assessor: L. Corwin. Mark so far: not yet passing.')}{doc('NOTE · L. CORWIN TO R. QUENNELL','“My overtime still doesn’t match my hours. Fix it or I’ll take it further.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['S. Hartigan','N. Abernethy','M. Ocampo','R. Quennell']
grid='<table><tr><th>Suspect</th><th style="width:20%">Where, 7:29 to 7:31?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Statement fits the records?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Leda Corwin, and what did they do at Press 2?',1),('Which plate printed the packet, and when could it have been printed?',1),('What do the paper count and the dry ink add?',2),('How are the other three ruled out?',2),('What was the motive, and how was the alibi built?',2)]
HT='<b>1.</b> Read the page numbers on the packet sheet (turn it round for the top two). Which plate prints them, and when was that plate out of the cabinet?<br><b>2.</b> Add up every sheet of Lantern Laid, then compare the ink tin with the police test.<br><b>3.</b> The power came back at 7:29 and the cycle started at 7:31. Whose records leave room to be at the panel then?'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">THE NEXT WITNESS<br><span style="color:#c8202a">SAW A SWARM</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 022</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE SILENT APIARY</div><div style="font:italic 20px/1.5 Lora">The witness described a swarm.<br>Every monitored hive remained silent.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Last Proof</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS SILVAN HARTIGAN</div>
<p>Silvan had patented Leda’s register pins as his own and was days from a $210,000 licence; she was about to prove they were hers. He printed the Halvorsen packet early, then withdrew fresh paper at 7:08 and plate H-2 at 7:10 to fake a second run. At 7:29 he restored Press 2’s power, and at 7:31 he started the cycle with her inside.</p><h2>How you could prove it</h2>
{stp(1,'The packet came from plate H-1.','<p>The sheet shows pages 1 and 16, and head-down 13 and 4. Only plate H-1 prints those pages; H-2 prints 2, 3, 14 and 15. H-1 was out of the cabinet only from 5:35 to 6:25, so that is when the packet was printed. The label’s “plate H-2, 7:15 to 7:45” is false, and the packet shows he used H-1 for a full run, not just tried it and put it back.</p>')}
{stp(2,'No Halvorsen proofs were printed in the claimed run.','<p>Silvan took 60 sheets: 30 at 5:33, 30 at 7:08. Police found 28 in the packet, 2 in the bin and 30 clean on the feed board: exactly 60. The only 30 printed sheets carry H-1’s pages; the second withdrawal is the 30 clean sheets. No H-2 sheet exists anywhere. The ink agrees: dry at 7:55, they had been printed by 6:55.</p>')}
{stp(3,'The others could not be at the panel from 7:29 to 7:31.','<p>Nikos fed the processor upstairs at 7:28, 7:30 and 7:33, three minutes from the panel each way. Marta weighed cartons at the dock at 7:28, 7:30 and 7:32, two minutes away, and the courier watched her. Rosa was on a recorded video call at her desk from 7:18 to 7:47.</p>')}
{stp(4,'Silvan was under a minute from the panel, with no record.','<p>Press 1 keeps no log; his only “record” is the packet, printed an hour earlier.</p>')}
{stp(5,'The motive.','<p>Leda’s 2019 notebook describes his patent word for word, four years before he filed it. Her January 3 e-mail warned him a lawyer would have it Wednesday, before the January 11 signing.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Nikos</b> wanted the press-room job Leda told Silvan not to give him, and works alone upstairs. But the processor slot takes a plate only by hand, and he fed it at 7:28, 7:30 and 7:33: no gap leaves the six minutes a trip to the panel and back needs.</p>
<p><b>Marta</b> faced a failing assessment, and the dock is only two minutes from Press 2. But her badge weighed cartons at 7:28, 7:30 and 7:32, the courier watched her the whole time, and a round trip takes four minutes.</p>
<p><b>Rosa</b> had a payroll problem Leda would not drop. But her video call recorded her at her desk from 7:18 to 7:47.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('2019','Leda tests her register pins on Press 2.'),('2023','Silvan patents them in his own name.'),('Dec 30','Kessel Press Works confirms the licence: $210,000 on January 11.'),('Jan 3','Leda e-mails Silvan: her lawyer will have the notebooks Wednesday.'),('Jan 4, 5:33 to 6:25','Silvan takes 30 sheets and plate H-1 and prints the 28-sheet packet (and 2 spoils).'),('7:02','Leda shuts Press 2 down and climbs inside the guard.'),('7:08 to 7:10','Silvan takes 30 more sheets and plate H-2 as cover. They never go through the press.'),('7:29','At the Press 2 panel he opens Leda’s padlock with the key from her toolbox, drops it in the scrap bin and restores the power.'),('7:31','He starts the service cycle with the override key. Leda is killed.'),('7:43 to 7:44','Nikos comes down, finds her and calls for help.'),('7:44 to 7:52','Nikos sees H-2 on Press 1; Silvan takes it off and returns it to the cabinet.')],['140px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,TI+': Case File '+CN),(OUT+'solution_'+VER,S,TI+': Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
