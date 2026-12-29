"""The scene kit, 3D edition: same names and coordinates as kit.py, but every part is a picture rendered in Blender (parts3.py, bg3.py)
or one of the user's photos (photo.py). Each call notes what it needs in NEED; gen.py writes that to assets/3d/manifest.json."""
import json,math,random,hashlib,pathlib
from kit import K,at,P,R,C,EL,T,lg,rg,DEFS,shadow,confetti,VIG
HERE=pathlib.Path(__file__).resolve().parent.parent; PH=json.load(open(HERE/'assets/3d/photo.json')); NEED={}
def img(k,x,y,w,h,extra=''): return f'<image href="assets/3d/{k}.webp" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" {extra}/>'
def spr(kind,box,*args,res=1.5):
    k=kind+'-'+hashlib.md5(json.dumps(args).encode()).hexdigest()[:6] if args else kind
    if k not in NEED or NEED[k]['res']<res: NEED[k]=dict(kind=kind,args=list(args),box=list(box),res=res)
    return img(k,*box)
# ---------- sets
CL=dict(day=('#ffffff','#cfe4f5'),sunset=('#ffb27a','#8d3d6b'),night=('#4a4378','#2b2550'),dawn=('#fff0e6','#f0a9b6'),sakura=('#ffffff','#f6cfe0'))
def bg(n,*a,clouds=None,seed=1,op=1):
    k='bg-'+'-'.join(map(str,a)).replace('#',''); NEED[k]=dict(kind='bg',args=list(a)); o=f'<g id="{n}-bg" class="c">{img(k,-100,-140,1280,2200)}</g>'
    if clouds:
        r=random.Random(seed); c=CL[clouds][0]; o+=f'<g id="{n}-cl" class="j" opacity="{op}">'+''.join(f'<g transform="translate({x+r.randint(-60,60)} {y+r.randint(-30,30)}) scale({s})">{spr("cloud",(-240,-110,480,210),c,"",1+i%3)}</g>' for i,(x,y,s) in enumerate(((120,250,1.0),(800,130,.8),(1000,400,1.05),(330,480,.65))))+'</g>'
    return o
def rays(id,c1,c2,x=540,y=800,n=16,floor=0):
    """turning sunburst wall (one render, tinted here) and, if wanted, a studio floor in front of it"""
    k=f'ray-{c1[1:]}-{c2[1:]}'; NEED[k]=dict(kind='tint',args=[c1,c2]); NEED['bg-disc-0']=dict(kind='bg',args=['disc',0]); NEED['bg-disc-1']=dict(kind='bg',args=['disc',1])
    o=at(id,x,y,img(k,-1500,-1500,3000,3000))
    if floor: f=f'floor-{c1[1:]}'; NEED[f]=dict(kind='floor',args=[c1]); o+=img(f,-300,floor,1680,1000)
    return o
def split(c1,c2): return bg('sp'+c1[1:3],'split',c1,c2)
def inspect_bg(n): return bg(n,'workshop')
def beams(sid): return ''.join(f'<g id="{sid}-sp{i}" class="j">'+P(f'M{a-30} -120 h60 L{b+260} 1420 H{b-260}Z','url(#beam)',0,x='opacity=".55"')+EL(b,1420,260,52,'#fff3bd',0,x2='opacity=".35"')+'</g>' for i,(a,b) in enumerate(((60,300),(540,540),(1020,780))))
def crowd(y=1960,n=8):
    cs=[('#c98a5e','#d8433f','short','#1d1518'),('#d79a6c','#2f7fd6','side','#2a1c18'),('#c98a5e','#ef6a7a','tudung','#e86a8a'),('#bd7f55','#35a860','curly','#1d1518')]
    return ''.join(f'<g transform="translate({-10+i*158} {y+(i%3)*26}) scale(1.0)">'+spr('back',(-150,-330,300,420),*cs[i%4],res=1.1)+'</g>' for i in range(n))
