#!/bin/bash
# go.sh epN: draw the episode with four workers; safe to run again after a restart
cd /home/user/series; rm -rf /home/user/out/$1/claims; for p in 0 1 2 3; do setsid nohup nice -n 15 /tmp/bl/bin/python render.py $1 > /home/user/out/$1/log$p 2>&1 < /dev/null & done
