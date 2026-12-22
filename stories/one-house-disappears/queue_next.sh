#!/bin/bash
# queue_next.sh: when the main queue finishes, draw any later episodes
cd /home/user/series; while pgrep -f "queue.sh ep2" >/dev/null; do sleep 5; done; exec ./queue.sh "$@"
