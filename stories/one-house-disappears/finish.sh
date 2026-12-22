#!/bin/bash
# finish.sh epN: wait until drawn, then edit, check and copy for delivery
cd /home/user/series; until [ -f /home/user/out/$1/DRAWN ]; do sleep 3; done
/home/user/video/backend/.venv/bin/python engine.py edit $1 && ./check.sh $1 && cp /home/user/out/$1/$1.mp4 /mnt/project-files/story/one-house-disappears-$1.mp4 && echo FINISHED
