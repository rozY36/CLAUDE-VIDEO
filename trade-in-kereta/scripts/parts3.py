"""3D sprites: one function per kind. The scene kit asks for them by kind + arguments; render3.py renders what is missing."""
from b3 import *
from mathutils import noise
R3=random.Random
def loft(sec,m,e=2.5,seg=56,sub=1,wr=0,ws=1,x=0,z=0):
    """sec = (y, half width, half depth[, x, z]) from top to bottom, rounded-square cross sections"""
    def f(b):
        rings=[]
        for s in sec:
            y,a,d=s[:3]; cx,cz=(tuple(s[3:5])+(0,0))[:2]; r=[]
            for i in range(seg):
                t=2*math.pi*i/seg; c,n=math.cos(t),math.sin(t); r.append(b.verts.new(V(x+cx+a*math.copysign(abs(c)**(2/e),c),y,z+cz+d*math.copysign(abs(n)**(2/e),n))))
            rings.append(r)
        for p,q in zip(rings,rings[1:]):
            for i in range(seg): b.faces.new((p[i],p[(i+1)%seg],q[(i+1)%seg],q[i]))
        b.faces.new(rings[0]); b.faces.new(rings[-1][::-1]); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    o=bmo('l',f,m)
    if sub: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2
    if wr:
        t=bpy.data.textures.new('w','CLOUDS'); t.noise_scale=.55*ws; q=o.modifiers.new('d','DISPLACE'); q.texture=t; q.strength=wr*U; q.mid_level=.5
    return o
def cloth(c): return mat(c,.82,bump=.22,bs=55)
def skin(c): return mat(c,.46,0,.12,sss=.22)
GOLD=lambda: mat('#ffb21c',.24,.75,.3)
STEEL=lambda: mat('#c3ccd8',.28,.85)
def torso(shirt,txt,tc,neck,pants):
    s=cloth(shirt); sk=skin(neck) if neck else None
    if sk: loft([(-760,30,30),(-700,31,31),(-640,40,34)],sk,2)
    loft([(-672,46,40),(-664,72,50),(-644,101,60),(-606,109,68),(-540,102,74),(-470,96,73),(-410,97,72),(-392,96,70),(-384,88,62)],s,2.6,wr=9)
    P=[(44*math.cos(a),-674+9*math.sin(a),6+40*math.sin(a)) for a in[2*math.pi*i/24 for i in range(24)]]; tube(P,7,s,True)
    if txt: txt_=txt; T_=len(txt_); 
    if txt: globals()['txt'](txt_,56 if T_<5 else 46,mat(tc,.5,em=.25),0,-535,74,14,.6,sp=1.16)
def ua(shirt,sk,q):
    s=cloth(shirt); k=skin(sk); caps((0,50,0),(0,136,0),21,k,20); loft([(-34,16,16),(-26,30,30),(0,39,40),(46,39,40),(84,37,38),(92,35,36),(93,28,28)],s,2.2,wr=6)
def fa(sk,q):
    k=skin(sk); caps((0,0,0),(0,106,0),20,k,16); loft([(96,15,13),(112,23,17),(136,26,18),(152,22,16),(156,14,10)],k,2.4)
    for i in range(4): a=-15+i*10; caps((a,140,4),(a*1.05,168-abs(i-1.4)*4,12),6.6,k,6)
    caps((q*-18,116,8),(q*-30,136,14),8,k,7); caps((q*-30,136,14),(q*-25,154,20),7,k,6)
def leg(pants,q,shoe='#f6f6f6'):
    p=mat(pants,.85,bump=.3,bs=70); w=mat(shoe,.35,0,.2); loft([(-40,40,40),(0,45,46),(120,41,42),(240,37,38),(320,37,38),(344,38,40),(350,34,36)],p,2.3,wr=7)
    loft([(330,30,32),(346,36,44,q*4,10),(366,44,66,q*8,24),(384,47,72,q*9,28)],w,2.4); loft([(380,49,75,q*9,28),(396,49,75,q*9,28)],mat('#d9dbe2',.5),2.4,sub=0)
    for i in range(3): tube([(q*6-18,342+i*9,58+i*12),(q*6,338+i*9,64+i*12),(q*6+18,342+i*9,58+i*12)],3,mat('#aeb4c2',.6))
