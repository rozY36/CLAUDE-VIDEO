"""Blender core for the 3D parts: materials, shapes, light and the sprite camera. Coordinates are the scene's own SVG pixels
(x right, y down, 0,0 = the part's origin); 100 px = 1 Blender unit; z = towards the viewer."""
import bpy,bmesh,math,random,os,pathlib,sys
from mathutils import Vector,Matrix
from svgpathtools import parse_path
FONT=os.environ.get('BC_TTF','bc-normal.ttf'); U=.01
def rgb(h):
    h=h.lstrip('#'); return tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in(int(h[i:i+2],16)/255 for i in(0,2,4)))+(1,)
def reset(engine_samples=40):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.samples=engine_samples; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=4; c.caustics_reflective=c.caustics_refractive=False; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.sample_clamp_indirect=4
    s.view_settings.view_transform='Standard'; s.view_settings.look='None'; s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w'); s.world=w; M.clear(); return s
M={}
def mat(c,rough=.42,metal=0,coat=0,em=0,sss=0,bump=0,bs=60,alpha=1,trans=0,key=''):
    k=(c,rough,metal,coat,em,sss,bump,bs,alpha,trans,key)
    if k in M: return M[k]
    m=bpy.data.materials.new(str(len(M))); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED'); i=b.inputs
    i['Base Color'].default_value=rgb(c); i['Roughness'].default_value=rough; i['Metallic'].default_value=metal; i['Coat Weight'].default_value=coat; i['Coat Roughness'].default_value=.08; i['Alpha'].default_value=alpha; i['Transmission Weight'].default_value=trans
    if em: i['Emission Color'].default_value=rgb(c); i['Emission Strength'].default_value=em
    if sss: i['Subsurface Weight'].default_value=sss; i['Subsurface Radius'].default_value=(.25,.08,.04); i['Subsurface Scale'].default_value=.35
    if bump:
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bs; t.inputs['Detail'].default_value=3; tc=n.nodes.new('ShaderNodeTexCoord'); n.links.new(tc.outputs['Object'],t.inputs['Vector'])
        p=n.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value=bump; p.inputs['Distance'].default_value=.05; n.links.new(t.outputs['Fac'] if 'Fac' in t.outputs else t.outputs[0],p.inputs['Height']); n.links.new(p.outputs['Normal'],i['Normal'])
    M[k]=m; return m
def V(x,y,z=0): return Vector((x*U,-z*U,-y*U))
def link(o,m=None,smooth=True):
    if o.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(o)
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if smooth and o.type=='MESH': o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
    return o
def bmo(name,f,m,smooth=True):
    b=bmesh.new(); f(b); me=bpy.data.meshes.new(name); b.to_mesh(me); b.free(); return link(bpy.data.objects.new(name,me),m,smooth)
