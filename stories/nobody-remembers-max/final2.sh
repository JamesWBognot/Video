# final2.sh name : pictures and sound for one episode, joined and levelled
N=$1; cd /home/user/max; python3 $N.py sound >/tmp/$N.log || exit 1
python3 $N.py part 0 1 || exit 1; rm -rf /tmp/fr_$N; node film.js /tmp/e2_0.json /tmp/fr_$N || exit 1
A="alimiter=limit=0.8:level=0,loudnorm=I=-14:TP=-1.5:LRA=11"; R="-f f32le -ar 48000 -ac 1 -i /tmp/e2.f32"
M=$(ffmpeg -hide_banner $R -af "$A:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p' | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -v error -y $R -af "$A:$M,aresample=48000,aformat=channel_layouts=stereo" /tmp/$N.wav
ffmpeg -v error -y -framerate 30 -i /tmp/fr_$N/%04d.jpg -i /tmp/$N.wav -vf "scale=in_range=pc:out_range=tv,format=yuv420p" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -shortest -movflags +faststart /home/user/out/style/$N.mp4
