exec(open('lib.py').read().split('def nxt')[0])
CN='015'
OUT='../drafts/WCF-015_The_Unbalanced_Ledger_'
VER='v3'
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-{CN} | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
tab=lambda h,R,cw=None:'<table><tr>'+''.join(f'<th{(" style=width:"+cw[i]) if cw and cw[i] else ""}>{x}</th>' for i,x in enumerate(h))+'</tr>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in q)+'</tr>' for q in R)+'</table>'
doc=lambda title,body:f'<div style="flex:1;border:1px solid #cdbb9f;background:#fffdf8;padding:10px 14px;font:13px/1.5 SE"><b>{title}</b><br>{body}</div>'
lab=lambda x,y,s,z=10,f='#2b211c',a='middle':t(x,y,s,z,f,'PM',a,'')

def plan():
    W,H=684,250;s=f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+r(0,0,W,H,'#f4f1ea','stroke="#cdbb9f"')
    s+=t(14,18,'GRAYHAVEN COMMUNITY CREDIT UNION · RIVERMILL ANNEX · back of house · not to scale',10.5,'#2b211c','PM','start')
    s+=r(14,116,656,34,'#e9e3d6','stroke="#6b5c52"')+lab(342,137,'BACK CORRIDOR (no cameras)',10,'#6b5c52')
    top=[(14,'RECONCILIATION SUITE','door log · buzzer',True),(178,'CASH CAGE','drawers R-1 to R-4',False),(342,'ATM SERVICE ROOM','ATM journal · no camera',False),(506,'LOAN OFFICE','camera',False)]
    bot=[(14,'TELLER LINE','windows 1-3 · camera'),(178,'STAFF LOCKERS',''),(342,'LOBBY','camera'),(506,'MAIN DOOR','badge in and out')]
    for x,n,sub,hot in top:
        s+=r(x,30,164,86,'#fde2e0' if hot else '#fff',f'stroke="{"#7A161E" if hot else "#6b5c52"}" stroke-width="{3 if hot else 2}"')+t(x+82,70,n,11,'#7A161E' if hot else '#2b211c')+lab(x+82,86,sub,8.5,'#6b5c52')
    for x,n,sub in bot: s+=r(x,150,164,86,'#fff','stroke="#6b5c52" stroke-width="2"')+t(x+82,190,n,11)+lab(x+82,206,sub,8.5,'#6b5c52')
    return s+'</svg>'

def strap(x,y,c,lbl,rot=0):
    g=f'<g transform="rotate({rot} {x+60} {y+28})">'
    for k in range(5): g+=r(x+k*1.2,y-k*3,120,56,c,'stroke="#3d4a3a" stroke-width="1" rx="2"')
    g+=r(x+48+6,y-12,22,56,'#f3ead9','stroke="#6b5520" stroke-width="1"')+t(x+65+0,y+20,lbl,9,'#6b5520')
    return g+'</g>'
def cov():
    s='<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto">'+r(0,0,560,300,'#efe6d2','rx="6"')
    s+='<g transform="rotate(-5 200 150)">'+r(40,30,300,240,'#fffdf6','stroke="#b9a894" stroke-width="2"')+r(40,30,300,30,'#7A161E')+t(190,50,'GENERAL LEDGER · DEC 18',12,'#fff')
    rows=[('Expected cash','238,200'),('J-884  W-71','-48,600'),('Adjusted','189,600'),('Counted','189,600'),('Difference','0.00')]
    for i,(a,b) in enumerate(rows):
        y=88+i*34;s+=r(52,y+8,276,1,'#cdbb9f')+t(60,y,a,13,'#2b211c','PM','start')+t(320,y,b,13,'#c8202a' if 'J-884' in a else '#2b211c','PM','end')
    s+='</g>'+strap(372,70,'#c9d6bf','$50',8)+strap(388,160,'#d8d0e8','$100',-6)
    s+='<g transform="rotate(10 470 250)">'+r(400,226,140,48,'none','stroke="#c8202a" stroke-width="4"')+t(470,258,'BALANCED?',24,'#c8202a','BS')+'</g>'
    return s+'</svg>'

