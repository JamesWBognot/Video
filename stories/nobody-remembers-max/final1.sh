# joins the hook and the rest into one finished episode
cd /home/user/max; python3 rest1.py >/tmp/r1.log || exit 1
rm -rf /tmp/ep; mkdir -p /tmp/ep; node film.js /tmp/r1.json /tmp/r1f; H=594
python3 - $H <<'P'
import os,sys,glob,numpy as np; H=int(sys.argv[1])
for i in range(H): os.link(f'/tmp/f3/{i:04d}.jpg',f'/tmp/ep/{i:04d}.jpg')
F=sorted(glob.glob('/tmp/r1f/*.jpg'))
for i,f in enumerate(F): os.link(f,f'/tmp/ep/{H+i:04d}.jpg')
a=np.fromfile('/tmp/o3.f32',np.float32)[:H*1600].copy(); a[-4800:]*=np.linspace(1,0,4800); b=np.fromfile('/tmp/r1.f32',np.float32)
x=np.concatenate([a,b]); x=np.pad(x,(0,max(0,(H+len(F))*1600-len(x)))); x.astype(np.float32).tofile('/tmp/ep.f32'); print(H+len(F),'frames')
P
A="alimiter=limit=0.8:level=0,loudnorm=I=-14:TP=-1.5:LRA=11"; R="-f f32le -ar 48000 -ac 1 -i /tmp/ep.f32"
M=$(ffmpeg -hide_banner $R -af "$A:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p' | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -v error -y $R -af "$A:$M,aresample=48000,aformat=channel_layouts=stereo" /tmp/ep.wav
ffmpeg -v error -y -framerate 30 -i /tmp/ep/%04d.jpg -i /tmp/ep.wav -vf "scale=in_range=pc:out_range=tv,format=yuv420p" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -shortest -movflags +faststart /home/user/out/style/ep1.mp4
