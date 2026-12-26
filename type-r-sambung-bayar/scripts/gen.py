"""Builds index.html from edl.json, transcript.json, style.css and anim.js. usage: gen.py [out.html]
All times are seconds in the RAW footage; o() turns them into seconds on the edited timeline, and @12.34 in anim.js does the same."""
import json,re,sys,pathlib
H=pathlib.Path(__file__).resolve().parent; P=str(H.parent)+'/'
sys.path.insert(0,str(H.parent.parent/'tools'))
from cartoon_kit import *
E=json.load(open(P+'edl.json'))['segments']
t=0
for s in E: s['o']=t; t+=s['out']-s['in']
VO=t; END=round(t+3.2,3)
def o(x):
    for s in E:
        if s['in']-1e-6<=x<=s['out']+1e-6: return round(s['o']+x-s['in'],3)
    raise SystemExit(f'src {x} was cut')
vids=[]
for i,s in enumerate(E):
    a=s['o']+(s.get('vin',s['in'])-s['in']); 
    b=E[i+1]['o']+(E[i+1].get('vin',E[i+1]['in'])-E[i+1]['in']) if i+1<len(E) else o(83.2)
    vids.append(f'<video id="v-{s["id"]}" class="clip" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-media-start="{round(s.get("vin",s["in"])-s.get("slip",0),3)}" data-track-index="0" src="assets/source.mp4" muted playsinline preload="auto"></video>')
HIT=dict(pop=.11,click=.05,ping=.32,error=.6,sparkle=.02,chime=.41,notification=.08,whoosh=.13,typing=.45)
HIT.update({'boom':.02,'glitch-1':.0,'impact-bass-1':.05,'impact-bass-2':.02,'whoosh-short':.13,'key-press':.07})
DUR=dict(pop=.6,click=.3,ping=1.0,error=.95,sparkle=1.7,chime=2.0,notification=1.6,whoosh=.44,typing=1.05)
DUR.update({'boom':2.3,'glitch-1':.6,'impact-bass-1':1.9,'impact-bass-2':2.3,'whoosh-short':.44,'key-press':.34})
sfx=[]
def fx(name,at,vol,dur=None,src=True):
    a=o(at) if src else at
    sfx.append((a+.03,name,HIT[name],dur or DUR[name],vol))
# hook
fx('whoosh-short',.98,.3); fx('riser',.0,.0) if 0 else None
fx('boom',2.02,1.0); fx('whoosh-short',2.92,.35)
fx('whoosh',3.96,.3)
for k,x in enumerate([4.08,4.24,4.4,4.56,4.72,4.88,5.04,5.2]): fx('pop',x,.36-.025*k)
fx('whoosh-short',9.75,.25)
for k,x in enumerate([10.4,10.75,11.1,11.45]): fx('whoosh-short',x,.2)
fx('impact-bass-1',12.23,.6)
fx('whoosh',12.6,.35); fx('pop',12.82,.4); fx('whoosh-short',14.74,.3); fx('error',15.3,1.7); fx('impact-bass-1',15.3,.4)
fx('whoosh',18.42,.3); fx('pop',18.56,.45); fx('impact-bass-1',20.55,.5); fx('pop',21.55,.4); fx('whoosh',22.7,.4); fx('chime',23.42,.6); fx('impact-bass-2',23.42,.35)
fx('whoosh',30.46,.35); fx('typing',30.95,.35,.5); fx('boom',32.2,.9); fx('glitch-1',33.31,.2)
fx('click',36.02,.8); fx('click',37.0,.8)
fx('whoosh',37.95,.45); fx('impact-bass-1',38.42,.6); fx('whoosh-short',38.2,.35); fx('sparkle',38.75,.22); fx('whoosh-short',39.5,.25)
fx('impact-bass-2',40.667,.85); fx('sparkle',40.75,.3)
fx('whoosh',43.62,.4); fx('boom',44.35,1.0); fx('glitch-1',44.36,.45); fx('impact-bass-1',44.8,.6)
fx('typing',45.95,.5,.75); fx('ping',46.7,.55)
fx('whoosh',47.36,.3); fx('typing',47.75,.5,.9); fx('ping',48.6,.5); fx('pop',49.4,.4)
fx('whoosh',50.48,.35); fx('whoosh-short',52.14,.35); fx('whoosh',54.21,.35); fx('pop',57.09,.4)
fx('sparkle',66.82,.35)
fx('impact-bass-1',71.14,.4); fx('whoosh',72.05,.35); fx('impact-bass-1',73.18,.6)
fx('whoosh',76.25,.35); fx('whoosh-short',76.75,.3); fx('sparkle',77.65,.35); fx('impact-bass-1',77.65,.4)
fx('click',78.6,.8); fx('click',79.97,.8); fx('click',80.99,.8)
fx('whoosh-short',82.11,.3); fx('whoosh',82.98,.45); fx('impact-bass-2',o(83.2)+.28,.6,src=False); fx('sparkle',o(83.2)+.85,.2,src=False); fx('notification',VO+1.2,.45,src=False)
for x in (17.45,29.09,34.77,45.45,49.18,78.17): fx('whoosh-short',x,.25)
sfx.append((o(40.667)-3.52,'riser',0,3.6,.22))
sfx.sort(); aud=[]; lanes=[0]*6
for i,(a,n,ms,d,v) in enumerate(sfx):
    l=next(k for k in range(6) if lanes[k]<=a); lanes[l]=a+d
    d=min(d,END-a)
    aud.append(f'<audio id="sfx-{i+1:02d}-{n}" data-start="{a:.3f}" data-duration="{d:.3f}" data-media-start="{ms}" data-volume="{v}" data-fade-out="0.08" data-track-index="{11+l}" src="assets/sfx/{n}.mp3"></audio>')
