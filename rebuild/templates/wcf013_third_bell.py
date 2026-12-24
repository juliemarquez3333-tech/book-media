exec(open('lib.py').read().split('def nxt')[0])
CN='013'
OUT='../drafts/WCF-013_The_Third_Bell_'
VER='v3'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')
BRZ='#b07a32'

def bell(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-8 -6 h16 v10 h-16z" fill="#6b5c52"/><path d="M-30 4 q-4 0 -6 30 q-4 44 -26 60 h124 q-22 -16 -26 -60 q-2 -30 -6 -30z" fill="{BRZ}" stroke="#5a3a12" stroke-width="2.5"/><path d="M-64 94 h128 v8 h-128z" fill="#8a5a22" stroke="#5a3a12" stroke-width="2"/><path d="M-22 20 q-4 30 -16 60" stroke="#e8c27a" stroke-width="5" fill="none" opacity=".6"/><circle cx="0" cy="104" r="8" fill="#5a3a12"/></g>'

def site():
    W,H=684,300;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f3efe2','stroke="#cdbb9f"')
    s+=t(14,18,'BRACKEN VALE BELLWORKS AND LISTENING POSTS · not to scale',10.5,'#2b211c','PM','start')
    s+=r(20,150,250,136,'#fff','stroke="#6b5c52" stroke-width="2"')+lab(210,166,'THE WORKS',9,'#6b5c52')+lab(400,290,'distances are measured from the bell in Pit 2',8,'#6b5c52')
    s+=r(32,176,104,54,'#fde2e0','stroke="#7A161E" stroke-width="3"')+t(84,198,'PIT 2 YARD',10.5,'#7A161E')+lab(84,212,'no camera',8,'#6b5c52')+f'<circle cx="84" cy="222" r="5" fill="none" stroke="#7A161E" stroke-width="2"/>'
    s+=r(146,176,112,54,'#fff','stroke="#6b5c52"')+t(202,198,'CASTING HALL',10)+lab(202,212,'camera',8,'#6b5c52')
    s+=r(32,238,104,40,'#fff','stroke="#6b5c52"')+t(84,256,'OFFICE',10)+lab(84,269,'radio base',8,'#6b5c52')
    s+=r(146,238,112,40,'#fff','stroke="#6b5c52"')+t(202,256,'STORE',10)+lab(202,269,'door log',8,'#6b5c52')
    posts=[(380,232,'EAST GATE','400 m · gate camera'),(500,176,'MILL BRIDGE','800 m · weir camera'),(596,62,'NORTH RIDGE','1,600 m · no camera')]
    for x,y,n,d in posts:
        s+=f'<path d="M260 200 L{x} {y}" stroke="#8d7b6c" stroke-width="1.5" stroke-dasharray="4 4"/><circle cx="{x}" cy="{y}" r="9" fill="#7A161E"/>'+t(x,y-16,n,10.5,'#7A161E')+lab(x+(16 if x>590 else 0),y+24,d,8.5,'#6b5c52')
    s+='<path d="M136 176 C200 110 420 74 586 64" stroke="#1f5a3a" stroke-width="3.5" fill="none"/>'+lab(300,76,'ridge footpath · 18 min walk',8.5,'#2f6f4e')
    s+='<path d="M20 140 C200 128 450 120 660 112" stroke="#9a9a9a" stroke-width="6" fill="none" opacity=".6"/>'+lab(80,130,'works road',8,'#6b5c52')
    return s+'</svg>'

def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#1d1712','rx="6"')
    s+=r(130,20,300,10,'#5a4a3a')+r(150,30,8,40,'#5a4a3a')+r(402,30,8,40,'#5a4a3a')+bell(280,64,1.25)
    for k,(op,rr) in enumerate([(.9,40),(.6,80),(.35,120)]): s+=f'<path d="M{380+rr*0.3} {140-rr*0.5} q{rr*0.5} {rr*0.5} 0 {rr}" stroke="#e8c27a" stroke-width="4" fill="none" opacity="{op}"/>'
    s+=t(120,150,'1',38,'#e8c27a','BS')+t(80,196,'2',38,'#e8c27a','BS')+t(120,242,'3',38,'#c8202a','BS')
    s+=r(0,262,560,38,'#2a221a')
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE THIRD<br><span style="color:#c8202a">BELL</span></div><div style="font:italic 21px Lora;margin-bottom:28px">A fatal fall.<br>A bell heard from a place it could not reach.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE BELLWORKS"),("5 CASE FILES","A TO E"),("3 STRIKES","DO THE SUMS"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">Three strikes of a new bell. Three listening posts. Four stories.<br>Do the sums, check the radio log, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Ione Carrow','Bell tuner','#f0cba8','#2a1a10','long','Tunes every bell the works casts. Listener at North Ridge for the test.'),
('Marek Holloway','Casting-hall foreman','#e0b090','#5a3a22','beard','Gideon blamed him in writing for the cracked casting in November. He was demoted.'),
('Bronwen Tregarth','Pattern carver','#a8714c','#1a120c','bun','Says Gideon put his name on her pattern design. Listener at East Gate.'),
('Caspian Wolde','Apprentice','#f2d2b6','#c26a2a','short','Gideon failed his journeyman test in December, which ends his place. Listener at Mill Bridge.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The acceptance test</h1>
<p>Bracken Vale Bellworks has cast a new bell for a hill church, whose contract says a full strike must carry 1.6 kilometres. On Friday, December 18, 2026, master patternmaker <b>Gideon Lark</b> ran the three-strike acceptance test from the gantry over Casting Pit 2 while listeners at three posts radioed in what they heard. <b>At 4:41 p.m. he was found dead at the bottom of the pit.</b></p>
<div class=n><b>What investigators know.</b> Gideon did not slip: he was pushed (File C). The killer is one of the four people below and acted alone. All four say they were at their posts or at work the whole afternoon.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out which reports from the listening posts are possible, where each suspect really was, and who killed Gideon, and why. Everything you need is in this file. A pencil helps.</p>'''))

walk=[('Casting hall','1 min'),('Office','1 min'),('Store','2 min, through the hall'),('East Gate post','5 min'),('Mill Bridge post','10 min'),('North Ridge post','18 min')]
P.append(page(3,f'''<div class=k>File A // The works and the posts</div><h2 style="margin:6px 0 6px">Three posts, three distances</h2>
{site()}
<div style="display:flex;gap:20px;margin-top:12px"><div style="flex:1;font-size:14px">
<p><b>Pit 2 yard.</b> The bell hangs from a gantry over Casting Pit 2, which is 4 m deep. The yard has no camera. The only ways in are from the casting hall, the office passage, and the ridge footpath gate.</p>
<p><b>Getting around.</b> The only vehicle out that afternoon was the works van (tracker on the master clock). Listeners were driven to Mill Bridge and North Ridge. East Gate is a walk from the works.</p>
<p><b>Master clock.</b> The pit sound meter, the radio base, cameras, the store door and the van tracker all keep time from one clock.</p></div>
<div style="flex:0 0 220px"><div class=k style="font-size:11px;margin-bottom:2px">Walk to Pit 2 yard</div>{tab(['From','Time'],walk,[None,'62px'])}<p style="font-size:12.5px;line-height:1.4">Fastest tested times on foot. Same in both directions.</p></div></div>'''))

loss=[('100 m','40 dB'),('200 m','46 dB'),('400 m','52 dB'),('800 m','58 dB'),('1,600 m','64 dB')]
bg=[('East Gate','400 m','40 dB','quiet lane'),('Mill Bridge','800 m','50 dB','beside the weir'),('North Ridge','1,600 m','41 dB','open hilltop, light wind')]
meter=[('Strike 1','4:00:00 p.m.','full hammer','120 dB'),('Strike 2','4:10:00 p.m.','full hammer','120 dB'),('Strike 3','4:20:01 p.m.','felt tone hammer','100 dB')]
P.append(page(4,f'''<div class=k>File B // How far a bell carries</div><h2 style="margin:6px 0 6px">The sound sheet</h2>
{doc('ACCEPTANCE TEST SHEET · G. LARK · GIVEN TO ALL LISTENERS DEC 16','Strikes at 4:00, 4:10 and 4:20 p.m. Strikes 1 and 2 with the full hammer (the contract test). Strike 3 with the felt tone hammer, for my tuning notes only. Send a radio check as soon as you reach your post. Radio in after each strike: heard or not heard. North Ridge and Mill Bridge listeners stay at their posts until the van collects them. The East Gate listener may walk back at 4:45.')}
<div class=k style="font-size:11px;margin:12px 0 2px">Pit sound meter · 1 m from the bell</div>{tab(['Strike','Time','Hammer','Level at 1 m'],meter,[None,None,None,'110px'])}
<div style="display:flex;gap:20px;margin-top:4px"><div style="flex:0 0 230px"><div class=k style="font-size:11px;margin-bottom:2px">Sound lost on the way</div>{tab(['Distance','Drop from 1 m'],loss,[None,'130px'])}</div>
<div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Background noise at each post, 4 to 4:30 p.m.</div>{tab(['Post','Distance','Background',''],bg,[None,None,None,None])}
{doc('ACOUSTICS NOTE','Level at a post = level at 1 m minus the drop for that distance. Investigators repeated the test with this bell at all three posts in the same conditions. Listeners could pick out a strike only when it arrived <b>louder than the measured background there.</b> Below that, none of the test listeners could pick it out.')}</div></div>'''))

radio=[('On arrival','Radio check','3:55 strong','3:46 medium','3:39 weak'),('4:00','Strike 1','“Heard.” strong','“Heard.” medium','“Heard.” strong'),('4:10','Strike 2','“Heard.” strong','“Heard.” medium','“Heard.” strong'),('4:20','Strike 3','“Heard, much softer.” strong','“Nothing on three.” medium','“Three heard. Clear.” strong'),('4:50','Collection','','','“Waiting for the van.” weak')]
P.append(page(5,f'''<div class=k>File C // The radio log and the scene</div><h2 style="margin:6px 0 6px">What came over the radio</h2>
<p style="font-size:14px">The radio base in the office logs the time of every call, the handset that called (each handset is assigned to one post), and how strong the signal arrived: <b>strong, medium or weak.</b> As the test sheet asked, each listener sent a radio check on reaching their post.</p>
{tab(['Time','Call','East Gate (Bronwen)','Mill Bridge (Caspian)','North Ridge (Ione)'],radio,['56px','90px',None,None,None])}
{doc('RADIO NOTE','Signal strength depends on where the radio is, not on how loudly the caller speaks: the ridge sits behind a shoulder of hill from the office aerial. Investigators walked the ridge footpath with Ione’s handset: <b>weak</b> at the North Ridge post, <b>medium</b> all along the path, <b>strong</b> only from the Pit 2 yard gate inwards. Repeated tests gave the same results. All three radios work normally.')}
<div style="display:flex;gap:18px;margin-top:12px">{doc('SCENE REPORT','Gideon at the bottom of Pit 2, below the gantry walkway. The walkway safety chain unhooked and hanging. The felt tone hammer on the walkway.')}{doc('MEDICAL EXAMINER','Died from the fall into the pit. Fresh bruising across the chest from a hard two-handed shove. Death between 4:20 and 4:35 p.m.; he was alive to make the 4:20 strike.')}</div>'''))

mv=[('Ione','North Ridge post, alone. No camera. Van tracker: dropped at North Ridge 3:38 p.m.; collected there 4:52 p.m.'),
('Marek','Casting-hall camera: in view 3:50 to 4:24 and 4:31 to 4:40 p.m. Store door: in 4:25, out 4:30. Walked into Pit 2 yard at 4:40 and found Gideon at 4:41.'),
('Bronwen','East Gate camera: at the post, in view without a break, 3:55 to 4:45 p.m.'),
('Caspian','Weir camera at Mill Bridge: at the post, in view without a break, 3:45 to 4:45 p.m., when the van collected him.')]
van=[('3:30','Leaves the works with Ione and Caspian.'),('3:38','Drops Ione at North Ridge.'),('3:45','Drops Caspian at Mill Bridge.'),('3:53','Back at the works. Parked until 4:37.'),('4:45','Collects Caspian at Mill Bridge.'),('4:52','Collects Ione at North Ridge.')]
P.append(page(6,f'''<div class=k>File D // The afternoon</div><h2 style="margin:6px 0 6px">Where everyone was</h2><p class=i style="margin-bottom:6px">All times are master-clock times.</p>
{tab(['Person','Record'],mv,['90px',None])}
<div style="display:flex;gap:20px;margin-top:6px"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Works van tracker</div>{tab(['Time','Van'],van,['60px',None])}</div>
<div style="flex:1">{doc('THE RIDGE FOOTPATH','Runs from the North Ridge post down to the Pit 2 yard gate. 18 minutes on foot, fastest. No camera at either end. It was dry, and walkers on it leave no useful prints.')}<div style="height:10px"></div>{doc('CASTING HALL','The store is reached by a 1-minute passage from the casting hall. The hall camera covers the passage entrance. There is no other way in or out of the passage or the store.')}</div></div>'''))

st=[(0,"I was on North Ridge from the minute the van dropped me until it came back. I heard all three strikes and called each one in. The third was clear as anything."),
(1,"I was in the hall all afternoon, apart from fetching flux from the store at about twenty-five past. I went out to ask Gideon how the test went and found him."),
(2,"East Gate, the whole time. The third strike was barely there. I nearly missed it."),
(3,"With the weir roaring I never heard the third, so I said so. I wasn’t going to make it up, not with my test result hanging over me.")]
P.append(page(7,f'''<div class=k>File E // Behind the test</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('REPORT · G. LARK · NOV 20','“The November bell cracked because the casting-hall crew poured too cold. I hold M. Holloway responsible.” Marek was demoted on Nov 27.')}{doc('GRIEVANCE · B. TREGARTH · DEC 2','“The rose pattern on the Hillcrest bell is my design. G. Lark has filed it under his own name.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('RESULT · JOURNEYMAN TEST · DEC 11','C. Wolde: not passed. Examiner G. Lark. Under works rules his apprenticeship ends in January.')}{doc('LETTER IN G. LARK’S DESK · UNSENT','“Dear Laurie, you are nineteen now, and you should hear this from me. I am your father. Your mother and I agreed long ago never to say. I can’t keep that promise any longer. I will give you this at Christmas. Gideon.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MESSAGE ON I. CARROW’S PHONE · DEC 15','11:02 p.m., to Gideon: “You swore to me. If Laurie or Ewan ever hears this from you, it ends my family. Please don’t.” <i>Ewan Carrow is Ione’s husband. Laurie is her son.</i>')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['I. Carrow','M. Holloway','B. Tregarth','C. Wolde']
grid='<table><tr><th>Suspect</th><th style="width:21%">Free between 4:20 and 4:35?</th><th style="width:21%">Master-clock record?</th><th style="width:21%">Radio reports possible?</th><th style="width:21%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Gideon Lark?',1),('At which posts could strike 3 be heard? Show your arithmetic.',2),('Which radio report cannot be true, and what else in the log supports that?',2),('How are the other three suspects ruled out?',2),('Why did the killer want Gideon dead?',2)]
HT='<b>1.</b> Work out how loud strike 3 was at each post, and compare it with the background.<br><b>2.</b> Compare each post’s first radio check with its calls during the test.<br><b>3.</b> Marek was off camera for 7 minutes. Where do the doors put him?'
def hint():
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':648,'height':70},device_scale_factor=4)
        g.set_content(f'<style>{F}body{{margin:0;background:#fff}}div{{transform:rotate(180deg);font:15px/22px Lora;color:#2b211c;height:68px;width:648px}}</style><div>{HT}</div>');g.wait_for_timeout(300)
        d=base64.b64encode(g.screenshot(clip={'x':0,'y':0,'width':648,'height':68})).decode();b.close();return d
