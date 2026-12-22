#!/bin/bash
# Draws each episode in order as soon as it is marked READY. Safe to start again after a restart.
cd /home/user/series
while pgrep -f "render.py ep1 " >/dev/null; do sleep 5; done
for ep in "$@"; do
  while [ ! -f /home/user/out/$ep/READY ]; do sleep 5; done
  [ -f /home/user/out/$ep/DRAWN ] && continue
  ./go.sh $ep; sleep 5; while pgrep -f "render.py $ep [^s]" >/dev/null; do sleep 4; done; touch /home/user/out/$ep/DRAWN
done