def head(sk,hair,hc,face):
    k=skin(sk); K_=mat('#1c1418',.35,0,.5); h=mat(hc,.38,0,.35); w=mat('#ffffff',.18,0,.8); r=R3(4)
    o=bmo('h',lambda b:bmesh.ops.create_uvsphere(b,u_segments=64,v_segments=40,radius=1),k)
    for v in o.data.vertices:
        t=v.co.z; j=1-.09*max(0,-t-.2)**1.3; v.co.x*=83*U*j*(1+.05*max(0,.3-abs(t+.25))); v.co.y*=88*U*(1-.08*max(0,-t)); v.co.z*=(108 if t>0 else 104)*U
    o.location=V(0,-97)
    for q in(-1,1): sph(q*84,-88,-6,13,21,10,k); sph(q*87,-88,2,7,13,6,mat('#a8603f',.6))
    sph(0,-64,88,13,11,13,k)
    def eye(rx,ry,p,dx=0,dy=0):
        for q in(-1,1):
            sph(q*34,-92,66,rx,ry,18,w); sph(q*34+dx,-90+dy,80,p,p,7,mat('#5a3019',.25,0,.6)); sph(q*34+dx,-90+dy,84.5,p*.62,p*.62,5,K_); sph(q*34+dx-p*.35,-90+dy-p*.4,90,p*.26,p*.26,2,mat('#ffffff',.3,em=1.5))
            tube([(q*34-rx,-94-ry*.2,70),(q*34-rx*.6,-92-ry*.95,78),(q*34+rx*.6,-92-ry*.95,78),(q*34+rx,-94-ry*.2,70)],3.2,K_)
    def brow(a,b,c):
        for q in(-1,1): tube([(q*14,a,80),(q*32,b,82),(q*54,c,70)],6.5,h,radii=[1,1.15,.5])
    def mouth(d,z=62,dep=30): ex(d,mat('#6d1220',.5),dep,z,3)
    if face=='smile': eye(19,23,14); brow(-128,-139,-128); tube([(-30,-40,72),(-14,-28,80),(14,-28,80),(30,-40,72)],4.2,mat('#7d2a2a',.5))
    if face=='grin': eye(19,22,14); brow(-134,-147,-134); mouth('M-40 -48 Q0 -38 40 -48 Q36 4 0 4 Q-36 4 -40 -48Z'); ex('M-33 -44 Q0 -35 33 -44 L30 -31 Q0 -22 -30 -31Z',w,8,80,2); sph(0,-9,76,16,9,8,mat('#e2606c',.4))
    if face=='shock': eye(25,31,9); brow(-146,-160,-148); mouth('M0 -50 C22 -50 24 4 0 4 C-24 4 -22 -50 0 -50Z'); sph(0,-6,76,11,8,8,mat('#e2606c',.4))
    if face=='sad': eye(18,20,12,0,4); brow(-142,-132,-116); tube([(-28,-20,72),(-14,-34,78),(14,-34,78),(28,-20,72)],4.2,mat('#7d2a2a',.5)); sph(62,-60,66,9,13,7,mat('#7fd4ff',.05,0,1))
    if face=='think': eye(18,21,13,7,-7); brow(-128,-142,-134); tube([(-16,-28,80),(6,-34,82),(28,-28,74)],4.2,mat('#7d2a2a',.5))
    if face=='lid':
        for q in(-1,1): tube([(q*34-19,-90,74),(q*34-8,-82,80),(q*34+8,-82,80),(q*34+19,-90,74)],4,K_)
        brow(-128,-139,-128); tube([(-28,-38,72),(-14,-29,79),(14,-29,79),(28,-38,72)],4.2,mat('#7d2a2a',.5))
    if hair=='tudung':
        ex('M-98 -50 C-116 -214 -62 -250 0 -250 C62 -250 116 -214 98 -50 C112 40 70 74 0 78 C-70 74 -112 40 -98 -50Z M-66 -70 C-64 14 -30 18 0 20 C30 18 64 14 66 -70 C66 -150 40 -184 0 -184 C-40 -184 -66 -150 -66 -70Z',cloth(hc),150,0,34,bres=8); sph(0,-110,-40,96,130,80,cloth(hc)); return
    sph(0,-124,-14,90,97,90,h)
    def tuft(x,y,z,l,rr,up=1):
        n=Vector((x,y+110,z)).normalized(); caps((x,y,z),(x+n.x*l,y+n.y*l-l*.45*up,z+n.z*l),rr,h,rr*.35)
    if hair=='curly':
        for i in range(70):
            a=math.acos(1-1.05*r.random()); p=r.random()*6.283; x=92*math.sin(a)*math.cos(p); z=-6+88*math.sin(a)*math.sin(p); y=-124-98*math.cos(a)
            if z>40 and y>-168: continue
            sph(x,y,z,24,24,24,h,16)
    else:
        for i in range(60):
            a=math.acos(1-.9*r.random()); p=r.random()*6.283; x=84*math.sin(a)*math.cos(p); z=-8+82*math.sin(a)*math.sin(p); y=-124-92*math.cos(a)
            if z>30 and y>-172: continue
            tuft(x,y,z,9,26,.3)
        for i in range(9): x=-64+i*16; caps((x,-196,40),(x+(26 if hair=='side' else 12),-166+abs(x)*.12,72-abs(x)*.34),15,h,5)
    if hair=='bun': sph(0,-246,-10,42,38,42,h); tube([(-30,-222,22),(0,-216,34),(30,-222,22)],7,mat('#e5486a',.4,0,.4))
