#!/bin/bash
# finish.sh epN: wait until drawn, then edit, check and copy for delivery
cd /home/user/series; until [ -f /home/user/out/$1/DRAWN ]; do sleep 3; done
O=/home/user/out/$1; P=/home/user/video/backend/.venv/bin/python; [ $O/mix.wav -nt $O/voice.wav ] || $P engine.py sound $1  # never mux a mix older than the voice
$P engine.py edit $1 && ./check.sh $1 && cp /home/user/out/$1/$1.mp4 /mnt/project-files/story/one-house-disappears-$1.mp4 && echo FINISHED