W=[(w['text'],w['start'],w['end']) for w in json.load(open(P+'transcript.json'))]; CAPS=[]
CENS={'bank':'B@NK','loan':'LO@N','accident':'ACCID3NT','sold':'S0LD','satu':'1','kedua':'KE-2','dua':'2','tujuh':'17,000'}
def cap(id,a,b,first,sizes,end=None):
    """burned-in captions are under the art here, so these words are set again, chunk by chunk, on the voice"""
    ws=[w for w in W if a<=w[1]<b and w[0] not in('belas','ribu')]; k=0
    for n,sz in enumerate(sizes):
        ch=ws[k:k+sz]; k+=sz; nx=ws[k][1] if k<len(ws) else b
        t0=(0 if id=='hook' else TR[id][0]+W_D) if n==0 else o(ch[0][1]); t1=o(nx) if k<len(ws) else o(end) if end else span(id)[1]
        i=len(CAPS)+1; sp=' '.join(f'<span data-t="{o(max(w[1],a)):.3f}">{CENS.get(w[0],w[0]).upper()}</span>' for w in ch)
        CAPS.append(f'<div id="cap-{i:02d}" class="clip cap" data-start="{t0:.3f}" data-duration="{t1-t0:.3f}" data-track-index="3" data-track-kind="captions" data-scene="{id}" style="z-index:{ZED[id]+1}"><p>{sp}</p></div>')
    assert k==len(ws),(a,b,k,len(ws),[w[0] for w in ws])
W_D=.34
# scene: (wipe-in starts, wipe-out starts) on the edited clock. Wipe-outs start once the footage below shows the next shot AND its next caption.
TR={'hook':(None,o(2.8)),'fleet':(o(3.95)-.15,None),'why1':(o(9.2)-.15,None),'why2':(o(12.56)-.15,o(17.385)),'flow':(o(18.4)-.15,o(29.02)),'paper':(o(30.45)-.15,o(34.7)),
 'title':(None,o(40.69)),'noacc':(o(43.5)-.28,o(45.38)),'odo':(o(47.34)-.15,o(49.11)),'stock':(o(70.92)-.15,None),'race':(o(76.233)-.15,o(78.11))}
NEXT={'fleet':'why1','why1':'why2','stock':'race'}; ZED={k:10+3*i for i,k in enumerate(TR)}
def span(id):
    i,u=TR[id]; return (0 if id=='hook' else o(37.8) if i is None else i),(u if u is not None else TR[NEXT[id]][0])+W_D+.03