def sph(x,y,z,rx,ry,rz,m,seg=40,rot=(0,0,0)):
    o=bmo('s',lambda b:bmesh.ops.create_uvsphere(b,u_segments=seg,v_segments=seg//2,radius=1),m); o.location=V(x,y,z); o.scale=(rx*U,rz*U,ry*U); o.rotation_euler=rot; return o
def rot2(o,deg,x=0,y=0,z=0,axis='Y'):  # turn an object about a point; Y is the axis towards the viewer
    p=V(x,y,z); o.matrix_world=Matrix.Translation(p)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-p)@o.matrix_basis; o.matrix_basis=o.matrix_world.copy(); return o
def box(x,y,z,w,h,d,m,bev=6,seg=4):
    """x,y,z = centre"""
    o=bmo('b',lambda b:bmesh.ops.create_cube(b,size=1),m); o.location=V(x,y,z); o.data.transform(Matrix.Diagonal((w*U,d*U,h*U,1)))
    if bev:
        q=o.modifiers.new('b','BEVEL'); q.width=min(bev,.49*min(w,h,d))*U; q.segments=seg; q.harden_normals=False
    return o
def cyl(x,y,z,r,h,m,axis='z',r2=None,bev=3,seg=64):
    """axis z = towards the viewer (a disc), y = upright, x = lying"""
    o=bmo('c',lambda b:bmesh.ops.create_cone(b,cap_ends=True,segments=seg,radius1=r*U,radius2=(r if r2 is None else r2)*U,depth=h*U),m)
    if axis=='z': o.data.transform(Matrix.Rotation(math.pi/2,4,'X'))
    if axis=='x': o.data.transform(Matrix.Rotation(math.pi/2,4,'Y'))
    o.location=V(x,y,z)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev*U; q.segments=3; q.limit_method='ANGLE'
    return o
def tube(pts,r,m,closed=False,radii=None,res=8):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r*U; c.bevel_resolution=res; c.use_fill_caps=True; c.resolution_u=16; s=c.splines.new('NURBS' if len(pts)>2 else 'POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*V(*p),1); s.points[i].radius=(radii[i] if radii else 1)
    if len(pts)>2: s.order_u=min(4,len(pts)); s.use_endpoint_u=not closed
    s.use_cyclic_u=closed; o=link(bpy.data.objects.new('t',c)); c.materials.append(m); return o
def caps(p,q,r,m,r2=None):
    """capsule from p to q"""
    a,b=V(*p),V(*q); r2=r if r2 is None else r2; ob=[]
    for c,rr in((p,r),(q,r2)): ob.append(sph(*c,rr,rr,rr,m,32))
    d=b-a; o=bmo('k',lambda bm:bmesh.ops.create_cone(bm,cap_ends=False,segments=48,radius1=r*U,radius2=r2*U,depth=d.length),m); o.location=(a+b)/2; o.rotation_mode='QUATERNION'; o.rotation_quaternion=d.to_track_quat('Z','Y'); return ob+[o]
def ex(d,m,depth=30,z=0,bev=5,x=0,y=0,s=1,step=10,bres=3,side=None):
    """an SVG path as a solid with rounded edges"""
    c=bpy.data.curves.new('e','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=max(0,depth/2-bev)*U; c.bevel_depth=bev*U; c.bevel_resolution=bres; c.offset=-bev*U*.5
    for sub in parse_path(d).continuous_subpaths():
        P=[]
        for g in sub:
            n=1 if type(g).__name__=='Line' else max(4,int(g.length()/step))
            for i in range(n): p=g.point(i/n); P.append((p.real,p.imag))
        e=sub[-1].end
        if abs(complex(*P[0])-e)>1e-3: P.append((e.real,e.imag))
        if len(P)<3: continue
        q=c.splines.new('POLY'); q.points.add(len(P)-1); q.use_cyclic_u=True
        for i,(a,b) in enumerate(P): q.points[i].co=(a*s*U,-b*s*U,0,1)
    o=link(bpy.data.objects.new('e',c)); c.materials.append(m); o.rotation_euler=(math.pi/2,0,0); o.location=V(x,y,z); return o
FN={}
def txt(t,sz,m,x=0,y=0,z=0,depth=30,bev=3,off=0,align='CENTER',sp=1):
    """y = baseline"""
    f=FN.get('f'); 
    try: f and f.name
    except ReferenceError: f=None
    if not f: f=FN['f']=bpy.data.fonts.load(FONT)
    c=bpy.data.curves.new('x','FONT'); c.body=t; c.font=f; c.size=sz*U; c.align_x=align; c.extrude=depth/2*U; c.bevel_depth=bev*U; c.bevel_resolution=3; c.offset=(off-bev*.95)*U; c.space_character=sp*1.03; c.materials.append(m)
    o=link(bpy.data.objects.new('x',c)); o.rotation_euler=(math.pi/2,0,0); o.location=V(x,y,z); return o
def area(x,y,z,size,power,col='#ffffff',at=(0,0,0),sy=None,spread=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.color=rgb(col)[:3]; l.size=size*U; l.shape='RECTANGLE' if sy else 'DISK'
    if sy: l.size_y=sy*U
    if spread: l.spread=math.radians(spread)
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=V(x,y,z); d=V(*at)-o.location; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); return o
def world(top='#cfe2ff',bottom='#8a7f8c',s=.55):
    n=bpy.context.scene.world; n.use_nodes=True; t=n.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputWorld'); b=t.nodes.new('ShaderNodeBackground'); b.inputs[1].default_value=s; r=t.nodes.new('ShaderNodeValToRGB'); g=t.nodes.new('ShaderNodeTexCoord'); m=t.nodes.new('ShaderNodeSeparateXYZ'); a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.5; a.inputs[2].default_value=.5
    t.links.new(g.outputs['Generated'],m.inputs[0]); t.links.new(m.outputs['Z'],a.inputs[0]); t.links.new(a.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs[0]); t.links.new(b.outputs[0],o.inputs[0]); r.color_ramp.elements[0].color=rgb(bottom); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].color=rgb(top); r.color_ramp.elements[1].position=.7
def studio(cx,cy,r,k=1):
    """sprite light: warm key upper left, cool rim right, soft sky; the same for every part so they belong together"""
    world(); q=r/300
    area(cx-420*q,cy-560*q,620*q,420*q,95*q*q*k,'#fff0da',(cx,cy,0)); area(cx+560*q,cy-260*q,-260*q,360*q,120*q*q*k,'#a9d0ff',(cx,cy,0)); area(cx+300*q,cy+200*q,700*q,600*q,16*q*q*k,'#ffd9c8',(cx,cy,0))
def ground_catch(y,w=4000):  # invisible floor that only bounces light
    pass
def shoot(path,x0,y0,w,h,res=1.5):
    """orthographic front camera on the SVG box x0,y0,w,h"""
    s=bpy.context.scene; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=max(w,h)*U; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=V(x0+w/2,y0+h/2,3000); o.rotation_euler=(math.pi/2,0,0); c.clip_end=200
    s.camera=o; s.render.resolution_x=round(w*res); s.render.resolution_y=round(h*res); s.render.filepath=str(path); s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('THR','4')); 
    so=os.dup(1); dn=os.open(os.devnull,os.O_WRONLY); os.dup2(dn,1); bpy.ops.render.render(write_still=True); os.dup2(so,1); os.close(so); os.close(dn)
