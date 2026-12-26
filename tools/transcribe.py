"""VAD-split audio, transcribe chunks in 2 parallel processes. usage: MODELS=dir transcribe.py in16k.wav out.json [lang]"""
import os, sys, json, numpy as np, soundfile as sf, sherpa_onnx as so
from concurrent.futures import ProcessPoolExecutor
S=os.environ['MODELS']+'/'; M=S+'turbo/sherpa-onnx-whisper-turbo/turbo-'
def init(lang):
    global R
    R=so.OfflineRecognizer.from_whisper(M+'encoder.int8.onnx',M+'decoder.int8.onnx',M+'tokens.txt',language=lang,num_threads=2,enable_segment_timestamps=True)
def run(a):
    t,x=a; s=R.create_stream(); s.accept_waveform(16000,x); R.decode_stream(s); r=s.result
    return dict(start=round(t,2),end=round(t+len(x)/16000,2),text=r.text.strip(),lang=r.lang,
      seg=[[round(t+b,2),round(t+b+d,2),w] for b,d,w in zip(getattr(r,'segment_timestamps',[]),getattr(r,'segment_durations',[]),getattr(r,'segment_texts',[]))])
if __name__=='__main__':
    x,sr=sf.read(sys.argv[1],dtype='float32'); assert sr==16000 and x.ndim==1
    c=so.VadModelConfig(); c.silero_vad.model=S+'silero_vad.onnx'; c.silero_vad.min_silence_duration=0.25; c.silero_vad.threshold=0.4; c.silero_vad.max_speech_duration=20; c.sample_rate=16000
    v=so.VoiceActivityDetector(c,buffer_size_in_seconds=len(x)/sr+30); P=[]
    for i in range(0,len(x),512): v.accept_waveform(x[i:i+512])
    v.flush()
    while not v.empty():
        f=v.front; a=max(0,f.start-1600); b=min(len(x),f.start+len(f.samples)+1600); P.append((a/sr,x[a:b])); v.pop()
    with ProcessPoolExecutor(2,initializer=init,initargs=(sys.argv[3] if len(sys.argv)>3 else '',)) as e: out=list(e.map(run,P))
    json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
    for o in out: print(o['start'],o['end'],o['lang'],o['text'])
