"""Exact frame where the footage cuts and where its burned-in caption changes. usage: shot_changes.py video start-end [start-end ...]
Start a wipe-out only after BOTH have changed, or the old shot flashes."""
import subprocess,sys,numpy as np
def grab(a,n,vf,w,h):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',sys.argv[1],'-frames:v',str(n),'-vf',vf,'-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,h,w).astype(float)
for x in sys.argv[2:]:
    a,b=map(float,x.split('-')); n=int((b-a)*60); at=lambda i:round(float(np.ceil(a*60-1e-6)/60+(i+1)/60),3)
    f=grab(a,n,'fps=60,scale=108:192',108,192); c=grab(a,n,'fps=60,crop=900:170:90:300,scale=450:85',450,85)>235
    d=np.abs(np.diff(f,axis=0)).mean((1,2)); m=np.array([1-(c[i]&c[i+1]).sum()/max(1,(c[i]|c[i+1]).sum()) for i in range(len(c)-1)])
    print(x,'shot',[(at(i),round(float(d[i]),1)) for i in np.argsort(-d)[:2]],'caption',[(at(i),round(float(m[i]),2)) for i in np.argsort(-m)[:2]])
