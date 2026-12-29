"""Builds index.html from edl.json, words.json, transcript.json and scenes.py. usage: gen.py
Times in scenes.py are seconds in the RAW voice recording; o() and @12.34 turn them into seconds on the edited timeline."""
import json,re,sys,pathlib
H=pathlib.Path(__file__).resolve().parent; P=H.parent; sys.path.insert(0,str(H))
from kit3 import DEFS,VIG,NEED
D=json.load(open(P/'edl.json')); E=D['segments']; VO=D['duration']; END=round(VO+1.6,2)
def o(x):
    for s in E:
        if x<s['in']: return s['o']
        if x<=s['out']: return round(s['o']+x-s['in'],3)
    return round(VO+x-E[-1]['out'],3)
import scenes; L=scenes.S; W=json.load(open(P/'words.json')); WD=W['words']; RAWW=json.load(open(P/'transcript.json'))
# sound: name -> (lead-in to the hit inside the file, length used)
HIT={'pop':(.11,.5),'click':(.05,.3),'ping':(.32,1.0),'error':(.6,.95),'sparkle':(.02,1.7),'chime':(.41,2.0),'notification':(.08,1.5),'whoosh':(.13,.44),'whoosh-short':(.13,.44),'typing':(.45,1.05),'glitch-1':(0,.5),'impact-bass-1':(.05,1.6),'impact-bass-2':(.02,2.0),'key-press':(.07,.3)}
SYN={'kaching':1.2,'coin':.6,'scratch':.55,'shutter':.4,'vroom':1.5,'chain':.9,'slide':.8,'horn':.6,'stamp':.6,'tick':.09,'snap':.7,'thunder':2.2,'riser2':1.1,'ship':1.6}
LV=json.load(open(H/'sfx_levels.json')); BASS={'impact-bass-1':2,'impact-bass-2':3,'stamp':2,'thunder':-2,'scratch':1}
sfx=[]
def fx(n,t,v,d=None):
    ms,L_=HIT.get(n,(0,SYN.get(n))); g=round(min(3.9,v*10**((-22+BASS.get(n,0)-LV[n])/20)),3); sfx.append([round(max(0,t),3),n,ms,d or L_,g])  # v=1 puts the hit about 7 dB under the voice
sec=[];js=[];meta=[];ppl=[]
AUTO={'whip':('whoosh-short',.32),'whipr':('whoosh-short',.32),'up':('whoosh',.32),'zoom':('whoosh',.26),'iris':('whoosh',.3)}
TR={'cut':'cut','whip':'pushl','whipr':'pushr','up':'pushu','zoom':'zoom','punch':'zoom','iris':'zoom'}; CHAP={'s08','s19','s28','s34','s45','s52'}; LEAD,TAIL=.21,.25
kind=lambda s:'wipe' if s['id'] in CHAP else TR[s['tr']]
ids=[s['id'] for s in L]; assert len(ids)==len(set(ids))
for i,s in enumerate(L):
    T=o(s['t']) if i else 0; k=kind(s); a=T-(LEAD if k[0]=='p' else 0); b=o(L[i+1]['t'])+(TAIL if kind(L[i+1])[0]=='p' else 0) if i+1<len(L) else END; n=s['id']; b2=b-(LEAD+TAIL if i+1<len(L) and kind(L[i+1])[0]=='p' else 0); a2=T+TAIL if k[0]=='p' else a; A0=a if k[0]=='p' or not i else T-.12  # things start arriving during the change, so no set shows up empty
    sec.append(f'<section id="{n}" class="clip sc" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="{i%2}" data-track-kind="graphics" style="z-index:{i+1}"><div class="w"><svg viewBox="0 0 1080 1920" preserveAspectRatio="xMidYMid slice"><g id="{n}-zm" class="c"><g id="{n}-sh"><g id="{n}-cam" class="c"><g id="{n}-dr">{s["svg"]}</g></g></g></g>{VIG}{s["top"]}</svg></div></section>')
    meta.append(f'["{n}", {a:.3f}, {b:.3f}, "{k}", {json.dumps(ids[i-1]) if i else "null"}, {T:.3f}, {a2:.3f}, {b2:.3f}]')
    ppl+=[f'["{p}", {a2:.3f}, {b2:.3f}]' for p in dict.fromkeys(re.findall(r'id="([\w]+)-top"',s['svg']+s['top']))]
    js.append(f'// {n}\n{{ const S = "{n}", A = {A0:.3f}, B = {b:.3f};\n'+re.sub(r'@([\d.]+)',lambda m:str(o(float(m[1]))),s['js'].strip())+' }')
    if i and (s['tr'] in AUTO or k=='wipe'): fx('whoosh' if k=='wipe' else AUTO[s['tr']][0],T,.4 if k=='wipe' else AUTO[s['tr']][1])
    for f in s['fx']: fx(f[0],o(f[1]),f[2],*(f[3:]))