# ---------- words
def title(t,sz,f,back,tilt=14):
    dk='#2b1117'; lite=f not in('#d3202a',); L=[txt(t,sz,mat(f,.26,0,.7),0,sz*.35,sz*.09,sz*.2,sz*.022,sp=1.05),txt(t,sz,mat(back or dk,.4,0,.25),0,sz*.35,-sz*.1,sz*.24,sz*.03,off=sz*.032,sp=1.05)]
    for o in L: rot2(o,-tilt,axis='X')
def slab(w,h,c,r,d=46,rim=1,tilt=9):
    tilt=tilt if h<300 else 0; r=min(r,h/2-1,w/2-1); p=lambda q:f'M{-w/2+q+r} {-h/2+q} H{w/2-q-r} Q{w/2-q} {-h/2+q} {w/2-q} {-h/2+q+r} V{h/2-q-r} Q{w/2-q} {h/2-q} {w/2-q-r} {h/2-q} H{-w/2+q+r} Q{-w/2+q} {h/2-q} {-w/2+q} {h/2-q-r} V{-h/2+q+r} Q{-w/2+q} {-h/2+q} {-w/2+q+r} {-h/2+q}Z'
    L=[ex(p(0),mat('#2b1117' if rim else c,.4,0,.3),d,-d*.4,min(12,d*.3)),ex(p(9 if rim else 0),mat(c,.32,0,.55),d*.7,d*.1,min(12,d*.3))]
    for o in L: rot2(o,-tilt,axis='X')
    return L
def pill(t,sz,c,f): w=len(t)*sz*.47+80; L=slab(w,sz*1.5,c,sz*.42,sz*.55); rot2(txt(t,sz,mat(f,.35,0,.4),0,sz*.35,sz*.24,sz*.12,sz*.012,sp=1.03),-9,axis='X')
def stamp(t,c,sz,w):
    h=sz*1.3; m=mat(c,.4,0,.35); r=26; o=f'M{-w/2+r} {-h/2} H{w/2-r} Q{w/2} {-h/2} {w/2} {-h/2+r} V{h/2-r} Q{w/2} {h/2} {w/2-r} {h/2} H{-w/2+r} Q{-w/2} {h/2} {-w/2} {h/2-r} V{-h/2+r} Q{-w/2} {-h/2} {-w/2+r} {-h/2}Z'; i=f'M{-w/2+20} {-h/2+20} V{h/2-20} H{w/2-20} V{-h/2+20}Z'
    for q in(ex(o+' '+i,m,40,6,7),ex(o,mat('#fff7ee',.5),14,-14,4),txt(t,sz,mat('#'+''.join('%02x'%int(int(c[i:i+2],16)*.62) for i in(1,3,5)),.45),0,sz*.35,8,14,sz*.012,sp=1.08)): rot2(q,-8,axis='X')
