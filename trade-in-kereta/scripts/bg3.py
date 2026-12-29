"""3D sets behind the scenes, in metres: x right, y away from the camera, z up. Picture = SVG box -100,-140,1280,2200."""
import b3
from b3 import *
from mathutils import noise
BX=(-100,-140,1280,2200); CAM={}; F=2058; Rn=random.Random
RES=float(os.environ.get('BGRES','1'))
def cam(h0,H,f=F): CAM.update(h0=h0,H=H,f=f)
def at(px,py,d): return ((px-540)/CAM['f']*d,d,CAM['H']-(py-CAM['h0'])/CAM['f']*d)
def dist(py): return CAM['H']*CAM['f']/(py-CAM['h0'])
def shoot(path):
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; w,h=BX[2],BX[3]; c.clip_end=5000; c.clip_start=.1; s.render.film_transparent=False
    if CAM.get('ortho'): c.type='ORTHO'; c.ortho_scale=h*U; o.location=V(540,960,3000); o.rotation_euler=(math.pi/2,0,0)
    else: c.sensor_fit='VERTICAL'; c.sensor_height=24; c.lens=CAM['f']/h*24; c.shift_y=(CAM['h0']-960)/h; o.location=(0,0,CAM['H']); o.rotation_euler=(math.pi/2,0,0)
    s.render.resolution_x=round(w*RES); s.render.resolution_y=round(h*RES); s.render.filepath=str(path); s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('THR','4'))
    so=os.dup(1); dn=os.open(os.devnull,os.O_WRONLY); os.dup2(dn,1); bpy.ops.render.render(write_still=True); os.dup2(so,1); os.close(so); os.close(dn)
def sun(el,az,e,c,soft=3):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=rgb(c)[:3]; l.angle=math.radians(soft); o=bpy.data.objects.new('s',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=(math.radians(90-el),0,math.radians(az))
def sky(st,s=1.0):
    """st = [(height 0 horizon..1 top of picture, colour)]"""
    n=bpy.context.scene.world; n.use_nodes=True; t=n.node_tree; t.nodes.clear(); N=t.nodes.new; o=N('ShaderNodeOutputWorld'); b=N('ShaderNodeBackground'); b.inputs[1].default_value=s; r=N('ShaderNodeValToRGB'); g=N('ShaderNodeTexCoord'); m=N('ShaderNodeSeparateXYZ'); a=N('ShaderNodeMath'); a.operation='MULTIPLY'; a.inputs[1].default_value=2.0
    t.links.new(g.outputs['Generated'],m.inputs[0]); t.links.new(m.outputs['Z'],a.inputs[0]); t.links.new(a.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs[0]); t.links.new(b.outputs[0],o.inputs[0]); e=r.color_ramp.elements
    e[0].position,e[0].color=st[0][0],rgb(st[0][1]); e[1].position,e[1].color=st[-1][0],rgb(st[-1][1])
    for p,c in st[1:-1]: q=e.new(p); q.color=rgb(c)
SK=dict(day=[(0,'#d8f0ff'),(.3,'#7cc4f2'),(1,'#2b7fd6')],sunset=[(0,'#ffe08a'),(.16,'#ff9d4d'),(.42,'#d9516a'),(1,'#54297c')],dawn=[(0,'#ffe9c9'),(.3,'#ffb9a6'),(1,'#7f7fd0')],night=[(0,'#8a4f86'),(.25,'#4a3578'),(1,'#141136')],sakura=[(0,'#fff0ee'),(.35,'#bfe0fa'),(1,'#5aa5e6')])
def light(k,K_=1):
    sky(SK[k],{'night':.55,'sunset':.75,'dawn':.85}.get(k,.8))
    dict(day=lambda:sun(42,-38,3.6,'#fff3d8'),sunset=lambda:sun(16,-32,3.6,'#ffb066'),dawn=lambda:sun(26,-36,3.2,'#ffdcb8'),night=lambda:sun(38,-30,.9,'#9db4ff'),sakura=lambda:sun(44,-36,3.4,'#fff3e2'))[k]()
def matn(c1,c2,sc=3,rough=.9,bump=.3,coat=0):
    k=('n',c1,c2,sc,rough,bump,coat)
    if k in M: return M[k]
    m=mat(c1,rough,0,coat,key=str(k)); n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc; t.inputs['Detail'].default_value=5; g=n.nodes.new('ShaderNodeNewGeometry'); r=n.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.64; r.color_ramp.elements[0].color=rgb(c1); r.color_ramp.elements[1].color=rgb(c2)
    n.links.new(g.outputs['Position'],t.inputs['Vector']); n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],b.inputs['Base Color']); p=n.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=bump; p.inputs['Distance'].default_value=.04; n.links.new(t.outputs[0],p.inputs['Height']); n.links.new(p.outputs['Normal'],b.inputs['Normal']); M[k]=m; return m
def tiles(c1,c2,mortar,size,rough=.4,coat=0,off=0,bump=.4):
    k=('t',c1,c2,mortar,size,rough,coat); m=mat(c1,rough,0,coat,key=str(k)); n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); t=n.nodes.new('ShaderNodeTexBrick'); t.offset=off; g=n.nodes.new('ShaderNodeNewGeometry'); n.links.new(g.outputs['Position'],t.inputs['Vector']); I=t.inputs; I['Color1'].default_value=rgb(c1); I['Color2'].default_value=rgb(c2); I['Mortar'].default_value=rgb(mortar); I['Scale'].default_value=1; I['Brick Width'].default_value=size; I['Row Height'].default_value=size; I['Mortar Size'].default_value=.025*min(1,size)
    n.links.new(t.outputs['Color'],b.inputs['Base Color']); p=n.nodes.new('ShaderNodeBump'); p.invert=True; p.inputs['Strength'].default_value=bump; p.inputs['Distance'].default_value=.02; n.links.new(t.outputs['Fac'],p.inputs['Height']); n.links.new(p.outputs['Normal'],b.inputs['Normal']); return m
def poly(P,m,smooth=False): return bmo('p',lambda b:b.faces.new([b.verts.new(p) for p in P]),m,smooth)
def flat(x0,x1,y0,y1,z,m): return poly([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],m)
def Bx(x,y,z,w,d,h,m,bev=.04,rz=0):
    """z = bottom"""
    o=bmo('b',lambda b:bmesh.ops.create_cube(b,size=1),m); o.data.transform(Matrix.Diagonal((w,d,h,1))); o.location=(x,y,z+h/2); o.rotation_euler[2]=math.radians(rz)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=min(bev,.45*min(w,d,h)); q.segments=3
    else: o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
    return o