P=[f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>THE RED CASE FILE · WEEKLY CASE FILE {CN}</div><div style="font:700 96px/.92 BS;margin:26px 0 24px">THE UNBALANCED<br><span style="color:#c8202a">LEDGER</span></div><div style="font:italic 21px Lora;margin-bottom:28px">The books balance, but the missing cash<br>tells a different story.</div>{cov()}<div class=box style="margin-top:26px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in [("4 SUSPECTS","ONE BRANCH"),("5 CASE FILES","A TO E"),("4 NOTE TYPES","COUNT THEM"),("1 KILLER","PROVE IT")])}</div><p style="margin:30px auto 0;width:580px;font-size:16px">A ledger that balances. A withdrawal that explains the gap.<br>Count every note, read the logs, test every story. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>']

crew=[('Dominic Farrow','Vault custodian','#e8c0a0','#3a2a1c','short','Keeps the cash cage and loads the ATM. Anika had refused to sign off his overtime claims.'),
('Esme Calloway','Senior teller','#c98e66','#1a120c','bun','Works window 2. Anika gave her a written warning this month over a drawer variance.'),
('Victor Strand','Branch manager','#f0cba8','#8a8a8a','beard','Anika had asked the board’s audit committee to review his expense claims.'),
('Rhea Tanaka','Loans officer','#f2d2b6','#2a1a10','long','Anika had blocked her transfer to the treasury team, twice.')]
cards=''.join(f'<div style="display:flex;gap:12px;border:1px solid #dccbb8;background:#fbf6ee;padding:10px"><div style="flex:none">{bust(a,b,c)}</div><div><div style="font:700 23px/1 BS">{n}</div><div class=k style="font-size:10.5px;margin:4px 0">{d}</div><div style="font-size:13.5px;line-height:1.38;margin-top:5px">{w}</div></div></div>' for n,d,a,b,c,w in crew)
P.append(page(2,f'''<div class=k>Your assignment</div><h1>The reconciliation suite</h1>
<p>Grayhaven Community Credit Union’s Rivermill Annex closed to members at 5:00 p.m. on Friday, December 18, 2026. At 8:15 p.m. the night guard found supervisory treasurer <b>Anika Sloane</b> dead in the secure reconciliation suite. <b>On her screen, a journal entry posted that evening made the day’s books balance to the cent.</b></p>
<div class=n><b>What investigators know.</b> Anika was struck from behind (File D). That evening she had found the annex’s cash $48,600 short. Journal entry J-884 explains the gap as a member withdrawal, W-71. The killer is one of the four people below and acted alone.</div>
<h2>The four suspects</h2><div class=g2>{cards}</div>
<p style="margin-top:14px"><b>Your job:</b> work out whether W-71 could ever have happened, which notes are really missing and when and how they were taken from reserve, who was in the suite with Anika, and who killed her, and why. Everything you need is in this file. A pencil helps.</p>'''))

walk=[('Cash cage','1 min'),('ATM service room','2 min'),('Teller line','2 min'),('Loan office','3 min'),('Main door','3 min')]
P.append(page(3,f'''<div class=k>File A // The annex</div><h2 style="margin:6px 0 6px">Behind the counter</h2>
{plan()}
<div style="display:flex;gap:20px;margin-top:12px"><div style="flex:1;font-size:14px">
<p><b>The reconciliation suite door.</b> A staff badge opens it from outside, and the log records whose. A visitor can instead press the buzzer, and someone inside releases the door: the log records “buzzer, released from inside”. Leaving needs no badge: the log records “opened from inside”.</p>
<p><b>The cash cage</b> holds four reserve drawers. Each is a time-delay drawer: it opens to one badge and logs whose.</p>
<p><b>The main door</b> is the only staff entrance and exit at all hours, and every staff pass through it is badged. After 5:00 p.m. it is the only way into or out of the annex.</p></div>
<div style="flex:0 0 210px"><div class=k style="font-size:11px;margin-bottom:2px">Walk to the suite</div>{tab(['From','Time'],walk,[None,'62px'])}<p style="font-size:12.5px;line-height:1.4">Fastest tested times. Same in both directions.</p></div></div>
<p style="font-size:13.5px"><b>Master clock.</b> Door logs, cage drawers, cameras, the ATM journal and the banking system all keep time from one clock.</p>'''))

led=[('Expected closing cash (banking system, all day’s transactions)','$238,200'),('Counted at 6:00 p.m. by A. Sloane','$189,600'),('Difference','<b>$48,600 short</b>'),('J-884, posted 7:31 p.m.: “W-71, member cash withdrawal, not keyed at the time”','−$48,600'),('Expected after J-884','$189,600 · <b>balanced</b>')]
P.append(page(4,f'''<div class=k>File B // The books</div><h2 style="margin:6px 0 6px">The entry that made it balance</h2>
<div class=k style="font-size:11px;margin-bottom:2px">Annex cash, Friday Dec 18</div>{tab(['Line','Amount'],led,[None,'170px'])}
<div style="display:flex;gap:18px;margin-top:8px">{doc('JOURNAL ENTRY J-884 · POSTED 7:31 P.M.','Posted from the suite terminal, in Anika Sloane’s session (left logged in; the system does not record who is at the keyboard).<br>“Cash withdrawal W-71, member 20417, $48,600, paid by hand at window 2 at 4:52 p.m. and not keyed. Voucher attached.”')}
<div style="flex:0 0 300px;border:1px solid #9a8a70;background:#f6f0dc;padding:10px 14px;font:13px/1.55 SE;transform:rotate(1deg)"><b>CASH WITHDRAWAL VOUCHER · W-71</b><br>Member no. 20417<br>Amount: <b>$48,600.00</b><br>Paid at: window 2 · 4:52 p.m.<br>Notes paid: <b>486 × $100</b><br>Teller: <span style="font:700 18px CV">E.C.</span> &nbsp; Member: <span style="font:700 18px CV">R. Holm</span><br><span style="font-size:11.5px">Found on Anika’s desk, beside the keyboard.</span></div></div>
<div class=n style="margin-top:12px"><b>Note.</b> The banking system shows no transaction of any kind at window 2 between 4:45 and 5:00 p.m. J-884 says W-71 was paid by hand and never keyed, which is why it does not appear there.</div>'''))

den=[('$100','620','85','140','565'),('$50','1,412','0','20','420'),('$20','12,500','1,240','9,350','4,390'),('$10','2,400','310','280','2,430')]
cage=[('11:40 a.m.','R-3 · $50','E. Calloway','20 × $50 to a member (in the paid-out column)'),('2:00 p.m.','R-3 · $50','A. Sloane','Midday reserve count, witnessed by V. Strand. Resealed.'),('3:20 p.m.','R-1 · $100','V. Strand','Spot check. Nothing out.'),('3:50 p.m.','R-2 · $20','R. Tanaka','50 × $20 to a member (in the paid-out column)'),('4:12 p.m.','R-3 · $50','D. Farrow','No reason entered'),('4:35 p.m.','R-2 · $20','D. Farrow','8,000 × $20 to load the ATM (in the paid-out column)'),('5:00 p.m.','R-1 to R-4','A. Sloane','Closing transfer, witnessed by E. Calloway: all four drawers emptied into a sealed trolley, secured in the cash cage. A. Sloane took it into the suite at 5:58. Seal intact at 6:00.')]
P.append(page(5,f'''<div class=k>File C // The cash</div><h2 style="margin:6px 0 6px">Note by note</h2>
<div class=k style="font-size:11px;margin-bottom:2px">Annex cash by note, Friday Dec 18 · number of notes</div>{tab(['Note','Opening count 8:30 a.m.','Paid in','Paid out','Counted 6:00 p.m.'],den,['70px',None,None,None,None])}
<p style="font-size:13px">“Paid in” and “Paid out” are every note movement in the banking system for the day, including the ATM load, which counts as paid out once it leaves the cage. W-71 is not among them. Opening and closing counts are of every note held by the annex, made by Anika Sloane with a counting machine; cash taken for the ATM and the ATM’s own cassettes are not part of them.</p>
<div style="display:flex;gap:18px;margin-top:8px">{doc('CASH RULES · RIVERMILL ANNEX','All $50 notes are kept in reserve drawer R-3. Tellers hold no $50s: any taken in go to R-3 at once, any paid out come from R-3. The ATM holds only $20s. The only $50 movement of the day in the banking system was at 11:40 a.m.')}{doc('MIDDAY RESERVE COUNT · 2:00 P.M.','R-3 counted by A. Sloane and V. Strand: <b>1,392 × $50</b>. Correct. Drawer resealed.')}</div>
<div class=k style="font-size:11px;margin:12px 0 2px">Cash cage drawer log, Friday Dec 18 · every opening from the 8:30 count to the 5:00 closing transfer</div>{tab(['Time','Drawer','Badge','Entry'],cage,['90px','100px','110px',None])}'''))

door=[('5:58 p.m.','Badge: A. Sloane.'),('6:59 p.m.','Buzzer, released from inside.'),('7:31 p.m.','J-884 posted at the suite terminal.'),('7:36 p.m.','Opened from inside.'),('8:15 p.m.','Badge: night guard.')]
atm=[('6:44','Service mode on'),('6:46','Safe opened'),('6:47 to 6:55','Cassettes 1 to 4 swapped'),('6:56','Safe closed'),('7:39','Test dispense'),('7:40','Service mode off')]
mv=[('Dominic','ATM service room, alone. No camera. ATM journal opposite. Every action at the ATM, test dispenses included, is logged.'),
('Esme','Main door: badged out 5:20 p.m.; car-park camera shows her drive away 5:22. No return.'),
('Victor','Main door: badged out 4:30 p.m. for a regional meeting. Badged back in 8:40 p.m., called by the guard.'),
('Rhea','Loan-office camera: at her desk on video calls with members, in view without a break, 6:30 to 7:50 p.m.')]
P.append(page(6,f'''<div class=k>File D // The closing window</div><h2 style="margin:6px 0 6px">Friday evening</h2>
<div style="display:flex;gap:18px"><div style="flex:1"><div class=k style="font-size:11px;margin-bottom:2px">Suite door log · Dec 18</div>{tab(['Time','Record'],door,['86px',None])}</div>
<div style="flex:0 0 250px"><div class=k style="font-size:11px;margin-bottom:2px">ATM journal · Dec 18 p.m.</div>{tab(['Time','Event'],atm,['92px',None])}<p style="font-size:12px;line-height:1.35">No other event between 6:56 and 7:39.</p></div></div>
<div style="display:flex;gap:18px;margin-top:4px">{doc('SCENE REPORT','Anika in her chair, slumped over the desk. A brass cash-scale weight on the floor behind her. Denomination sheets and the cage log spread on the desk. Nobody else in the suite.')}{doc('MEDICAL EXAMINER','A single blow to the back of the head with a heavy object, from behind. Death between <b>7:00 and 7:25 p.m.</b>')}</div>
<div class=k style="font-size:11px;margin:12px 0 2px">Where everyone was, Friday Dec 18, 6:45 to 7:45 p.m.</div>{tab(['Person','Record'],mv,['90px',None])}'''))

st=[(0,"I was in the ATM room from quarter to seven until twenty to eight, loading the machine and testing it the whole time. The only drawer I opened all afternoon was the twenties, for the ATM."),
(1,"I never paid out W-71. I’ve never handed anyone forty-eight thousand dollars in my life, and I was gone by twenty past five."),
(2,"I opened the hundreds at twenty past three for a spot check and left at half four for the regional meeting."),
(3,"I was on calls with members until ten to eight. I didn’t leave my desk.")]
P.append(page(7,f'''<div class=k>File E // Behind the books</div><h2 style="margin:6px 0 6px">Papers from the case</h2>
<div style="display:flex;gap:18px">{doc('E-MAIL · A. SLOANE TO ALL CASH STAFF · DEC 18, 6:05 P.M.','“Cash is $48,600 short and no transaction matches. I am staying tonight to go through the note counts and the cage log, and I will report to the board on Monday.”')}{doc('WRITTEN WARNING · E. CALLOWAY · DEC 2','“Window 2 drawer $180 short on Nov 27. A second variance will lead to a final warning.” A. Sloane.')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('MEMO · A. SLOANE TO AUDIT COMMITTEE · DEC 10','“I ask the committee to review V. Strand’s expense claims for October and November.”')}{doc('NOTE · A. SLOANE TO R. TANAKA · DEC 7','“I can’t support your move to treasury this year. Let’s talk again in the spring.”')}</div>
<div style="display:flex;gap:18px;margin-top:10px">{doc('LETTER FOUND IN LOCKER 6 · D. FARROW','OSTBERG PRIVATE LENDING · FINAL DEMAND<br>“Mr. Farrow, your personal loan of $47,900, outstanding since September 14, remains unpaid. The full balance is due by Monday, December 21. We will not extend again.”')}{doc('ANNUAL STAFF DECLARATION · D. FARROW · NOV 2','“Do you have personal debts over $10,000?” Answer: <b>No.</b><br><i>Staff must declare large debts. A false declaration is grounds for dismissal.</i>')}</div>
<h2 style="margin:14px 0 6px">Four statements</h2>
{"".join(f'<div style="display:flex;gap:14px;margin-bottom:8px"><div style="flex:none;border:1px solid #cdbb9f;height:80px;width:70px;overflow:hidden">{bust(*crew[i][2:5]).replace(chr(119)+"idth=\"92\" height=\"104\"","width=\"70\" height=\"80\"")}</div><div><div style="font:700 21px/1.1 BS;color:#7A161E">{crew[i][0]}</div><div style="font-size:14.5px;line-height:1.45">“{q}”</div></div></div>' for i,q in st)}'''))

names=['D. Farrow','E. Calloway','V. Strand','R. Tanaka']
grid='<table><tr><th>Suspect</th><th style="width:20%">Free between 6:59 and 7:36?</th><th style="width:20%">Master-clock record?</th><th style="width:20%">Could reach the missing notes?</th><th style="width:20%">Motive?</th></tr>'+''.join(f'<tr><td style="height:31px;white-space:nowrap"><b>{n}</b></td><td></td><td></td><td></td><td></td></tr>' for n in names)+'</table>'
qs=[('Who killed Anika Sloane?',1),('Could W-71 have been paid as the voucher says? Show the note count.',2),('Which notes are really missing, and when and how were they taken from reserve?',2),('How do the closing-window records show who was in the suite with Anika?',2),('Why did the killer want Anika dead?',2)]
HT='<b>1.</b> If 486 $100 notes left at 4:52, how many $100s should have been counted at 6:00?<br><b>2.</b> Work out the expected 6:00 count for every note. Which one is short? Where is it kept?<br><b>3.</b> Someone was let in at 6:59 and left at 7:36. Check every suspect’s record for that window.'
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
P.append(f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>While you wait for the solution</div><div style="font:700 70px/.95 BS;margin:24px 0 24px">SOMEBODY KEPT<br><span style="color:#c8202a">A FALSE LOG</span></div><p style="font-size:18px;margin-bottom:28px">Your sealed solution arrives in three days.</p>
<div style="background:#2b070a;color:#f3ead9;padding:32px 40px 34px"><div class=k style="color:#d9b45a">Next week · Weekly Case File 016</div><div style="font:700 54px/1 BS;margin:12px 0 14px">THE LANTERN CROSSING</div><div style="font:italic 20px/1.5 Lora">The crossing log shows three trips.<br>The ferry machinery recorded only two.</div></div>
<p style="font-size:17px;margin:28px 0 0">Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response.</p><p style="font:italic 20px Lora;margin-top:14px">Julie</p></div></div>''')

def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:4px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;word-spacing:3px;margin-bottom:3px">{h}</div>{b}</div></div>'
S=[page(1,f'''<div class=k>WCF-{CN} // Sealed solution</div><h1 style="margin-bottom:0">The Unbalanced Ledger</h1><p class=i>Open only after you’ve named your killer.</p><div style="background:#7A161E;color:#fff;font:700 34px BS;padding:9px 20px;margin:8px 0 12px">THE KILLER IS DOMINIC FARROW</div>
<p>Dominic owed a private lender $47,900, due Monday, and had hidden the debt from his employer. At 4:12 p.m. he took $48,600 in $50 notes from reserve drawer R-3. When Anika’s 6:05 e-mail said she would go through the note counts and the cage log that night, he left the ATM room, killed her in the suite and posted J-884 with a forged voucher for a withdrawal that never happened.</p><h2>How you could prove it</h2>
{stp(1,'W-71 could not have been paid.','<p>Without W-71, the $100s should end at 620 + 85 − 140 = 565, and 565 were counted. If 486 hundreds had left at 4:52, only 79 could have been in the annex at 6:00. Every $100 note is there, so W-71 never happened.</p>')}
{stp(2,'The missing cash is 972 fifties.','<p>Expected $50s: 1,412 + 0 − 20 = 1,392. Counted: 420. Short 972 × $50 = $48,600, the whole gap. The $20s (4,390) and $10s (2,430) match exactly.</p>')}
{stp(3,'Only one drawer opening fits.','<p>All $50s are kept in R-3. The 2:00 count found all 1,392 there, so they left later. Between the 2:00 count and the sealed 5:00 transfer, R-3 was opened only once: by Dominic, alone, at 4:12, with no reason entered. His statement that he opened only the twenties is false.</p>')}
{stp(4,'He is the one whose records go quiet.','<p>Anika let a visitor in at 6:59 and the visitor left at 7:36. J-884 was posted at 7:31, after Anika was dead (7:00 to 7:25), so the visitor posted it. The ATM journal shows Dominic’s work done by 6:56 and nothing more until 7:39, though every test is logged, and the suite is 2 minutes away. Esme and Victor had badged out hours earlier; Rhea is on camera from 6:30 to 7:50.</p>')}
{stp(5,'The motive is in locker 6.','<p>Ostberg’s demand for the $47,900 he had owed since September, and his November declaration of no debts over $10,000.</p>')}''','SEALED SOLUTION'),
page(2,f'''<h2 style="margin-top:0">If you accused someone else</h2>
<p><b>Esme</b> is the teller named on the voucher, and she had a written warning. But the $100s prove W-71 never happened, so there was nothing for her to pay out, and she badged out at 5:20, drove away at 5:22 and never came back. Her only R-3 opening was at 11:40, before the 2:00 count found every fifty present.</p>
<p><b>Victor</b> opened the $100 drawer at 3:20, which looks bad if you believe the voucher. But the $100s are all there, and he badged out at 4:30 and only came back at 8:40, after the guard called him.</p>
<p><b>Rhea</b> lost her transfer, but she is on the loan-office camera without a break from 6:30 to 7:50. Her only drawer opening was the $20s at 3:50, and the $20s balance.</p>
<h2>The investigators’ reconstruction</h2>{tab(['When','What happened'],[('Sep 14 to Nov 2','Dominic borrows $47,900 from Ostberg Private Lending, then declares he has no large debts.'),('Dec 18, 2:00 p.m.','The midday count finds all 1,392 fifties in R-3.'),('4:12 p.m.','Dominic opens R-3 alone and takes 972 fifties: $48,600.'),('6:00 to 6:05 p.m.','Anika counts the cash, finds it $48,600 short and e-mails all cash staff.'),('6:44 to 6:56 p.m.','Dominic swaps the ATM cassettes.'),('6:59 p.m.','He buzzes at the suite and Anika lets him in.'),('7:00 to 7:25 p.m.','He strikes her from behind.'),('By 7:31 p.m.','He writes the W-71 voucher in $100s and posts J-884 in her open session.'),('7:36 p.m.','He leaves the suite. 7:39: test dispense at the ATM.'),('8:15 p.m.','The night guard finds Anika.')],['130px',None])}
<p style="margin-top:8px;font-size:14px"><b>Did you catch the killer?</b> Reply to your Red Case File email and tell me who you suspected first, and which clue changed your mind. I read every response. <i>Julie</i></p><p class=c style="margin-top:4px;font:700 13px PM;letter-spacing:3px;color:#7A161E">CASE STATUS: CLOSED</p>''','SEALED SOLUTION')]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,L,ti in ((OUT+'case_'+VER,P,'The Unbalanced Ledger: Case File 015'),(OUT+'solution_'+VER,S,'The Unbalanced Ledger: Sealed Solution')):
        g.set_viewport_size({'width':816,'height':1056});g.set_content(f'<!doctype html><html lang=en><title>{ti}</title><meta charset=utf-8><style>{CSS}</style>'+''.join(L));g.wait_for_timeout(700)
        print(n,g.evaluate('''()=>[...document.querySelectorAll('.p:not(.cv)')].map((p,i)=>{const t=p.getBoundingClientRect().top;let m=0;p.querySelectorAll(':scope>*:not(.ft)').forEach(e=>m=Math.max(m,e.getBoundingClientRect().bottom-t));return Math.round(m)})'''))
        g.pdf(path=n+'.pdf',width='8.5in',height='11in',print_background=True,tagged=True)