def sign(t,c,sz,w):
    for q in(-1,1): cyl(q*w*.32,-sz*.8-420,-6,7,860,STEEL(),'y')
    slab(w,sz*1.6,c,26,60); txt(t,sz,mat('#ffffff',.3,0,.5),0,sz*.36,26,26,sz*.02,sp=1.04)
    n=int(w//44)
    for i in range(n):
        for y in(-sz*.8+22,sz*.8-22): sph(-w/2+30+i*(w-60)/(n-1),y,22,8,8,8,mat('#ffe9a0',.3,em=2.2),16)
# ---------- props
def coin(a):
    g=GOLD(); d=mat('#d98a0c',.32,.7); L=[cyl(0,0,0,100,26,g,bev=7,seg=96)]
    for s in(1,-1): L+=[cyl(0,0,s*12.5,78,3,d,bev=0,seg=96)]
    L+=[txt('RM',96,g,0,34,16,10,3)]; b=txt('RM',96,g,0,34,0,10,3); b.rotation_euler=(math.pi/2,0,math.pi); b.location=V(0,34,-16); L+=[b]
    for o in L: rot2(o,a,axis='Z')
    for o in L: rot2(o,-10,axis='X')
def note(bend):
    g=mat('#3fae6c',.6); l=mat('#dff7e4',.6)
    def f(b):
        n=24
        for i in range(n+1):
            for j in(0,1): x=-75+150*i/n; b.verts.new(V(x,-37+74*j,math.sin(i/n*math.pi*1.6)*bend))
        b.verts.ensure_lookup_table()
        for i in range(n): b.faces.new([b.verts[k] for k in(2*i,2*i+1,2*i+3,2*i+2)])
    def strip(x0,x1,y0,y1,m,dz):
        def h(b):
            n=20
            for i in range(n+1):
                x=x0+(x1-x0)*i/n
                for y in(y0,y1): b.verts.new(V(x,y,math.sin((x+75)/150*math.pi*1.6)*bend+dz))
            b.verts.ensure_lookup_table()
            for i in range(n): b.faces.new([b.verts[k] for k in(2*i,2*i+1,2*i+3,2*i+2)])
        return bmo('n',h,m)
    L=[bmo('n',f,g)]; q=L[0].modifiers.new('s','SOLIDIFY'); q.thickness=.05
    for a in((-66,66,-29,-26),(-66,66,26,29),(-66,-63,-29,29),(63,66,-29,29)): L.append(strip(*a,l,3))
    z=math.sin(.5*math.pi*1.6)*bend; L+=[cyl(0,0,z+3,20,3,l,bev=1),txt('RM',26,mat('#1c6b40',.6),0,9,z+5,3,.5)]
    for o in L: rot2(o,-24,axis='X')
def stack(n):
    for i in range(n):
        x=(i%2)*8-4; y=-i*27-13; box(x,y,0,140,25,80,mat('#45b475' if i%2 else '#58c98a',.7,bump=.5,bs=9),3); box(x,y,0,34,26.5,82,mat('#fff1c0',.6),2)
def wing():
    note(4); w=mat('#ffffff',.5)
    for q in(-1,1):
        for i,(l,a) in enumerate(((150,34),(128,14),(100,-6))): r=math.radians(a); caps((q*66,-4+i*10,0),(q*(66+l*math.cos(r)*.8),-4+i*10-l*math.sin(r)*.8,-4*i),17,w,8)
def bank(part):
    w=mat('#f4f6fa',.5); c=mat('#dfe6ef',.5); b=mat('#5f86bd',.55); g=GOLD()
    if part=='roof':
        ex('M-344 -500 L0 -706 L344 -500Z',w,150,0,8); ex('M-250 -520 L0 -668 L250 -520Z',mat('#8fb0dc',.5),20,72,4); cyl(0,-572,84,50,22,g,bev=5); txt('RM',52,mat('#8a5203',.5),0,-554,98,8,2); return
    if part=='eyes':
        for q in(-1,1): sph(q*62,-446,82,46,34,20,mat('#fff27a',.3,em=.9)); sph(q*56,-442,100,14,18,8,mat('#1a1014',.3,0,.6)); o=box(q*66,-486,96,120,22,26,mat('#1a1014',.5),8); rot2(o,q*20,q*66,-486,96)
        return
    box(0,-30,20,680,60,230,c); box(0,-82,10,620,46,200,w); box(0,-260,-30,540,320,110,b,4); box(0,-462,0,630,80,160,c,8); txt('B@NK',74,mat('#1d3a66',.4),0,-436,84,14,2,sp=1.05)
    ex('M-52 -104 V-250 Q0 -304 52 -250 V-104Z',mat('#1f3454',.25,0,.7),30,30,4); ex('M-64 -104 V-256 Q0 -322 64 -256 V-104 H52 V-250 Q0 -304 -52 -250 V-104Z',w,40,34,3); sph(34,-176,52,7,7,7,g)
    for q in(-1,1):
        o=box(q*168,-250,28,46,130,10,mat('#ffe39a',.3,em=.7),4)
        for x in(116,222):
            cyl(q*x,-262,56,28,290,w,'y',bev=2)
            for a in range(9): t=math.pi*a/8; cyl(q*x+29*math.cos(t),-262,56+29*math.sin(t),3,280,c,'y',bev=0,seg=8)
            box(q*x,-412,56,82,24,82,w); box(q*x,-114,56,82,24,82,w)
def ball(t): 
    m=mat('#34313c',.36,.55,.3,bump=.15,bs=12); sph(0,0,0,100,100,100,m,96); cyl(0,-104,0,26,18,m,'y'); tube([(20*math.cos(a),-128+20*math.sin(a),0) for a in[2*math.pi*i/16 for i in range(16)]],7,STEEL(),True)
    if t: o=txt(t,48,mat('#ffffff',.35,0,.3),0,18,0,8,1.2,sp=1.05); wrap(o,100)
def wrap(o,r):  # bend flat letters round a ball
    bpy.context.view_layer.update(); d=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(d)); n=bpy.data.objects.new('w',me); n.matrix_world=o.matrix_world; bpy.context.scene.collection.objects.link(n); bpy.data.objects.remove(o)
    me.transform(n.matrix_world); n.matrix_world=Matrix()
    for v in me.vertices: x,z=v.co.x/U,v.co.z/U; v.co.y-=math.sqrt(max(0,r*r-x*x-z*z))*U
