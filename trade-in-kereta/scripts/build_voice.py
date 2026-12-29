"""Cuts the dead air out of the raw voice, clears it up, and times every word on the edited timeline.
usage: build_voice.py RAW.MOV      writes edl.json, words.json, assets/voice.wav
Long pauses shrink to KEEP seconds; nothing that is spoken is removed. Level moves are kept (gentle compression, one fixed gain)."""
import json,re,subprocess,sys,pathlib,numpy as np,tempfile,wave
P=pathlib.Path(__file__).resolve().parent.parent; RAW=sys.argv[1]; KEEP=.24; R=48000
def ff(*a): return subprocess.run(['ffmpeg','-hide_banner','-y',*a],check=True,capture_output=True)
def load(f):
    w=wave.open(str(f)); return np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
d=pathlib.Path(tempfile.mkdtemp())
ff('-i',RAW,'-vn','-ac','1','-ar',str(R),str(d/'r.wav')); x=load(d/'r.wav'); T=len(x)/R
err=ff('-i',str(d/'r.wav'),'-af','silencedetect=noise=-38dB:d=0.30','-f','null','-').stderr.decode()
st=[float(v) for v in re.findall(r'silence_start: ([\d.]+)',err)]; en=[float(v) for v in re.findall(r'silence_end: ([\d.]+)',err)]
segs=[]; a=0
for s,e in zip(st,en):
    if e-s<=KEEP+.04: continue
    if e>=T-.05: segs.append((a,min(T,s+.2))); a=None; break
    segs.append((a,s+KEEP*.6)); a=e-KEEP*.4
if a is not None: segs.append((a,T))
segs=[(round(a,3),round(b,3)) for a,b in segs]
E=[];t=0
for a,b in segs: E.append({'in':a,'out':b,'o':round(t,3)}); t+=b-a
json.dump({'segments':E,'duration':round(t,3)},open(P/'edl.json','w'),indent=0)
f=[];n=''
for i,(a,b) in enumerate(segs):
    L=b-a; f.append(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={L-.012:.3f}:d=0.012[a{i}]'); n+=f'[a{i}]'
CLEAR='highpass=f=80,equalizer=f=300:t=q:w=1.0:g=-3,equalizer=f=3000:t=q:w=0.9:g=4,treble=g=4:f=6500,deesser=i=0.3,acompressor=threshold=-20dB:ratio=1.7:attack=15:release=180'
f.append(f'{n}concat=n={len(segs)}:v=0:a=1,{CLEAR}[o]')
ff('-i',str(d/'r.wav'),'-filter_complex',';'.join(f),'-map','[o]','-c:a','pcm_s16le',str(d/'v.wav'))
I=float(re.findall(r'I:\s+(-[\d.]+) LUFS',ff('-i',str(d/'v.wav'),'-af','ebur128','-f','null','-').stderr.decode())[-1])
ff('-i',str(d/'v.wav'),'-af',f'volume={-14.5-I:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=0','-ar',str(R),'-c:a','pcm_s16le',str(P/'assets/voice.wav'))
def o(v):
    for s in E:
        if v<s['in']: return s['o']
        if v<=s['out']: return round(s['o']+v-s['in'],3)
    return round(t,3)
v=load(P/'assets/voice.wav'); W=[]
for w in json.load(open(P/'transcript.json')):
    a,b=o(w['start']),o(w['end']); y=v[int(a*R):max(int(b*R),int(a*R)+2400)]
    W.append(dict(t=w['text'],a=a,b=max(b,a+.08),db=round(20*np.log10(np.sqrt((y**2).mean())+1e-5),1),brk=w.get('brk',0)))
m=float(np.median([w['db'] for w in W]))
for w in W: w['e']=round(max(-1,min(1,(w.pop('db')-m)/5)),2)
h=R//12; env=[round(float(min(1,np.sqrt((v[i:i+h]**2).mean())*5)),2) for i in range(0,len(v),h)]
json.dump({'words':W,'env12':env},open(P/'words.json','w'),ensure_ascii=False)
print('raw',round(T,1),'edit',round(t,1),'cuts',len(segs)-1,'LUFS before gain',I)
