#!/bin/bash
# remux.sh epN: put the current sound mix on the finished picture, then check and deliver
cd /home/user/series; O=/home/user/out/$1; D=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 $O/$1.mp4)
ffmpeg -v error -y -i $O/$1.mp4 -i $O/mix.wav -map 0:v -map 1:a -c:v copy -af alimiter=limit=.8:level=false -c:a aac -b:a 320k -t $D -movflags +faststart $O/new.mp4 && mv $O/new.mp4 $O/$1.mp4 && ./check.sh $1 && cp $O/$1.mp4 /mnt/project-files/story/one-house-disappears-$1.mp4 && echo REMUXED
