#!/bin/bash
# refit.sh ep...: re-edit finished episodes to their new narration, one after another
cd /home/user/series; for e in "$@"; do ./finish.sh $e > /tmp/fin_$e 2>&1; done