def link3(k):
    s=STEEL(); a=math.radians(20 if k==0 else 72); P=[]
    for i in range(28): t=2*math.pi*i/28; x=32*math.copysign(abs(math.cos(t))**.7,math.cos(t)); y=17*math.copysign(abs(math.sin(t))**.8,math.sin(t)); P.append((x,y*math.cos(a),y*math.sin(a)))
    tube(P,7,s,True)
def magnifier():
    g=mat('#ffc02a',.25,.6,.4); tube([(100*math.cos(a),100*math.sin(a),0) for a in[2*math.pi*i/32 for i in range(32)]],13,g,True); caps((78,78,0),(104,104,0),12,STEEL()); caps((108,108,0),(176,176,0),21,mat('#7a3d20',.35,0,.6),23)
    tube([(-72,-20,6),(-60,-52,6),(-26,-72,6)],6,mat('#ffffff',.2,em=.8)); cyl(0,0,-2,92,3,mat('#bfe6ff',.05,alpha=.16),bev=0)
def cross():
    m=mat('#f0202c',.3,0,.6)
    for q in(-1,1): rot2(box(0,0,q*3,400,84,70,m,24,6),45*q)
def tick(): ex('M-190 14 L-140 -36 L-44 58 L150 -168 L204 -122 L-40 162Z',mat('#2fc457',.3,0,.6),76,0,20,bres=6)
def star(c,c2,n):
    f=lambda k:'M'+' L'.join(f'{math.cos(math.pi*i/n)*(230*k if i%2==0 else 161*k):.1f} {math.sin(math.pi*i/n)*(230*k if i%2==0 else 161*k):.1f}' for i in range(2*n))+'Z'
    ex(f(1),mat(c,.35,0,.4),50,-20,10); ex(f(.76),mat(c2,.4,0,.3),26,14,8)
def paper(t,w,h,lines,c):
    p=mat('#fff8ea',.7); box(8,8,-10,w,h,4,p,2); box(0,0,0,w,h,5,p,2); txt(t,54,mat(c,.5),0,-h/2+74,5,6,1)
    for i in range(lines): box(-(i%3)*25,-h/2+122+i*48,4,w-72-(i%3)*50,9,4,mat('#c9b795',.7),2)
def tag(c,w):
    tube([(0,-96,0),(-26,-160,4),(6,-214,0),(26,-160,-6),(4,-100,-8)],4,mat('#e8dcc0',.8)); p=f'M{-w/2} -60 L-50 -128 H50 L{w/2} -60 V120 Q{w/2} 146 {w/2-26} 146 H{-w/2+26} Q{-w/2} 146 {-w/2} 120Z M0 -113 A17 17 0 0 0 0 -79 A17 17 0 0 0 0 -113Z'
    ex(p,mat(c,.34,0,.5),40,0,9); tube([(20*math.cos(a),-96+20*math.sin(a),21) for a in[2*math.pi*i/20 for i in range(20)]],5,GOLD(),True)
def bubble(t):
    w=mat('#ffffff',.35,0,.4); ex('M-85 -45 Q-85 -85 -45 -85 H45 Q85 -85 85 -45 V45 Q85 85 45 85 H-10 L-70 140 L-60 85 H-45 Q-85 85 -85 45Z',w,60,0,22,bres=6); txt(t,140,mat('#e5383b',.35,0,.5),0,48,40,26,3)
def arrow(c): ex('M-120 -34 H30 V-84 L140 0 L30 84 V34 H-120Z',mat(c,.3,0,.6),60,0,14)
def swap():
    cyl(0,0,-20,120,40,mat('#ffc21f',.3,0,.5),bev=12,seg=96); k=mat('#2b1117',.4,0,.4)
    for q in(0,1):
        L=[tube([(70*math.cos(a),70*math.sin(a),12) for a in[math.radians(195+i*13) for i in range(11)]],13,k),ex('M70 -88 L58 -8 L-6 -44Z',k,26,12,5)]
        if q: [rot2(o,180) for o in L]
def key():
    g=GOLD(); tube([(34*math.cos(a),34*math.sin(a),0) for a in[2*math.pi*i/24 for i in range(24)]],11,g,True); box(0,78,0,18,92,16,g,5); box(16,112,0,26,16,14,g,4); box(14,86,0,20,14,14,g,4)
