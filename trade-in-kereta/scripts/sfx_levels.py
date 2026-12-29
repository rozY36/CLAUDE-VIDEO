"""Measures the loudest 100 ms of every effect, so gen.py can set volumes relative to the voice. writes scripts/sfx_levels.json"""
import json,subprocess,pathlib,numpy as np
P=pathlib.Path(__file__).resolve().parent; o={}
for f in sorted((P.parent/'assets/sfx').glob('*.mp3')):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',str(f),'-ac','1','-ar','48000','-f','s16le','-'],capture_output=True,check=True).stdout,'<i2')/32768; h=4800
    n=max(1,len(x)//2400-1); o[f.stem]=round(max(20*np.log10(np.sqrt((x[i*2400:i*2400+h]**2).mean())+1e-6) for i in range(n)),1)
json.dump(o,open(P/'sfx_levels.json','w'),indent=0); print(o)