# ---------- words
def tw(t,sz): return len(t)*sz*.5
def words(t,sz,f='#fff',back=None):
    f='#ffffff' if f=='#fff' else f; q=min(sz,250); s=sz/q; w=tw(t,q)+q*.5; i=spr('title',(-w/2,-q*.68,w,q*1.36),t,q,f,back,res=1.3); return f'<g transform="scale({s:.3f})">{i}</g>' if s!=1 else i
def title(id,x,y,t,sz=150,f='#fff',sw=26,r=0): sz=min(sz,int(900/(len(t)*.475))); return at(id,x,y,words(t,sz,f),1,r)
def SL(x,y,w,h,c,r=20,d=46,rim=1): return f'<g transform="translate({x+w/2} {y+h/2})">'+spr('slab',(-w/2-14,-h/2-14,w+28,h+36),w,h,c,r,d,rim,res=1.2)+'</g>'
def pill(id,x,y,t,sz=74,c='#ffd22e',f=K,r=0): w=len(t)*sz*.47+80; c='#ffffff' if c=='#fff' else c; f='#ffffff' if f=='#fff' else f; return at(id,x,y,spr('pill',(-w/2-16,-sz*.9,w+32,sz*2.0),t,sz,c,f,res=1.4),1,r)
def stamp(id,x,y,t,c='#d3202a',sz=110,r=-10,w=None): w=w or len(t)*sz*.49+90; return at(id,x,y,spr('stamp',(-w/2-16,-sz*.8,w+32,sz*1.7),t,c,sz,round(w),res=1.4),1,r)
def sign(id,x,y,t,c='#c62f35',sz=96,w=None,s=1): w=w or len(t)*sz*.48+110; return at(id,x,y,spr('sign',(-w/2-20,-sz*.8-700,w+40,sz*1.7+730),t,c,sz,round(w),res=1.2),s)
# ---------- cars: the user's own pictures. face = which way the car points
WD=dict(myvi=560,bezza=590,alza=580,civic=630,stepwgn=650,alphard=650,vellfire=650); FACE=dict(myvi=-1,alza=-1,bezza=1,civic=1,stepwgn=1,alphard=1,vellfire=1)
LAMP=dict(alza=((.07,.46),(.48,.42)),myvi=((.05,.46),(.42,.48)),bezza=((.64,.49),(.96,.50)),alphard=((.50,.47),(.94,.46)),vellfire=((.52,.45),(.95,.46)),stepwgn=((.95,.53),),civic=((.07,.40),(.46,.42)))
def car(id,x,y,m,c='',s=1,flip=0,plate='',cover=''):
    w=WD[m]; h=w*PH[m]['h']/PH[m]['w']; red=m=='civic'; f=FACE[m]
    gl=''.join(C(-w/2+a*w,-h+b*h+8,46 if red else 60,f'url(#{"glowr" if red else "glow"})',0) for a,b in LAMP[m])
    if not red: gl+=''.join(P(f'M{-w/2+a*w:.0f} {-h+b*h+8:.0f} l{f*470} -46 v190Z',f'url(#{"lampg" if f<0 else "lampr"})',0,x='opacity=".6"') for a,b in LAMP[m][:1 if f<0 else None][-1:])
    return f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="j" data-face="{f}">'+EL(0,-6,w*.53,40,'url(#sh)')+EL(0,-10,w*.44,24,'url(#sh)')+f'<g id="{id}-b" class="j">{img("ph-"+m,-w/2,-h+8,w,h)}{cover}</g><g id="{id}-lamp" class="j" opacity="0">{gl}</g></g></g>'
DEFS+=lg('lampr',(0,'#fff3b0',.75),(1,'#fff3b0',0),v=0)
def front(id,x,y,m,c='',s=1):
    w=740; h=w*PH[m]['h']/PH[m]['w']; red=m=='civic'
    return f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="j">'+EL(0,-10,w*.54,52,'url(#sh)')+EL(0,-14,w*.44,30,'url(#sh)')+img('ph-'+m,-w/2,-h+8,w,h)+f'<g class="{id}-l" opacity="0">'+''.join(C(-w/2+a*w,-h+b*h+8,80,f'url(#{"glowr" if red else "glow"})',0) for a,b in LAMP[m])+'</g></g></g>'
# ---------- people. photo heads: chin position and size inside the picture; the picture itself is never altered
HD=dict(rozy=dict(chin=908,cx=330,k=.385),jun=dict(chin=553,cx=235,k=.60),naim=dict(chin=505,cx=200,k=.66))
def person(id,x,y,s=1,skin='#c98a5e',shirt='#23202a',txt='',pants='#33313c',hair='short',hc='#1d1518',faces=('smile',),held_l='',held_r='',glasses=0,tc='#ffffff',back='',legs=1,photo=''):
    hexw=lambda c:'#ffffff' if c=='#fff' else c
    leg=lambda k,q: f'<g transform="translate({q*46} -404)"><g id="{id}-{k}" class="j">'+spr('leg',(-80,-60,160,470),pants,q,res=1.3)+'</g></g>'
    arm=lambda k,f,q,held: f'<g transform="translate({q*96} -622)"><g id="{id}-{k}" class="j">'+f'<g transform="translate(0 132)"><g id="{id}-{f}" class="j">'+held+spr('fa',(-60,-40,120,230),skin,q,res=1.6)+'</g></g>'+spr('ua',(-60,-60,120,230),shirt,skin,q,res=1.6)+'</g></g>'
    emo=dict(sad=f'<g transform="translate(118 -190)">{spr("drop",(-30,-45,60,90))}</g>',shock=f'<g transform="translate(138 -250) rotate(12) scale(1.25)">{spr("bang",(-90,-95,180,175))}</g>')
    if photo:
        h=HD[photo]; p=PH[photo]; hd=f'<g id="{id}-nod" class="j">'+img('ph-'+photo,-h['cx']*h['k'],-h['chin']*h['k']-4,p['w']*h['k'],p['h']*h['k'])+'</g>'+''.join(f'<g id="{id}-{f}" opacity="{1 if i==0 else 0}">{emo.get(f,"")}</g>' for i,f in enumerate(faces))
        lid=''
    else:
        H=lambda f: spr('head',(-150,-300,300,400),skin,hair,hc,f,res=1.7)
        hd=f'<g id="{id}-nod" class="j"><g transform="scale(1.22)">'+''.join(f'<g id="{id}-{f}" opacity="{1 if i==0 else 0}">{H("grin" if f=="talk" else f)}</g>' for i,f in enumerate(faces))+f'<g id="{id}-lid" opacity="0">{H("lid")}</g></g></g>'
    head=f'<g transform="translate(0 -698)"><g id="{id}-head" class="j">{back}{hd}</g></g>'
    tor=spr('torso',(-150,-770,300,400),shirt,txt,hexw(tc),None if photo else skin,pants,res=1.6)
    return f'<g transform="translate({x} {y}) scale({s})">'+(EL(0,0,170,30,'url(#sh)') if legs else '')+f'<g id="{id}" class="j">'+(leg('ll',-1)+leg('lr',1) if legs else '')+f'<g transform="translate(0 -400)"><g id="{id}-top" class="j"><g transform="translate(0 400)">'+(head+tor if photo else tor+head)+arm("al","fl",-1,held_l)+arm("ar","fr",1,held_r)+'</g></g></g></g></g>'
ROZY=dict(skin='#c07a50',shirt='#26232d',txt='ROZY',pants='#46527a',photo='rozy')
JUN=dict(skin='#cf9a7c',shirt='#2f7fd6',txt='JUN',pants='#4a4f66',photo='jun')
NAIM=dict(skin='#96664e',shirt='#1f9a63',txt='NAIM',pants='#3a4260',photo='naim')
AIMAN=dict(skin='#cf9266',shirt='#e8901e',txt='AIMAN',pants='#33405e',hair='curly',hc='#1d1518')
# ---------- props
def coin(r=40,t='RM',a=26): return f'<g transform="scale({r/100})">{spr("coin",(-116,-116,232,232),a,res=.9)}</g>'
def note(w=150,c='',b=9): return f'<g transform="scale({w/150})">{spr("note",(-90,-60,180,120),b,res=1.6)}</g>'
def stack(n=4,w=170): return f'<g transform="scale({w/170})">{spr("stack",(-90,-n*27-20,180,n*27+40),n)}</g>'
def WING(): return spr('wing',(-250,-150,500,240))
def bank(id,x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})">'+EL(0,0,420,44,'url(#sh)')+f'<g id="{id}" class="j">{spr("bank",(-350,-520,700,540),"base")}<g id="{id}-roof" class="j">{spr("bank",(-360,-720,720,250),"roof")}</g><g id="{id}-eyes" class="j" opacity="0">{spr("bank",(-160,-530,320,150),"eyes")}</g></g></g>'
def paper(t,w=360,h=470,lines=6,c='#c62f35'): return spr('paper',(-w/2-20,-h/2-20,w+40,h+40),t,w,h,lines,c)
def cross(id,x,y,s=1): return at(id,x,y,spr('cross',(-190,-190,380,380),res=2),s)
def tick(id,x,y,s=1): return at(id,x,y,spr('tick',(-210,-190,440,380),res=1.8),s)
def chain(x1,y1,x2,y2,n=8,sag=60):
    L=math.hypot(x2-x1,y2-y1)+sag*.6; n=max(3,round(L/40)); o=''
    for i in range(n):
        t=(i+.5)/n; x=x1+(x2-x1)*t; y=y1+(y2-y1)*t+math.sin(t*math.pi)*sag; a=math.degrees(math.atan2((y2-y1)+math.cos(t*math.pi)*math.pi*sag,x2-x1)); o+=f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">{spr("link3",(-46,-30,92,60),i%2)}</g>'
    return o
def ball(r=130,t='HUTANG'): return EL(0,r*.98,r*1.1,r*.2,'url(#sh)')+f'<g transform="scale({r/100})">{spr("ball",(-106,-165,212,275),t,res=2)}</g>'
def magnifier(r=150): return f'<g transform="scale({r/100})">{spr("magnifier",(-120,-120,330,330),res=1.8)}</g>'
def tag(id,x,y,num,lbl='',c='#ffd22e',s=1,w=470): return at(id,x,y,spr('tag',(-w/2-16,-230,w+32,400),c,w,res=1.6)+T(0,-20,46,lbl,'#2b1117' if c!='#e5383b' else '#ffffff',0)+T(0,104,122,num,'#ffffff',20,id=id+'-n'),s)
def bubble(w,h,t,sz=70,tail=-1,c=''): return spr('bubble',(-100,-100,200,250),t)
def arrow(c='#ffd22e'): return spr('arrow',(-136,-100,292,200),c)
def burst(c='#ffd22e',c2='#ffffff',n=14,r=230): c2='#ffffff' if c2=='#fff' else c2; return f'<g transform="scale({r/230})">{spr("star",(-246,-246,492,492),c,c2,n,res=1.7)}</g>'
def rain(cls,what,n=14,seed=5):
    r=random.Random(seed); return ''.join(f'<g transform="translate({int(60+960*((i*.618)%1))} 0) scale({r.choice([.7,.9,1.1])})"><g class="{cls} j">{what}</g></g>' for i in range(n))
SWAP=lambda id,x,y,s=1: at(id,x,y,spr('swap',(-136,-136,272,272),res=1.6),s)
KEYS=lambda: spr('key',(-60,-60,120,200))
