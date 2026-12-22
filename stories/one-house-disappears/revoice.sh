#!/bin/bash
# revoice.sh ep...: narration and sound mix, one episode at a time
cd /home/user/series; for e in "$@"; do /home/user/video/backend/.venv/bin/python engine.py voice $e && /home/user/video/backend/.venv/bin/python engine.py sound $e; done; echo REVOICED
