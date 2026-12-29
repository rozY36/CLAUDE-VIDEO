"""Makes preview/index.html: the same composition in a small web player (no video is rendered). usage: preview.py   (after gen.py and build_sound.py)"""
import re,pathlib,json
P=pathlib.Path(__file__).resolve().parent.parent; s=(P/'index.html').read_text()
s=re.sub(r'<audio [^>]*></audio>\n?','',s).replace('<!-- SOUND -->','')
s=s.replace('src="assets/gsap.min.js"','src="gsap.min.js"').replace('assets/fonts/','').replace('assets/3d/','3d/')
s=s.replace('<title>Trade-in kereta: 3 contoh</title>','<title>Preview trade-in kereta</title>\n<meta name="claude:search" content="Preview video kartun menegak tentang konsep trade-in kereta dengan tiga contoh kiraan. Tekan main, seret garis masa atau lompat ke babak untuk semak animasi, sari kata dan bunyi.">\n<meta name="viewport" content="width=device-width,initial-scale=1">')
C=json.load(open(P/'chapters.json')); chips=''.join(f'<button type="button" data-t="{t}">{n}</button>' for t,n in C)
css='''
html,body{height:100%}body{background:#17131c;color:#fff;font:400 16px/1.4 system-ui,sans-serif;color-scheme:dark;display:flex;flex-direction:column;align-items:center;overflow:hidden}
#stagebox{position:relative;flex:1 1 0;min-height:0;width:100%;display:grid;place-items:center;overflow:hidden}#fit{position:relative;overflow:hidden;background:#1b1318}#root{transform-origin:0 0;position:absolute!important;left:0;top:0}
.clip{display:none}.cap.live{display:flex}#cv{position:absolute;inset:0;width:1080px;height:1920px}#world{will-change:transform}
#big{position:absolute;inset:0;margin:auto;width:104px;height:104px;border-radius:50%;border:0;background:#ffd22e;color:#1b1318;font:700 20px system-ui;cursor:pointer;z-index:200}#big[hidden]{display:none}
#ctl{width:100%;max-width:640px;padding:10px 14px 14px;display:grid;gap:8px}#row{display:flex;gap:10px;align-items:center}#ctl button{min-height:44px;border:0;border-radius:10px;background:#352c3e;color:#fff;font:600 15px system-ui;padding:0 14px;cursor:pointer;white-space:nowrap}#ctl #pp{background:#ffd22e;color:#1b1318;min-width:78px}
#ctl button:focus-visible,#big:focus-visible,#sk:focus-visible{outline:3px solid #6fc3ff;outline-offset:2px}#sk{flex:1;min-width:0;height:44px;accent-color:#ffd22e}#tm{font-variant-numeric:tabular-nums;font-size:14px;min-width:96px;text-align:right}#ch{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none}
'''
s=s.replace('</style>',css+'</style>',1).replace('<body>\n','<body>\n<div id="stagebox"><div id="fit">\n',1)
ui=f'''</div><button id="big" type="button" aria-label="Main video">Main</button></div>
<div id="ctl"><div id="row"><button id="pp" type="button">Main</button><input id="sk" type="range" min="0" max="1000" value="0" step="1" aria-label="Garis masa"><span id="tm">0:00.0</span></div><div id="ch">{chips}</div></div>
<audio id="mix" src="mix.mp3" preload="auto"></audio>
<script>'''
i=s.rindex('<script>'); s=s[:i]+ui+s[i+8:]
player='\n'+(pathlib.Path(__file__).resolve().parent/'preview_canvas.js').read_text()+'''
{ const root=document.getElementById("root"),fit=document.getElementById("fit"),box=document.getElementById("stagebox"),mix=document.getElementById("mix"),sk=document.getElementById("sk"),tm=document.getElementById("tm"),pp=document.getElementById("pp"),big=document.getElementById("big"),D=+root.dataset.duration;
  const clips=[...document.querySelectorAll(".cap")].map(e=>[e,+e.dataset.start,+e.dataset.start+ +e.dataset.duration,null]);
  const size=()=>{const k=Math.min(box.clientWidth/1080,box.clientHeight/1920);fit.style.width=1080*k+"px";fit.style.height=1920*k+"px";root.style.transform=`scale(${k})`;if(paintScenes.size(1080*k)&&window.READY)paintScenes.frame(now)};new ResizeObserver(size).observe(box);size();
  const seek=t=>{t=Math.max(0,Math.min(D-.01,t));for(const c of clips){const on=t>=c[1]&&t<c[2];if(on!==c[3]){c[0].classList.toggle("live",on);c[3]=on}}tl.seek(t,false);paintScenes.frame(t);sk.value=t/D*1000;tm.textContent=`${Math.floor(t/60)}:${(t%60).toFixed(1).padStart(4,"0")} / ${Math.floor(D/60)}:${String(Math.floor(D%60)).padStart(2,"0")}`};
  // The picture follows the sound but never jumps: it waits until the sound has really started (a phone needs a moment), then runs on the page clock and leans gently towards the audio clock.
  let raf=0,last=0,hold=0,now=0,seen=-1,rate=1; const loop=()=>{const n=performance.now()/1000,dt=Math.min(.1,n-last);last=n;if(!hold)paintScenes.pace(dt);const a=mix.currentTime;
    if(hold){if(a>hold-1+.02){hold=0;seen=a;rate=1;now+=dt}}else{if(a!==seen){seen=a;const e=a-now;if(Math.abs(e)>.4)now=a-dt;rate=1+Math.max(-.12,Math.min(.12,e*.8))}now+=dt*rate}
    seek(now);if(!mix.paused)raf=requestAnimationFrame(loop)};
  const ui=()=>{const p=mix.paused;pp.textContent=p?"Main":"Henti";big.hidden=!p};
  mix.addEventListener("play",()=>{ui();cancelAnimationFrame(raf);now=mix.currentTime;hold=now+1;last=performance.now()/1000;loop()});mix.addEventListener("pause",ui);mix.addEventListener("ended",()=>{mix.currentTime=0;seek(0);ui()});
  const tog=()=>mix.paused?mix.play().catch(()=>{pp.textContent="Cuba lagi"}):mix.pause();pp.onclick=big.onclick=tog;fit.onclick=()=>{if(!mix.paused)mix.pause()};
  const go=t=>{mix.currentTime=t;now=t;hold=mix.paused?0:t+1;seek(t)};sk.oninput=()=>go(sk.value/1000*D);document.querySelectorAll("#ch button").forEach(b=>b.onclick=()=>{go(+b.dataset.t);if(mix.paused)mix.play().catch(()=>{})});
  addEventListener("keydown",e=>{if(e.target.tagName==="BUTTON"&&e.key===" ")return;if(e.key===" "){e.preventDefault();tog()}if(e.key==="ArrowRight"&&e.target!==sk)go(mix.currentTime+2);if(e.key==="ArrowLeft"&&e.target!==sk)go(mix.currentTime-2)});
  window.seekTo=seek;tl.seek(0,false);big.textContent=pp.textContent="Muat…";big.disabled=pp.disabled=true;
  Promise.all([document.fonts.ready,window.PICS]).then(([,p])=>{for(let t=0;t<D;t+=.25)tl.seek(t,false);tl.seek(0,false);paintScenes.pics(window.PSRC);window.READY=p.filter(Boolean).length;big.disabled=pp.disabled=false;big.textContent="Main";seek(+sk.value/1000*D);ui()}); }
'''
j=s.rindex('</script>'); s=s[:j]+player+s[j:]
O=P/'preview'; O.mkdir(exist_ok=True)
PX=sorted(set(re.findall(r'3d/([\w.-]+\.webp)',s))); miss=[f for f in PX if not (P/'assets/3d'/f).exists()]; print('pictures',len(PX),round(sum((P/'assets/3d'/f).stat().st_size for f in PX)/1e6,1),'MB; missing',len(miss),miss[:5])
# the pictures travel in a few json files (name -> base64); the page turns them into blob urls once, then shows them
import base64,json
B=[{} for _ in range(4)]; z=[0]*4
for f in sorted(PX,key=lambda f:-(P/'assets/3d'/f).stat().st_size):
    i=z.index(min(z)); b=(P/'assets/3d'/f).read_bytes(); B[i][f]=base64.b64encode(b).decode(); z[i]+=len(b)