def gauge():
    w=mat('#f3f5fa',.4,0,.3); cs=('#e5383b','#ffc72e','#2fc457')
    arc=lambda a,b,r1,r2:'M'+' L'.join(f'{r*math.cos(t):.1f} {-r*math.sin(t):.1f}' for r,t in[(r1,a+(b-a)*i/24) for i in range(25)]+[(r2,b+(a-b)*i/24) for i in range(25)])+'Z'
    ex(arc(math.pi,0,336,200),w,50,-20,12)
    for i,c in enumerate(cs): a=math.pi*(1-i/3)-.02; ex(arc(a,a-math.pi/3+.04,318,220),mat(c,.3,0,.6),40,10,9)
    L=slab(330,100,'#2b1117',30,50,0,0); [setattr(o,'location',o.location+V(0,72)) for o in L]; txt('KONDISI',74,mat('#ffffff',.4),0,98,34,12,1.5,sp=1.04)
def needle(L,c): ex(f'M-{L*.07} 0 L0 -{L} L{L*.07} 0Z',mat(c,.3,0,.6),24,24,5); sph(0,0,26,L*.13,L*.13,20,mat('#2b1117',.3,0,.6))
def beam(): g=GOLD(); tube([(-330,0,0),(-160,-26,0),(0,-34,0),(160,-26,0),(330,0,0)],13,g); sph(0,-30,0,42,42,42,mat('#c62f35',.25,0,.7)); [sph(q*330,0,0,19,19,19,g) for q in(-1,1)]
def post():
    g=GOLD(); cyl(0,380,-20,20,740,g,'y'); loft([(740,30,30),(770,60,56),(800,150,110),(822,190,130),(836,192,132)],g,2)
    for y in(120,700): sph(0,y,-20,34,20,34,g)
def pan():
    g=GOLD(); [tube([(0,0,0),(q*75,150,0),(q*150,300,0)],3.4,STEEL(),res=4) for q in(-1,1)]; loft([(296,194,120),(304,196,122),(340,170,104),(376,110,70),(390,60,40)],g,2); tube([(196*math.cos(a),300+16*math.sin(a),122*math.sin(a)) for a in[2*math.pi*i/32 for i in range(32)]],7,g,True)
def bar(w,h,c): box(0,-h/2,0,w,h,120,mat(c,.3,0,.6),18,6)
def cover(): loft([(-342,150,30,60),(-334,290,60,40),(-300,322,80,20),(-226,352,100,0),(-160,372,108,-4),(-60,384,114,-4),(-14,392,118,-4)],mat('#c01c30',.5,0,.1),3.2,seg=120,wr=26,ws=1.1)
def mega():
    y=mat('#ffc21f',.3,0,.6); r=mat('#d3202a',.35,0,.5); k=mat('#3a3a46',.4,0,.3)
    def f(b): bmesh.ops.create_cone(b,cap_ends=False,segments=72,radius1=.36,radius2=1.36,depth=2.1)
    o=bmo('m',f,y); o.data.transform(Matrix.Rotation(math.pi/2,4,'Y')); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.1; o.location=V(65,0); L=[o,cyl(-60,0,0,40,60,r,'x',bev=12),tube([(172,136*math.sin(a),136*math.cos(a)) for a in[2*math.pi*i/40 for i in range(40)]],11,r,True),sph(60,0,0,24,24,24,k),caps((0,30,0),(12,118,0),15,k)]
    for o in L:
        for p in(o if isinstance(o,list) else [o]): rot2(p,-28,axis='Z')
def phone():
    slab(840,1420,'#1b1a22',90,70,0,0); [None]; ex('M-385 -580 Q-385 -640 -325 -640 H325 Q385 -640 385 -580 V640 Q385 700 325 700 H-325 Q-385 700 -385 640Z',mat('#ece6dc',.4,0,.3),10,34,3); ex('M-385 -580 Q-385 -640 -325 -640 H325 Q385 -640 385 -580 V-505 H-385Z',mat('#128c7e',.35,0,.4),16,38,3); txt('ROZY',78,mat('#ffffff',.4),0,-546,50,8,1); box(0,-618,46,150,20,6,mat('#101015',.3),9)
def geran(): p=mat('#eaf3ff',.6); rot2(box(0,0,0,300,250,8,p,4),4); txt('GERAN',58,mat('#1d4f91',.5),0,-66,8,8,1); [box(-(i%2)*30,-34+i*34,8,230-(i%2)*60,9,4,mat('#8fb0d6',.7),2) for i in range(4)]; cyl(100,86,12,30,10,mat('#d3202a',.4,0,.4),bev=3); [None]
def odo():
    k=mat('#23202a',.35,0,.5); ex('M-164 74 A164 164 0 0 1 164 74 Q164 124 112 124 H-112 Q-164 124 -164 74Z',STEEL(),40,-14,8); ex('M-150 70 A150 150 0 0 1 150 70 Q150 112 108 112 H-108 Q-150 112 -150 70Z',k,30,0,4)
    for a in range(-80,81,20): r=math.radians(a); caps((118*math.sin(r),70-118*math.cos(r),16),(136*math.sin(r),70-136*math.cos(r),16),4,mat('#ffffff',.4,em=.4))
    box(0,92,16,176,40,8,mat('#050507',.3),6); txt('085,120',36,mat('#ffffff',.4,em=.6),0,105,22,4,.4)
