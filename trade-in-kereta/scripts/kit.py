"""Painted-cartoon SVG parts for full-screen scenes (1080x1920). Every part draws around its own 0,0 (feet / ground centre) and is
placed with at(); the inner group carries the id, so anim code always moves it from an identity transform."""
import math,random
K='#1b1318'
def at(id,x,y,inner,s=1,r=0,op=None): return f'<g transform="translate({x} {y})'+(f' rotate({r})' if r else '')+(f' scale({s})' if s!=1 else '')+f'"><g id="{id}" class="j"'+(f' opacity="{op}"' if op is not None else '')+f'>{inner}</g></g>'
def P(d,f='none',w=7,s=K,x=''): return f'<path d="{d}" fill="{f}"'+(f' stroke="{s}" stroke-width="{w}"' if w else ' stroke="none"')+f' {x}/>'
def R(x,y,w,h,f,r=0,sw=7,s=K,x2=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"'+(f' stroke="{s}" stroke-width="{sw}"' if sw else '')+f' {x2}/>'
def C(x,y,r,f,sw=7,s=K,x2=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"'+(f' stroke="{s}" stroke-width="{sw}"' if sw else '')+f' {x2}/>'
def EL(x,y,rx,ry,f,sw=0,s=K,x2=''): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}"'+(f' stroke="{s}" stroke-width="{sw}"' if sw else '')+f' {x2}/>'
def T(x,y,sz,t,f='#fff',sw=None,s=K,a='middle',id='',x2=''):
    sw=sz*.17 if sw is None else sw
    return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{f}" text-anchor="{a}"'+(f' id="{id}"' if id else '')+(f' stroke="{s}" stroke-width="{sw:.0f}"' if sw else '')+f' {x2}>{t}</text>'
def lg(id,*st,v=1): return f'<linearGradient id="{id}" x1="0" y1="0" x2="{0 if v else 1}" y2="{1 if v else 0}">'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in st)+'</linearGradient>'
def rg(id,*st): return f'<radialGradient id="{id}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in st)+'</radialGradient>'
DEFS=''.join([
 lg('sunset',(0,'#3b1f5e'),(.35,'#a63a63'),(.62,'#f2743c'),(.85,'#ffc15e'),(1,'#ffe39a')),
 lg('day',(0,'#2f8fe0'),(.55,'#8fd0f7'),(1,'#e8f7ff')), lg('night',(0,'#060b24'),(.6,'#152a5e'),(1,'#33508f')),
 lg('storm',(0,'#211a33'),(.6,'#554a78'),(1,'#9a88a8')), lg('dawn',(0,'#4a5fb0'),(.5,'#f59ab0'),(1,'#ffe2b0')),
 lg('sakura',(0,'#6db4ea'),(.5,'#f7c4d8'),(1,'#fff0ea')), lg('teal',(0,'#0d3b46'),(1,'#2c8b8b')),
 lg('road',(0,'#6d6470'),(1,'#3b343f')), lg('grass',(0,'#7fb545'),(1,'#3c7430')), lg('grassn',(0,'#2f5a4a'),(1,'#142e2c')), lg('sea',(0,'#4aa9c9'),(1,'#125a80')),
 lg('floor',(0,'#e9e2da'),(1,'#a99c97')), lg('floord',(0,'#4d5673'),(1,'#1e2238')), lg('wall',(0,'#f7f2ea'),(1,'#d9cfc4')), lg('walld',(0,'#1f2a48'),(1,'#39486f')),
 lg('gold',(0,'#fff0a0'),(.45,'#ffc72e'),(1,'#d38708')), lg('curt',(0,'#7d0f20'),(1,'#b81e2e')), lg('steel',(0,'#e8eef5'),(1,'#8a97aa')),
 lg('glass',(0,'#26384f'),(1,'#7fb4d2')), lg('bshade',(0,'#ffffff',.28),(.35,'#ffffff',0),(.62,'#000000',0),(1,'#000000',.42)),
 lg('beam',(0,'#fff6c8',.75),(1,'#fff6c8',0)), lg('wood',(0,'#b97a45'),(1,'#7a4a28')), lg('paper',(0,'#fffaf0'),(1,'#ecdcc0')),
 lg('vtop',(0,'#000',.42),(1,'#000',0)), lg('vbot',(0,'#000',0),(1,'#000',.5)),
 rg('glow',(0,'#fff7d0',1),(.3,'#ffe28a',.65),(1,'#ffcf5a',0)), rg('glowb',(0,'#e0f6ff',.95),(1,'#7fc8ff',0)), rg('glowr',(0,'#ff5a4a',.85),(1,'#ff2a2a',0)), rg('sh',(0,'#000',.45),(.7,'#000',.28),(1,'#000',0))])
def shadow(w,h=26): return EL(0,0,w,h,'url(#sh)')
# ---------- backgrounds
def cloud(x,y,s,c=('#fff','#dfe9f5'),id=None):
    p='M-150 30 Q-190 28 -186 -6 Q-180 -40 -140 -36 Q-128 -92 -66 -88 Q-30 -130 26 -104 Q70 -124 98 -78 Q150 -84 156 -40 Q196 -34 188 4 Q184 32 150 30 Z'
    i=P(p,c[1],0)+P('M-140 4 Q-176 0 -170 -14 Q-160 -40 -132 -34 Q-122 -90 -66 -84 Q-30 -126 24 -100 Q66 -118 92 -74 Q140 -80 146 -44 Q120 -54 96 -34 Q70 -66 30 -46 Q-10 -70 -44 -34 Q-90 -44 -100 -8 Q-120 -16 -140 4Z',c[0],0)
    return f'<g transform="translate({x} {y}) scale({s})">'+(f'<g id="{id}" class="j">{i}</g>' if id else i)+'</g>'
