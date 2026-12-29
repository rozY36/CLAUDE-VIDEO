"""Trims the user's cut-out pictures (assets/gambar/cut/*.png, background already removed) into the parts the scenes use.
Heads are cut along the jaw and neck and are otherwise untouched; cars get their windows filled back in. writes assets/3d/ph-*.webp and photo.json"""
import json,pathlib,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
P=pathlib.Path(__file__).resolve().parent.parent; I=P/'assets/gambar/cut'; O=P/'assets/3d'; J={}
KEEP=dict(rozy=[(0,0),(1179,0),(1179,1010),(850,1010),(824,1130),(826,1262),(700,1440),(395,1440),(384,1330),(368,1140),(240,1010),(0,1000)],
 jun=[(84,226),(62,300),(62,560),(120,705),(222,705),(232,642),(262,680),(300,700),(345,690),(400,642),(455,582),(480,640),(540,640),(560,0),(84,0)],
 naim=[(0,0),(588,0),(588,505),(395,505),(352,538),(320,590),(300,640),(220,672),(140,650),(100,600),(86,522),(40,455),(0,455)])
DROP=dict(civic=[(1225,181),(1345,188),(1437,209),(1520,247),(1585,304),(1640,372),(1660,398),(1667,364),(1710,356),(1800,372),(2000,300),(2000,0),(1225,0)],stepwgn=[(1690,560),(1690,634),(1800,652),(1908,690),(2000,690),(2000,500)])
for f in sorted(I.glob('*.png')):
    n=f.stem; m=Image.open(f).convert('RGBA'); a=np.array(m).astype(float); A=a[...,3]
    if n in KEEP:
        k=Image.new('L',m.size,0); ImageDraw.Draw(k).polygon(KEEP[n],fill=255); A*=np.array(k.filter(ImageFilter.GaussianBlur(2)))/255
        if n=='jun': yy=np.arange(m.height)[:,None]; A[(a[...,2]>a[...,0]-4)&(yy>535)]=0
    else:
        if n in DROP:
            k=Image.new('L',m.size,255); ImageDraw.Draw(k).polygon(DROP[n],fill=0); A*=np.array(k.filter(ImageFilter.GaussianBlur(1.5)))/255
        solid=nd.binary_closing(np.pad(A>120,30),iterations=6)[30:-30,30:-30]; A=np.maximum(A,255*nd.binary_erosion(nd.binary_fill_holes(solid),iterations=3))
    lb,c=nd.label(A>60); A[lb!=1+np.argmax(nd.sum(np.ones_like(A),lb,range(1,c+1)))]*=0
    A=np.clip((nd.gaussian_filter(nd.minimum_filter(A,3),1)-40)*255/190,0,255)  # pull the edge in so no old background shows
    a[...,3]=A; ys,xs=np.where(A>8); m=Image.fromarray(a.astype('uint8')).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    lim=760 if n in KEEP else 1500; box=m.size
    if m.width>lim: m=m.resize((lim,round(lim*m.height/m.width)),Image.LANCZOS)
    m.save(O/f'ph-{n}.webp',quality=90,method=6); J[n]=dict(w=m.width,h=m.height,x0=int(xs.min()),y0=int(ys.min()),k=round(m.width/box[0],4))
json.dump(J,open(O/'photo.json','w'),indent=0); print(J)
