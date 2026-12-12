from PIL import Image,ImageDraw
from pathlib import Path
import sys,math
d=Path("bounce/clips/miss_me_most");items=[]
for arg in sys.argv[1:]:
    final=arg.startswith('f');i=int(arg.lstrip('f'))
    p=d/('segs_final' if final else 'proof')/str(i)/'frames'
    files=sorted(p.glob('*.png'))
    if not files:continue
    for j in range(6):
        k=round((len(files)-1)*[0,.193,.417,.59,.76,.92][j])
        items.append((files[k],i,k))
out=Image.new('RGB',(6*159,math.ceil(len(items)/6)*283))
for n,(f,i,k) in enumerate(items):
    x=n%6*159;y=n//6*283
    out.paste(Image.open(f).convert('RGB').resize((158,281)),(x,y));a=ImageDraw.Draw(out)
    a.rectangle((x,y,x+44,y+13),fill='black');a.text((x+1,y),f'{i}-{k}')
out.save(d/'review.jpg',quality=90)

