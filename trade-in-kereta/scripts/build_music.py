"""The music: an original score, one mood per part of the story, every downbeat on a scene change. Played by real sampled instruments
(FluidR3 GM soundfont, MIT, through fluidsynth), then ducked under the voice. usage: build_music.py   (after gen.py) -> assets/music.mp3
needs: apt install fluidsynth fluid-soundfont-gm; pip install mido numpy scipy"""
import json,subprocess,pathlib,random,tempfile,re,numpy as np,mido
from scipy.signal import butter,sosfilt
P=pathlib.Path(__file__).resolve().parent.parent; TMP=pathlib.Path(tempfile.mkdtemp()); R=48000; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
E=json.load(open(P/'edl.json')); END=json.load(open(P/'cues.json'))['end']
def o(x):
    for s in E['segments']:
        if x<s['in']: return s['o']
        if x<=s['out']: return s['o']+x-s['in']
    return E['duration']+x-E['segments'][-1]['out']
GM=dict(piano=1,rhodes=4,clav=7,glock=9,vibes=11,marimba=12,xylo=13,organ=16,nylon=24,steel=25,clean=27,mute=28,abass=32,fbass=33,slap=36,sbass=38,violin=40,cello=42,trem=44,pizz=45,harp=46,timp=47,strings=48,choir=52,hit=55,trumpet=56,bone=57,tuba=58,mtrumpet=59,brass=61,sbrass=62,sax=66,bassoon=70,clar=71,picc=72,flute=73,shaku=77,whistle=78,saw=81,koto=107,taiko=116,revcym=119)
VOL=dict(piano=84,rhodes=92,clav=74,glock=70,vibes=84,marimba=100,xylo=80,nylon=100,steel=88,clean=84,mute=92,abass=112,fbass=108,slap=106,sbass=100,violin=92,cello=100,trem=86,pizz=108,harp=88,timp=112,strings=80,choir=80,hit=84,trumpet=86,bone=100,tuba=104,mtrumpet=88,brass=86,sbrass=78,sax=88,bassoon=104,clar=92,picc=66,flute=84,shaku=104,whistle=76,saw=60,koto=108,taiko=120,revcym=90)
PAN=dict(clav=40,mute=88,clean=92,nylon=44,steel=84,piano=54,glock=86,vibes=80,marimba=46,pizz=50,strings=74,brass=78,trumpet=50,whistle=70,koto=48,shaku=82,violin=58,flute=74,clar=80,harp=40,xylo=84)
EV=[]; used=[-1]*16; prog=[None]*16
class Sec:
    def __init__(s,a,b,bpm,key=0,cut=.03): s.a=o(a) if a else 0; s.b=o(b) if b<900 else END; s.q=60/bpm; s.k=key; s.ch={}; s.cut=cut; s.n=int((s.b-s.a)/s.q)+1; s.r=random.Random(int(a*10))
    def c(s,i):
        if i=='dr': return 9
        if i not in s.ch:
            free=[c for c in range(16) if c!=9 and used[c]<=s.a-.01 and c not in s.ch.values()]; c=min(free,key=lambda c:used[c]); used[c]=s.b+.6; s.ch[i]=c; EV.append((max(0,s.a-.02),0,mido.Message('program_change',channel=c,program=GM[i]))); EV.append((max(0,s.a-.02),0,mido.Message('control_change',channel=c,control=7,value=VOL[i]))); EV.append((max(0,s.a-.02),0,mido.Message('control_change',channel=c,control=10,value=PAN.get(i,64))))
        return s.ch[i]
    def n_(s,i,beat,m,d,v=90,abs_=0):
        t=s.a+beat*s.q if not abs_ else beat
        if t>=s.b-s.cut or t<s.a-.001: return
        t+=s.r.uniform(-.004,.006) if beat else 0; e=min(t+d*s.q*.95,s.b+(.25 if i!='dr' else .5)); c=s.c(i); m=m if i=='dr' else m+s.k; v=max(1,min(127,int(v+s.r.randint(-5,5)))); EV.append((max(0,t),2,mido.Message('note_on',channel=c,note=m,velocity=v))); EV.append((max(t+.03,e),1,mido.Message('note_off',channel=c,note=m)))
    def dr(s,pat,v=88,a=0,b=999,L=4,sw=0):
        """pat: {drum: 'x..o' sixteenths}"""
        N=dict(k=36,s=38,c=39,h=42,o=46,r=51,t=54,sh=70,sn=37,cr=49,lt=45,mt=47,ht=50,cow=56,co=63,cg=64,bo=60,tb=54,wh=72,cl=75)
        for d,p in pat.items():
            st=4/(len(p)/ (L/4) ) if 0 else L/len(p)
            for bar in range(int(s.n//L)+1):
                for i,x in enumerate(p):
                    bt=bar*L+i*st+(sw*st if i%2 else 0)
                    if x!='.' and a<=bt<b: s.n_('dr',bt,N[d],.2,v*(1 if x=='x' else 1.2 if x=='X' else .55))
    def ch_(s,i,prog_,pat,d=.4,v=72,oct_=0,a=0,b=999):
        for bt in range(0,s.n+1):
            C=prog_[(bt//4)%len(prog_)][1]
            for p in pat:
                if p//1==bt%4 and a<=bt<b: [s.n_(i,bt+p%1,m+12*oct_,d,v) for m in C]
    def bs(s,i,prog_,pat,v=96,a=0,b=999):
        """pat: (beat, semitones above the root, length)"""
        for bar in range(s.n//4+1):
            r=prog_[bar%len(prog_)][0]
            for p,x,d in pat:
                if a<=bar*4+p<b: s.n_(i,bar*4+p,r+x,d,v)
    def arp(s,i,prog_,step=.5,d=.4,v=70,oct_=1,order=(0,1,2,1),a=0,b=999):
        k=0;t=0
        while t<s.n:
            C=prog_[int(t//4)%len(prog_)][1]
            if a<=t<b: x=order[k%len(order)]; s.n_(i,t,C[x%len(C)]+12*(oct_+x//len(C)),d,v)
            k+=1;t+=step
    def mel(s,i,N,v=88,start=0,loop=0,oct_=0):
        L=sum(d for _,d in N); r=0
        while True:
            t=start+r*L
            for m,d in N:
                if m is not None: s.n_(i,t,m+12*oct_,d,v)
                t+=d
            r+=1
            if not loop or start+r*L>=s.n: break
    def hit(s,at_,notes,ins=('brass','strings'),d=1.2,v=112,crash=1):
        t=o(at_)
        for i in ins: [s.n_(i,t,m,d,v,1) for m in notes]
        if crash: s.n_('dr',t,49,1,v,1); s.n_('dr',t,36,.3,v,1)
C=(60,64,67);G=(59,62,67);Am=(57,60,64);F=(57,60,65);Dm=(57,62,65);Em=(59,64,67);E7=(56,59,64);Gm=(58,62,67);Bb=(58,62,65)
POP=[(36,C),(43,G),(45,Am),(41,F)]; HAP=[(36,C),(41,F),(36,C),(43,G)]; TEN=[(33,Am),(33,Am),(41,F),(40,E7)]; DRK=[(33,Am),(41,F),(38,Dm),(40,E7)]
# the tune that comes back in every mood
TUNE=[(67,.5),(69,.5),(72,.5),(69,.5),(67,1),(64,1),(65,.5),(67,.5),(69,.5),(67,.5),(62,2),(67,.5),(69,.5),(72,.5),(74,.5),(76,1),(72,1),(74,.5),(72,.5),(71,.5),(69,.5),(67,2)]
FUNK=dict(k='x..x..x...x.....',s='....X.......X..o',h='x.xxx.xxx.xxx.x.',c='....x.......x...'); FB=[(0,0,.4),(.75,0,.2),(1.5,12,.2),(2,0,.4),(2.75,7,.25),(3.5,10,.3)]
def funk(s,pr=POP,v=1,tune='brass'):
    s.dr(FUNK,92*v); s.bs('slap',pr,FB,100*v); s.ch_('clav',pr,(.5,1.25,2.5,3.25),.18,78*v); s.ch_('mute',pr,(0,.75,1.5,2,2.75,3.5),.12,66*v,1); s.mel(tune,TUNE,92*v,0,1)
    s.n_('dr',0,49,1,105)
def tense(s,v=1,pr=TEN,beat=1):
    s.arp('pizz',pr,.5,.22,92*v,0,(0,2,1,2)); s.bs('bassoon',pr,[(0,12,.45),(1.5,12,.3),(2,19,.45),(3,18,.4)],96*v); s.ch_('trem',pr,(0,),3.8,60*v,0); s.bs('timp',pr,[(0,0,.6),(3.5,0,.3)],82*v)
    if beat: s.dr(dict(cl='x...x...x...x.x.',sh='o.x.o.x.o.x.o.x.'),64*v)
def sneaky(s,v=1):
    pr=[(36,C),(36,C),(41,F),(43,G)]; s.bs('abass',pr,[(0,0,.5),(1,7,.4),(2,4,.4),(3,7,.4)],96*v); s.arp('pizz',pr,.5,.22,78*v,0,(None or 0,1,2,1)); s.mel('marimba',[(72,.5),(None,.5),(76,.5),(74,.5),(72,.5),(69,.5),(67,1),(69,.5),(72,.5),(69,.5),(67,.5),(64,1),(None,1)],92*v,0,1); s.dr(dict(cl='....x.......x...',sh='x.o.x.o.x.o.x.o.',k='o.......o.......'),74*v)
def happy(s,v=1,pr=HAP,lead='whistle'):
    s.ch_('nylon',pr,(0,.5,.75,1.5,2,2.5,2.75,3.5),.22,84*v,1); s.bs('abass',pr,[(0,0,.8),(2,7,.7),(3.5,5,.3)],98*v); s.mel(lead,TUNE,88*v,0,1,1); s.arp('glock',pr,1,.5,56*v,2,(0,2,1,2)); s.dr(dict(k='x.......x.......',c='....x.......x...',t='x.x.x.x.x.x.x.x.'),80*v)
def fanfare(a,b,x,key):
    s=Sec(a,b,120,key); t=o(x)+.32
    for i in range(int((t-s.a)/.055)): s.n_('dr',s.a+i*.055,38,.1,44+i*60*.055/max(.3,t-s.a),1)
    s.n_('timp',o(x),43,.5,100,1); s.n_('hit',o(x),55,.4,92,1)
    for i in('brass','trumpet','strings'): [s.n_(i,t,m,2.0,112,1) for m in(60,64,67,72)]
    s.n_('timp',t,36,1.5,118,1); s.n_('dr',t,49,2,118,1); s.n_('tuba',t,36,1.5,108,1)
# ---- the story, in seconds of the original voice recording
s=Sec(0,5.8,112); funk(s)
s=Sec(5.8,11.1,112); s.hit(6.2,(45,52,57),('hit','strings'),1.0,116); tense(s,.95)
s=Sec(11.1,20.64,112); sneaky(s)
fanfare(20.64,23.56,21.2,0)
s=Sec(23.56,28.9,112); happy(s)
s=Sec(28.9,35.12,112); tense(s,1.05,DRK); s.hit(31.18,(33,45,52),('hit','timp'),1.2,112)
s=Sec(35.12,43.22,112); pr=[(33,Am),(38,Dm),(41,F),(43,G)]; s.bs('abass',pr,[(0,0,.5),(1,3,.4),(2,7,.4),(3,10,.4)],100); s.ch_('vibes',pr,(.5,2.5),.5,76,1); s.mel('clar',[(None,1),(69,.5),(72,.5),(71,.5),(69,.5),(68,1),(69,1),(None,3)],86,0,1); s.dr(dict(r='x...x.x.x...x.x.',sn='....x.......x...',k='x.........x.....'),70); s.hit(42.85,(60,65,69),('brass','glock'),.8,100)
s=Sec(43.22,45.06,132)
for i in range(30): s.n_('dr',i*.25,38,.1,46+i*3); s.n_('trem',i*.25,57+i//3,.3,60+i*2)
s.mel('xylo',[(72,.5),(74,.5),(76,.5),(77,.5),(79,.5),(81,.5),(83,.5)],84)
s=Sec(45.06,47.36,100); s.n_('dr',0,49,1,112)
for i,(m,d) in enumerate(((58,.62),(57,.62),(56,.62),(55,1.9))): t=[0,.62,1.24,1.86][i]+.42; s.n_('bone',t,m,d,112); s.n_('tuba',t,m-12,d,96); s.n_('mtrumpet',t,m+12,d,84)
s=Sec(47.36,57.85,108); tense(s,1,DRK); s.hit(49.35,(33,45,52),('hit','timp'),1.0,112); s.bs('cello',DRK,[(0,12,1.8),(2,15,1.8)],84); s.hit(55.46,(45,52,57,60),('strings','timp'),1.4,108)
s=Sec(57.85,62.88,76); s.mel('violin',[(76,1.5),(74,.5),(72,1),(71,1),(72,1.5),(69,.5),(68,2)],104,.2); s.ch_('piano',[(33,Am),(40,E7)],(0,1,2,3),.9,58); s.bs('cello',[(33,Am),(40,E7)],[(0,12,3.8)],84)
fanfare(62.88,64.16,63.2,2)
s=Sec(64.16,68.56,112,2); funk(s,HAP,.95,'sax')
s=Sec(68.56,75.42,112,2); tense(s,.9,TEN)
s=Sec(75.42,82.5,112,2); pr=[(41,F),(43,G),(45,Am),(48,C)]; s.ch_('piano',pr,(0,.5,1,1.5,2,2.5,3,3.5),.4,78,1); s.ch_('strings',pr,(0,),3.9,80,1); s.bs('fbass',pr,[(i*.5,0,.4) for i in range(8)],96); s.dr(dict(k='x...x...x...x...',h='x.x.x.x.x.x.x.x.',c='....x.......x...'),84); s.mel('flute',[(77,1),(79,1),(81,1),(84,1),(83,1),(81,1),(79,2)],84,4,1); s.hit(78.0,(60,64,67,72),('brass',),.9,108)
s=Sec(82.5,92.16,118,2); DIS=dict(k='x...x...x...x...',s='....X.......X...',o='..x...x...x...x.',h='x.x.x.x.x.x.x.x.',c='....x.......x...'); pr=[(41,F),(43,G),(40,Em),(45,Am)]; s.dr(DIS,90); s.bs('fbass',pr,[(i*.5,12*(i%2),.35) for i in range(8)],102); s.ch_('strings',pr,(0,1.5,3),.6,84,1); s.ch_('clean',pr,(.25,.75,1.25,1.75,2.25,2.75,3.25,3.75),.12,70,1); s.mel('brass',TUNE,86,8,1); s.hit(86.3,(60,64,67,72),('brass','glock'),1.2,114); s.hit(91.0,(60,64,67,72),('brass',),.9,110)
s=Sec(92.16,97.0,126,2); s.dr(dict(k='x..xx..xx..xx..x',s='o.ooX.oo.oooX.oo',t='xxxxxxxxxxxxxxxx',cow='x.x..x.xx.x..x.x',co='..x..xx...x..xx.'),90); pr=HAP; s.bs('slap',pr,[(0,0,.5),(.75,7,.3),(1.5,12,.3),(2,0,.4),(2.75,7,.3),(3.5,12,.3)],104); s.ch_('brass',pr,(0,.75,1.5,2.5,3.25),.25,98,1); s.mel('trumpet',TUNE,100,0,1); s.mel('whistle',TUNE,78,0,1,1); s.ch_('piano',pr,(0,.75,1.5,2.25,3,3.5),.3,80,1)
fanfare(97.0,98.6,97.3,4)
s=Sec(98.6,106.85,112,4); happy(s,1,POP,'flute'); s.hit(102.34,(60,64,67,72),('brass','strings','glock'),1.4,114)
s=Sec(106.85,108.42,100,4); [s.n_('trem',i*.25,48+i,.4,56+i*6) for i in range(12)]; [s.n_('dr',i*.125,38,.1,36+i*3.4) for i in range(24)]; [s.n_('harp',.6+i*.09,60+[0,2,4,7,9][i%5]+12*(i//5),.6,80) for i in range(18)]
s=Sec(108.42,115.36,112,4); pr=[(33,Am),(41,F),(36,C),(43,G)]; s.hit(108.42,(45,52,57,60,64),('hit','brass','strings'),2,120); s.ch_('strings',pr,(0,.5,.75,1.5,2,2.5,2.75,3.5),.3,92,0); s.ch_('choir',pr,(0,),3.9,92,1); s.ch_('brass',pr,(0,),1.6,92,0); s.bs('sbass',pr,[(0,0,.9),(1.5,0,.4),(2.5,0,.9)],100); s.bs('taiko',pr,[(0,12,.5),(.75,12,.3),(1.5,17,.5),(2,12,.5),(3,17,.3),(3.5,17,.3)],110); s.dr(dict(k='x.....x...x.....',s='........X.......',h='xoxoxoxoxoxoxoxo'),86); s.mel('trumpet',TUNE,86,0,1)
s=Sec(115.36,117.34,112,4); s.hit(115.98,(60,64,67,72),('brass','strings','glock'),1.2,118); [s.n_('glock',o(116.1)+i*.07,72+[0,4,7,12,16][i%5]+12*(i//5),.5,84,1) for i in range(10)]; s.dr(dict(k='x...x...x...x...',c='....x.......x...',t='x.x.x.x.x.x.x.x.'),84)
s=Sec(117.34,123.7,92); pr=[(41,(57,60,64,67)),(40,(55,59,62,67)),(38,(57,60,65,69)),(43,(57,59,65,67))]; s.ch_('rhodes',pr,(0,1.75,2.5),1.0,84); s.bs('fbass',pr,[(0,0,1.2),(1.75,7,.4),(2.5,12,.6),(3.5,5,.4)],96); s.dr(dict(k='x......x..x.....',sn='....X.......X...',h='x.xox.xox.xox.xo'),78,sw=.18); s.mel('vibes',[(None,1),(76,.5),(74,.5),(72,1),(69,1),(None,1),(71,.5),(72,.5),(74,2)],76,0,1)
s=Sec(123.7,134.27,116); funk(s,POP,1,'sbrass'); s.hit(125.42,(60,64,67,72),('brass',),.9,108); s.hit(132.4,(59,62,67,71),('brass',),.9,108)
s=Sec(134.27,139.95,104); pr=[(41,F),(43,G),(36,C),(45,Am)]; s.ch_('steel',pr,(0,.5,1.5,2,2.5,3.5),.45,82,1); s.bs('abass',pr,[(0,0,.9),(2,7,.8)],96); s.ch_('strings',pr,(0,),3.9,64,0); s.mel('glock',[(72,.5),(76,.5),(79,1),(None,2),(74,.5),(77,.5),(81,1),(None,2)],78,0,1); s.dr(dict(k='x.......x.......',cl='....x.......x...',sh='x.x.x.x.x.x.x.x.'),72); s.hit(138.75,(56,59,64),('hit',),.6,96)
s=Sec(139.95,149.85,104); pr=[(45,Am),(43,(59,62,67)),(41,F),(40,E7)]; s.arp('pizz',pr,.25,.2,80,1,(2,1,0,1)); s.bs('cello',pr,[(0,0,1.9),(2,0,1.9)],96); s.bs('timp',pr,[(0,-7,.5),(2.5,-7,.4)],80); s.mel('clar',[(76,1),(74,1),(72,1),(71,1),(72,1),(71,1),(69,1),(68,1)],82,4,1); s.dr(dict(cl='x..x..x.x..x..x.',k='x.......x.......'),70); [s.n_('strings',o(148.88)+i*.11,76-i*2,.3,96,1) for i in range(8)]
s=Sec(149.85,152.12,112); [s.n_('trem',i*.25,55+i//2,.4,62+i*4) for i in range(18)]; [s.n_('dr',i*.25,38,.1,40+i*4) for i in range(18)]; s.bs('abass',TEN,[(i,0,.4) for i in range(4)],92)
s=Sec(152.12,154.15,112); s.hit(152.12,(60,64,67,72),('brass','strings','glock'),2,120); s.bs('slap',HAP,FB,96); s.dr(FUNK,88)
s=Sec(154.15,156.95,100,2); s.mel('koto',[(69,.25),(70,.25),(74,.5),(76,.25),(77,.25),(76,.5),(74,.25),(70,.25),(69,.75),(65,.25),(64,.5),(69,1)],112,0,1); s.mel('shaku',[(81,1.5),(77,.5),(76,2)],96,.5); s.bs('taiko',[(45,Am)],[(0,0,.6),(1.5,0,.3),(2,5,.6),(3,0,.3),(3.5,5,.3)],116); s.ch_('strings',[(45,(57,62,64))],(0,),3.9,62)
s=Sec(156.95,163.95,128,2); pr=[(33,Am),(33,Am),(41,F),(40,E7)]; s.dr(dict(k='x...x...x...x...',c='....X.......X...',h='..x...x...x...xx',o='..x...x...x...x.'),96); s.bs('sbass',pr,[(i*.5+.0,0 if i%2 else 12,.35) for i in range(8)],104); s.mel('koto',[(69,.5),(70,.5),(74,.5),(76,.5),(77,.25),(76,.25),(74,.5),(70,.5),(69,.5)],112,0,1); s.ch_('sbrass',pr,(0,.75,1.5),.3,88,1); s.bs('taiko',pr,[(0,12,.5),(2.75,17,.4),(3.5,17,.3)],108)
for t in(157.12,158.7,160.3,161.42): s.hit(t,(57,64,69),('hit',),.6,104)
s=Sec(163.95,999,116); funk(s,POP,1.05,'brass'); s.hit(164.66,(60,64,67,72),('strings','glock'),1.4,116); s.hit(165.72,(60,65,69,72),('strings','trumpet'),1.2,112)
# last chord, right after "ciao"
fin=E['duration']-.12; EV[:]=[e for e in EV if e[2].type!='note_on' or e[0]<fin-.02]; s=Sec(0,999,116); s.a=fin-.01; s.ch={}
for c in range(16): used[c]=min(used[c],fin-.2)
for i in('brass','strings','piano','glock'): [s.n_(i,fin,m,3.2,112,1) for m in(60,64,67,72,76)]
s.n_('fbass',fin,36,3,112,1); s.n_('dr',fin,49,2,116,1); s.n_('dr',fin,36,1,116,1); s.n_('timp',fin,36,2,108,1)
# ---- play it
mf=mido.MidiFile(ticks_per_beat=960); tr=mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=500000)); last=0
for t,_,m in sorted(EV,key=lambda e:(e[0],e[1])): k=round(t*1920); tr.append(m.copy(time=max(0,k-last))); last=max(k,last)
mf.save(TMP/'m.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','.5','-r',str(R),'-o','synth.reverb.room-size=.45','-o','synth.reverb.level=.5','-o','synth.polyphony=512','-F',str(TMP/'m.wav'),SF,str(TMP/'m.mid')],check=True,capture_output=True)
def load(f,ch): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(f),'-ac',str(ch),'-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,ch).astype(float)
N=int(END*R); x=load(TMP/'m.wav',2)[:N]; x=np.pad(x,((0,N-len(x)),(0,0))); v=load(P/'assets/voice.wav',1)[:N,0]; v=np.pad(v,(0,N-len(v)))
# even out the sections (slow gain), then duck: a little everywhere while Rozy speaks, more in the band where words live
def env(a,ms): k=int(ms*R/1000); c=np.cumsum(np.pad(a**2,(k//2,k-k//2))); return np.sqrt(np.maximum(1e-12,(c[k:]-c[:-k])/k))[:len(a)]
e=env(x.mean(1),2600); ref=np.median(e[e>1e-3]); x*=np.clip((ref/np.maximum(e,1e-4))**.65,.3,2.6)[:,None]
sp=env(v,70); tgt=np.clip((20*np.log10(sp+1e-6)+42)/16,0,1); g=np.zeros(N//48+1); q=tgt[::48]; y=0
for i,z in enumerate(q): y+=(z-y)*(.09 if z>y else .0045); g[i]=y   # 11 ms down, 220 ms back up
g=np.interp(np.arange(N),np.arange(len(q))*48,g[:len(q)])[:,None]; sos=butter(2,[450,4200],'band',fs=R,output='sos'); mid=sosfilt(sos,x,axis=0); x=(x-mid*g*.42)*10**(-4.5*g/20)
def lufs(a):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac',str(a.shape[1]),'-i','-',str(TMP/'l.wav')],input=a.astype('<f4').tobytes(),check=True); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i',str(TMP/'l.wav'),'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
vl=lufs(np.stack([v,v],1)); x*=10**((vl-12.5-lufs(x))/20)
x[-int(.5*R):]*=np.linspace(1,0,int(.5*R))[:,None]; pk=np.abs(x).max(); x=np.tanh(x/.5)*.5 if pk>.5 else x
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(R),'-ac','2','-i','-','-b:a','192k',str(P/'assets/music.mp3')],input=x.astype('<f4').tobytes(),check=True)
A,B=env(v,250)[::R//4],env(x.mean(1),250)[::R//4]; m=A>.03; d=20*np.log10(A[m]/np.maximum(B[m],1e-6)); print('notes',sum(e[2].type=='note_on' for e in EV),'voice LUFS',vl,'music',round(lufs(x),1),'| voice above music while speaking: median',round(float(np.median(d)),1),'dB, worst 5%',round(float(np.percentile(d,5)),1))
import itertools
for s0 in range(0,int(END),10): z=x[s0*R:(s0+10)*R].mean(1); print(s0,round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1),end=' | ')