[(O/f'gambar-{i+1}.json').write_text(json.dumps(b)) for i,b in enumerate(B)]
s=s.replace('href="3d/','data-h="3d/')
s,n=re.subn(r'window\.PICS = Promise\.all\(.*?\}\)\);','''window.PICS = Promise.all([1,2,3,4].map((i) => fetch("gambar-" + i + ".json").then((r) => r.json()))).then((L) => { const U = {}, B = {};
  L.forEach((b) => { for (const k in b) { const u = "3d/" + k; B[u] = new Blob([Uint8Array.from(atob(b[k]), (c) => c.charCodeAt(0))], { type: "image/webp" }); U[u] = URL.createObjectURL(B[u]); } });
  window.PSRC = {};
  return Promise.all(Object.keys(U).map((u) => new Promise((ok) => { const i = new Image(); i.onload = () => { PSRC[u] = { blob: B[u], img: i }; ok(i); }; i.onerror = () => ok(null); i.src = U[u]; }))); });''',s,flags=re.S); assert n==1; (O/'index.html').write_text(s)
for f in('assets/gsap.min.js','assets/fonts/barlow-condensed-latin-900-normal.woff2','assets/fonts/barlow-condensed-latin-900-italic.woff2'): (O/pathlib.Path(f).name).write_bytes((P/f).read_bytes())
print('preview',round((O/'index.html').stat().st_size/1e6,2),'MB')
