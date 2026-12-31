exec(open('lib.py').read().split('def nxt')[0])
CN='025'
OUT='../drafts/WCF-025_The_Echo_Chamber_'
VER='v4'
TI='The Echo Chamber'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')

def X(ch): return 30+ch*0.62
def tunnel():
    W,H=684,200;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f7f1e6','stroke="#cdbb9f"')
    s+=t(14,18,'HALDEN MUNICIPAL WATER TUNNEL · LONG SECTION · chainage = metres from the portal',10,'#2b211c','PM','start')
    s+=r(X(0),92,X(1000)-X(0),34,'#d9d2c4','stroke="#2b211c" stroke-width="2"')
    s+=r(X(0)-4,88,6,42,'#fff','stroke="#2b211c" stroke-dasharray="3 2"')+lab(X(0),146,'PORTAL',8.5)+lab(X(0),157,'ch 0 · open',8,'#6b5c52')
    s+=r(X(1000)-2,84,10,50,'#5f6b73','stroke="#2b211c" stroke-width="1.5"')+lab(X(1000)-8,146,'STEEL',8.5,'#2b211c')+lab(X(1000)-8,157,'BULKHEAD',8.5)+lab(X(1000)-8,168,'ch 1,000',8,'#6b5c52')
    s+=r(X(450)-9,32,18,60,'#e9e2d2','stroke="#2b211c" stroke-width="2"')+lab(X(450),28,'SHAFT 2 · ch 450',9,'#2b211c')
    for i,c in enumerate([120,250,380,520,655,790,928]):
        s+=r(X(c)-7,126,14,14,'#efe3cc','stroke="#2b211c" stroke-width="1.5"')+lab(X(c),180,f'BC-{i+1}',8.5)+lab(X(c),191,f'ch {c}',7.5,'#6b5c52')
    for n,c in (('AS-1',300),('AS-2',700)):
        s+=f'<circle cx="{X(c)}" cy="100" r="6" fill="#c8202a" stroke="#2b211c"/>'+lab(X(c),78,n,9.5,'#7A161E')+lab(X(c),68,f'ch {c}',8,'#7A161E')
    s+=lab(X(150),114,'tunnel 4 m wide, straight, dry',8,'#6b5c52')
    return s+'</svg>'
def wave():
    W,H=684,180;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#111')
    x0,x1,t0,t1=110,670,6.0,9.0
    tx=lambda v:x0+(v-t0)/(t1-t0)*(x1-x0)
    for k in range(7):
        v=t0+k*0.5;x=tx(v);s+=f'<line x1="{x}" y1="22" x2="{x}" y2="150" stroke="#333"/>'+t(x,166,f'{int(v)}.{"5" if k%2 else "0"}0',9,'#aaa','PM','middle','')
    s+=t(390,176,'seconds after 10:41:00, master clock',8.5,'#aaa','PM','middle','')
    for row,(n,d,e) in enumerate((('AS-2',7.00,7.42),('AS-1',8.17,8.59))):
        y=60+row*50;s+=t(14,y+4,n,10,'#ffd75e','PM','start')+f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#4a4" stroke-width="1"/>'
        for v,a in ((d,15),(e,7)):
            x=tx(v);s+=f'<path d="M{x-3} {y} L{x-1.5} {y-a} L{x} {y+a*.8} L{x+1.5} {y-a*.6} L{x+3} {y+a*.4} L{x+5} {y}" stroke="#7f7" stroke-width="1.5" fill="none"/>'
    s+=t(14,16,'SOUND RECORDINGS · DEC 2 · loud events only',9,'#ccc','PM','start','')
    return s+'</svg>'
def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#1d2226','rx="6"')
    s+='<ellipse cx="280" cy="150" rx="230" ry="120" fill="#2f363b"/><ellipse cx="280" cy="150" rx="150" ry="80" fill="#3c454b"/><ellipse cx="280" cy="150" rx="70" ry="38" fill="#11161a"/>'
    for k in range(4): s+=f'<path d="M{150-k*22} {150-40-k*14} q-30 40 0 80" stroke="#ffd75e" stroke-width="3" fill="none" opacity="{1-k*.2}"/><path d="M{410+k*22} {110-k*14} q30 40 0 80" stroke="#ffd75e" stroke-width="3" fill="none" opacity="{1-k*.2}"/>'
    s+='<g transform="rotate(-6 440 250)">'+r(370,222,150,64,'#f3ead9','rx="6" stroke="#c8202a" stroke-width="3"')+t(445,246,'ECHO DELAY',11,'#7A161E')+t(445,276,'0.42 s',28,'#2b211c','BS')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE ECHO<br><span style="color:#c8202a">CHAMBER</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The tunnel returned an echo<br>the killer could not explain.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE TUNNEL"),("5 CASE FILES","A TO E"),("4 RECORDINGS","ONE BANG"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A kilometre of dark tunnel, two microphones, and four people with a story.<br>Time the sound, place the bang, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Ruairi Brask','Tunnel foreman','#f0cba8','#a0522d','beard','Runs the tunnel crew. Ran his own lining firm until 2022.'),
