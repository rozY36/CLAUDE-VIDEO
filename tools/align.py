"""Word timings by forced alignment. usage: MODELS=dir align.py in16k.wav blocks.json out.json
blocks.json = [[start,end,"corrected text, lower case, numbers written as words"],...]; a ? in the output marks a word to check."""
import numpy as np,soundfile as sf,onnxruntime as o,glob,json,os,sys
M=os.environ['MODELS']
x,sr=sf.read(sys.argv[1],dtype='float32')
tok={}
for l in open(glob.glob(M+'/omni/*/tokens.txt')[0],encoding='utf8'):
    l=l.rstrip('\n'); k,_,i=l.rpartition(' '); tok[k if k else ' ']=int(i)
blocks=json.load(open(sys.argv[2]))
s=o.InferenceSession(glob.glob(M+'/omni/*/model*.onnx')[0]); out=[]
for a,b,t in blocks:
    y=x[int(a*sr):int(b*sr)]; y=(y-y.mean())/y.std()
    L=s.run(None,{'x':y[None]})[0][0]; L=L-np.logaddexp.reduce(L,1,keepdims=True)
    fd=(b-a)/len(L); ids=[tok[c] for c in t]; ex=[0]
    for i in ids: ex+=[i,0]
    n,m=len(L),len(ex); D=np.full((n,m),-1e9); B=np.zeros((n,m),int); D[0,0]=L[0,0]; D[0,1]=L[0,ex[1]]
    for f in range(1,n):
        for j in range(m):
            c=[(D[f-1,j],j)]
            if j: c.append((D[f-1,j-1],j-1))
            if j>1 and ex[j] and ex[j]!=ex[j-2]: c.append((D[f-1,j-2],j-2))
            v,k=max(c); D[f,j]=v+L[f,ex[j]]; B[f,j]=k
    j=m-1 if D[-1,-1]>D[-1,-2] else m-2; P=[]
    for f in range(n-1,-1,-1): P.append(j); j=B[f,j]
    P=P[::-1]; pos=0
    for w in t.split(' '):
        fs=[f for f,j in enumerate(P) if j%2 and pos<=j//2<pos+len(w)]
        out.append([w,round(a+fs[0]*fd,2),round(a+(fs[-1]+1)*fd,2),round(float(np.mean([L[f,ex[P[f]]] for f in fs])),1)]); pos+=len(w)+1
json.dump([dict(text=w,start=a,end=b) for w,a,b,_ in out],open(sys.argv[3],'w'),indent=0)
print(' '.join(f'{w}[{a}-{b}]'+('?' if c<-3 else '') for w,a,b,c in out))
