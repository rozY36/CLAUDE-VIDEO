"""Renders every 3D part the scenes ask for (assets/3d/manifest.json) that is not on disk yet. usage: render3.py [--only kind,kind] [--force]
needs: pip install bpy svgpathtools pillow, and BC_TTF = Barlow Condensed 900 as .ttf"""
import json,pathlib,sys,os,subprocess,time
H=pathlib.Path(__file__).resolve().parent; O=pathlib.Path(os.environ.get('OUT3D',H.parent/'assets/3d')); M=json.load(open(O/'manifest.json'))
GRADE={'bg-showroom-day':.74,'bg-workshop':.72,'bg-showroom-dark':.88,'bg-showroom-day-0':.74,'bg-showroom-dark-0':.88,'bg-hw-sunset':.86,'bg-city-night':.9}  # lift the darker sets a little
def lift(m):
    """studio parts: whites up to white, colours a touch richer"""
    from PIL import Image,ImageEnhance
    a=m.getchannel('A'); c=ImageEnhance.Color(m.convert('RGB').point([min(255,round(255*(i/255*1.2)**.94)) for i in range(256)]*3)).enhance(1.08); c.putalpha(a); return c
def tint():
    """colours the one white sunburst wall for every scene that uses it, and paints matching studio floors"""
    import numpy as np; from PIL import Image,ImageFilter
    h=lambda c: np.array([int(c[i:i+2],16) for i in(1,3,5)],float)
    for k,s in M.items():
        if s['kind'] not in('tint','floor') or ((O/f'{k}.webp').exists() and '--force' not in sys.argv): continue
        if s['kind']=='tint':
            if not all((O/f'bg-disc-{i}.webp').exists() for i in(0,1)): continue
            a,m=[np.asarray(Image.open(O/f'bg-disc-{i}.webp').convert('L'),float)/255 for i in(0,1)]; a=a/np.percentile(a,97); yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; r=np.hypot(xx-a.shape[1]/2,yy-a.shape[0]/2)/(a.shape[1]/2); a=np.clip(a,0,1.15)*(1.12-.42*np.clip(r,0,1)); m=np.clip(m,0,1)[...,None]; o=(h(s['args'][0])*(1-m)+h(s['args'][1])*m)*a[...,None]; im=Image.fromarray(np.clip(o,0,255).astype('uint8'))
        else:
            yy,xx=np.mgrid[:500,:840]; d=np.hypot((xx-420)/430,(yy-110)/190); c=h(s['args'][0]); v=np.clip(.5+.75*np.exp(-d**2*1.1)-.12*yy/500,0,1.2)[...,None]; o=c*v+70*np.exp(-d**2*2.2)[...,None]; al=np.clip(yy/7,0,1)*255; im=Image.fromarray(np.dstack([np.clip(o,0,255),al]).astype('uint8'),'RGBA')
        im.save(O/f'{k}.webp',quality=88)
def work(keys):
    sys.path.insert(0,str(H)); import b3,parts3,bg3; from PIL import Image
    for k in keys:
        s=M[k]; t=time.time(); f=O/f'{k}.png'
        if (O/f'{k}.webp').exists() and not os.environ.get('FORCE'): continue  # another run got here first
        try:
            if s['kind']=='bg': b3.reset(int(os.environ.get('SPP','64'))); bg3.CAM.clear(); bg3.BX=(-100,-140,1280,2200); getattr(bg3,s['args'][0])(*s['args'][1:]); bg3.shoot(f)
            else:
                x,y,w,h=s['box']; b3.reset(26); getattr(parts3,s['kind'])(*s['args']); b3.studio(x+w/2,y+h/2,max(w,h)/2,3.3); b3.shoot(f,x,y,w,h,s['res'])
            m=Image.open(f); g=GRADE.get(k); m=m.convert('RGB').point([round(255*(i/255)**g) for i in range(256)]*3) if g else m; m=m if s['kind']=='bg' else lift(m); (m.convert('RGB') if s['kind']=='bg' else m).save(O/f'{k}.webp',quality=88 if s['kind']=='bg' else 90,method=4); f.unlink(); print(k,round(time.time()-t,1),flush=True)
        except Exception as e: import traceback; print('FAILED',k,repr(e),traceback.format_exc().splitlines()[-4:],flush=True)
if __name__=='__main__':
    if '--work' in sys.argv: work(json.loads(sys.stdin.read())); sys.exit()
    only=sys.argv[sys.argv.index('--only')+1].split(',') if '--only' in sys.argv else None
    K=[k for k,s in M.items() if s['kind'] not in('tint','floor') and (not only or s['kind'] in only or any(k.startswith(o) for o in only)) and ('--force' in sys.argv or not (O/f'{k}.webp').exists())]
    K.sort(key=lambda k:-(M[k]['kind']=='bg')); K=K[::-1] if os.environ.get('REV') else K; n=int(os.environ.get('JOBS','4')); print(len(K),'to render'); L=[]
    for i in range(n):
        if K[i::n]: p=subprocess.Popen([sys.executable,__file__,'--work'],stdin=subprocess.PIPE,env={**os.environ,'THR':'1',**({'FORCE':'1'} if '--force' in sys.argv else {})}); p.stdin.write(json.dumps(K[i::n]).encode()); p.stdin.close(); L.append(p)
    for p in L: p.wait()
    tint()
    print('missing:',[k for k in M if not (O/f'{k}.webp').exists()])
