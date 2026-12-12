import os,sys,subprocess,concurrent.futures
from pathlib import Path
folder=Path('bounce/clips/miss_me_most')
def render(i):
    p=folder/'proof'/str(i);p.mkdir(exist_ok=True,parents=True)
    r=subprocess.run([sys.executable,'bounce/run.py',str(folder/'story.py'),'--fps','5','--res','324x576','--samples','3','--out',str(p),'--sheet-only'],env=dict(os.environ,SEG=str(i),POLISH='soft_outline'),stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (p/'log.txt').write_bytes(r.stdout);print(i,r.returncode,len(list((p/'frames').glob('*.png'))),flush=True)
with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(render,list(map(int,sys.argv[1:])) or [0,16,7,3,12,1,18,9,14,11,17,2,4,5,6,8,10,13,15,19,20,21]))

