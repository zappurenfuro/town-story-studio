"""Check the full frame sequence before making local delivery copies."""
import json,sys,subprocess,shutil
from pathlib import Path
root=Path(__file__).resolve().parents[1]
d=root/'bounce/clips/miss_me_most'
sys.path.insert(0,str(d))
import story
tm=json.loads((d/'timings.json').read_text())
fps=story.FPS
N=round(tm['duration']*fps)
for i,(_,a,b,*_) in enumerate(story.SEGMENTS):
    f0,f1=story.frames_of(a,b)
    files=sorted((d/'segs_final'/str(i)/'frames').glob('*.png'))
    assert [int(p.stem) for p in files]==list(range(1,1+f1-f0)),i
assert f1==N
v=d/'out.mp4'
p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(v)]))
video,audio=p['streams']
assert video['width']==1080 and video['height']==1920 and video['codec_name']=='h264'
assert int(video['nb_frames'])==N
assert audio['codec_name']=='aac' and abs(float(audio['duration'])-tm['duration'])<.085
print(N,fps,video['duration'],audio['duration'],audio['sample_rate'],audio['channels'])
out=root/'finals'
out.mkdir(exist_ok=True)
dest=out/'Miss Me Most.mp4'
subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',v,'-map','0','-c','copy','-metadata','title=Miss Me Most','-movflags','+faststart',dest],check=True)
subprocess.run(['ffmpeg','-v','error','-xerror','-i',dest,'-f','null','-'],check=True)
# Optional text captions for editing. Each cue ends before the next speaker or sentence.
cues="""In this town,
sneeze and you land beside
whoever misses you most.
I sneezed halfway
through my math test.
Mom.
I'd been gone eleven minutes.
My little sister Mia
thought that was hilarious.
Then, on Tuesday,
she disappeared.
For three days
I tried to sneeze my way to her.
I tried at school.
I tried across town.
Every single time, Mom.
On try forty-three,
I only moved six inches.
Wait.
Could she still miss me
if she was holding me?
I hugged Mom.
Don't let go.
One sniff of pepper, and...
Leo?
You brought pepper?
Mia was trapped in the old maze.
She'd been trying to sneeze
since Tuesday.
I gave her the pepper.
One tiny sneeze,
and Mom had her little girl back.
Now it was my turn.
Guess who missed me most.
Question four, Leo.""".splitlines()
assert ' '.join(cues).split()==tm['words']
def clock(t):
    m,ms=divmod(round(t*1000),1000)
    return f'00:{m//60:02d}:{m%60:02d},{ms:03d}'
i=0
with (d/'Miss Me Most.srt').open('w',encoding='utf8') as f:
    for j,c in enumerate(cues,1):
        t=tm['times'][i][0];i+=len(c.split())
        e=tm['times'][i][0] if i<len(tm['words']) else tm['duration']
        print(f'{j}\n{clock(t)} --> {clock(e)}\n{c}\n',file=f)
# A clean frame for the cover, from the same grade as the video.
sys.path.insert(0,str(root/'bounce/tools'))
import grade,cv2
import numpy as np
frame=sorted((d/'segs_final/16/frames').glob('*.png'))[7]
x=cv2.imread(str(frame))[:,:,::-1].astype(np.float32)/255.
im=grade.grade(x,grade.PRESETS['elm'])
cv2.imwrite(str(out/'Miss Me Most cover.jpg'),np.uint8(np.clip(im[:,:,::-1],0,1)*255+.5),[cv2.IMWRITE_JPEG_QUALITY,96])
print(dest)

