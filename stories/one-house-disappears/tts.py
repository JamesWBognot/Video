"""Kokoro narrator, sped up so the pitch rises: the 'classic' short-story sound. Returns audio at 24 kHz and exact word times."""
import sys; sys.path.insert(0,"/home/user/video/backend")
import re,numpy as np; from pathlib import Path; from scipy.signal import resample_poly; from fractions import Fraction
from app.providers.local_voice import align,_groups; from kokoro_onnx import Kokoro
D="/home/user/video/backend/models/"; K=Kokoro(D+"kokoro-timed.onnx",D+"voices-v1.0.bin"); SR=24000
def say(text,voice="am_puck",rate=1.27,speed=1.0):
    a,sr,tm=K.create_timed(text,voice=voice,speed=speed,lang="en-us"); tok=text.split(); n=[len(K.tokenizer.phonemize(t,"en-us").split()) if re.search(r"\w",t) else 0 for t in tok]
    w=align(tok,n,_groups(tm),len(a)/sr); f=Fraction(rate).limit_denominator(100); a=resample_poly(np.asarray(a,dtype=np.float64),f.denominator,f.numerator); r=float(f)
    return a,[(x["w"],x["s"]/r,x["e"]/r) for x in w]