def Cy(x,y,z,r,h,m,r2=None,seg=32,bev=0): o=bmo('c',lambda b:bmesh.ops.create_cone(b,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h),m); o.location=(x,y,z+h/2); return o
def Sp(x,y,z,r,m,rz=None,seg=24,em=0): o=bmo('s',lambda b:bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=1),m); o.location=(x,y,z); o.scale=(r,r,rz or r); return o
def rod(P,r,m,res=4):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(P)-1); [setattr(s.points[i],'co',(*p,1)) for i,p in enumerate(P)]; c.materials.append(m); return link(bpy.data.objects.new('t',c))
def word(t,x,y,z,sz,m,d=.1): o=txt(t,100,m,0,0,0,10,1,sp=1.09); o.data.size=sz; o.data.extrude=d/2; o.data.bevel_depth=d*.12; o.location=(x,y,z); return o
def land(h,m,x0=-60,x1=60,y0=3,y1=140,n=110,k=1.6):
    def f(b):
        g=[]
        for j in range(n+1):
            y=y0+(y1-y0)*(j/n)**k; g.append([b.verts.new((x0+(x1-x0)*i/n,y,h(x0+(x1-x0)*i/n,y))) for i in range(n+1)])
        for j in range(n):
            for i in range(n): b.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
    return bmo('g',f,m)
def fb(x,y,s,sd=0): return noise.fractal(Vector((x/s+sd*7.3,y/s,sd)),1.0,2.0,4)
def mount(y,H,W,c1,c2,seed,base=-2,rx=300):
    land(lambda a,b_: base+max(0,H*(.55+.75*fb(a,b_,W,seed))*math.sin(min(1,max(0,(b_-y)/(W*1.1)))*math.pi/2)),matn(c1,c2,.05,1,0),-rx,rx,y,y+W*1.6,150,1)
def puff(seed):
    k=f'puff{seed}'
    if k in bpy.data.meshes: return bpy.data.meshes[k]
    b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=5,radius=1)
    for v in b.verts: n=v.co.normalized(); v.co=n*(1+.2*noise.noise(n*2.3+Vector((seed,0,0)))+.16*abs(noise.noise(n*7+Vector((seed,3,0))))+.07*noise.noise(n*16))
    me=bpy.data.meshes.new(k); b.to_mesh(me); b.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return me
def ob(me,m,loc,sc,rz=0):
    o=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(o)
    if not me.materials: me.materials.append(m)
    o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m; o.location=loc; o.scale=sc if hasattr(sc,'__len__') else (sc,)*3; o.rotation_euler[2]=rz; return o
GR=(('#3f8a35','#79b943'),('#2f7434','#5fa53c'),('#4d9a3a','#93c84f')); PK=(('#f39ab8','#ffd3e0'),('#ee86a9','#ffc3d6'))
def tree(x,y,z=0,s=1,seed=1,pal=GR):
    r=Rn(seed); Cy(x,y,z,.16*s,2.2*s,mat('#6b4630',.9,bump=.5,bs=6),.1*s,14); m=matn(*pal[seed%len(pal)],2.5/s,.95,.7)
    for i in range(9): a=i*2.4; q=(.95 if i else 0)*s; ob(puff(i%4),m,(x+math.cos(a)*q*r.uniform(.6,1),y+math.sin(a)*q*r.uniform(.6,1),z+(2.7+.9*(i%3)*.8+(1.3 if not i else 0))*s),r.uniform(.85,1.15)*s,a)
def bush(x,y,z=0,s=1,seed=1,pal=GR):
    r=Rn(seed)
    for i in range(4): ob(puff(i),matn(*pal[seed%len(pal)],4/s,.95,.7),(x+(i-1.5)*.5*s,y+r.uniform(-.2,.2)*s,z+.35*s),(.6*s*r.uniform(.8,1.1),.55*s,.55*s*r.uniform(.8,1.2)),i)
def palm(x,y,z=0,h=6,seed=1):
    r=Rn(seed); lean=r.uniform(-.8,.8); P=[(x+lean*(i/8)**2,y,z+h*i/8) for i in range(9)]; rod(P,.13,mat('#94714c',.9,bump=.6,bs=5)); tx,ty,tz=P[-1]; g=mat('#3c8a36',.6); g2=mat('#5aa83e',.6)
    for i in range(13):
        a=i*2.399; L=r.uniform(1.9,2.7); up=r.uniform(.2,1.0)
        def f(b,a=a,L=L,up=up):
            n=9; q=[]
            for k in range(n+1):
                t=k/n; d=L*t; zz=up*math.sin(t*2.2)-1.5*t*t; w=.34*math.sin(min(1,t*1.15+.08)*math.pi)**.7+.02; c,s=math.cos(a),math.sin(a); q.append([b.verts.new((d*c-w*j*s,d*s+w*j*c,zz-abs(j)*.16)) for j in(-1,0,1)])
            for u,v in zip(q,q[1:]):
                for j in(0,1): b.faces.new((u[j],u[j+1],v[j+1],v[j]))
        bmo('f',f,g if i%2 else g2).location=(tx,ty,tz)
    for i in range(3): Sp(tx+.16*math.cos(i*2),ty+.16*math.sin(i*2),tz-.12,.14,mat('#8a5a2a',.5))
def blades(area_,n,m,h=.18,z=lambda x,y:0,seed=1,skip=lambda x,y:False):
    r=Rn(seed)
    def f(b):
        for _ in range(n):
            y=area_[2]+(area_[3]-area_[2])*r.random()**1.8; x=r.uniform(area_[0],area_[1])
            if skip(x,y): continue
            zz=z(x,y); a=r.random()*3.14; q=.022*(1+y/14); hh=h*r.uniform(.6,1.3); c,s=math.cos(a)*q,math.sin(a)*q; b.faces.new([b.verts.new(p) for p in((x-c,y-s,zz),(x+c,y+s,zz),(x+r.uniform(-.06,.06),y,zz+hh))])
    bmo('bl',f,m)