# captions
G=[];cur=[]
def flush():
    global cur
    if cur: G.append(cur); cur=[]
for i,w in enumerate(WD):
    w['raw']=RAWW[i]; n=sum(len(x['t'])+1 for x in cur)
    if cur and (n+len(w['t'])>26 or len(cur)>=5 or w['raw']['start']-cur[-1]['raw']['end']>.3): flush()
    cur.append(w)
    if w['brk']: flush()
flush()
# no one-word leftovers
k=1
while k<len(G):
    if len(G[k])==1 and G[k][0]['raw']['start']-G[k-1][-1]['raw']['end']<.25 and not G[k-1][-1]['brk'] and len(G[k-1])>2: G[k].insert(0,G[k-1].pop())
    k+=1
cap=[]
for k,g in enumerate(G):
    a=g[0]['a']; nx=G[k+1][0]['a'] if k+1<len(G) else END; b=min(nx,g[-1]['b']+.45)
    cap.append(f'<div id="cap-{k+1:03d}" class="clip cap" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="3" data-track-kind="captions"><p>'+''.join(f'<span data-t="{w["a"]:.3f}" data-e="{w["e"]}">{w["t"].upper()}</span>' for w in g)+'</p></div>')
hits=[];last=-9
for w in WD:
    if w['e']>.45 and w['a']-last>.55: hits.append(f'[{w["a"]:.3f}, {w["e"]}]'); last=w['a']
sfx.sort(); lanes=[0]*8; aud=[]
for i,(a,n,ms,d,v) in enumerate(sfx):
    d=min(d,END-a); l=next((k for k in range(8) if lanes[k]<=a),7); lanes[l]=a+d
    aud.append(f'<audio id="sfx-{i+1:03d}-{n}" data-start="{a:.3f}" data-duration="{d:.3f}" data-media-start="{ms}" data-volume="{v}" data-track-index="{12+l}" src="assets/sfx/{n}.mp3"></audio>')
json.dump(dict(sfx=sfx,end=END),open(P/'cues.json','w'))
json.dump([[round(o(t),2),n] for t,n in ((0,'Mula'),(20.64,'Contoh 1'),(43.22,'Tak boleh!'),(62.88,'Contoh 2'),(82.5,'Dapat cash'),(97,'Contoh 3'),(117.34,'Rumusan'),(126.56,'Cara hantar'),(139.95,'Susut nilai'),(154.15,'Kereta recon'),(165.3,'Penutup'))],open(P/'chapters.json','w'))
prel=(H/'anim.js').read_text().replace('$LEAD',str(LEAD)).replace('$TAIL',str(TAIL)).replace('$ENV',json.dumps(W['env12'])).replace('$SCENES',', '.join(meta)).replace('$PEOPLE',', '.join(ppl)).replace('$HITS',', '.join(hits))
nl='\n'
json.dump(NEED,open(P/'assets/3d/manifest.json','w'),indent=0)
PICS=sorted(set(re.findall(r'assets/3d/[\w.-]+\.webp',''.join(sec))))
(P/'index.html').write_text(f'''<!doctype html>
<html lang="ms">
<head>
<meta charset="utf-8" />
<title>Trade-in kereta: 3 contoh</title>
<script src="assets/gsap.min.js"></script>
<style>
{(H/"style.css").read_text()}</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
<svg id="defs" width="0" height="0"><defs>{DEFS}</defs></svg>
<div id="world">
{nl.join(sec)}
</div>
<div id="streak"></div><div id="wipe"></div><div id="flash"></div>
<!-- CAPTIONS -->
{nl.join(cap)}
<!-- SOUND -->
<audio id="voice" data-start="0" data-duration="{VO}" data-volume="1" data-track-index="10" src="assets/voice.wav"></audio>
<audio id="music" data-start="0" data-duration="{END}" data-volume="1" data-track-index="11" src="assets/music.mp3"></audio>
{nl.join(aud)}
</div>
<script>
{prel}
{nl.join(js)}
tl.set("#root", {{ "--end": 1 }}, {END});
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
// every picture is decoded before the first frame
window.__hf = window.__hf || {{}}; (window.__hf.buildReady = window.__hf.buildReady || {{}}).pics = window.PICS = Promise.all({json.dumps(PICS)}.map((u) => {{ const i = new Image(); i.src = u; return i.decode().then(() => i, () => null); }}));
</script>
</body>
</html>
''')
print('scenes',len(L),'captions',len(G),'sfx',len(sfx),'hits',len(hits),'end',END)
