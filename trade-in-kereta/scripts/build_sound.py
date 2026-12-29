"""Synthesises the extra effects and mixes the preview track (voice, build_music.py's score, effects). usage: build_sound.py [--mix]   (after gen.py, build_music.py)"""
import json,subprocess,pathlib,numpy as np,wave,tempfile,sys
from scipy.signal import butter,sosfilt
P=pathlib.Path(__file__).resolve().parent.parent; R=48000; rs=np.random.RandomState(4); X=P/'assets/sfx'; TMP=pathlib.Path(tempfile.mkdtemp())
def t(d): return np.arange(int(d*R))/R
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,fs=R,output='sos'),x)
def noise(d): return rs.randn(int(d*R))
def ex(d,k): return np.exp(-t(d)*k)
def save(n,x,peak=.8):
    x=x/np.abs(x).max()*peak; f=min(400,len(x)//8); x[-f:]*=np.linspace(1,0,f); wav(TMP/'a.wav',x); subprocess.run(['ffmpeg','-v','error','-y','-i',str(TMP/'a.wav'),'-b:a','128k',str(X/f'{n}.mp3')],check=True)
def wav(p,x):
    w=wave.open(str(p),'wb'); w.setnchannels(1 if x.ndim==1 else 2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
def put(o,x,at,g=1):
    i=int(at*R); n=min(len(x),len(o)-i)
    if n>0: o[i:i+n]+=x[:n]*g
def bell(f,d,k=6): return sum(np.sin(2*np.pi*f*m*t(d))*np.exp(-t(d)*k*(1+.5*i))/(i+1) for i,m in enumerate((1,2.01,2.76,4.1)))
def sweep(a,b,d): f=np.linspace(a,b,int(d*R)); return np.sin(2*np.pi*np.cumsum(f)/R)
if '--mix' not in sys.argv:
    x=np.zeros(int(1.2*R)); put(x,bp(noise(.12),1500,7000)*ex(.12,40),0,.5); put(x,bell(1568,1.0,5),.11,.6); put(x,bell(2093,1.0,4.5),.16,.6)
    for i in range(7): put(x,bell(3000+rs.randint(1800),.2,26),.2+i*.045,.2)
    save('kaching',x)
    x=np.zeros(int(.6*R)); put(x,bell(1975,.5,14),0,.7); put(x,bell(2637,.5,9),.07,.9); save('coin',x,.7)
    f=np.concatenate([np.linspace(300,2600,int(.16*R)),np.linspace(2600,250,int(.2*R)),np.linspace(400,3000,int(.12*R))]); y=np.sign(np.sin(2*np.pi*np.cumsum(f)/R))*.4+noise(len(f)/R)[:len(f)]*.35; save('scratch',bp(y,300,5000)*np.concatenate([np.ones(len(f)-3000),np.linspace(1,0,3000)]))
    x=np.zeros(int(.4*R)); put(x,bp(noise(.05),2000,9000)*ex(.05,90),0,1); put(x,bp(noise(.09),1200,6000)*ex(.09,55),.11,.9); save('shutter',x)
    d=1.5; f=np.concatenate([np.linspace(55,190,int(.55*R)),np.linspace(190,95,int(d*R)-int(.55*R))]); ph=2*np.pi*np.cumsum(f)/R; y=sum(np.sin(ph*k+k)/k for k in range(1,14))+lp(noise(d),900)*1.2*(1+np.sin(ph)); save('vroom',lp(np.tanh(y*.8),2600)*np.minimum(1,t(d)/.05)*np.exp(-np.maximum(0,t(d)-.6)*3.2))
    x=np.zeros(int(.9*R))
    for i in range(16): put(x,bell(1500+rs.randint(2600),.12,45)+bp(noise(.12),2500,8000)*ex(.12,60),i*.045+rs.rand()*.02,.5*np.exp(-i*.12))
    save('chain',x,.7)
    save('slide',(sweep(1500,300,.8)+.3*sweep(3000,600,.8))*np.minimum(1,t(.8)/.02)*(1+.15*np.sin(2*np.pi*9*t(.8))),.5)
    d=.6; g=np.where((t(d)<.16)|((t(d)>.24)&(t(d)<.52)),1,0); save('horn',lp(sum(np.sign(np.sin(2*np.pi*f*t(d))) for f in(415,523)),2600)*lp(g.astype(float),60),.6)
    x=np.zeros(int(.6*R)); put(x,sweep(150,45,.35)*ex(.35,11),0,1.2); put(x,lp(noise(.08),2200)*ex(.08,50),0,.9); save('stamp',x,.9)
    save('tick',bp(noise(.09),1800,5200)*ex(.09,90),.7)
    x=np.zeros(int(.7*R)); put(x,noise(.05)*ex(.05,120),0,1); 
    for i in range(6): put(x,bell(1200+i*420,.5,16),.01+i*.035,.35)
    put(x,sweep(220,50,.4)*ex(.4,9),0,.9); save('snap',x,.9)
    d=2.2; save('thunder',lp(noise(d),420)*np.exp(-t(d)*1.7)*(1+.7*np.sin(2*np.pi*5.3*t(d)))+bp(noise(d),700,4000)*np.exp(-t(d)*16)*.7,.85)
    d=1.1; save('riser2',(bp(noise(d),600,6000)*.5+sweep(180,900,d)*.5)*(t(d)/d)**2.2,.6)
    d=1.6; save('ship',lp(sum(np.sign(np.sin(2*np.pi*f*t(d)))/(i+1) for i,f in enumerate((92,138,185))),700)*np.minimum(1,t(d)/.12)*np.minimum(1,(d-t(d))/.4),.6)
# ---- preview mix: same cues the composition plays
C=json.load(open(P/'cues.json')); N=int(C['end']*R); M=np.zeros(N+R)
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',str(f),'-ac','1','-ar',str(R),'-f','s16le','-'],capture_output=True,check=True).stdout; return np.frombuffer(r,'<i2')/32768
put(M,load(P/'assets/voice.wav'),0); v=M.copy(); K={}; fxs=np.zeros(N+R)
for a,n,ms,d,g in C['sfx']:
    if n not in K: K[n]=load(X/f'{n}.mp3')
    y=K[n][int(ms*R):int((ms+d)*R)].copy(); f=min(960,len(y)//3); y[-f:]*=np.linspace(1,0,f); put(fxs,y,a,g)
M+=fxs; r=subprocess.run(['ffmpeg','-v','error','-i',str(P/'assets/music.mp3'),'-ac','2','-ar',str(R),'-f','s16le','-'],capture_output=True,check=True).stdout; mu=np.frombuffer(r,'<i2').reshape(-1,2)/32768; ST=np.stack([M[:N],M[:N]],1); q=min(N,len(mu)); ST[:q]+=mu[:q]; wav(TMP/'mix.wav',ST*.94); (P/'preview').mkdir(exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',str(TMP/'mix.wav'),'-af','alimiter=limit=0.8:level=0','-ac','2','-b:a','160k',str(P/'preview/mix.mp3')],check=True)
(P/'renders').mkdir(exist_ok=True); subprocess.run(['ffmpeg','-v','error','-y','-i',str(TMP/'mix.wav'),'-af','alimiter=limit=0.8:level=0','-ar','48000','-ac','2','-c:a','aac','-b:a','256k',str(P/'renders/audio.m4a')],check=True)  # sound of the final file
h=R//4; rms=lambda x:20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-6); a,bb=rms(v[:N]),rms(fxs[:N]); m=a>-30
print('voice above effects, dB: median',round(float(np.median((a-bb)[m])),1),' worst quarter-seconds:',[(round(i*.25,2),round(float(a[i]-bb[i]),1)) for i in np.where(m)[0][np.argsort((a-bb)[m])[:12]]])