HI=hint()
P.append(page(8,f'''<h1 style="margin-top:0">Accusation report</h1><p class=i>Fill in the grid first. Then commit to a name before you open the solution.</p>{grid}
{"".join(f'<div style="margin-top:10px;font:700 20px BS;word-spacing:3px"><span style="display:inline-block;background:#7A161E;color:#fff;border-radius:50%;width:26px;height:26px;text-align:center;line-height:26px;font-size:16px;margin-right:8px">{i+1}</span>{q}</div>'+"<div class=ln></div>"*k for i,(q,k) in enumerate(qs))}
<div style="margin-top:12px;border:2px dashed #b99;padding:10px 16px"><div class=k style="font-size:11px;margin-bottom:6px">Stuck? Turn the page upside down for three hints.</div><img src="data:image/png;base64,{HI}" alt="Hint 1: Work out how loud strike 3 was at each post, and compare it with the background. Hint 2: Compare each post’s first radio check with its calls during the test. Hint 3: Marek was off camera for 7 minutes. Where do the doors put him?" style="display:block;width:100%"></div>
<p class=c style="margin-top:12px;font-size:14px"><b>Ready?</b> Your sealed solution comes by email in three days.</p>'''))
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">SOME DAMAGE<br><span style="color:#c8202a">COMES FIRST</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 014</div><div style="font:700 58px/1 BS;margin:12px 0 14px">THE GREENHOUSE KEY</div><div style="font:italic 20px/1.5 Lora">The plants were damaged<br>before the blamed treatment existed.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Third Bell</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS IONE CARROW</div>
<p>Ione and Gideon had long agreed to keep it secret that Gideon was her son Laurie’s father. Gideon had written to Laurie and meant to give him the letter at Christmas. Ione walked down from North Ridge, radioed in the strikes from Pit 2 yard, pushed Gideon from the gantry after the third and walked back up to be collected.</p><h2>How you could prove it</h2>
{stp(1,'Strike 3 could not be heard on North Ridge.','<p>100 − 64 = <b>36 dB</b> at 1,600 m, under the ridge’s 41 dB background. At Mill Bridge, 100 − 58 = 42 dB, under the weir’s 50 dB: Caspian’s “nothing on three” is true. At East Gate, 100 − 52 = 48 dB, over 40 dB: Bronwen’s “much softer” is true.</p>')}
{stp(2,'Ione’s radio was not on the ridge.','<p>Her 3:39 check from the ridge and her 4:50 call both came in weak. Her three strike calls came in strong, and on the path that happens only from the Pit 2 yard gate inwards. She was in or at the yard from before 4:00 to after 4:20, and heard strike 3 clearly because she was beside the bell. Strike 3 was “for my tuning notes only”: nothing to gain by inventing it.</p>')}
{stp(3,'She had the time.','<p>After her 3:39 radio check she could reach Pit 2 yard by 3:57, three minutes before the first strike. To make her weak 4:50 call from the ridge she had to leave the yard by 4:32, 18 minutes earlier. That leaves 4:20 to 4:32 for the push, inside the 4:20 to 4:35 death window.</p>')}
{stp(4,'Everyone else is fixed by the master clock.','<p>Bronwen and Caspian were on camera at their posts from before 4:20 until after 4:35. Marek’s 7 minutes off camera were accounted for by the store visit and the walk through its access passage, whose entrance the hall camera covers.</p>')}
{stp(5,'The motive was the letter.','<p>Gideon’s unsent letter and Ione’s message of December 15: if Laurie or her husband heard it, “it ends my family.”</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Marek</b> found the body and had a grudge in writing, and he was off camera from 4:24 to 4:31. But the store opens only off the casting hall: the camera saw him go into the store passage at 4:24 and come back out at 4:31, and the store door logged him in at 4:25 and out at 4:30. The only way from the store to the pit is back through the passage and the hall, on camera. When he walked into the yard at 4:40, Gideon had been dead at least 5 minutes.</p>
<p><b>Caspian</b> said he heard nothing on strike 3, which can look like a listener who wasn’t listening. But the numbers say nobody at Mill Bridge could hear it, and the weir camera has him at his post from 3:45 to 4:45, 10 minutes from the pit.</p>
<p><b>Bronwen</b> had a real grievance, but the East Gate camera shows her at her post, unbroken, from 3:55 to 4:45, 5 minutes from the pit. Her report of a soft third strike is exactly what East Gate would hear.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Dec 15','Ione begs Gideon to keep their secret from Laurie and Ewan.'),('3:38','The van drops Ione at North Ridge. Her 3:39 radio check comes in weak, from the ridge. She sets off down the footpath.'),('3:57 or later','She reaches Pit 2 yard and waits out of sight.'),('4:00 to 4:20','She radios in all three strikes from the yard. Her calls arrive strong.'),('After 4:20:01, by 4:32','After the third strike she pushes Gideon from the gantry. (The safety chain is later found unhooked.) By 4:32 she has started back up the ridge footpath.'),('4:41','Marek finds Gideon.'),('4:50','Back on the ridge, Ione’s “waiting for the van” call arrives weak. 4:52: the van collects her.')],['120px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,'The Third Bell: Case File 013'),(OUT+'solution_'+VER,S,'The Third Bell: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
