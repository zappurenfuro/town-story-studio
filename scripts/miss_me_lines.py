"""Slight voice contrast on quoted lines in the one-person reading. Keep the master intact."""
import subprocess, shutil, wave, sys
from pathlib import Path
import numpy as np
d=Path('bounce/clips/miss_me_most/audio')
master=d/'narration_original.wav'
if not master.exists():shutil.copyfile(d/'vo.wav',master)
with wave.open(str(master)) as f:
    sr=f.getframerate()
    x=np.frombuffer(f.readframes(f.getnframes()),dtype='<i2').astype(float)
for a,b,p in [(25.63,27,1.206),(37.27,38.921,.909)]:
    i,j=int(a*sr),min(len(x),int(b*sr))
    chunk=np.pad(x[i:j],(int(sr*.21),int(sr*.24)))
    y=subprocess.check_output(['ffmpeg','-loglevel','error','-f','s16le','-ac','1','-ar',str(sr),'-i','pipe:0','-af',f'rubberband=pitch={p}:pitchq=quality','-f','s16le','pipe:1'],input=chunk.astype('<i2').tobytes())
    y=np.frombuffer(y,dtype='<i2')[int(sr*.21):int(sr*.21)+j-i].astype(float)
    y*=np.std(x[i:j])/np.std(y)
    w=np.minimum(1,np.arange(len(y))/(sr*.015)); w*=w[::-1]
    x[i:j]+=w*(y-x[i:j])
out=d/'dialogue.wav'
with wave.open(str(out),'wb') as f:
    f.setparams((1,2,sr,0,'NONE','NONE'));f.writeframes(np.int16(x.clip(-32767,32767)).tobytes())
if '--apply' in sys.argv:shutil.copyfile(out,d/'vo.wav')

