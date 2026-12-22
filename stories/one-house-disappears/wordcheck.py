import json,sys,re,difflib; from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=4); n=lambda x:re.sub(r"[^a-z0-9]","",x.lower())
for ep in sys.argv[1:]:
    P=json.load(open(f"/home/user/out/{ep}/plan.json")); A=[(n(w[0]),w[1],s["name"]) for s in P["shots"] for w in s["words"]]
    S,_=m.transcribe(f"/home/user/out/{ep}/voice.wav",language="en",word_timestamps=True); B=[(n(w.word),w.start) for x in S for w in x.words]
    off=[]
    for a,b,k in difflib.SequenceMatcher(None,[x[0] for x in A],[x[0] for x in B]).get_matching_blocks():
        off+=[(round(A[a+i][1]-B[b+i][1],2),A[a+i][2],A[a+i][0]) for i in range(k)]
    print(ep,len(A),"words, matched",len(off),"| worst",sorted(off,key=lambda x:-abs(x[0]))[:6]); print("   ",(" ".join(x[0] for x in B)))
