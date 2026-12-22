#!/bin/bash
# Waits for the first five episodes, then draws the second chapter.
while [ ! -f /home/user/out/ep5/DRAWN ]; do sleep 5; done; exec /home/user/series/queue.sh ep6 ep7 ep8 ep9
