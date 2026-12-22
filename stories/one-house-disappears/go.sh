#!/bin/bash
# go.sh epN: render the episode in two halves at once; safe to run again after a restart
cd /home/user/series; mapfile -t L < <(python3 -c "import json;print(*[s['name'] for s in json.load(open('/home/user/out/$1/plan.json'))['shots']],sep='\n')")
for p in 0 1; do S=(); for i in "${!L[@]}"; do [ $((i%2)) = $p ] && S+=("${L[$i]}"); done; setsid nohup /tmp/bl/bin/python render.py $1 "${S[@]}" > /home/user/out/$1/log$p 2>&1 < /dev/null & done