def toon(id,a,b,bg,ray,body,**k): return sc(id,a,b,f'<div class="drift"><div class="stage" style="background:{bg}">{rays(ray) if ray else ""}<div class="dots"></div>{body}</div></div>',cls='toonsc',**k)
def sc(id,a,b,body,cls='',ab=False):
    if not ab: a,b=o(a),o(b)
    tk,z=2,''
    if id in TR: (a,b),tk,z=span(id),4+list(TR).index(id)%2,f' style="z-index:{ZED[id]}"'
    return f'<section id="{id}" class="clip {cls}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="{tk}" data-track-kind="graphics"{z}>{body}</section>'
CAR='<svg viewBox="0 0 120 50"><path d="M4 36 L6 25 Q8 21 16 20 L34 17 L50 7 Q53 5 60 5 L82 5 Q90 5 96 11 L104 18 Q114 19 115 25 L116 36 Q116 39 112 39 L104 39 A10 10 0 0 0 84 39 L38 39 A10 10 0 0 0 18 39 L8 39 Q4 39 4 36Z"/><path class="win" d="M42 17 L54 9 L68 9 L68 17Z M72 9 L82 9 Q87 9 91 13 L95 17 L72 17Z"/><circle cx="28" cy="40" r="7.5"/><circle cx="94" cy="40" r="7.5"/></svg>'
TICK='<svg class="ic" viewBox="0 0 40 40"><path class="draw" pathLength="100" d="M7 21 L16 31 L34 9"/></svg>'
X='<svg class="ic x" viewBox="0 0 40 40"><path class="draw" pathLength="100" d="M8 8 L32 32 M32 8 L8 32"/></svg>'
bills=''.join(f'<i class="bill" style="left:{(i*197)%1000+10}px;background:{["#ffd23f","#fff","#e4002b"][i%3]};width:{26+(i*7)%22}px;height:{14+(i*5)%12}px"></i>' for i in range(34))
reel=lambda n:''.join(f'<b>{i%10}</b>' for i in range(n))
S=[
toon('hook',0,2.84,'#ffc81f','#ffdb5c','<div class="ground" style="background:#f08c00"></div>'+person('ali','#e0a878','#1aa7e0','#2b3350','cap','#e4002b',held_r=KEY(282,548,1.15))+person('abu','#f0c39a','#17b26a','#3b2a20','side',held_l=CASH(118,548))+'<div class="big" id="hook-t"><span>SAMBUNG</span><span>BAYAR?</span></div>'+burst('boom-b',14,'#fff')+burst('boom-r',14,'#e4002b')+'<div id="boom-t">APA<br>PASAL?!</div><div id="hook-car"><u class="sh"></u><img src="assets/img/fl5-car.png" alt=""><div class="sheen"><b id="hk-sheen"></b></div><u class="lamp" id="hk-l1" style="left:470px;top:328px"></u><u class="lamp s" id="hk-l2" style="left:64px;top:282px"></u></div><div class="flash" id="boom-f"></div>'),
sc('tease',2.84,3.97,'<div class="slab" id="tease-c" style="left:120px;top:520px"><small>HARGA TYPE R FL5 NI?</small><strong>TUNGGU.</strong></div>'),
toon('fleet',3.95,5.967,'#1aa7e0','#38b8ec','<div class="ground" style="background:#5b6472;top:560px;height:1400px"></div>'+''.join(f'<div class="lot" style="left:{[-120,250,640][i%3]+(i//3)%2*60}px;top:{[520,800,1080,1360,1640][i//3]}px">{car(f"lot-{i}",["#e4002b","#ffc81f","#ffffff","#17b26a","#8e5bd6","#ff8a1f","#38b8ec"][i%7])}</div>' for i in range(15))),
toon('why1',9.2,12.56,'#2c4fc4','#3a5fd6','<div class="ground" style="background:#1c3690"></div><div class="num">1</div>'+person('own','#d89a6a','#ff8a1f','#2b3350','side')+''.join(paper(f"bill-{i}","ANSURAN","bill2") for i in range(6))+'<div class="stamp" id="why1-s">TERTUNGGAK</div>'),
toon('why2',12.56,17.13,'#ffe2a8','#ffecc4','<div class="ground" style="background:#e8a33d"></div><div class="num">2</div><div id="sign">LO@N</div>'+person('off','#f3c9a0','#ffffff','#2b3350','tudung','#1a8f86')+person('buy','#c98a5c','#e4002b','#2b3350','spike')+'<div id="desk"></div>'+paper('dok','DOKUMEN')+'<div id="dok-x">'+X+'</div>'),
toon('flow',18.4,24.09,'#ff9a2e','','<div id="half"></div><div class="ground" style="background:rgba(0,0,0,.18)"></div>'+person('jual','#e0a878','#8e5bd6','#2b3350','cap','#16110f')+'<div class="tag3" id="tag-s">SAMBUNG<br>BAYAR</div>'+bank('bnk')+burst('coin-b',12,'#fff')+BAG+'<div id="bnk-ok">'+TICK+'</div>'),
toon('paper',30.45,34.62,'#7fd3c4','#94ddd0','<div class="ground" style="background:#3f9e8d"></div><div id="storm"></div>'+person('p1','#e0a878','#ff8a1f','#2b3350','side')+person('p2','#f0c39a','#2c4fc4','#3b2a20','cap','#17b26a')+CLOUD('cl1')+CLOUD('cl2')+BOLT+'<div id="paper-c"><h4>SURAT PERJANJIAN</h4><u style="width:86%"></u><u style="width:94%"></u><u style="width:70%"></u><u style="width:90%"></u><svg viewBox="0 0 260 80"><path class="draw" pathLength="100" d="M8 58 C30 -10 48 10 40 52 S70 20 88 44 S110 60 124 34 S150 26 160 48 S210 40 250 22"/></svg></div><div class="stamp" id="paper-s">RISIKO<br>SENDIRI</div><div class="flash" id="bolt-f"></div>'),
sc('check',35.3,37.5,f'<div class="row" id="check-1"><span class="box">{TICK}</span>DOKUMEN CANTIK</div><div class="row" id="check-2" style="top:640px"><span class="box">{TICK}</span>DEPOSIT READY</div>'),
sc('title',37.8,40.68,'<div class="wipe" id="t-w1"></div><div class="wipe" id="t-w2"></div><div id="t-world"><div id="t-glow"></div><div id="t-streaks">'+''.join(f'<i style="top:{(i*263)%1900}px;height:{[3,10,5,22,4][i%5]}px;width:{500+(i*170)%700}px;opacity:{[.5,.18,.35,.12,.4][i%5]}"></i>' for i in range(16))+'</div><div id="t-floor"></div><div id="t-echo">FL5</div><div id="t-hc">HONDA CIVIC</div><div id="t-fl5"><span>F</span><span>L</span><span>5</span></div><div id="t-car"><div class="shadow"></div><img src="assets/img/fl5-car.png" alt=""><div class="sheen"><b id="t-sheen"></b></div><u class="lamp" id="t-l1" style="left:470px;top:328px"></u><u class="lamp s" id="t-l2" style="left:64px;top:282px"></u></div><div id="t-name"><span>TYPE R</span> <em>2023</em></div><div id="t-sub">TERMURAH DEKAT ABAD NI</div></div><div class="wipe" id="t-w3"></div>'),
sc('price',40.6,43.2,f'{bills}'),
toon('noacc',43.5,45.33,'#ff8a1f','#ff9f45','<div class="ground" style="background:#5b6472"></div>'+burst('cr-r',13,'#ffc81f')+'<div id="cr-a">'+car('cra','#1aa7e0')+'</div><div id="cr-b">'+car('crb','#17b26a')+'</div>'+burst('cr-y',11,'#fff')+''.join(f'<i class="bit" id="bit-{i}" style="background:{["#1aa7e0","#17b26a","#fff","#16110f"][i%4]}"></i>' for i in range(12))+'<svg id="ban" viewBox="0 0 500 500"><circle class="draw" pathLength="100" cx="250" cy="250" r="205"/><path class="draw" pathLength="100" d="M105 105 L395 395"/></svg><div class="stamp ok" id="noacc-s">BUKAN!</div><div class="flash" id="cr-f"></div>'),
sc('grade',45.8,46.96,'<div class="stat" id="grade-c"><small>GRED</small><strong><span class="reel"><span id="grade-a">'+reel(5)+'</span></span>.<span class="reel"><span id="grade-b">'+reel(16)+'</span></span></strong></div>'),
toon('odo',47.34,49.0,'radial-gradient(circle at 50% 46%, #7a0018, #1c0207 70%)','','<svg id="dial" viewBox="0 0 800 800"><circle cx="400" cy="400" r="380" fill="#0f0f13" stroke="#ff2440" stroke-width="10"/><circle cx="400" cy="400" r="352" fill="none" stroke="#33333b" stroke-width="4"/>'+''.join(f'<path d="M{400+math.cos(math.radians(a))*340:.1f} {400+math.sin(math.radians(a))*340:.1f} L{400+math.cos(math.radians(a))*(290 if i%4==0 else 312):.1f} {400+math.sin(math.radians(a))*(290 if i%4==0 else 312):.1f}" stroke="{"#ff2440" if i>=26 else "#fff"}" stroke-width="{12 if i%4==0 else 6}"/>' for i,a in enumerate(range(135,406,9)))+'<g id="needle"><path d="M388 430 L396 96 L404 96 L412 430 Z" fill="#ff2440"/></g><circle cx="400" cy="400" r="46" fill="#26262d" stroke="#ff2440" stroke-width="8"/></svg><div class="stat" id="odo-c"><small>MILEAGE</small><strong>'+''.join(f'<span class="reel dig"><span id="odo-{i}">{reel(28)}</span></span>'+(',' if i==1 else '') for i in range(5))+'<sub>KM</sub></strong></div>'),
sc('murah',49.0,50.33,'<div id="ptag"><small>JUAL</small><strong>MURAH</strong></div>'),
sc('mod1',50.48,51.93,'<div class="chip" id="mod1-c"><em>1</em><strong>SPOON</strong><small>SIDE MIRROR</small></div><div class="focus" id="mod1-f" style="left:225px;top:640px;width:760px;height:720px"><i></i><i></i><i></i><i></i></div>'),
sc('mod2',52.14,53.8,'<div class="chip" id="mod2-c"><em>2</em><strong>SPOON</strong><small>REAR VIEW</small></div>'),
sc('mod3',54.2,55.5,'<div class="chip" id="mod3-c"><em>3</em><strong>YUPITERU</strong><small>METER</small></div><div class="focus" id="mod3-f" style="left:205px;top:650px;width:720px;height:480px"><i></i><i></i><i></i><i></i></div>'),
sc('mod4',56.95,59.7,'<div class="chip" id="mod4-c"><em>4</em><strong>CARBON</strong><small>JALUR MERAH</small></div>'),
sc('night',o(66.3),o(67.45)+.05,'<div id="night-d"></div><div id="night-g"></div>',ab=True),
toon('stock',70.92,73.467,'#f4f4f2','','<div id="lane"></div><div id="stk-n">1</div><div id="stk-u">UNIT JE</div><div class="stk" id="stk-2"><img src="assets/img/fl5-car.png" alt=""></div><div class="stk" id="stk-1"><img src="assets/img/fl5-car.png" alt=""></div><div class="stamp" id="stock-s">S0LD</div>'),
toon('race',76.233,78.03,'#1aa7e0','#38b8ec','<div class="ground" style="background:#c65a2e"></div><div id="track"><i></i><i></i><i></i></div>'+burst('win',12,'#ffc81f')+'<svg class="toon" id="gkey" viewBox="-60 -60 120 200">'+KEY(0,0).replace('<g ','<g stroke="#16110f" stroke-linejoin="round" ',1)+'</svg>'+person('r2','#f3c9a0','#ff8a1f','#2b3350','tudung','#8e5bd6')+person('r1','#c98a5c','#17b26a','#2b3350','spike')),
sc('perks',78.05,81.62,f'<div class="row" id="perk-1" style="top:510px"><span class="box">{TICK}</span>WARRANTY 10 TAHUN</div><div class="row" id="perk-2" style="top:632px"><span class="box">{TICK}</span>PAYSLIP SG BOLEH</div><div class="row" id="perk-3" style="top:754px"><span class="box">{TICK}</span>KERJA SG BOLEH</div>'),
sc('rozy',82.05,83.2,'<div class="slab" id="rozy-c" style="left:120px;top:520px"><small>BERMINAT?</small><strong>ROGER ROZY</strong></div>'),
sc('end',o(83.2)-.3,END,'<div id="end-pic"><img src="assets/img/fl5-showroom.jpg" alt=""><div class="sheen" id="end-carmask"><b id="end-sheen"></b></div><u class="lamp" id="end-l1" style="left:487px;top:1108px"></u><u class="lamp s" id="end-l2" style="left:122px;top:1065px"></u></div><div id="end-shade"></div><div id="end-t"><div class="ln"><p id="end-1">HONDA CIVIC FL5</p></div><div class="ln"><h1 id="end-2">TYPE R 2023</h1></div><i id="end-rule"></i><div class="ln"><h2 id="end-3">RM218,800</h2></div><p id="end-4">GRED 4.5 &nbsp;/&nbsp; 17,000 KM &nbsp;/&nbsp; WARRANTY 10 TAHUN</p></div><div id="end-cta">BERMINAT? <b>ROGER ROZY</b></div><div class="wipe" id="e-w1"></div><div class="wipe" id="e-w2"></div>',ab=True),
]
cap('hook',0,1.39,0,[4],2.0); cap('fleet',3.95,5.96,3.95,[3,4])
cap('why1',9.2,12.6,9.2,[3,2,5,2]); cap('why2',12.6,17.13,12.6,[3,4,4,5]); cap('flow',18.4,24.1,18.4,[3,3,4,3,3])
cap('paper',30.35,34.62,30.45,[4,2,2,2,5]); cap('noacc',43.5,45.2,43.5,[3,3]); cap('odo',47.34,49.0,47.34,[3,2]); cap('stock',70.92,73.46,70.92,[4,2,5]); cap('race',76.233,78.03,76.233,[2,4])
BARS=[]; WJ=[]
for id,(i,u) in TR.items():
    for t,d in ((i,'in'),(u,'out')):
        if t is None: continue
        n=len(BARS)+1; BARS.append(f'<div id="bar-{n}" class="clip bar" data-start="{t:.3f}" data-duration="{W_D+.03:.3f}" data-track-index="6" data-track-kind="graphics" style="z-index:{ZED[id]+2}"><div><i></i><i></i></div></div>')
        WJ.append(f'["{id}", "{d}", {t:.3f}, {n}]')
