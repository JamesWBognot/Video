#!/bin/bash
# stills.sh epN [shots]: two frames of every shot on one sheet
cd /home/user/series; ep=$1; shift; L=("$@"); [ ${#L[@]} = 0 ] && L=($(python3 -c "import json;print(*[s['name'] for s in json.load(open('/home/user/out/$ep/plan.json'))['shots']])")); rm -rf /tmp/st_$ep; mkdir -p /tmp/st_$ep
for p in 0 1 2; do S=(); for i in "${!L[@]}"; do [ $((i%3)) = $p ] && S+=("${L[$i]}"); done; [ ${#S[@]} -gt 0 ] && (timeout 200 /tmp/bl/bin/python render.py $ep still "${S[@]}" >/tmp/stl$p.log 2>&1 || grep -E "Error|ep[0-9].py|town.py" /tmp/stl$p.log | tail -4) & done; wait
/tmp/bl/bin/python - "$ep" "${L[@]}" <<'P'
import sys,glob; from PIL import Image,ImageDraw,ImageEnhance
ep=sys.argv[1]; fs=[f for n in sys.argv[2:] for f in sorted(glob.glob(f"/tmp/st_{ep}/{n}_*.jpg"))]; c=8; W,H=250,444; o=Image.new("RGB",(c*W,-(-len(fs)//c)*H)); d=ImageDraw.Draw(o)
for i,f in enumerate(fs): o.paste(ImageEnhance.Color(Image.open(f).resize((W,H))).enhance(1.28),(i%c*W,i//c*H)); d.text((i%c*W+5,i//c*H+5),f.split("/")[-1][:-4],fill="red")
o.save("/tmp/sheet.jpg",quality=88)
P
