import glob,soundfile as sf,numpy as np,librosa; from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=4)
for f in sorted(glob.glob("voices/*.wav")):
    a,sr=sf.read(f); y=librosa.resample(a.astype("float32"),orig_sr=sr,target_sr=16000); f0,v,_=librosa.pyin(y,fmin=65,fmax=450,sr=16000); f0=f0[v]; s,_=m.transcribe(f,language="en"); s=list(s)
    print(f,"pitch",round(np.median(f0)),"spread",round((12*np.log2(f0/np.median(f0))).std(),1),"bright",round(librosa.feature.spectral_centroid(y=y,sr=16000).mean()),"conf",round(np.mean([x.avg_logprob for x in s]),3)," ".join(x.text for x in s)[:150])
