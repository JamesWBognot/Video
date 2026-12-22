#!/bin/bash
# capt.sh epN: one captioned still per shot -> /tmp/capt_'+sys.argv[1]+'.jpg
cd /home/user/series; F=$(python3 -c "import json;print(*[int((s['start']+.62*(s['end']-s['start']))*24) for s in json.load(open('/home/user/out/$1/plan.json'))['shots']])")
/home/user/video/backend/.venv/bin/python engine.py edit $1 $F; /tmp/bl/bin/python - $1 $F <<'P'
import sys; from PIL import Image
F=sys.argv[2:]; s=Image.new('RGB',(2000,444*((len(F)+7)//8)))
for i,f in enumerate(F): s.paste(Image.open(f'/tmp/{sys.argv[1]}_{f}.jpg').resize((250,444)),(i%8*250,i//8*444))
s.save('/tmp/capt_'+sys.argv[1]+'.jpg')
P
