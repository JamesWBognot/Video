"""finalcheck.py epN...: transcribe the FINISHED videos and compare spoken word times with the captions."""
import json,sys,re,difflib,statistics; from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=4); n=lambda x:re.sub(r"[^a-z0-9]","",x.lower())
for ep in sys.argv[1:]:
    P=json.load(open(f"/home/user/out/{ep}/plan.json")); A=[(n(w[0]),w[1]) for s in P["shots"] for w in s["words"]]
    S,_=m.transcribe(f"/mnt/project-files/story/one-house-disappears-{ep}.mp4",language="en",word_timestamps=True,beam_size=1)
    B=[(n(w.word),w.start) for x in S for w in x.words]
    o=[A[a+i][1]-B[b+i][1] for a,b,k in difflib.SequenceMatcher(None,[x[0] for x in A],[x[0] for x in B]).get_matching_blocks() for i in range(k)]
    print(ep,f"{len(o)}/{len(A)} words matched, median offset {statistics.median(o):+.2f}s, within .35s: {sum(abs(x)<.35 for x in o)/len(o):.0%}",flush=True)