def lamp(x,y,side=1,night=0,h=6.5,z=0):
    m=mat('#59626f',.4,.5); rod([(x,y,z),(x,y,z+h-.6),(x+side*.3,y,z+h-.1),(x+side*1.5,y,z+h)],.07,m); Bx(x+side*1.6,y,z+h-.08,.7,.3,.12,m); Bx(x+side*1.6,y,z+h-.14,.55,.24,.06,mat('#ffe3a0',.4,em=14 if night else .6),0)
    if night: l=bpy.data.lights.new('p','SPOT'); l.energy=900; l.color=rgb('#ffc06a')[:3]; l.spot_size=2.1; l.spot_blend=.6; l.shadow_soft_size=.3; o=bpy.data.objects.new('p',l); bpy.context.scene.collection.objects.link(o); o.location=(x+side*1.6,y,z+h-.3)
def build(x,y,w,d,h,c,k,seed):
    r=Rn(seed); Bx(x,y,-.2,w,d,h+.2,mat(c,.7),.08); Bx(x,y,h,w+.3,d+.3,.35,mat('#e9e4dc' if k=='day' else c,.7),.05)
    if r.random()<.6: Bx(x+w*.2,y,h+.3,w*.25,d*.3,1.1,mat('#9aa3b0',.6),.05)
    L=[[],[]]; fy=y-d/2-.02
    for i in range(int((w-.6)//1.25)):
        for j in range(int((h-1.6)//1.6)):
            a=x-w/2+.55+i*1.25+((w-.6)%1.25)/2; b=1.7+j*1.6; L[r.random()<(.55 if k!='day' else .06)].append(((a,fy,b),(a+.8,fy,b),(a+.8,fy,b+1.0),(a,fy,b+1.0)))
    sx=x-math.copysign(w/2+.02,x)
    for i in range(int((d-.6)//1.4)):
        for j in range(int((h-1.6)//1.6)): a=y-d/2+.5+i*1.4; b=1.7+j*1.6; L[r.random()<(.5 if k!='day' else .06)].append(((sx,a,b),(sx,a+.8,b),(sx,a+.8,b+1.0),(sx,a,b+1.0)))
    for q,m in zip(L,(mat('#2f4f78',.08,0,.8) if k=='day' else mat('#1a2144',.1,0,.8),mat('#ffd58a',.4,em=2.4 if k=='night' else 1.0))):
        if q: bmo('w',lambda b:[b.faces.new([b.verts.new(p) for p in f]) for f in q],m,False)
    if r.random()<.7: Bx(x,fy-.45,1.25,w*.8,.9,.12,mat(r.choice(['#d8433f','#2f9a6a','#e8963a','#3a6fd0']),.5),.04)
def toy(x,y,c,rz=0,s=1,z=0,lampon=0):
    e=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(e); L=[Bx(0,0,.3,1.8,4.2,.62,mat(c,.25,0,1),.22),Bx(0,.25,.85,1.55,2.3,.6,mat('#1d2a3c',.08,0,1),.24),Bx(0,.3,1.34,1.42,1.8,.14,mat(c,.25,0,1),.07)]
    for q in(-1,1):
        for w in(-1.3,1.3): o=Cy(q*.8,w,0,.36,.26,mat('#1b1a20',.7),seg=28); o.data.transform(Matrix.Rotation(math.pi/2,4,'Y')); o.location=(q*.8,w,.36); L.append(o)
        L+=[Bx(q*.6,-2.1,.6,.38,.08,.18,mat('#fff3c8',.2,em=9 if lampon else 1.2),.03),Bx(q*.62,2.1,.62,.36,.08,.16,mat('#ff2a2a',.2,em=1.4),.03)]
    L.append(Bx(0,-2.12,.38,.6,.05,.16,mat('#f4f4f4',.5),.01))
    for o in L: o.parent=e
    e.location=(x,y,z); e.rotation_euler[2]=math.radians(rz); e.scale=(s,)*3
# ---------- sets
def hw(k):
    cam(1000,3); light(k); n=k=='night'; g=matn('#4f9438','#86bb46',.6,.95,.6)
    H=lambda x,y: -.12+max(0,(abs(x)-11))*.05*(1+fb(x,y,9))+max(0,y-60)*.004*max(0,abs(x)-9)*.3; land(H,g)
    road=matn('#5d5864','#66606b',1.4,.85,.35); flat(-8.2,8.2,2,400,0,road); w=mat('#f6f0e2',.6)
    for x in(-7.5,7.5): flat(x-.11,x+.11,2,400,.012,w)
    for x in(-2.5,2.5): [flat(x-.09,x+.09,y,y+3,.012,w) for y in range(3,220,8)]
    s=mat('#d4dae3',.3,.7)
    for q in(-1,1):
        rod([(q*8.9,4,.72),(q*8.9,200,.72)],.13,s); [Bx(q*8.95,y,0,.12,.12,.75,s,0) for y in range(6,140,4)]
        for i,y in enumerate((17,29,44,64,90)): palm(q*(11.6+i%2),y,.1,6.5+i%3,i+(5 if q>0 else 0))
        for i,y in enumerate((23,37,53,75)): bush(q*(10.8+i*.7),y,.1,1.5,i); tree(q*(16+i*3),y+4,.2,1.7,i+q+2)
        [lamp(q*9.5,y,-q,n) for y in(33,58,90)]
    blades((-15,15,5,40),16000,mat('#7fbf45',.8),.24,H,2,lambda x,y:abs(x)<9.2)
    c={'sunset':(('#7a4a78','#935a80'),('#4d6a4c','#6f8a50')),'dawn':(('#8f8fc4','#b0a3cc'),('#5d8a5a','#86ad60')),'day':(('#7fa9cc','#9cc3d8'),('#4f8a4c','#7bb155'))}[k]; mount(260,62,90,*c[0],2); mount(130,20,60,*c[1],5)
    for x,y,cc,rz in((-4.9,44,'#e0a92e',0),(.2,62,'#3a78c8',0),(5,38,'#d9dde4',180),(4.8,80,'#c9353c',180),(-5,95,'#eef1f6',0)): toy(x,y,cc,rz)
    gm=mat('#1f7a46',.5); y=74; [Bx(q*9.3,y,0,.35,.35,8.4,s,.05) for q in(-1,1)]; Bx(0,y,7.6,18.8,.3,.35,s,.05); Bx(-4,y-.3,6.4,6.4,.14,2.8,gm,.06); Bx(4.4,y-.3,6.4,5.4,.14,2.8,gm,.06); word('TRADE-IN',-4,y-.42,7.4,1.25,w); word('RECON',4.4,y-.42,7.4,1.25,w)
def meadow(k):
    cam(1000,3); light(k); H=lambda x,y: -.1+.5*fb(x,y,14,3)*min(1,y/25)+max(0,y-38)*.05*(1+fb(x,y,22,1)); land(H,matn('#58a03b','#9acb4d',.5,.95,.5),-70,70,3,170); blades((-16,16,5,36),26000,mat('#8ccb4a',.8),.22,H,3); r=Rn(3)
    for i in range(16): x=r.choice([-1,1])*r.uniform(8,34); y=r.uniform(26,90); tree(x,y,H(x,y)-.1,r.uniform(1.3,2.1),i)
    for i in range(9): x=r.uniform(-14,14); y=r.uniform(28,44); bush(x,y,H(x,y),r.uniform(.8,1.3),i)
    for i in range(120): x=r.uniform(-9,9); y=r.uniform(8,26); z=H(x,y)+.2; Sp(x,y,z,.07,mat(r.choice(['#ffffff','#ffd84a','#ff8ab0']),.6),.05,10)
    a=dict(dawn=(('#9a93cc','#bfa8cf'),('#6fa06a','#9cbf6a')),day=(('#86b4d6','#a8d0e2'),('#5b9a50','#8fc25a')))[k]; mount(270,58,90,*a[0],4); mount(150,20,60,*a[1],8)
def cross():
    cam(1000,3); light('day'); H=lambda x,y:-.12+.3*fb(x,y,16,3)*min(1,y/40)+max(0,y-50)*.04; land(H,matn('#58a03b','#93c74c',.5,.95,.5),-70,70,3,170); m=matn('#5d5864','#66606b',1.4,.85,.35); w=mat('#f6f0e2',.6)
    def ribbon(P,a,b,z,m,dash=0):
        def f(bm):
            v=[]
            for i,(x,y) in enumerate(P):
                x2,y2=P[min(i+1,len(P)-1)]; x1,y1=P[max(i-1,0)]; d=math.hypot(x2-x1,y2-y1); nx,ny=(y2-y1)/d,-(x2-x1)/d; v.append((bm.verts.new((x+nx*a,y+ny*a,z)),bm.verts.new((x+nx*b,y+ny*b,z))))
            for i,(p,q) in enumerate(zip(v,v[1:])):
                if (not dash or i%4<2) and (not dash or P[i][1]>13): bm.faces.new((p[0],p[1],q[1],q[0]))
        bmo('r',f,m,False)
    for q in(-1,1):
        P=[(q*(.0+26*max(0,t-.12)**1.7),2+70*t) for t in[i/60 for i in range(61)]]; ribbon(P,-3.6,3.6,.02+(q>0)*.004,m); ribbon(P,-.08,.08,.035,w,1)
        for e in(-3.35,3.35): ribbon([p for p in P if p[1]>(34 if e*q<0 else 0)],e-.08,e+.08,.034,w)
    r=Rn(6); inside=lambda x,y: min(abs(x-q*26*max(0,(y-2)/70-.12)**1.7) for q in(-1,1))<4.4; blades((-15,15,5,36),20000,mat('#8ccb4a',.8),.2,H,3,inside)
    for x,y,s in((0,36,1.5),(-2,42,1.8),(2.2,44,1.7),(0,52,2.2)): tree(x,y,H(x,y),s,int(y))
    for i in range(16): x=r.choice([-1,1])*r.uniform(17,40); y=r.uniform(24,95); tree(x,y,H(x,y),r.uniform(1.4,2.2),i)
    mount(270,56,90,'#86b4d6','#a8d0e2',4); mount(150,18,60,'#5b9a50','#8fc25a',8)
def city(k):
    cam(1000,3); light(k); wet=k=='night'; flat(-60,60,2,160,0,tiles('#5a5272' if wet else '#d5c9bd','#4e4766' if wet else '#c9bbae','#38334e' if wet else '#a8998d',1.6,.16 if wet else .55,.6 if wet else .1)); r=Rn(9)
    cs=dict(day=['#e8c79a','#d98b72','#8fb3d1','#efe2c8','#a9c7a0','#c9a3b4'],night=['#3c3566','#4a3d70','#2f3a66','#54406e'],sunset=['#a8627a','#c97a6a','#7a5a92','#d99a70'])[k]
    x=-34; i=0
    while x<34: w=r.uniform(6,9.5); build(x+w/2,58+r.uniform(-2,4),w,9,r.uniform(13,29),cs[i%len(cs)],k,i); x+=w+.4; i+=1
    for q in(-1,1):
        for j,y in enumerate((44,33)): build(q*(15.5+j*1.2),y,7,8,r.uniform(9,16),cs[(i+j+q)%len(cs)],k,40+j+q)
        [lamp(q*8.2,y,-q,wet) for y in(26,40)]; [tree(q*9.8,y,0,1.15,y+q,GR) for y in(22,30)]; Bx(q*7,24,0,1.9,.5,.42,mat('#8a5e3c',.6),.05); [Cy(q*5.6,y,0,.12,.8,mat('#ffc12e',.4)) for y in(18,21,24)]
    if k=='night':
        for i in range(70): Sp(r.uniform(-190,190),500,r.uniform(60,420),r.uniform(.5,1.1),mat('#ffffff',.5,em=3),None,8)
def room(wall,ceil,floor,H=5.6,D=17.4,W=9):
    flat(-W,W,1,D,0,floor); poly([(-W,D,0),(W,D,0),(W,D,H),(-W,D,H)],wall); [poly([(q*W,1,0),(q*W,D,0),(q*W,D,H),(q*W,1,H)],wall) for q in(-1,1)]; flat(-W,W,1,D,H,ceil)
def strips(H,e,c='#fff4e0',xs=(-4.6,0,4.6),D=17.4):
    for x in xs:
        for y in(6,10,14): Bx(x,y,H-.1,2.4,.34,.08,mat(c,.4,em=e),0)
        l=bpy.data.lights.new('r','AREA'); l.shape='RECTANGLE'; l.size=2.6; l.size_y=11; l.energy=170*e/6; l.color=rgb(c)[:3]; o=bpy.data.objects.new('r',l); bpy.context.scene.collection.objects.link(o); o.location=(x,9,H-.2)
def plant(x,y,s=1):
    Cy(x,y,0,.3*s,.6*s,mat('#f4f0ea',.4,0,.4),.4*s); g=mat('#3f8f3d',.5,0,.2)
    for i in range(12): a=i*2.4; L=(.9+.3*(i%3))*s; rod([(x,y,.55*s),(x+math.cos(a)*L*.25,y+math.sin(a)*L*.25,.55*s+L*.8),(x+math.cos(a)*L*.62,y+math.sin(a)*L*.62,.55*s+L*.95)],.05*s,g)
def showroom(k,name=1):
    cam(860,2.2); d=k=='day'
    if d: sky(SK['day'],.45)
    else: sky(SK['night'],.35)
    room(mat('#f4eee6' if d else '#28345c',.6),mat('#fbf8f3' if d else '#1c2546',.7),tiles('#ece6de' if d else '#2a3258','#e4ddd4' if d else '#262e52','#c9c0b6' if d else '#3e4a7c',2.2,.07,.7,bump=.1)); strips(5.6,1.7 if d else 3.6,'#fff4e0' if d else '#b8c8ff')
    fr=mat('#2b2f3a',.35,.4)
    for i in range(5):
        x=-6.6+i*3.3; Bx(x,17.36,.35,2.9,.02,3.9,mat('#bfe4ff' if d else '#22386e',.3,em=1.05 if d else .5),0)
        for a in(-1.5,1.5): Bx(x+a,17.3,.25,.12,.16,4.1,fr,.02)
        for z in(.25,2.9,4.25): Bx(x,17.3,z,3.1,.14,.1,fr,.02)
        [ob(puff(j),matn('#4d9a3a','#93c84f' if d else '#2f6f4a',3,.95,.5),(x-.9+j*.9,17.25,.55+.25*(j%2)),(.62,.05,.6+.2*(j%2))) for j in range(3)] if d else None
    Bx(0,17.2,4.45,13.5,.2,.9,mat('#c9202c',.35,0,.5),.08); name and word('KERETA RECON JEPUN',0,17.05,4.64,.74,mat('#ffffff',.4,em=.8),.08)
    for q in(-1,1): plant(q*7.4,15.6,1.7); Bx(q*8.96,10,1.5,.06,3.4,2.0,fr,.03); Bx(q*8.9,10,1.62,.05,3.15,1.76,mat('#e8963a' if q<0 else '#2f7fd6',.5,em=.35),0)
    Cy(0,10.2,0,4.6,.12,mat('#fdfbf8' if d else '#35407a',.15,0,.8),4.5,96); o=bmo('t',lambda b:bmesh.ops.create_cone(b,cap_ends=False,segments=96,radius1=4.62,radius2=4.62,depth=.03),mat('#ffd27a' if d else '#6fb0ff',.4,em=5)); o.location=(0,10.2,.06)
def workshop():
    cam(860,2.2); sky(SK['night'],.9); room(tiles('#5d70a0','#566897','#43538a',.9,.6),mat('#20294a',.7),tiles('#6d7694','#646d8b','#515a78',2.4,.22,.5,bump=.12)); y=mat('#ffc21f',.4); k=mat('#20202a',.5); s=mat('#cdd5e0',.25,.8); w=mat('#a26a3c',.7,bump=.3,bs=4)
    for i in range(24): Bx(-8.6+i*.75,14.2,.003,.38,.4,.006,y if i%2 else k,0)
    Bx(-4.6,17.25,2.0,5.2,.12,2.6,w,.05); r=Rn(3)
    for i in range(7): x=-6.7+i*.7; Bx(x,17.12,2.5+.2*(i%2),.1,.08,1.3,s,.03); (Sp if i%2 else Cy)(x,17.12,*( (3.95,.19,s) if i%2 else (3.7,.17,.2,s))) 
    Bx(4.6,16.9,0,3.0,.9,2.5,mat('#c42a2a',.35,0,.6),.08)
    for j in range(5): Bx(4.6,16.42,.2+j*.45,2.7,.06,.38,mat('#dd3c38',.35,0,.6),.03); Bx(4.6,16.36,.36+j*.45,1.0,.05,.06,s,.02)
    for i in range(3): Bx(3.7+i*.8,16.8,2.5,.5,.4,.5+.2*(i%2),mat(['#2f7fd6','#ffc21f','#35a860'][i],.4),.05)
    def tyre(x,yy,z): o=bmo('ty',lambda b:None,k); bpy.data.objects.remove(o); bpy.ops.mesh.primitive_torus_add(location=(x,yy,z),major_radius=.42,minor_radius=.19); o=bpy.context.object; o.data.materials.append(mat('#1f1e25',.8,bump=.3,bs=20)); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.scale[2]=.85
    for q,n in((-7.9,4),(-6.8,3),(7.6,4)):
        for j in range(n): tyre(q,15.4,.16+j*.33)
    for x in(-3.3,0,3.3):
        rod([(x,11,5.6),(x,11,4.7)],.03,k); o=Cy(x,11,4.35,.62,.36,mat('#ffb02a',.3,0,.5),.14); Sp(x,11,4.36,.17,mat('#fff0c0',.3,em=18),None,16); l=bpy.data.lights.new('p','SPOT'); l.energy=2600; l.color=rgb('#ffd9a0')[:3]; l.spot_size=1.7; l.spot_blend=.8; l.shadow_soft_size=.4; q=bpy.data.objects.new('p',l); bpy.context.scene.collection.objects.link(q); q.location=(x,11,4.2)
    strips(5.6,7,'#dfe8ff',(-5.5,5.5)); Bx(-8.4,11,0,.9,3,1.1,w,.05); Bx(8.4,11,0,.9,3,1.1,w,.05)
def stage():
    cam(860,2.2); sky([(0,'#2a0a18'),(1,'#1a0610')],.5); c=mat('#b3162a',.62,0,.15)
    def cur(x0,x1,y,H,amp,m,n=300,z0=0):
        def f(b):
            v=[[b.verts.new((x0+(x1-x0)*i/n,y+amp*math.sin(i*.42+.5*math.sin(i*.07))*(1 if j else .7),z0+(H-z0)*j)) for j in(0,1)] for i in range(n+1)]
            for p,q in zip(v,v[1:]): b.faces.new((p[0],q[0],q[1],p[1]))
        bmo('cu',f,m)
    cur(-9,9,16.5,9,.26,c); [cur(q*4.0,q*7.5,13.4,9,.24,mat('#8f1022',.62,0,.15),110) for q in(-1,1)]
    def val(b):
        n=240; v=[]
        for i in range(n+1): x=-7+14*i/n; dz=.75*abs(math.sin(x*1.1)); v.append((b.verts.new((x,13+.14*math.sin(i*.7),9)),b.verts.new((x,12.8+.14*math.sin(i*.7),5.5+dz*-1.0))))
        for p,q in zip(v,v[1:]): b.faces.new((p[1],q[1],q[0],p[0]))
    bmo('v',val,mat('#c9203a',.6,0,.2)); [rod([(-7+14*i/120,12.75,5.5-.75*abs(math.sin((-7+14*i/120)*1.1))) for i in range(121)],.06,mat('#ffc02a',.3,.6))]
    w=[mat(x,.32,0,.5,bump=.12,bs=2) for x in('#a8663a','#9a5a32','#b57244')]; [Bx(-9+i*.62,9.4,-.1,.6,15,.1,w[i%3],.012) for i in range(30)]
    for i in range(13): x=-6+i; Sp(x,15.6,.14,.11,mat('#fff0b8',.3,em=9),None,14); Cy(x,15.6,0,.17,.1,mat('#3a2a20',.5))
    for x,cc in((-3.8,'#ffd9a0'),(0,'#fff3d0'),(3.8,'#ffd9a0')): l=bpy.data.lights.new('p','SPOT'); l.energy=7500; l.color=rgb(cc)[:3]; l.spot_size=.75; l.spot_blend=.5; o=bpy.data.objects.new('p',l); bpy.context.scene.collection.objects.link(o); o.location=(x*1.4,3,9); o.rotation_euler=(Vector((x*.7,15,2.4))-o.location).to_track_quat('-Z','Y').to_euler()
def house():
    cam(1000,3); light('day'); H=lambda x,y:-.08+max(0,y-55)*.05; land(H,matn('#58a03b','#93c74c',.5,.95,.5)); flat(-3.6,7.2,2,31,.01,tiles('#d9d0c5','#cfc5b9','#b0a598',1.3,.6)); w=mat('#fff0d2',.7); rf=tiles('#c8502f','#b9462a','#8f331f',.55,.6,off=.5,bump=1); wh=mat('#ffffff',.5)
    Bx(1.5,36,0,15,9,5.2,w,.05); Bx(3.3,34,5.2,9.5,8,3.4,w,.05)
    def roof(x,y,z,W,D,h): ex_=[(x-W/2,y-D/2,z),(x+W/2,y-D/2,z),(x+W/2,y+D/2,z),(x-W/2,y+D/2,z)]; a,b=(x-W/2+D*.35,y,z+h),(x+W/2-D*.35,y,z+h); poly([ex_[0],ex_[1],b,a],rf); poly([ex_[1],ex_[2],b],rf); poly([ex_[3],ex_[0],a],rf); poly([ex_[2],ex_[3],a,b],rf); Bx(x,y-D/2+.1,z-.22,W,.25,.24,wh,.03)
    roof(1.5,36,5.2,17,11.5,2.4); roof(3.3,34,8.6,11.5,10,2.8)
    def win(x,y,z,a,b): Bx(x,y,z,a+.3,.14,b+.3,wh,.03); Bx(x,y-.06,z+.15,a,.1,b,mat('#4f86b8',.06,0,1),0); Bx(x,y-.12,z+.15,.09,.1,b,wh,0); Bx(x,y-.12,z+.1+b/2,a,.1,.09,wh,0); Bx(x,y-.2,z-.12,a+.6,.35,.14,wh,.03)
    win(1.2,29.95,6.3,1.9,1.5); win(5.4,29.95,6.3,1.9,1.5); win(-2.8,31.45,1.5,2.4,1.9); Bx(1.4,31.42,0,1.7,.16,3.0,wh,.03); Bx(1.4,31.34,0,1.4,.14,2.8,mat('#8a3b22',.35,0,.5),.03); Sp(1.9,31.2,1.35,.09,mat('#ffc02a',.3,.6))
    [Bx(x,28.2,0,.3,.3,3.7,wh,.04) for x in(3.4,8.6)]; Bx(6,29.6,3.7,6.2,4.4,.3,wh,.05); Bx(6,31.4,0,4.2,.16,3.1,mat('#cfd6de',.4),.02); [Bx(6,31.3,.3+i*.55,4.1,.08,.05,mat('#aab3bf',.4),0) for i in range(5)]
    for i in range(24):
        x=-13+i*.42
        if x<-3.9: Bx(x,24,0,.22,.08,1.1,wh,.04)
    [Bx(-8.5,24.06,z,9.2,.06,.14,wh,.02) for z in(.35,.8)]; tree(-9.5,31,0,2.2,1); tree(12.4,33,0,2.4,2); tree(-13,44,0,2.6,3); [bush(x,27,0,1.0,int(x+9)) for x in(-7.5,-5.6,9.8,11.2)]; blades((-14,-3.8,6,30),12000,mat('#8ccb4a',.8),.2,H,3); blades((7.3,14,6,30),6000,mat('#8ccb4a',.8),.2,H,4); mount(150,18,60,'#5b9a50','#8fc25a',8); r=Rn(2)
    for i in range(50): Sp(r.choice([r.uniform(-9,-4.2),r.uniform(7.6,10)]),r.uniform(14,26),.24,.09,mat(r.choice(['#ff6a8a','#ffd84a','#ffffff']),.6),.06,10)
def desk():
    CAM['ortho']=1; world('#fff2dc','#c9a988',.5); area(-300,-300,1600,700,9000,'#fff0d6',(540,900,0)); area(1500,700,900,900,2200,'#bcd8ff',(540,900,0)); r=Rn(2)
    for i in range(9): x=-160+i*175; c=['#b87642','#a96836','#c2834c'][i%3]; box(x,960,-30,172,2400,40,matn(c,'#a9683a',1.6,.4,.25,.35),5)
    caps((960,1500,24),(1120,1080,24),17,mat('#1d4fae',.25,0,.7)); caps((1120,1080,24),(1130,1052,24),8,mat('#e8c46a',.25,.7),2); cyl(60,150,40,150,20,mat('#ffffff',.3,0,.5),bev=8); cyl(60,150,70,92,120,mat('#ffffff',.3,0,.5),bev=10); cyl(60,150,131,80,2,mat('#4a2412',.12,0,.6),bev=0); box(1030,130,20,250,330,40,mat('#2d303c',.4,0,.4),18); box(1030,30,42,200,70,8,mat('#b8d8b0',.2),6)
    for i in range(12): box(960+(i%3)*70,110+(i//3)*56,44,52,40,16,mat('#f2f2f4' if i%4 else '#ff9a3a',.4),8)
    for x,y,z in((60,1500,10),(110,1560,10),(75,1515,30)): cyl(x,y,z,62,18,mat('#ffb21c',.24,.75,.3),bev=5)
def office():
    cam(860,2.2); sky(SK['day'],.45); room(mat('#e9c79a',.7),mat('#fff8ee',.7),tiles('#c08a55','#b57f4c','#8f5f36',1.4,.35,.4)); strips(5.6,4); w=mat('#a86c3c',.4,0,.4,bump=.2,bs=3); d=dist(1420)
    Bx(0,d+.2,-.2,9,2.6,.34,w,.05); plant(-4.3,14,2.2); plant(4.6,14.5,2.0); cs=['#d8433f','#2f7fd6','#35a860','#f0a93a','#7a4fc0','#f3eee6']; r=Rn(4)
    for q in(-1,1):
        for z in(3.7,4.7):
            Bx(q*4.6,17.1,z,2.6,.5,.1,w,.02)
            for i in range(9): Bx(q*4.6-1.1+i*.26,17.05,z+.1,.2,.36,r.uniform(.45,.72),mat(r.choice(cs),.6),.02)
def classroom():
    cam(860,2.2); sky(SK['day'],.45); room(mat('#f1dcae',.7),mat('#fff8ee',.7),mat('#b98a58',.5),8.6); strips(8.6,5); w=mat('#9a5f33',.4,0,.4,bump=.2,bs=3)
    x0,_,z1=at(20,170,17.2); x1,_,z0=at(1060,880,17.2); Bx(0,17.2,z0-.15,x1-x0+.4,.18,z1-z0+.3,w,.05); Bx(0,17.08,z0,x1-x0,.1,z1-z0,matn('#23614d','#2d7059',.9,.75,.1),0); Bx(0,16.9,z0-.2,x1-x0,.4,.1,w,.02); word('FAHAM?',0,16.98,z1-2.0,1.75,mat('#fdfdf5',.9),.03); rod([(-2.6+5.2*i/30,16.98,z1-2.4-.12*math.sin(i/30*3.14)) for i in range(31)],.05,mat('#ffd22e',.8))
    d=dist(1330); Bx(0,d-1.2,-.4,10,2.6,.42,w,.06); r=Rn(3)
    for i,c in enumerate(('#d8433f','#2f7fd6','#35a860')): Bx(-3.0,d-.7,.02+i*.14,.9,.6,.13,mat(c,.5),.02,8*i)
    Sp(3.1,d-.6,.62,.42,matn('#2f86c9','#4fae5a',2.2,.3,0,.6)); Cy(3.1,d-.6,0,.26,.12,mat('#8a5e3c',.4)); rod([(3.1,d-.6,.1),(3.1,d-.6,.24)],.05,mat('#ffc02a',.3,.6))
def grid():
    cam(1050,1.6); sky([(0,'#5a78c8'),(1,'#2c4488')],1.0); room(tiles('#24407e','#213a74','#5d80d0',1.0,.45,.2,bump=.6),mat('#141f3f',.7),tiles('#24407e','#213a74','#5d80d0',1.0,.2,.5,bump=.3),7.6); w=mat('#eef3ff',.3,0,.5,em=.25); d=16.4
    a,b,c=at(130,450,d),at(130,1235,d),at(1012,1235,d); rod([a,b,c],.085,w); [o for o in(Cy(a[0],d,a[2],.22,.45,w,0),)]; o=Cy(0,0,0,.22,.45,w,0); o.rotation_euler[1]=math.pi/2; o.location=(c[0]+.2,d,c[2])
    for i in range(1,5): p=at(130+i*190,1235,d); Bx(p[0],d,p[2]-.12,.07,.07,.24,w,0); p=at(130,1235-i*160,d); Bx(p[0],d,p[2]-.03,.24,.07,.07,w,0)
    strips(7.6,7,'#a9c4ff')
def downhill():
    cam(560,8); light('day'); s=math.radians(21.8); T=Matrix.Translation(Vector((0,0,at(540,1024,20)[2])))@Matrix.Rotation(s,4,'Y'); o=[]; m=matn('#5d5864','#66606b',1.4,.85,.35); w=mat('#f6f0e2',.6)
    def add(q): q.matrix_basis=T@q.matrix_basis; return q
    add(flat(-40,40,16.6,24,0,m)); [add(flat(-40,40,y,y+.16,.02,w)) for y in(17,23.4)]; [add(flat(x,x+2.4,20.2,20.4,.02,w)) for x in range(-40,40,5)]; add(Bx(0,8.2,-3,90,16.8,2.98,matn('#58a03b','#93c74c',.5,.95,.5),0)); add(Bx(0,41,-3.4,90,34,3.4,matn('#4f9438','#86bb46',.4,.95,.5),0)); g=mat('#d4dae3',.3,.7); add(rod([(-40,24.8,.8),(40,24.8,.8)],.13,g)); [add(Bx(x,24.8,0,.14,.14,.8,g,0)) for x in range(-38,40,3)]
    zz=lambda x:T@Vector((x,0,0)); r=Rn(3)
    for i in range(20): x=r.uniform(-16,16); y=r.uniform(28,50); z=at(540,1024,20)[2]-math.tan(s)*x; tree(x,y,z-.3,r.uniform(1.3,2.1),i)
    land(lambda x,y:-14,matn('#4f9438','#86bb46',.1,.95,.2),-300,300,40,300,20); mount(240,64,90,'#7a4a78','#935a80',2,-14); mount(140,26,60,'#4d6a4c','#6f8a50',5,-14)
def japan():
    cam(1000,3); light('sakura'); land(lambda x,y:-.35+.06*fb(x,y,3,2),matn('#2f8fc0','#57b8d8',.4,.12,.5,.5),-200,200,34,420,120); flat(-60,60,2,35,0,tiles('#d8d2c8','#cdc6bb','#a9a196',1.5,.6)); Bx(0,35,-.6,120,.8,1.0,mat('#b8b0a6',.8),.05)
    def fuji(b):
        n=120; g=[]
        for j in range(41):
            t=j/40; rad=230*(1-t)**1.55+13*(t>0) ; g.append([b.verts.new((-30+rad*math.cos(a)*(1+.03*math.sin(a*9)),640+rad*math.sin(a),130*t+(2*math.sin(a*7) if j==40 else 0))) for a in[2*math.pi*i/n for i in range(n)]])
        for p,q in zip(g,g[1:]):
            for i in range(n): b.faces.new((p[i],p[(i+1)%n],q[(i+1)%n],q[i]))
        b.faces.new(g[-1])
    o=bmo('f',fuji,matn('#5f7fb8','#7492c4',.03,1,0)); o.data.materials.append(matn('#ffffff','#eef4ff',.05,.8,0))
    for p in o.data.polygons: c=p.center; a=math.atan2(c.y-640,c.x+30); p.material_index=1 if c.z>78+9*math.sin(a*11)+6*math.sin(a*23) else 0
    mount(380,24,60,'#6f9a78','#8fb58a',7,-3); r=Rn(5)
    for x,y,s in((-7.5,24,2.0),(9.2,26,2.3),(-12,31,2.2),(13.5,33,2.2),(6.4,33,1.5),(-4.6,33.5,1.3)): tree(x,y,0,s,int(abs(x)*3),PK)
    for i in range(260): x=r.uniform(-9,9); y=r.uniform(6,32); Sp(x,y,.02,.06,mat('#ffb9cd',.8),.012,8)
    rm_=mat('#d9281f',.4,0,.3); [Cy(q*2.1-4.2,30,0,.3,6,rm_) for q in(-1,1)]; Bx(-4.2,30,4.6,5.6,.42,.46,rm_,.05); Bx(-4.2,30,5.8,7.0,.7,.55,rm_,.08); Bx(-4.2,30,6.3,7.5,.9,.25,mat('#2b2733',.5),.05)
def port():
    cam(1000,3); light('day'); land(lambda x,y:-1.2+.09*fb(x,y,3,2),matn('#1f7fb4','#4fb3d6',.35,.12,.6,.5),-300,300,21,600,130); flat(-60,60,2,21.5,0,tiles('#a8a4ac','#9c98a2','#7d7985',2.2,.7)); Bx(0,21.6,-1.6,120,.5,1.8,mat('#8a8690',.8),.05); [Bx(x*1.3,20.9,.003,.65,.7,.01,mat('#ffc21f' if x%2 else '#2b2733',.6),0) for x in range(-14,15)]; r=Rn(8); cs=['#d8433f','#2f7fd6','#35a860','#f0a93a','#7a4fc0','#e8ecf2']
    for i in range(12): Bx(-150+i*27+r.uniform(-6,6),330,-1,r.uniform(12,20),14,r.uniform(18,62),mat(r.choice(['#a9c0d8','#bccfe2','#9db5d0']),.8),0)
    for x,n in((9.5,3),(12.2,2)):
        for j in range(n): Bx(x,18-j*.0,j*2.5,2.5,5.6,2.46,mat(cs[(j+int(x))%6],.5),.05); [Bx(x-1.28,15.6+q*.36,j*2.5+.12,.05,.2,2.2,mat(cs[(j+int(x))%6],.5),0) for q in range(14)]
    [Cy(x,20.4,0,.28,.6,mat('#3a3a44',.5),.2) for x in(-7,-1.5,4,8)]; mount(430,30,60,'#8fb3cc','#a9cadb',3,-2)
def split(c1,c2):
    cam(480,5.34); sky([(0,'#ffffff'),(1,'#dfe8ff')],.5); w=mat('#ffffff',.3,0,.5); z=3.24
    def back(c,z0,z1):
        for i in range(26): Bx(-8+i*.64,18.2,z0,.6,.3,z1-z0,mat(c,.45,0,.3),.09)
    back(c1,z+.0,9.5); back(c2,-.1,z); flat(-9,9,3,18.2,0,mat(c2,.18,0,.6)); Bx(0,15.4,z-.5,18,5.6,.5,mat(c1,.2,0,.6),.08); Bx(0,12.55,z-.56,18,.14,.62,w,.05)
    for x,y,zz,e in((-4,6,9.2,800),(4.5,5,9.0,560)): l=bpy.data.lights.new('a','AREA'); l.size=3; l.energy=e; l.color=rgb('#fff2dc')[:3]; o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=(x,y,zz); o.rotation_euler=(Vector((0,15,2.4))-o.location).to_track_quat('-Z','Y').to_euler()
    for i in range(7): Bx(-6+i*2,12.4,z-.72,.9,.2,.1,mat('#fff0c0',.3,em=5),.03)
def disc(mask):
    """sunburst wall; lit from its own centre, so it can be turned"""
    CAM['ortho']=1; BXs=(-900,-900,1800,1800); globals()['BX']=BXs; n=16; W=1300
    world('#ffffff','#ffffff',.35 if not mask else 1); 
    for i in range(2*n):
        a0,a1=math.pi*i/n,math.pi*(i+1)/n; up=i%2; m=mat('#ffffff',.55,em=1) if mask and up else mat('#000000',.9) if mask else mat('#ffffff',.55); ex(f'M0 0 L{math.cos(a0)*W:.1f} {math.sin(a0)*W:.1f} L{math.cos(a1)*W:.1f} {math.sin(a1)*W:.1f}Z',m,120 if up else 40,0,14 if up else 4,x=0,y=0)
    if not mask: area(0,0,900,300,560,'#ffffff',(0,0,0))
_o=shoot
def shoot(path):
    if BX[0]==-900:
        s=bpy.context.scene; s.world.node_tree.nodes; b3.shoot(path,-900,-900,1800,1800,.9); return
    _o(path)
