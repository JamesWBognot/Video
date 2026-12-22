import sys,subprocess,numpy as np
from faster_whisper import WhisperModel as W; m=W('small.en',compute_type='int8')
for n in sys.argv[1:]:
    r=[s for s in m.transcribe(n+'.mp3',word_timestamps=True)[0]]; print(n,round(r[0].words[0].start,2),'|',' '.join(s.text.strip() for s in r))