def calc():
    slab(940,400,'#c62f35',60,90); ex('M-435 -115 Q-435 -145 -405 -145 H405 Q435 -145 435 -115 V115 Q435 145 405 145 H-405 Q-435 145 -435 115Z',mat('#64121a',.5),20,34,5); txt('RM',130,mat('#ffc21f',.3,0,.5),-345,46,54,20,3)
    for i in range(5): box(-170+i*122+(36 if i>1 else 0),0,46,106,206,30,mat('#ffffff',.3,0,.5),14)
def bulb():
    y=mat('#ffdf3a',.2,0,.8,em=.9); loft([(-88,20,20),(-84,44,44),(-60,64,64),(-26,66,66),(6,54,54),(30,36,36),(42,32,32)],y,2); [cyl(0,50+i*12,0,33-i*2,9,STEEL(),'y',bev=3) for i in range(4)]
def hat(): k=mat('#211d2b',.45,0,.4); loft([(-222,128,70),(-216,136,76),(-110,138,78),(0,150,86)],k,2,sub=0); loft([(-100,142,80),(-46,147,83)],mat('#c62f35',.4,0,.4),2,sub=0); loft([(-8,214,110),(0,226,118),(12,226,118),(18,210,108)],k,2); ex('M-122 -220 A122 26 0 1 0 122 -220 A122 26 0 1 0 -122 -220Z',mat('#08060a',.9),4,82,1)
def wand(): caps((0,0,0),(-150,240,0),14,mat('#1d1a22',.3,0,.6)); caps((0,0,1),(-24,38,1),15,mat('#ffffff',.3,0,.5)); sph(0,0,20,1,1,1,mat('#ffffff'))
def cal(n):
    p=mat('#fff8ea',.6); box(8,60,-14,600,600,20,p,8); box(0,50,0,600,600,16,p,8); box(0,-185,6,602,132,20,mat('#d3202a',.35,0,.5),8); txt('TAHUN',92,mat('#ffffff',.4),0,-154,18,10,1.4,sp=1.05); txt(str(n),440,mat('#2b1117',.35,0,.4),0,266,18,24,5)
    for x in(-215,215): cyl(x,-245,14,13,90,STEEL(),'y',bev=6)
def shield():
    d='M0 -430 Q180 -330 380 -340 Q400 120 0 400 Q-400 120 -380 -340 Q-180 -330 0 -430Z'; ex(d,GOLD(),110,-10,34,bres=8); o=ex('M0 -360 Q160 -278 320 -284 Q332 86 0 326 Q-332 86 -320 -284 Q-160 -278 0 -360Z',mat('#1d5cc4',.28,0,.7),60,46,16,bres=6)
    txt('WARANTI',122,mat('#ffffff',.35,0,.4),0,-150,90,24,3,sp=1.04); txt('10',350,mat('#ffc21f',.25,.35,.6),0,140,96,50,7); txt('TAHUN',112,mat('#ffffff',.35,0,.4),0,240,90,24,3,sp=1.04)
def torii():
    r=mat('#dd2f28',.4,0,.3); k=mat('#2b2733',.5); [cyl(q*138,-200,0,24,420,r,'y',bev=4) for q in(-1,1)]; [cyl(q*138,-6,0,32,34,k,'y') for q in(-1,1)]; box(0,-330,0,410,38,40,r); box(0,-372,10,64,64,30,k); ex('M-236 -482 Q0 -432 236 -482 L248 -424 Q0 -380 -248 -424Z',r,70,0,8); ex('M-246 -500 Q0 -448 246 -500 L240 -478 Q0 -428 -240 -478Z',k,90,0,6)