CL=dict(day=('#ffffff','#cfe4f5'),sunset=('#ffb27a','#8d3d6b'),night=('#3c5795','#22376f'),storm=('#75688f','#3d3457'),dawn=('#fff0e6','#f0a9b6'),sakura=('#ffffff','#f6cfe0'))
def sky(sid,k,seed=1,h=1920):
    r=random.Random(seed); o=R(-300,-300,1680,h+300,f'url(#{k})',sw=0)
    if k in('night',): o+=''.join(C(r.randint(-100,1180),r.randint(-60,900),r.choice([2,2,3,4]),'#fff',0,x2=f'opacity="{r.choice([.5,.8,1])}"') for _ in range(60))+P('M820 210 A92 92 0 1 0 900 330 A74 74 0 1 1 820 210Z','#fff3c4',0)
    if k in('sunset','dawn'): o+=C(560,900,430,'url(#glow)',0)+C(560,900,96,'#fff6d2',0)
    if k in('day','sakura'): o+=C(880,220,360,'url(#glow)',0)+C(880,220,72,'#fffbe0',0)
    o+=f'<g id="{sid}-cl" class="j">'+''.join(cloud(x+r.randint(-60,60),y+r.randint(-40,40),s,CL[k]) for x,y,s in((140,300,1.3),(760,170,1.0),(1010,470,1.45),(330,560,.95),(-40,760,1.2),(720,720,.8)))+'</g>'
    return o
def hills(y,cs=('#6a5b8c','#4f7a4a','#3d6a35')):
    return P(f'M-300 {y} L-120 {y-120} Q20 {y-250} 170 {y-130} Q300 {y-300} 470 {y-140} Q640 {y-280} 780 {y-120} Q920 {y-260} 1100 {y-110} L1380 {y} V{y+400} H-300Z',cs[0],0)+P(f'M-300 {y} Q-40 {y-150} 240 {y-50} Q520 {y-150} 760 {y-40} Q1000 {y-140} 1380 {y-20} V{y+400} H-300Z',cs[1],0)
