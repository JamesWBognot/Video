#!/bin/bash
# check.sh epN: contact sheet, length, loudness
f=/home/user/out/$1/$1.mp4; ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate -show_entries format=duration,size -of csv=p=0 $f; ffmpeg -hide_banner -i $f -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "^ +(I|Peak):"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); ffmpeg -v error -y -i $f -vf "fps=32/$d,scale=250:-1,tile=8x4" -frames:v 1 -q:v 3 /tmp/check_$1.jpg

echo "black frames: $(ffmpeg -nostats -i $f -an -vf scale=108:-1,blackdetect=d=0.05:pix_th=0.06 -f null - 2>&1 | grep -c black_start)"