def ship():
    ex('M-560 0 H560 L470 190 H-480Z',mat('#c62f35',.45,0,.3),220,0,20); box(0,92,112,1040,14,6,mat('#ffffff',.5),2); cs=('#2f7fd6','#f0a93a','#35a860','#d8433f','#7a4fc0')
    for i in range(15):
        x=-430+(i%5)*176; y=-56-(i//5)*108; c=mat(cs[(i*3+i//5)%5],.5); box(x,y,20,168,102,120,c,4)
        for j in range(9): box(x-68+j*17,y,81,6,86,4,c,1)
    box(490,-170,0,120,340,150,mat('#f5f7fb',.45)); [box(490,-280+i*70,78,90,30,6,mat('#2c4c70',.1,0,.8),4) for i in range(3)]; cyl(490,-370,0,26,80,mat('#c62f35',.4),'y')
def cloud(c,c2,seed):
    m=mat(c,.9); r=R3(seed)
    for i in range(16): t=i/15; x=-160+320*t; q=math.sin(t*math.pi); sph(x+r.randint(-14,14),20-q*r.randint(10,70),r.randint(-40,40),38+q*36,34+q*32,40+q*30,m,28)
def drop(): loft([(-34,1,1),(-22,8,8),(0,18,18),(14,22,22),(28,17,17),(34,4,4)],mat('#6fd0ff',.05,0,1),2)
def bang(): 
    r=mat('#ff3b30',.3,0,.6)
    for q,a in((-1,-14),(1,12)): L=[loft([(-70,17,17),(-60,21,21),(20,10,10),(24,6,6)],r,2,x=q*30),sph(q*30,50,0,13,13,13,r)]; [rot2(o,a,q*30,50) for o in L]
def clip():
    slab(900,1240,'#8a4b2a',44,60); box(0,40,34,810,1120,10,mat('#fffaf0',.7),6); s=STEEL(); box(0,-560,50,340,110,40,s,20); tube([(-70,-600,60),(-60,-680,60),(60,-680,60),(70,-600,60)],14,s)
def board(): 
    slab(980,960,'#8a5e3c',22,70); box(0,5,36,905,885,8,mat('#fdfdf8',.25,0,.6),6); box(0,470,60,500,26,60,mat('#8a5e3c',.5)); [caps((-120+i*90,452,70),(-60+i*90,452,70),9,mat(c,.4,0,.4)) for i,c in enumerate(('#d3202a','#1f9a4f','#2f6fd6'))]
def brd(t1,t2,c,q):
    box(0,170,-14,34,440,34,mat('#8a5e3c',.7),6); ex('M-190 -170 H140 L220 -85 L140 0 H-190Z' if q>0 else 'M190 -170 H-140 L-220 -85 L-140 0 H190Z',mat(c,.35,0,.45),50,10,10); w=mat('#ffffff',.4,0,.3); txt(t1,62,w,0,-100,42,14,1.5); txt(t2,82,w,0,-26,42,14,1.5)
def lift(): 
    s=STEEL(); y=mat('#ffc21f',.35,0,.4); box(0,30,0,800,54,160,s,8); [box(q*195,190,0,72,290,72,y,8) for q in(-1,1)]; [box(q*195,340,0,170,30,170,mat('#3a3f55',.5),6) for q in(-1,1)]
def crane():
    y=mat('#f0a02a',.4,0,.3); s=STEEL()
    box(130,760,0,60,1040,60,y,4); box(480,275,0,860,50,60,y,4)
    for i in range(11): box(100+i*76,240,0,8,60,8,y,1)
    tube([(130,160,0),(500,250,0)],5,s) if 0 else caps((130,150,0),(620,250,0),5,s); caps((130,150,0),(-20,260,0),5,s); box(130,200,0,60,110,50,y,4); box(10,290,0,110,80,80,mat('#59606e',.6),6); box(200,320,30,90,90,70,mat('#2c4c70',.1,0,.8),8)
def hook(): s=STEEL(); caps((0,0,0),(0,350,0),5,s); [caps((0,350,0),(q*170,510,0),4,s) for q in(-1,1)]; cyl(0,350,0,20,24,mat('#ffc21f',.3,0,.5))
def dream():
    w=mat('#ffffff',.6); r=R3(2)
    for i in range(22): a=2*math.pi*i/22; sph(400*math.cos(a),-60+230*math.sin(a),-20,r.randint(105,150),r.randint(105,140),90,w)
    loft([(-280,250,50),(-200,390,70),(-60,440,80),(80,390,70),(180,250,50)],w,2); sph(-200,400,0,56,50,46,w); sph(-262,500,0,32,29,28,w)
def back(sk,shirt,hair,hc):
    s=cloth(shirt); h=mat(hc,.45,0,.3); loft([(-120,40,30),(-104,78,44),(-70,118,56),(20,132,62),(110,132,62)],s,2.5,wr=8); caps((0,-150,0),(0,-100,0),32,skin(sk)); sph(0,-205,0,82,100,80,cloth(hc) if hair=='tudung' else h)
    for q in(-1,1): sph(q*82,-190,-10,12,20,10,skin(sk)) if hair!='tudung' else None
    if hair=='tudung': loft([(-190,70,60),(-120,84,66),(-60,112,76),(-30,100,70)],cloth(hc),2,wr=6); return
    r=R3(3)
    for i in range(50):
        a=r.uniform(-70,70); y=r.uniform(-290,-140); z=70*math.sqrt(max(0,1-(a/84)**2)); 
        if hair=='curly': sph(a,y,z*.8,24,24,20,h,16)
        else: caps((a,y,z*.8),(a*1.04,y+9,z*.84),24,h,18)