CSS=open(H/'style.css').read()
JS=re.sub(r'@([\d.]+)',lambda m:str(o(float(m[1]))),open(H/'anim.js').read()).replace('$END',str(o(83.2))).replace('$WIPES',', '.join(WJ))
nl='\n      '
open(sys.argv[1] if len(sys.argv)>1 else P+'index.html','w').write(f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="utf-8" />
    <title>Type R, jangan sambung bayar</title>
    <script src="assets/gsap.min.js"></script>
    <style>
{CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <!-- FOOTAGE: cuts from assets/source.mp4, in edl.json order. Punch-ins move #cam, never the videos. -->
      <div id="cam">
      {nl.join(vids)}
      </div>
      <!-- MOTION GRAPHICS -->
      {nl.join(S)}
      <!-- CAPTIONS for the scenes that cover the burned-in ones -->
      {nl.join(CAPS)}
      <!-- WIPE EDGES -->
      {nl.join(BARS)}
      <!-- SOUND -->
      <audio id="voice" data-start="0" data-duration="{VO:.3f}" data-volume="1" data-track-index="10" src="assets/voice.wav"></audio>
      {nl.join(aud)}
    </div>
    <script>
{JS}    </script>
  </body>
</html>
''')
print('voice',round(VO,2),'total',END,'sfx',len(sfx))
