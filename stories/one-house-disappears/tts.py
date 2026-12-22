"""Kokoro narrator, sped up so the pitch rises: the 'classic' short-story sound. Returns audio at 24 kHz and exact word times."""
import sys; sys.path.insert(0,"/home/user/video/backend")
import re,numpy as np; from pathlib import Path; from scipy.signal import resample_poly; from fractions import Fraction
from app.providers.local_voice import align,_groups; from kokoro_onnx import Kokoro
D="/home/user/video/backend/models/"; K=Kokoro(D+"kokoro-timed.onnx",D+"voices-v1.0.bin"); SR=24000
def _words(text,tm,total):
    """Exact word times: match each written word's sounds to the spoken sounds (spoken words can merge, like "in the")."""
    cl=lambda c: c.isalpha() or c in "ɾʔ"; Q=[(t.phoneme,t.start,t.end) for t in tm if cl(t.phoneme[:1] or " ")]; W=text.split(); O=[(c,i) for i,w in enumerate(W) if re.search(r"\w",w) for c in K.tokenizer.phonemize(w,"en-us") if cl(c)]
    n,m=len(O),len(Q); V=set("aeiouəɪʊʌɛɔæɑɐɚɜᵻ"); C=np.zeros((n+1,m+1)); C[:,0]=np.arange(n+1); C[0]=np.arange(m+1)
    sub=lambda a,b: 0 if a==b else .6 if (a in V)==(b in V) else 1.7
    for x in range(1,n+1):
        for y in range(1,m+1): C[x,y]=min(C[x-1,y-1]+sub(O[x-1][0],Q[y-1][0]),C[x-1,y]+1,C[x,y-1]+1)
    S={}; x,y=n,m
    while x and y:
        if C[x,y]==C[x-1,y-1]+sub(O[x-1][0],Q[y-1][0]): S.setdefault(O[x-1][1],[]).append(Q[y-1]); x-=1; y-=1
        elif C[x,y]==C[x-1,y]+1: x-=1
        else: y-=1
    R=[]; last=0.
    for i,w in enumerate(W):
        q=S.get(i); a,b=(min(z[1] for z in q),max(z[2] for z in q)) if q else (last,last+.05); a=max(a,last); R.append((w,a,max(b,a+.04))); last=R[-1][2]
    return R
def say(text,voice="am_puck",rate=1.27,speed=1.0):
    a,sr,tm=K.create_timed(text,voice=voice,speed=speed,lang="en-us"); f=Fraction(rate).limit_denominator(100); r=float(f); w=_words(text,tm,len(a)/sr); a=resample_poly(np.asarray(a,dtype=np.float64),f.denominator,f.numerator)
    return a,[(x,s/r,e/r) for x,s,e in w]
