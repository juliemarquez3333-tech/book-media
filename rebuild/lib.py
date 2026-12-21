import base64,io,qrcode,glob
from playwright.sync_api import sync_playwright
def ff(n,f,w=400):
    d=base64.b64encode(open(f'node_modules/@fontsource/{f}-latin-{w}-normal.woff2','rb').read()).decode()
    return f'@font-face{{font-family:"{n}";font-weight:{w};src:url(data:font/woff2;base64,{d})}}'
F=ff('BS','big-shoulders/files/big-shoulders',700)+ff('PM','ibm-plex-mono/files/ibm-plex-mono',700)+ff('PM','ibm-plex-mono/files/ibm-plex-mono',400)+ff('CV','caveat/files/caveat',700)+ff('SE','special-elite/files/special-elite')
CSS=F+'''@page{size:8.5in 11in;margin:0}*{box-sizing:border-box;margin:0;padding:0}body{font:15px/1.5 Lora;color:#2b211c;-webkit-print-color-adjust:exact}
.p{width:816px;height:1056px;position:relative;overflow:hidden;page-break-after:always;padding:78px 66px 60px}.p:last-child{page-break-after:auto}
.hd,.ft{position:absolute;left:0;right:0;text-align:center;font:700 10.5px PM;letter-spacing:2.5px;color:#7A161E}.hd{top:34px}.ft{bottom:28px}
.k{font:700 13px PM;letter-spacing:2.5px;color:#7A161E;text-transform:uppercase}h1{font:700 48px/1 BS;text-transform:uppercase;margin:4px 0 8px}h2{font:700 28px/1.1 BS;text-transform:uppercase;color:#7A161E;margin:20px 0 8px}
.i{font-style:italic;color:#6b5c52;font-size:14px}p{margin:0 0 9px}
table{width:100%;border-collapse:collapse;font-size:14px;margin:6px 0 10px}th{background:#7A161E;color:#fff;font:700 11px PM;letter-spacing:1px;text-align:left;padding:7px 9px;text-transform:uppercase}td{border:1px solid #dccbb8;padding:7px 9px;vertical-align:top}tr:nth-child(odd) td{background:#fbf6ee}
.n{background:#f5ecdf;border-left:5px solid #7A161E;padding:10px 14px;font-size:14px;margin:10px 0}
.cv{background:#fcf7ee;height:1056px;padding:0}.fr{position:absolute;inset:28px;border:4px solid #7A161E}.c{text-align:center}
.box{display:flex;gap:10px;justify-content:center}.box div{border:2px solid #7A161E;width:152px;padding:8px 0;text-align:center;font:700 21px/1.2 BS}.box small{display:block;font:700 10px PM;letter-spacing:1.5px;color:#7A161E}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:14px}.btn{display:inline-block;background:#c8202a;color:#fff;font:700 25px BS;letter-spacing:1px;padding:13px 40px;text-decoration:none}svg{display:block}a{color:#7A161E}
.ln{border-bottom:1.5px solid #8d7b6c;height:27px}'''
def page(n,b,doc='CASE FILE'): return f'<div class=p><div class=hd>THE RED CASE FILE | WCF-001 | {doc}</div>{b}<div class=ft>FOLLOW THE EVIDENCE. FIND THE KILLER. PROVE THE CASE. | {n}</div></div>'
def t(x,y,s,z,f='#2b211c',fam='PM',a='middle',e='font-weight="700"'): return f'<text x="{x}" y="{y}" font-size="{z}" fill="{f}" font-family="{fam}" text-anchor="{a}" {e}>{s}</text>'
def r(x,y,w,h,f,e=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {e}/>'
def spoon(x,y,rot,c,s=1): return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="21" ry="14" fill="#cdd4d9" stroke="#5f6b73" stroke-width="2.5"/><ellipse cx="-4" cy="-3" rx="10" ry="6" fill="#e9eef1"/><rect x="20" y="-4" width="92" height="8" rx="4" fill="#cdd4d9" stroke="#5f6b73" stroke-width="2"/><rect x="72" y="-6.5" width="30" height="13" rx="3" fill="{c}" stroke="#222" stroke-width="1.2"/></g>'
INJ='<g transform="rotate(-8 92 62)"><rect x="52" y="54" width="80" height="17" rx="8" fill="#f5a623" stroke="#222" stroke-width="2"/><rect x="66" y="54" width="36" height="17" fill="#fff" stroke="#222" stroke-width="1.5"/><rect x="124" y="57" width="15" height="11" rx="4" fill="#2a5aa8" stroke="#222" stroke-width="1.5"/></g>'
def frame(k,tm):
    s=f'<svg width="684" height="246" viewBox="0 0 684 246" style="border:7px solid #fff;outline:1px solid #b9a894;box-shadow:0 3px 8px #0003;margin-bottom:11px">'
    s+=r(0,0,684,150,'#e6e1d6')+''.join(r(i*57,0,1.5,150,'#cfc8b9') for i in range(13))+''.join(r(0,j*37,684,1.5,'#cfc8b9') for j in range(5))
    s+=r(0,150,684,78,'#b8bfc3')+r(0,150,684,4,'#8e979c')+r(0,222,684,24,'#79838a')
    s+=r(28,18,130,84,'#fff','stroke="#7A161E" stroke-width="4" rx="5"')+r(36,38,114,56,'#eef6f8','stroke="#9db4bb" stroke-width="1.5"')+t(93,33,'MEDICATION: S. VALE',9,'#7A161E')
    s+='<path d="M60 80 v8 M124 78 v10" stroke="#777" stroke-width="3"/>'
    if k<3: s+=INJ
    s+='<path d="M44 90 L74 42 M128 90 L146 60" stroke="#fff" stroke-width="3" opacity=".8"/>'
    s+=(spoon(38,196,26,'#c8202a',.85) if k==1 else spoon(38,180,0,'#c8202a',.85))+spoon(162,180,0,'#2a5aa8',.85)+spoon(286,180,0,'#2f8f4e',.85)+t(112 if k>1 else 130,214 if k>1 else 210,'RED',10)+t(236,214,'BLUE',10)+t(360,214,'GREEN',10)
    for i,(x,y,a) in enumerate([(428,164,0),(430,162,0),(432,160,0)] if k!=2 else [(402,168,-17),(424,160,6),(444,166,26)]):
        s+=f'<g transform="rotate({a} {x+20} {y+25})">{r(x,y,40,50,"#fffdf6","stroke=\'#555\' stroke-width=\'1.5\'")}{"".join(r(x+6,y+10+q*9,28,2,"#999") for q in range(4))}</g>'
    for i,l in enumerate('ABCD'):
        x=525+i*43
        s+=f'<ellipse cx="{x}" cy="190" rx="19" ry="11" fill="#fff" stroke="#777" stroke-width="1.5"/>'+r(x-9,177,18,12,['#d9c27a','#a3344c','#4a2a1c','#e8953a'][i],'rx="3"')+t(x,217,l,13)
        if (k>=2 and i<2) or k==3:
            for o in (-7,0,7): s+=['<path d="M%d 179 q4 -18 7 -17 q4 2 -2 17z" fill="#f2e3a8" stroke="#6b5520"/>','<path d="M%d 179 l4 -19 l4 19z" fill="#c94f66" stroke="#511"/>','<path d="M%d 179 q0 -24 9 -24 q-5 11 -3 24z" fill="#23120b" stroke="#000"/>','<path d="M%d 179 l1 -17 l7 3 l-2 14z" fill="#c96a12" stroke="#511"/>'][i]%(x-3+o)
    s+=r(546,10,128,24,'#111')+t(610,27,f'CAM 2  {tm}',13,'#ffd75e')+t(350,27,'FIXED CAMERA OVER THE PASS, WEST END',11,'#6b5c52')
    return s+'</svg>'
def bust(sk,hair,h,coat='#fff'):
    b=f'<svg width="92" height="104" viewBox="0 0 92 104">{r(0,0,92,104,"#e9dcc6")}'
    back={'long':f'<path d="M22 40 q-2 -30 24 -30 q26 0 24 30 l4 42 h-56z" fill="{hair}"/>','bun':f'<circle cx="46" cy="12" r="11" fill="{hair}"/><path d="M24 44 q-2 -30 22 -30 q24 0 22 30z" fill="{hair}"/>','short':'','beard':''}[h]
    b+=back+f'<path d="M8 104 q2 -32 38 -32 q36 0 38 32z" fill="{coat}" stroke="#8a7a6a" stroke-width="1.5"/><path d="M46 74 v30 M38 84 h.1 M38 95 h.1" stroke="#8a7a6a" stroke-width="3" stroke-linecap="round"/>{r(38,58,16,18,sk)}<ellipse cx="46" cy="44" rx="17" ry="21" fill="{sk}"/>'
    b+={'long':f'<path d="M28 42 q0 -24 22 -23 q15 2 14 22 q-8 -12 -20 -12 q-10 2 -16 13z" fill="{hair}"/>','bun':f'<path d="M28 40 q2 -22 18 -21 q18 0 18 21 q-8 -10 -18 -10 t-18 10z" fill="{hair}"/>','short':f'<path d="M27 40 q-2 -26 20 -25 q20 0 18 25 l-5 -10 h-26z" fill="{hair}"/>','beard':f'<path d="M28 34 q2 -18 18 -18 q17 0 18 18 q-18 -8 -36 0z" fill="{hair}"/><path d="M29 46 q0 22 17 22 t17 -22 q-5 8 -17 8 t-17 -8z" fill="{hair}"/>'}[h]
    return b+'<circle cx="39" cy="43" r="2" fill="#221"/><circle cx="53" cy="43" r="2" fill="#221"/><path d="M40 55 q6 2 12 0" stroke="#733" stroke-width="2" fill="none"/></svg>'
def qr():
    q=qrcode.QRCode(border=2);q.add_data('https://redcasefile.com/weekly');q.make();b=io.BytesIO();q.make_image().save(b);return base64.b64encode(b.getvalue()).decode()
def cover(sub,items,stamp,doc):
    sp=f'<svg width="560" height="300" viewBox="0 0 560 300" style="margin:0 auto"><g transform="rotate(-4 280 150)">{r(26,34,508,232,"#d8c7a8")}{r(20,28,508,232,"#f2e7d2","stroke=\'#d2bd98\'")}{r(20,28,508,40,"#e6d2ad")}{t(38,54,"EVIDENCE · ITEM 01 · RED-BANDED SPOON",14,"#4b2e16","PM","start")}{spoon(105,165,-11,"#c8202a",2.35)}{t(38,244,"Lab results in File C.",13,"#5d4a3a","PM","start","")}<g transform="rotate(6 440 205)">{r(370,172,140,62,"none","stroke=\'#c8202a\' stroke-width=\'5\'")}{t(440,213,stamp,29,"#c8202a","BS")}</g></g></svg>'
    return f'<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:56px;left:0;right:0"><div class=k>{doc}</div><div style="font:700 96px/.92 BS;margin:26px 0 26px">THE LAST<br><span style="color:#c8202a">COURSE</span></div><div style="font:italic 21px Lora;margin-bottom:34px">{sub}</div>{sp}<div class=box style="margin-top:30px">{"".join(f"<div>{a}<small>{b}</small></div>" for a,b in items)}</div><p style="margin:38px auto 0;width:560px;font-size:16px">Four people had a turn at that table. One of them used it to kill.<br>Look at the photographs. Check the numbers. Then make your accusation.</p></div><div class=ft style="bottom:56px">CASE STATUS: OPEN · REDCASEFILE.COM</div></div>'
def nxt(top,head,lead): return f'''<div class="p cv"><div class=fr></div><div class=c style="position:absolute;top:70px;left:90px;right:90px"><div class=k>{top}</div><div style="font:700 74px/.95 BS;margin:24px 0 26px">{head}</div><p style="font-size:18px;margin-bottom:30px">{lead}</p>
<div style="background:#2b070a;color:#f3ead9;padding:34px 40px 36px"><div class=k style="color:#d9b45a">Weekly Case File 002</div><div style="font:700 60px/1 BS;margin:12px 0 14px">THE NIGHT BLOOM</div><div style="font:italic 20px/1.5 Lora">A flower that blooms once a decade.<br>A curator who never saw it close.</div></div>
<div style="font-size:17px;line-height:1.65;margin:22px auto 16px;width:440px;text-align:left"><b style="color:#c8202a">&#10003;</b> A brand-new mystery by email every week<br><b style="color:#c8202a">&#10003;</b> About 10 to 20 minutes of detective work<br><b style="color:#c8202a">&#10003;</b> A separate sealed solution with every case</div>
<div class=box style="margin-bottom:24px"><div style="width:210px;font-size:30px">$9<small>A MONTH · CANCEL ANYTIME</small></div><div style="width:210px;font-size:30px">$89<small>A YEAR · SAVE $19</small></div></div>
<a class=btn href="https://redcasefile.com/weekly">GET A NEW CASE EVERY WEEK</a><div style="display:flex;gap:18px;justify-content:center;align-items:center;margin-top:24px"><img src="data:image/png;base64,{qr()}" width=104><div style="text-align:left;font:700 14px/1.6 PM;color:#7A161E">Solving on paper?<br>Scan, or go to<br>redcasefile.com/weekly</div></div></div></div>'''
P.append(nxt('While you wait for the solution','SIMONE\'S CASE<br><span style="color:#c8202a">WON\'T BE THE LAST</span>','Somebody new is already lying.'))
# solution
def mini(k,tm): return frame(k,tm).replace('width="684" height="246"','width="290" height="104"').replace('border:7px','border:4px')
def stp(n,h,b): return f'<div style="display:flex;gap:16px;margin-bottom:3px"><div style="flex:none;width:44px;height:44px;border-radius:50%;background:#7A161E;color:#fff;font:700 26px/44px BS;text-align:center">{n}</div><div><div style="font:700 23px/1.15 BS;margin-bottom:3px">{h}</div>{b}</div></div>'
