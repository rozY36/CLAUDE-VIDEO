"""Cut the voice from the raw footage using edl.json. usage: build_voice.py RAW OUT.wav"""
import json,subprocess,sys,pathlib
segs=json.loads((pathlib.Path(__file__).parent.parent/'edl.json').read_text())['segments']
f=[];n=''
for i,s in enumerate(segs):
    d=s['out']-s['in']
    f.append(f"[0:a]atrim={s['in']}:{s['out']},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={d-0.015:.3f}:d=0.015[a{i}]"); n+=f'[a{i}]'
f.append(f"{n}concat=n={len(segs)}:v=0:a=1,volume=-5dB,aresample=48000[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-filter_complex',';'.join(f),'-map','[o]','-c:a','pcm_s16le',sys.argv[2]],check=True)
