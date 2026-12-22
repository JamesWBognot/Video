#!/bin/bash
# tts.sh name voice_id "text" : one take with character timings. The key is added by the network, never stored here.
python3 - "$3" > /tmp/b_$1.json <<'P'
import json,sys
print(json.dumps(dict(text=sys.argv[1],model_id="eleven_v4")))
P
curl -s -m 90 -D $1.hdr -o $1.json -w "$1 %{http_code}\n" -H 'Content-Type: application/json' -d @/tmp/b_$1.json "https://api.elevenlabs.io/v1/text-to-speech/$2/with-timestamps?output_format=mp3_44100_128"
grep -i character-cost $1.hdr
python3 - $1 <<'P'
import json,sys,base64
n=sys.argv[1]; d=json.load(open(n+'.json'))
if 'audio_base64' not in d: print(d); sys.exit(1)
open(n+'.mp3','wb').write(base64.b64decode(d['audio_base64'])); a=d['alignment']; w=[];c='';s=None;tag=0
for ch,x,y in zip(a['characters'],a['character_start_times_seconds'],a['character_end_times_seconds']):
    if ch=='[': tag=1
    if tag:
        tag=ch!=']'; continue
    if ch==' ':
        if c: w.append((c,round(s,2),round(e,2)))
        c='';s=None
    else:
        if s is None: s=x
        c+=ch;e=y
c and w.append((c,round(s,2),round(e,2))); json.dump(w,open(n+'.words.json','w')); print(n,w[-1][2],[x for x in w if x[0][-1] in '.,?'])
P