('Celestine Nwosu','Control-room operator','#6b4430','#1a120c','bun','Runs the tunnel from the surface control room. Yolanda had turned down her promotion.'),
('Greta Ivanova','Hoist driver','#f2d2b6','#d9b45a','long','Drives the Shaft 2 cage hoist. Yolanda wanted a new hoist contractor.'),
('Mateo Fairbanks','Pump fitter','#c99872','#2a1a10','short','Looks after the valves and pumps. Yolanda had given him a final warning.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The far end</h1>
<p>The Halden Municipal Water Tunnel carries the city’s water for a kilometre under the river. On Wednesday, December 2, 2026, it was drained for its winter inspection. At 10:41 a.m. a loud bang echoed down the tunnel. City tunnel engineer <b>Yolanda Strickland</b> was found dead in branch chamber BC-7, under a two-tonne concrete lining segment that had fallen from its storage cradle.</p>
<div class=n><b>What investigators know.</b> The segment did not fall by itself: it was released on purpose while Yolanda knelt beneath it, and the 10:41 bang was the moment she died. The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out where the bang was made, where each person was when it happened, and why. Everything you need is in this file. A calculator helps.</p>'''))

dist=[('Shaft 2 bottom','6 minutes'),('Portal','12 minutes'),('Hoist cab or control room (surface)','at least 9 minutes')]
P.append(page(3,f'''<div class=k>File A // The tunnel</div><h2 style="margin:6px 0 6px">One kilometre, two entrances</h2>
{tunnel()}
<div style="display:flex;gap:18px;margin-top:10px;align-items:flex-start"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Fastest walking time to BC-7</div>{tab(['From','Time, one way'],dist,['62%',None])}
<p style="font-size:13px"><b>Getting in.</b> There are two ways underground: the portal, and the Shaft 2 cage or ladder down from the surface. Both gates log every badge in and out.</p></div>
<div style="flex:1;font-size:14px"><p><b>The branch chambers.</b> Seven small side chambers, BC-1 to BC-7, open off the tunnel. Spare lining segments are stored in BC-7.</p>
<p><b>The acoustic sensors.</b> Two leak microphones, AS-1 at chainage 300 and AS-2 at chainage 700, record every loud sound. Shaft 2 is at chainage 450, between them.</p>
<p><b>Master clock.</b> Both sensors, the radio logger, the badge gates, the hoist and the valve recorder keep time from one clock, to a hundredth of a second. Times are a.m.</p></div></div>'''))

rec=[('AS-1 (ch 300)','10:41:08.17','10:41:08.59'),('AS-2 (ch 700)','10:41:07.00','10:41:07.42')]
P.append(page(4,f'''<div class=k>File B // The sound</div><h2 style="margin:6px 0 6px">Two microphones and two radios</h2>
{wave()}
<div class=k style="font-size:11px;margin:10px 0 2px">Acoustic sensors · the 10:41 bang</div>{tab(['Sensor','Bang arrives','Echo arrives'],rec)}
<div style="display:flex;gap:18px;margin-top:4px">{doc('ACOUSTIC SURVEY · HALDEN WATER','Sound travels through the drained tunnel at <b>343 metres per second</b>. Only the steel bulkhead at chainage 1,000 sends back a clear echo. The open portal, the shaft and the small chambers do not. No other loud sound was recorded between 10:00 and 11:00.')}
{doc('HOW AN ECHO WORKS','Part of a sound runs straight to a listener. Part runs on to the bulkhead, bounces off and comes back. The echo arrives later by the time the sound takes to cover the extra distance there and back.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE RADIO LOGGER','Records every radio call with its sound, stamped on the master clock to a hundredth of a second. Each handset has its own number and is signed out to one person. There are two channels: 1 for tunnel operations (to the control console), 2 for the pump crew (to the pump office on the surface). The radio link adds no measurable delay.')}{doc('TWO HANDSETS CAUGHT THE BANG','<b>H-4</b> (call on channel 1, next page): the call starts at 10:41:03.00; the bang comes 3.37 s in, the echo 0.42 s after that.<br><b>H-2</b> (call on channel 2): the call starts at 10:41:05.00; the bang comes 4.00 s in, the echo 0.42 s after that.')}</div>'''))

rad=[('10:40:58','Control (console)','“Ruairi, where are you? Greta’s sending your pallet down.”'),('10:41:03 to 10:41:15','H-4 (Ruairi), ch 1','“Control, Ruairi. Shaft Two bottom. Waiting for the pallet. <i>[bang]</i> What was that? Something big, down the far end.”'),('10:41:05 to 10:41:13','H-2 (Mateo), ch 2','“Pump office, Mateo. Penstock’s at forty per cent. <i>[bang]</i> Did you hear that?”'),('10:41:18','Control (console)','“Copy. Yolanda’s down there. Yolanda, do you read?” No answer.'),('10:49:02','H-4 (Ruairi)','“Pallet’s off, bell rung. Still nothing from Yolanda. Walking down to look.”'),('10:55:40','H-4 (Ruairi)','“She’s under a segment in BC-7. Get the ambulance.”')]
P.append(page(5,f'''<div class=k>File C // The calls</div><h2 style="margin:6px 0 6px">What the radio heard</h2>
<div class=k style="font-size:11px;margin-bottom:2px">Radio logger · Dec 2</div>{tab(['Time','From','Words'],rad,['140px','150px',None])}
<p style="font-size:13px;margin-top:-4px">Only one handset can transmit on a channel at a time. The control console is fixed to the desk in the surface control room and can only be used there.</p>
<div style="display:flex;gap:18px;margin-top:8px">{doc('SHAFT 2 HOIST LOG','10:40:30: cage starts down with the tool pallet.<br>10:41:40: cage lands at the bottom.<br>10:48:10: bottom bell rung (push button at the bottom of the shaft only).<br>10:48:20: cage hoisted up, empty.')}
{doc('HOIST RULE','The person at the bottom takes the pallet off the cage and then rings the bell. The cage waits at the bottom until the bell rings.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('BADGE GATES · UNDERGROUND AT 10:41','Yolanda: in at the portal 9:30.<br>Mateo: in at the portal 9:40.<br>Ruairi: in at Shaft 2 bottom 9:55.<br>Nobody else went underground until the paramedics, in by Shaft 2 at 11:05.')}{doc('MEDICAL EXAMINER','Yolanda was killed instantly by the falling segment. Paramedics reached her at 11:15.')}</div>'''))

mv=[('Ruairi','Underground since 9:55. Radio call from handset H-4, 10:41:03 to 10:41:15 (File C).'),
('Celestine','Surface control room. The fixed console transmits at 10:40:58 and 10:41:18. She never badged underground.'),
('Greta','Shaft 2 hoist cab, on the surface. The hoist runs only while the driver holds the lever down in the cab: it ran without a stop from 10:40:30 to 10:41:40. She never badged underground.'),
('Mateo','Underground since 9:40, working alone. Radio call from handset H-2 on channel 2, 10:41:05 to 10:41:13 (File C). He says he was at the portal valve chamber, chainage 15.')]
P.append(page(6,f'''<div class=k>File D // The alibis</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times, Wednesday morning.</p>
{tab(['Person','Record'],mv,['90px',None])}
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE HANDSETS','H-4: signed out at 9:50 to R. Brask, found in his jacket pocket. H-2: signed out at 9:35 to M. Fairbanks, found on his belt. No other handset transmitted between 10:40 and 10:49.')}{doc('BC-7','BC-7 is 10 m deep. The segment cradle stands across its entrance, at chainage 928. The release is on the rear wall, 10 m inside the chamber, and must be held by hand until the segment drops. There is no remote or automatic release.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('THE TOOL PALLET','Found at the bottom of Shaft 2, off the cage, at 11:05.')}{doc('PATHS UNDERGROUND','The tunnel is the only path between the portal, Shaft 2 and BC-7. There is no other passage.')}</div>'''))

st=[(0,"I was at the bottom of Shaft 2, waiting for Greta’s pallet, talking to Control when the crash came from down the far end. Then I heard the echo off the bulkhead. I unloaded the pallet, rang the bell and walked down to find her."),
(1,"I was at my console the whole time. I sent Ruairi his pallet and heard the bang come through on his radio."),
(2,"I held the hoist lever down from the moment the cage started, at 10:40:30, until it landed. You can’t let go of it."),
(3,"I was at the portal valve chamber opening the penstock, calling the pump office, when the bang came down the tunnel.")]
P.append(page(7,f'''<div class=k>File E // Behind the inspection</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('CITY REPORT · 2021 · Y. STRICKLAND','“The BC-3 to BC-7 lining by Brask Lining Ltd is defective. I recommend the contract be ended and the firm barred from city work.”')}{doc('COMPANY REGISTER','Brask Lining Ltd. Director: Ruairi Brask. Wound up 2022.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('CITY TO R. BRASK · NOV 30','“Your appeal against the 2021 ban is refused. The reviewing engineer, Y. Strickland, stands by her report.”')}{doc('Y. STRICKLAND · THREE MEMOS','To C. Nwosu: “Promotion not approved.” To the hoist contractor: “We will tender for a new hoist firm.” To M. Fairbanks: “Final written warning: missed gas test.”')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['R. Brask','C. Nwosu','G. Ivanova','M. Fairbanks']
grid='<table><tr><th>Suspect</th><th style="width:20%">Where at 10:41?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Statement fits the records?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Yolanda Strickland?',1),('Where was the bang made, and at what exact moment? Show the numbers.',2),('Where were handsets H-4 and H-2 when the bang reached them?',1),('How are the other three ruled out?',2),('What was the motive?',1)]
HT='<b>1.</b> The bang reached AS-1 1.17 seconds after AS-2. About how far does sound go in 1.17 seconds? So which side of AS-2 was the bang?<br><b>2.</b> The echo goes on to the bulkhead and back. Half its extra distance is how far the bang was from the bulkhead.<br><b>3.</b> When would the bang reach Shaft 2, and the portal? Compare each handset.'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">THE NEXT WITNESS<br><span style="color:#c8202a">SAW TOO MUCH</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 026</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE MISSING SPOOL</div><div style="font:italic 20px/1.5 Lora">The witness named a finished spool<br>that did not yet exist.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Echo Chamber</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS RUAIRI BRASK</div>
<p>Yolanda’s 2021 report had ended Ruairi’s firm, and on November 30 the city refused his appeal after she stood by it. He released the segment onto her in BC-7 while on the radio claiming to be at Shaft 2, so the bang would seem to come from far away. His own handset recorded it too soon.</p><h2>How you could prove it</h2>
{stp(1,'The bang came from the far side of AS-2.','<p>The two sensors are 400 m apart, and sound covers 400 m in 400 ÷ 343 = 1.17 s: exactly the gap between them. A bang between the sensors would give a smaller gap, so it was on the bulkhead side of AS-2.</p>')}
{stp(2,'The echo puts it 72 m from the bulkhead: BC-7.','<p>Both echoes come 0.42 s after the bang: 0.42 × 343 = 144 m there and back, so 72 m from the bulkhead, at chainage 928, which is BC-7. The bang reached AS-2, 228 m away, after 228 ÷ 343 = 0.66 s, so it was made at 10:41:06.34.</p>')}
{stp(3,'Handset H-4 was at the release.','<p>From BC-7 to Shaft 2 is 478 m: 1.39 s, so a radio there would hear the bang at 10:41:07.73, after AS-2. H-4 heard it at 10:41:03.00 + 3.37 = 10:41:06.37: 0.03 s after it was made, about 10 m away, exactly where the hand release sits at the back of BC-7. And the cage he was “unloading” waited at the bottom until the bell at 10:48:10, seven minutes after the bang; the walk takes six.</p>')}
{stp(4,'The other three were far from BC-7.','<p>Celestine was at the fixed console in the control room at 10:40:58 and 10:41:18, and Greta held the hoist lever on the surface from 10:40:30 to 10:41:40; neither went underground. Mateo’s H-2 heard the bang at 10:41:05.00 + 4.00 = 10:41:09.00, 2.66 s after it: 913 m away, at the portal valve chamber.</p>')}
{stp(5,'Why.','<p>Revenge. Brask Lining was barred on Yolanda’s report and wound up a year later. The refusal of his appeal on November 30, on her word, ended his last hope of clearing the firm’s name.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Celestine</b> lost her promotion, and she heard the bang come through on his radio. But she spoke from the fixed console in the surface control room at 10:40:58 and 10:41:18, and never badged underground.</p>
<p><b>Greta</b> was losing the hoist contract. But the hoist runs only while the driver holds the lever in the surface cab, and it ran without a stop from 10:40:30 to 10:41:40.</p>
<p><b>Mateo</b> was underground, alone, and had a final warning. But his own handset H-2 heard the bang 2.66 s after it was made, 913 m away at the portal: a 12-minute walk from BC-7.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Nov 30','The city refuses Brask’s appeal on Yolanda’s word.'),('9:30 to 10:01','Yolanda and Mateo enter at the portal; Ruairi comes down Shaft 2 at 9:55 and walks to BC-7.'),('10:40:30','Greta starts the pallet down Shaft 2.'),('10:40:58','Control asks Ruairi where he is.'),('10:41:03','Standing in BC-7, Ruairi radios that he is at Shaft 2.'),('10:41:06.34','At the hand release in BC-7, he drops the segment onto Yolanda. H-4 picks up the bang 0.03 s later.'),('10:41 to 10:48','He walks 478 m back to Shaft 2, takes the pallet off and rings the bell at 10:48:10.'),('10:49 to 10:55','He “walks down to look” and reports finding her.')],['150px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,TI+': Case File '+CN),(OUT+'solution_'+VER,S,TI+': Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
