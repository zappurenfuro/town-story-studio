"""Copy the editable example. Never replace an existing production."""
import shutil, subprocess, sys
from pathlib import Path
base=Path(__file__).resolve().parents[1]
clip=base/'bounce/clips/miss_me_most'
if clip.exists():
    sys.exit(f'{clip} exists. Keep your edits and run the check directly.')
clip.parent.mkdir(parents=True,exist_ok=True)
shutil.copytree(base/'examples/miss_me_most',clip,ignore=shutil.ignore_patterns('*.mp4'))
(clip/'audio').mkdir()
subprocess.run([sys.executable,'scripts/miss_me_score.py'],cwd=base,check=True)
subprocess.run([sys.executable,'make_video.py','check','miss_me_most'],cwd=base,check=True)
print('Ready for a silent test: python scripts/miss_me_preview.py 0 7 16')