def tree(x,y,s=1,c=('#5c9a3c','#3d6f2d')): return f'<g transform="translate({x} {y}) scale({s})">'+P('M-14 0 L-10 -120 L10 -120 L14 0Z','#6b4630',6)+P('M-90 -110 Q-130 -160 -84 -196 Q-90 -262 -20 -262 Q30 -300 72 -246 Q130 -236 104 -176 Q130 -118 70 -104 Q0 -84 -90 -110Z',c[1],6)+P('M-70 -150 Q-96 -190 -58 -206 Q-56 -250 -10 -248 Q30 -276 56 -236 Q90 -226 72 -196 Q20 -220 -10 -186 Q-46 -190 -70 -150Z',c[0],0)+'</g>'
def palm(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})">'+P('M-12 0 Q0 -180 26 -330 L44 -328 Q24 -170 16 0Z','#8a5e3c',6)+''.join(P(f'M34 -330 Q{34+dx*.5} {-330+dy-60} {34+dx} {-330+dy} Q{34+dx*.5} {-330+dy-14} 34 -330Z','#4c8c3a',6) for dx,dy in((-170,40),(-130,-60),(-30,-130),(100,-90),(190,10),(130,90),(-90,110)))+'</g>'
def city(y,c='#3e3a63',lit='#ffd879',seed=3,h=1.0):
    r=random.Random(seed); o='';x=-260
    while x<1360:
        w=r.randint(80,150);H=int(r.randint(160,430)*h); o+=R(x,y-H,w,H+20,c,sw=0)
        for i in range(int(w//30)):
            for j in range(int(H//44)):
                if r.random()<.5: o+=R(x+12+i*28,y-H+18+j*42,13,20,lit,sw=0,x2=f'opacity="{r.choice([.35,.6,.9])}"')
        x+=w+r.randint(-6,14)
    return o
def road(y,w0=46,w1=760,cx=540,grass='grass',id='',bend=0):
    o=R(-300,y,1680,2300-y,f'url(#{grass})',sw=0)+P(f'M{cx-w0} {y} L{cx+w0} {y} L{cx+w1} 2100 L{cx-w1} 2100Z','url(#road)',7)
    o+=P(f'M{cx-w0+6} {y} L{cx-w1+70} 2100 L{cx-w1+30} 2100Z M{cx+w0-6} {y} L{cx+w1-70} 2100 L{cx+w1-30} 2100Z','#f3ecdc',0)
    H=2100-y; ds=''
    for i in range(9):
        a=(i/9)**2.1;b=((i+.5)/9)**2.1; ya,yb=y+H*a,y+H*b; wa,wb=2+16*a,2+16*b
        ds+=P(f'M{cx-wa} {ya:.0f} L{cx+wa} {ya:.0f} L{cx+wb} {yb:.0f} L{cx-wb} {yb:.0f}Z','#f3ecdc',0)
    r=random.Random(5)
    return o+(f'<g id="{id}">{ds}</g>' if id else ds)+''.join(P(f'M{(a:=r.randint(-60,1100))} {(b:=r.randint(int(y+H*.3),1880))} l{r.randint(12,36)} {r.randint(-8,10)} l{r.randint(8,22)} {r.randint(-10,14)}','none',3,'#2b252f','opacity=".5"') for _ in range(16))
def flatroad(y,c='url(#road)'):
    return R(-300,y,1680,2300-y,c,sw=0)+R(-300,y-6,1680,16,'#cfc6c0',sw=5)+''.join(P(f'M{x} {y+150} h150 l-20 30 h-150Z','#f3ecdc',0) for x in range(-260,1400,300))
def showroom(day=1):
    o=R(-300,-300,1680,1600,'url(#wall)' if day else 'url(#walld)',sw=0)
    for x in(-190,130,450,770,1090):
        o+=R(x,330,290,790,'url(#day)' if day else 'url(#night)',sw=9)+(P(f'M{x} 1000 q80 -120 150 -60 q80 -80 140 20 V1118 H{x}Z','#79a95a' if day else '#243b56',0))+P(f'M{x+30} 1110 L{x+190} 340 h50 L{x+80} 1110Z','#fff',0,x='opacity=".28"')
    o+=R(-300,190,1680,90,'#efe6da' if day else '#2a3558',sw=7)
    for x in(80,400,720,1040): o+=P(f'M{x-50} 196 h100 l-14 34 h-72Z','#3a3340',6)+P(f'M{x-36} 230 h72 L{x+190} 1250 H{x-190}Z','url(#beam)',0,x='opacity=".45"')
    return o+R(-300,1120,1680,1200,'url(#floor)' if day else 'url(#floord)',sw=8)+''.join(P(f'M540 700 L{x} 2300','none',3,'#fff','opacity=".35"') for x in())+''.join(P(f'M{540+(x)*.55:.0f} 1124 L{540+x*2.4:.0f} 2300','none',4,'#fff' if day else '#8fa3d8','opacity=".4"') for x in range(-900,1000,220))+''.join(P(f'M-300 {y} H1400','none',4,'#fff' if day else '#8fa3d8','opacity=".35"') for y in(1190,1300,1470,1710))
def workshop():
    o=R(-300,-300,1680,1600,'url(#walld)',sw=0)+''.join(P(f'M-300 {y} H1400','none',4,'#182240','opacity=".6"') for y in range(260,1200,90))
    o+=R(60,430,340,300,'#8a5e3c',10)+''.join(f'<g transform="translate({x} {y}) rotate({r})">'+R(-10,-60,20,120,'url(#steel)',6,5)+C(0,-62,24,'url(#steel)',5)+C(0,-70,10,'#8a5e3c',0)+'</g>' for x,y,r in((130,560,0),(200,570,12),(270,556,-8),(335,570,4)))
    o+=R(730,500,300,250,'#b8322c',12)+''.join(R(750,520+i*56,260,42,'#d6473d',6,5)+R(850,535+i*56,60,10,'#eee',4,0) for i in range(4))
    for x in(250,830): o+=P(f'M{x} -300 V150','none',8)+P(f'M{x-70} 200 Q{x-60} 140 {x} 136 Q{x+60} 140 {x+70} 200Z','#ffb42e',7)+P(f'M{x-60} 204 h120 L{x+330} 1260 H{x-330}Z','url(#beam)',0,x='opacity=".6"')
    return o+R(-300,1180,1680,1100,'url(#floord)',sw=8)+P('M-300 1240 H1400','none',22,'#ffc72e')+P('M-300 1240 H1400','none',22,K,'stroke-dasharray="40 40"')
def stage(sid):
    o=R(-300,-300,1680,2300,'#2a0a18',sw=0)
    for i,x in enumerate(range(-240,1400,120)): o+=P(f'M{x} -200 H{x+120} Q{x+104} 600 {x+120} 1300 H{x} Q{x+16} 600 {x} -200Z','url(#curt)',5,'#5a0a16')+P(f'M{x+46} -200 Q{x+40} 600 {x+48} 1290','none',14,'#e2454f','opacity=".35"')
    o+=P('M-300 -200 H1400 V130 Q1250 260 1100 130 Q960 270 820 130 Q680 270 540 130 Q400 270 260 130 Q120 270 -20 130 Q-160 260 -300 130Z','#c02235',8)
    o+=P('M-300 1240 H1400 V2300 H-300Z','url(#wood)',9)+''.join(P(f'M{540+x*.6:.0f} 1244 L{540+x*1.9:.0f} 2300','none',4,'#5a3318') for x in range(-1100,1200,170))
    for i,(a,b) in enumerate(((60,300),(540,540),(1020,780))): o+=f'<g id="{sid}-sp{i}" class="j">'+P(f'M{a-30} -120 h60 L{b+260} 1420 H{b-260}Z','url(#beam)',0)+EL(b,1420,260,52,'#fff3bd',0,x2='opacity=".55"')+'</g>'
    return o
def crowd(y=1960,c='#120a16',n=9): return ''.join(f'<g transform="translate({-40+i*145} {y+(i%3)*24})">'+C(0,-120,52,c,0)+P('M-86 60 Q-86 -66 0 -70 Q86 -66 86 60Z',c,0)+'</g>' for i in range(n))
def rays(id,c1,c2,x=540,y=800,n=16):
    return R(-300,-300,1680,2520,c1,sw=0)+at(id,x,y,''.join(P(f'M0 0 L{math.cos(a)*2200:.0f} {math.sin(a)*2200:.0f} L{math.cos(a+math.pi/n)*2200:.0f} {math.sin(a+math.pi/n)*2200:.0f}Z',c2,0) for a in[i*2*math.pi/n for i in range(n)]))
def house():
    return sky('hs','day',4)+hills(1130,('#8fb7c9','#6fa552'))+R(-300,1130,1680,1200,'url(#grass)',sw=0)+P('M120 1130 L960 1130 L1400 2100 H-320Z','#cfc6bd',7)+R(470,640,560,500,'#fff1d8',0)+P('M420 650 L750 430 L1090 650Z','#c4502f',9)+P('M470 650 h560','none',7)+R(540,740,150,150,'url(#day)',8)+P('M615 740 v150 M540 815 h150','none',7)+R(810,800,150,336,'#8a4b2a',8)+C(930,970,10,'#ffc72e',4)+P('M-20 700 L480 660 L480 700 L-20 744Z','#8f3a22',8)+R(10,740,26,400,'#e8e0d4',4)+R(420,704,26,430,'#e8e0d4',4)+tree(1060,1160,1.25)+tree(-30,1150,1.0)
def bankstreet(k='day'): return sky('bk',k,8)+city(1120,'#7f93b8' if k=='day' else '#2c2848','#fff' if k=='day' else '#ffd879',4,1.1)+R(-300,1120,1680,1200,'#b9b0ac' if k=='day' else '#4c4560',sw=8)+''.join(P(f'M{540+x*.6:.0f} 1124 L{540+x*2.2:.0f} 2300','none',4,'#8c8380','opacity=".6"') for x in range(-1000,1100,200))+P('M-300 1260 H1400 M-300 1460 H1400 M-300 1760 H1400','none',4,'#8c8380','opacity=".6"')
VIG=R(-300,-300,1680,620,'url(#vtop)',sw=0)+R(-300,1240,1680,980,'url(#vbot)',sw=0)
# ---------- cars (side view, facing left, ground at y=0)
CARS=dict(
myvi=('M-245 -60 L-248 -110 Q-246 -138 -205 -146 L-135 -156 L-62 -222 Q-50 -232 -28 -234 L130 -234 Q160 -234 178 -214 L222 -150 Q244 -140 246 -110 L248 -62 Q248 -44 232 -44 L-230 -44 Q-245 -44 -245 -60Z',['M-118 -158 L-56 -214 Q-48 -220 -34 -220 L28 -220 L28 -158Z','M44 -158 L44 -220 L126 -220 Q146 -220 156 -206 L188 -158Z'],-158,158,52,[36],248,-148),
bezza=('M-275 -60 L-278 -108 Q-275 -134 -232 -142 L-150 -152 L-78 -212 Q-62 -224 -36 -226 L70 -226 Q100 -226 122 -210 L186 -158 L258 -148 Q276 -142 278 -112 L278 -62 Q278 -44 262 -44 L-260 -44 Q-275 -44 -275 -60Z',['M-132 -154 L-70 -204 Q-58 -212 -40 -212 L6 -212 L6 -154Z','M22 -154 L22 -212 L72 -212 Q94 -212 108 -200 L158 -154Z'],-180,180,52,[14],278,-144),
alza=('M-295 -60 L-298 -112 Q-294 -140 -250 -150 L-172 -162 L-84 -236 Q-68 -248 -44 -250 L210 -250 Q238 -250 250 -228 L282 -160 Q296 -148 297 -116 L297 -62 Q297 -44 280 -44 L-280 -44 Q-295 -44 -295 -60Z',['M-150 -164 L-74 -228 Q-64 -236 -46 -236 L-2 -236 L-2 -164Z','M14 -164 V-236 H128 V-164Z','M144 -164 V-236 H204 Q222 -236 230 -220 L254 -164Z'],-190,196,54,[6,136],297,-152),
civic=('M-305 -58 L-308 -98 Q-304 -124 -256 -134 L-150 -148 L-70 -200 Q-50 -212 -20 -214 L70 -214 Q120 -214 170 -188 L262 -146 Q296 -140 304 -112 L306 -60 Q306 -42 290 -42 L-288 -42 Q-305 -42 -305 -58Z',['M-128 -150 L-60 -192 Q-46 -200 -24 -200 L14 -200 L14 -150Z','M30 -150 V-200 H70 Q112 -200 152 -180 L204 -150Z'],-200,196,58,[22],306,-136),
stepwgn=('M-292 -60 L-296 -128 Q-292 -158 -262 -168 L-226 -176 L-166 -282 Q-156 -298 -130 -300 L262 -300 Q288 -300 290 -272 L296 -120 L296 -62 Q296 -44 280 -44 L-276 -44 Q-292 -44 -292 -60Z',['M-204 -180 L-150 -274 Q-144 -284 -128 -284 L-64 -284 L-64 -180Z','M-48 -180 V-284 H116 V-180Z','M132 -180 V-284 H262 Q272 -284 273 -272 L276 -180Z'],-200,200,54,[-56,124],296,-164),
alphard=('M-322 -60 L-328 -150 Q-326 -186 -286 -192 L-232 -198 L-160 -290 Q-148 -306 -120 -308 L290 -308 Q318 -306 320 -278 L326 -130 L326 -62 Q326 -44 308 -44 L-304 -44 Q-322 -44 -322 -60Z',['M-206 -200 L-144 -282 Q-136 -292 -118 -292 L-46 -292 L-46 -200Z','M-30 -200 V-292 H150 V-200Z','M166 -200 V-292 H288 Q302 -292 303 -278 L306 -200Z'],-222,216,58,[-38,158],326,-186))
def car(id,x,y,m,c,s=1,flip=0,plate='',cover=''):
    d,wins,wf,wr,r,lines,L,by=CARS[m]
    def wh(n,xx):
        sp=''.join(f'<path d="M0 0 L{math.cos(a)*r*.6:.0f} {math.sin(a)*r*.6:.0f}" stroke="#aeb8c6" stroke-width="{r*.2:.0f}"/>' for a in[i*2*math.pi/5 for i in range(5)])
        return C(xx,-r+2,r+13,K,0)+f'<g transform="translate({xx} {-r+2})"><g id="{id}-w{n}" class="j">'+C(0,0,r,'#2b262d',6)+C(0,0,r*.66,'#e8edf3',5)+sp+C(0,0,r*.15,'#59616e',0)+'</g></g>'
    dark=m in('alphard',)
    b=f'<clipPath id="{id}-c"><path d="{d}"/></clipPath>'+P(d,c,0)+f'<g clip-path="url(#{id}-c)">'+R(-L-10,-320,2*L+20,300,'url(#bshade)',sw=0)+P(f'M{-L} {by+16} Q0 {by+4} {L} {by+14} L{L} {by+28} Q0 {by+18} {-L} {by+30}Z','#fff',0,x='opacity=".5"')+R(-L-4,-72,2*L+8,40,K,sw=0,x2='opacity=".55"')+'</g>'
    b+=''.join(P(w,'url(#glass)',6)for w in wins)+f'<g opacity=".45">'+P(f'M{wins and -20} {by-6} l40 -52 h22 l-40 52Z M80 {by-6} l40 -52 h12 l-40 52Z','#fff',0)+'</g>'
    b+=''.join(P(f'M{l} {by-4} V-56','none',4) for l in lines)+''.join(R(l+18,by+32,38,10,'#f3f3f3',4,3) for l in lines)
    b+=P(d,'none',9)
    fl=-L
    b+=P(f'M{fl+2} {by+34} L{fl+62} {by+20} L{fl+72} {by+36} L{fl+4} {by+56}Z','#fff6c0',5)+P(f'M{L-4} {by+20} L{L-34} {by+18} L{L-36} {by+58} L{L-3} {by+60}Z','#e6262e',5)
    if m=='alphard': b+=P(f'M{fl-2} {by+62} h52 l-6 64 h-48Z','url(#steel)',5)+P(f'M{fl+4} {by+78} h42 M{fl+3} {by+94} h41 M{fl+2} {by+110} h40','none',5)+P(f'M-30 -192 H150 L166 -204 H306','none',7,'#f4f7fb')
    if m=='civic': b+=P(f'M210 -170 L300 -176 L302 -162 L236 -156Z',K,4)+P(f'M{fl+2} -78 h60 l-14 24 h-46Z',K,0)
    if m in('stepwgn',): b+=P(f'M{fl} {by+66} h46 v16 h-46Z',K,0)
    b+=P(f'M{wins and int(wins[0].split()[0][1:])+4} {by-2} q-34 -4 -34 -24 q20 -8 34 6Z',c,5)
    if plate: b+=f'<g transform="translate({-6} -92)'+(' scale(-1 1)' if flip else '')+'">'+T(0,18,44,plate,'#fff',9)+'</g>'
    b+=wh(1,wf)+wh(2,wr)+cover
    lamp=f'<g id="{id}-lamp" class="j" opacity="0">'+P(f'M{fl+20} {by+38} L{fl-520} {by-70} L{fl-520} {by+230}Z','url(#lampg)',0)+C(fl+26,by+38,70,'url(#glow)',0)+'</g>'
    return f'<g transform="translate({x} {y})'+(f' scale({-s if flip else s} {s})')+f'"><g id="{id}" class="j">{shadow(L+30,24)}{lamp}<g id="{id}-b" class="j">{b}</g></g></g>'
DEFS+=lg('lampg',(0,'#fff3b0',0),(1,'#fff3b0',.75),v=0)
def front(id,x,y,m,c,s=1):
    """head-on view for the showcase shots"""
    W,H,roof,gr={'alphard':(270,520,190,'bars'),'vellfire':(270,520,190,'split'),'stepwgn':(250,520,196,'thin'),'civic':(286,350,170,'low')}[m]; hood=H*.52
    d=f'M{-W} -60 V{-hood+20} Q{-W+4} {-hood-30} {-W+46} {-hood-40} L{-roof} {-H+40} Q{-roof+14} {-H} {-roof+60} {-H} H{roof-60} Q{roof-14} {-H} {roof} {-H+40} L{W-46} {-hood-40} Q{W-4} {-hood-30} {W} {-hood+20} V-60 Q{W} -40 {W-30} -40 H{-W+30} Q{-W} -40 {-W} -60Z'
    o=R(-W+8,-80,86,82,'#221d24',16)+R(W-94,-80,86,82,'#221d24',16)+P(d,c,0)+f'<clipPath id="{id}-c"><path d="{d}"/></clipPath><g clip-path="url(#{id}-c)">'+R(-W,-H,2*W,H,'url(#bshade)',sw=0)+P(f'M{-W} {-hood-36} L{-W+120} {-hood-36} L{-W+40} 0 H{-W}Z','#fff',0,x='opacity=".22"')+'</g>'
    o+=P(f'M{-W+62} {-hood-44} L{-roof+26} {-H+52} Q{-roof+34} {-H+28} {-roof+66} {-H+26} H{roof-66} Q{roof-34} {-H+28} {roof-26} {-H+52} L{W-62} {-hood-44} Q0 {-hood-64} {-W+62} {-hood-44}Z','url(#glass)',7)+P(f'M{-60} {-hood-58} L20 {-H+34} h50 L-6 {-hood-60}Z','#fff',0,x='opacity=".3"')+P(d,'none',10)
    gy=-hood+6; gh=hood-90
    if gr=='bars': o+=P(f'M-150 {gy} H150 L176 {gy+gh} H-176Z','url(#steel)',7)+''.join(P(f'M{-140-i*4} {gy+18+i*24} H{140+i*4}','none',8) for i in range(int(gh//24)))+''.join(P(f'M{x} {gy+4} V{gy+gh-4}','none',6) for x in(-100,-50,0,50,100))
    if gr=='split': o+=P(f'M-160 {gy} H160 L180 {gy+gh} H-180Z',K,7)+''.join(P(f'M{-150-i*5} {gy+22+i*34} H{150+i*5}','none',11,'#cfd8e4') for i in range(int(gh//34)))
    if gr=='thin': o+=R(-150,gy+20,300,30,K,6,6)+P(f'M-150 {gy+36} H150','none',6,'#e8eef5')+R(-140,gy+90,280,54,K,10,6)
    if gr=='low': o+=R(-120,gy+10,240,20,K,6,5)+P(f'M-170 {gy+58} H170 L140 {gy+gh+16} H-140Z',K,7)+T(0,gy+4,40,'H','#e6262e',0)
    for q in(-1,1): o+=P(f'M{q*(W-6)} {gy+6} L{q*166} {gy+22} L{q*172} {gy+56} L{q*(W-8)} {gy+60}Z','#fff6c0',6)+f'<g class="{id}-l" opacity="0">'+C(q*(W-60),gy+34,150,'url(#glow)',0)+'</g>'+P(f'M{q*W} {-hood-60} q{q*56} -10 {q*52} 26 q{-q*20} 14 {-q*52} 6Z',c,6)
    o+=R(-70,-92,140,40,'#fff',6,5)+T(0,-61,32,{'alphard':'AGH40','vellfire':'TAHA40','stepwgn':'STEP','civic':'FL1'}[m],K,0)
    return f'<g transform="translate({x} {y}) scale({s})"><g id="{id}" class="j">{shadow(W+60,34)}{o}</g></g>'
# ---------- people: feet at 0,0, about 900 tall. joints: al fl ar fr (arms), ll lr (legs), head, top
def person(id,x,y,s=1,skin='#c98a5e',shirt='#23202a',txt='',pants='#33313c',hair='short',hc='#1d1518',faces=('smile',),held_l='',held_r='',glasses=0,tc='#fff',back='',legs=1):
    sk2='#00000026'
    def leg(k,q): return f'<g transform="translate({q*46} -404)"><g id="{id}-{k}" class="j">'+P('M-44 -6 L40 -6 L32 340 L-34 340Z',pants,7)+P(f'M{-44 if q>0 else 6} 0 L{-14 if q>0 else 38} 0 L{-10 if q>0 else 30} 336 L{-32 if q>0 else 8} 336Z','#000',0,x='opacity=".22"')+P(f'M{-40-(10 if q<0 else 0)} 392 Q{-50-(8 if q<0 else 0)} 340 -26 334 H26 Q{50+(8 if q>0 else 0)} 344 {42+(10 if q>0 else 0)} 392 Q0 402 {-40-(10 if q<0 else 0)} 392Z','#fbfbfb',7)+P('M-44 380 H44','none',5,'#b9b9c4')+'</g></g>'
    def arm(k,f,q,held): return f'<g transform="translate({q*89} -624)"><g id="{id}-{k}" class="j">'+P('M0 0 V136','none',52)+P('M0 0 V136','none',38,skin)+P('M0 0 V84','none',68)+P('M0 0 V80','none',54,shirt)+P(f'M{-q*16} 4 V84','none',18,'#000','opacity=".2" stroke-linecap="butt"')+f'<g transform="translate(0 136)"><g id="{id}-{f}" class="j">'+P('M0 0 V104','none',48)+P('M0 0 V104','none',34,skin)+held+P('M-22 112 Q-30 148 -16 164 Q2 176 18 162 Q30 146 22 112 Q0 98 -22 112Z',skin,6)+P(f'M{-6} 150 V166 M8 150 V165 M{q*-22} 122 q{q*-18} 10 {q*-10} 28','none',5)+'</g></g></g></g>'
    H={'short':P('M-86 -108 C-96 -190 -60 -236 6 -234 C74 -236 100 -180 86 -106 C82 -140 66 -158 46 -164 C10 -150 -40 -150 -62 -166 C-78 -150 -82 -132 -86 -108Z',hc,7)+P('M-46 -196 Q-10 -222 40 -206','none',9,'#ffffff','opacity=".25"'),
       'cap':P('M-86 -128 C-92 -222 -46 -244 0 -244 C48 -244 92 -222 86 -128 Q0 -158 -86 -128Z',hc,7)+P('M-84 -134 Q-40 -166 40 -160 Q110 -150 142 -118 Q60 -130 0 -128 Q-44 -126 -84 -134Z',hc,7)+T(4,-172,40,'R','#ffc72e',0)+P('M-84 -126 L-84 -84 M84 -126 L84 -84','none',14,'#1d1518'),
       'spike':P('M-88 -100 L-98 -170 L-66 -166 L-70 -222 L-28 -200 L-8 -252 L24 -206 L66 -236 L64 -188 L102 -190 L86 -100 C78 -140 40 -160 0 -158 C-46 -160 -78 -140 -88 -100Z',hc,7),
       'curly':''.join(C(a,b,r,hc,7) for a,b,r in((-70,-140,32),(-66,-186,34),(-24,-214,38),(28,-216,38),(70,-184,34),(74,-138,30)))+P('M-76 -130 Q-60 -200 0 -200 Q64 -200 78 -130 Q40 -168 0 -166 Q-44 -168 -76 -130Z',hc,0),
       'side':P('M-88 -96 C-104 -200 -50 -244 24 -236 C90 -236 106 -170 86 -96 C82 -130 70 -146 58 -154 C30 -124 -40 -140 -58 -170 C-74 -150 -84 -126 -88 -96Z',hc,7),
       'bun':C(0,-250,40,hc,7)+P('M-86 -90 C-96 -200 -56 -238 0 -238 C56 -238 96 -200 86 -90 C78 -140 44 -170 0 -172 C-44 -170 -78 -140 -86 -90Z',hc,7),
       'tudung':P('M-92 -60 C-110 -210 -60 -244 0 -244 C60 -244 110 -210 92 -60 C120 20 70 60 0 62 C-70 60 -120 20 -92 -60Z M-64 -70 C-62 10 -30 14 0 16 C30 14 62 10 64 -70 C64 -150 40 -178 0 -178 C-40 -178 -64 -150 -64 -70Z',hc,7,x='fill-rule="evenodd"')}[hair]
    def ey(rx,ry,p,dx=0,dy=0): return ''.join(EL(q*33,-88,rx,ry,'#fff',5)+C(q*33+dx,-86+dy,p,K,0)+C(q*33+dx-p*.3,-90+dy,p*.32,'#fff',0) for q in(-1,1))
    F=dict(smile=ey(17,21,11)+P('M-52 -128 Q-34 -140 -16 -130 M16 -130 Q34 -140 52 -128','none',9)+P('M-32 -36 Q0 -8 32 -36','none',8),
      grin=P('M-50 -84 Q-33 -108 -16 -84 M16 -84 Q33 -108 50 -84','none',8)+P('M-52 -130 Q-34 -146 -16 -134 M16 -134 Q34 -146 52 -130','none',9)+P('M-40 -46 Q0 -34 40 -46 Q36 6 0 6 Q-36 6 -40 -46Z','#7d1420',6)+P('M-34 -42 Q0 -32 34 -42 L31 -30 Q0 -20 -31 -30Z','#fff',0),
      shock=ey(25,31,7)+P('M-60 -138 Q-34 -164 -12 -148 M12 -148 Q34 -164 60 -138','none',9)+EL(0,-22,20,27,'#7d1420',6)+EL(0,-10,12,10,'#e2606c'),
      sad=ey(17,18,10,0,5)+P('M-54 -118 Q-34 -134 -14 -138 M14 -138 Q34 -134 54 -118','none',9)+P('M-28 -18 Q0 -46 28 -18','none',8)+P('M66 -150 Q86 -122 70 -108 Q52 -114 66 -150Z','#8fdcff',4),
      think=ey(17,20,10,7,-6)+P('M-52 -132 Q-34 -140 -16 -128 M14 -144 Q34 -158 54 -140','none',9)+P('M-18 -28 Q6 -36 28 -26','none',8),
      angry=ey(18,18,9)+P('M-56 -136 L-14 -116 M14 -116 L56 -136','none',11)+P('M-34 -16 Q0 -44 34 -16 Q0 -28 -34 -16Z','#7d1420',6),
      talk=ey(18,22,11)+P('M-52 -130 Q-34 -144 -16 -133 M16 -133 Q34 -144 52 -130','none',9)+f'<g transform="translate(0 -30)"><g id="{id}-m" class="j">'+EL(0,4,27,24,'#7d1420',6)+EL(0,16,16,9,'#e2606c')+P('M-20 -8 Q0 -18 20 -8 L17 0 Q0 -6 -17 0Z','#fff',0)+'</g></g>')
    fc=''.join(f'<g id="{id}-{f}" opacity="{1 if i==0 else 0}">{F[f]}</g>' for i,f in enumerate(faces))
    gl=(P('M-58 -112 h50 v36 q-25 18 -50 0Z M8 -112 h50 v36 q-25 18 -50 0Z M-8 -100 H8 M-58 -100 L-82 -104 M58 -100 L82 -104','#ffffff22',7) if glasses else '')
    head=f'<g transform="translate(0 -694)"><g id="{id}-head" class="j">{back}'+C(-82,-86,18,skin,6)+C(82,-86,18,skin,6)+P('M-80 -110 C-82 -30 -42 12 0 14 C42 12 82 -30 80 -110 C80 -182 42 -206 0 -206 C-42 -206 -80 -182 -80 -110Z',skin,7)+P('M50 -190 C92 -160 88 -20 14 10 C60 -30 66 -110 50 -190Z','#000',0,x='opacity=".12"')+EL(-52,-50,13,8,'#e8604a',x2='opacity=".28"')+EL(52,-50,13,8,'#e8604a',x2='opacity=".28"')+fc+P('M-4 -76 Q-14 -56 4 -54','none',6)+f'<g id="{id}-lid" opacity="0">'+''.join(EL(q*33,-88,21,24,skin)+P(f'M{q*33-19} -82 q19 12 38 0','none',7) for q in(-1,1))+'</g>'+H+gl+'</g></g>'
    torso=P('M-28 -730 V-664 Q0 -640 28 -664 V-730Z',skin,7)+P('M-26 -700 Q0 -676 26 -700 V-690 Q0 -664 -26 -690Z','#000',0,x='opacity=".25"')+P('M-108 -634 Q-100 -664 -36 -678 Q0 -648 36 -678 Q100 -664 108 -634 L92 -392 Q0 -374 -92 -392Z',shirt,7)+P('M54 -664 Q102 -656 105 -630 L90 -396 Q60 -390 40 -388 Q74 -520 54 -664Z','#000',0,x='opacity=".22"')+P('M-70 -440 Q-40 -430 -20 -444 M-80 -480 Q-60 -470 -50 -478','none',5,'#000','opacity=".3"')+(T(0,-548,50 if len(txt)<5 else 42,txt,tc,0) if txt else '')
    return f'<g transform="translate({x} {y}) scale({s})">'+(shadow(150,24) if legs else '')+f'<g id="{id}" class="j">'+(leg('ll',-1)+leg('lr',1) if legs else '')+f'<g transform="translate(0 -400)"><g id="{id}-top" class="j"><g transform="translate(0 400)">{torso}{head}{arm("al","fl",-1,held_l)}{arm("ar","fr",1,held_r)}</g></g></g></g></g>'
ROZY=dict(skin='#c98a5e',shirt='#201d27',txt='ROZY',pants='#3a3844',hair='cap',hc='#d12a34')
JUN=dict(skin='#d79a6c',shirt='#2f7fd6',txt='JUN',pants='#4a4f66',hair='spike',hc='#1d1518')
NAIM=dict(skin='#bd7f55',shirt='#1f9a63',txt='NAIM',pants='#2f3448',hair='side',hc='#241a1a')
AIMAN=dict(skin='#cf9266',shirt='#e08a1e',txt='AIMAN',pants='#2b2f45',hair='curly',hc='#1d1518')
# ---------- props
def coin(r=40,t='RM'): return C(0,0,r,'url(#gold)',6)+C(0,0,r*.74,'none',r*.09,'#b97406')+T(0,r*.3,r*.82,t,'#8a5203',0)
def note(w=150,c='#46b877'): h=w*.5; return R(-w/2,-h/2,w,h,c,8,6)+R(-w/2+11,-h/2+10,w-22,h-20,'none',5,3,'#d9ffe6')+C(0,0,h*.27,'#d9ffe6',4)+T(0,w*.06,w*.17,'RM','#1c6b40',0)
def stack(n=4,w=170): return ''.join(f'<g transform="translate({(i%2)*8-4} {-i*24})">'+R(-w/2,-30,w,30,'#46b877' if i%2 else '#58c98a',6,6)+R(-20,-30,40,30,'#fff3c4',0,4)+'</g>' for i in range(n))
def bank(id,x,y,s=1):
    o=R(-330,-60,660,60,'#cfd8e2',4,8)+R(-300,-104,600,46,'#e6ecf3',4,8)+R(-270,-420,540,318,'#7f9fc6',0,8)
    o+=P('M-50 -104 V-250 Q0 -300 50 -250 V-104Z','#23395c',8)+C(34,-180,7,'#ffc72e',0)
    for q in(-220,-120,120,220): o+=R(q-30,-410,60,300,'#fbfcfe',0,8)+P(f'M{q-12} -396 V-122 M{q+12} -396 V-122','none',5,'#b9c6d6')+R(q-40,-424,80,24,'#e6ecf3',4,7)+R(q-40,-124,80,24,'#e6ecf3',4,7)
    o+=R(-310,-500,620,80,'#e6ecf3',4,8)+T(0,-440,66,'B@NK','#1d3a66',0)+f'<g id="{id}-roof" class="j">'+P('M-340 -500 L0 -700 L340 -500Z','#fbfcfe',9)+P('M0 -690 L330 -502 H200Z','#000',0,x='opacity=".1"')+C(0,-572,50,'url(#gold)',7)+T(0,-556,46,'RM','#8a5203',0)+'</g>'
    eyes=f'<g id="{id}-eyes" class="j" opacity="0">'+''.join(EL(q*120,-330,34,30,'#ffef7a',6)+C(q*112,-326,12,K,0)+P(f'M{q*170} -386 L{q*76} -350','none',14) for q in(-1,1))+'</g>'
    return f'<g transform="translate({x} {y}) scale({s})">'+shadow(380,30)+f'<g id="{id}" class="j">{o}{eyes}</g></g>'
def paper(t,w=360,h=470,lines=6,c='#c62f35'): return R(-w/2+10,-h/2+12,w,h,'#00000044',8,0)+R(-w/2,-h/2,w,h,'url(#paper)',8,7)+T(0,-h/2+74,54,t,c,0)+''.join(P(f'M{-w/2+36} {-h/2+122+i*48} H{w/2-36-(i%3)*50}','none',9,'#b9a88a') for i in range(lines))
def stamp(id,x,y,t,c='#d3202a',sz=110,r=-10,w=None):
    w=w or len(t)*sz*.47+70; return at(id,x,y,R(-w/2,-sz*.68,w,sz*1.3,'#ffffffe0',18,14,c)+R(-w/2+16,-sz*.68+16,w-32,sz*1.3-32,'none',10,5,c)+T(0,sz*.32,sz,t,c,0),1,r)
def cross(id,x,y,s=1): return at(id,x,y,P('M-150 -150 L150 150 M150 -150 L-150 150','none',104)+P('M-150 -150 L150 150 M150 -150 L-150 150','none',76,'#f0262f')+P('M-160 -140 L-20 0 M140 -160 L20 -30','none',16,'#ff8a84'),s)
def tick(id,x,y,s=1): return at(id,x,y,P('M-150 10 L-40 120 L160 -130','none',104)+P('M-150 10 L-40 120 L160 -130','none',74,'#35c759')+P('M-146 -8 L-44 92 L140 -138','none',14,'#b4f5c4'),s)
def chain(x1,y1,x2,y2,n=8,sag=60):
    o=''
    for i in range(n):
        t=(i+.5)/n; x=x1+(x2-x1)*t; y=y1+(y2-y1)*t+math.sin(t*math.pi)*sag; a=math.degrees(math.atan2((y2-y1)+math.cos(t*math.pi)*math.pi*sag,x2-x1)); L=math.hypot(x2-x1,y2-y1)/n*.68
        o+=f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">'+(R(-L,-15,2*L,30,'none',15,22)+R(-L,-15,2*L,30,'none',15,11,'#b7c1cf') if i%2==0 else P(f'M{-L:.0f} 0 H{L:.0f}','none',22)+P(f'M{-L:.0f} 0 H{L:.0f}','none',11,'#8f9bac'))+'</g>'
    return o
def ball(r=130,t='HUTANG'): return C(0,0,r,'#38343f',9)+P(f'M{-r*.7} {-r*.3} Q{-r*.5} {-r*.78} 0 {-r*.8} Q{-r*.4} {-r*.5} {-r*.46} {-r*.05}Z','#fff',0,x='opacity=".22"')+T(0,r*.16,r*.5,t,'#fff',r*.08)
def magnifier(r=150): return P(f'M{r*.7} {r*.7} L{r*1.6} {r*1.6}','none',66)+P(f'M{r*.75} {r*.75} L{r*1.6} {r*1.6}','none',46,'#8a4b2a')+C(0,0,r,'#bfe6ff55',34)+C(0,0,r,'none',18,'#ffc72e')+P(f'M{-r*.6} {-r*.2} Q{-r*.45} {-r*.62} 0 {-r*.68}','none',16,'#fff','opacity=".8"')
def tag(id,x,y,num,lbl='NILAI KERETA',c='#ffd22e',s=1,w=470): return at(id,x,y,P('M0 -210 Q30 -160 0 -112','none',9)+P(f'M{-w/2} -60 L-50 -128 H50 L{w/2} -60 V120 Q{w/2} 146 {w/2-26} 146 H{-w/2+26} Q{-w/2} 146 {-w/2} 120Z',c,9)+C(0,-96,17,'#fff',7)+T(0,-22,46,lbl,K,0)+T(0,104,122,num,'#fff',20,id=id+'-n'),s)
def bubble(w,h,t,sz=70,tail=-1,c='#fff'): return P(f'M{-w/2} {-h/2+40} Q{-w/2} {-h/2} {-w/2+40} {-h/2} H{w/2-40} Q{w/2} {-h/2} {w/2} {-h/2+40} V{h/2-40} Q{w/2} {h/2} {w/2-40} {h/2} H{tail*60+50} L{tail*110} {h/2+70} L{tail*60-30} {h/2} H{-w/2+40} Q{-w/2} {h/2} {-w/2} {h/2-40}Z',c,8)+T(0,sz*.34,sz,t,K,0)
def arrow(c='#ffd22e'): return P('M-120 -34 H30 V-84 L140 0 L30 84 V34 H-120Z',c,10)
def burst(c='#ffd22e',c2='#fff',n=14,r=230):
    f=lambda k:' '.join(f'{math.cos(math.pi*i/n)*(r*k if i%2==0 else r*k*.7):.0f},{math.sin(math.pi*i/n)*(r*k if i%2==0 else r*k*.7):.0f}' for i in range(2*n))
    return f'<polygon points="{f(1)}" fill="{c}" stroke="{K}" stroke-width="10"/><polygon points="{f(.74)}" fill="{c2}"/>'
def confetti(cls,n=26,seed=2):
    r=random.Random(seed); return ''.join(f'<g transform="translate({r.randint(-20,1100)} 0)"><g class="{cls} j">'+R(-11,-7,22,14,r.choice(['#ff4a5a','#ffd22e','#35c7ff','#5fe07a','#ff8ad8']),2,0)+'</g></g>' for _ in range(n))
def rain(cls,what,n=14,seed=5):
    r=random.Random(seed); return ''.join(f'<g transform="translate({int(60+960*((i*.618)%1))} 0) scale({r.choice([.7,.9,1.1])})"><g class="{cls} j">{what}</g></g>' for i in range(n))
def sign(id,x,y,t,c='#c62f35',sz=96,w=None,s=1):
    w=w or len(t)*sz*.46+90; return at(id,x,y,P(f'M{-w*.32} {-sz*.8} V-900 M{w*.32} {-sz*.8} V-900','none',9)+R(-w/2,-sz*.8,w,sz*1.6,c,22,10)+R(-w/2+14,-sz*.8+14,w-28,sz*1.6-28,'none',12,5,'#fff')+T(0,sz*.35,sz,t,'#fff',12),s)
