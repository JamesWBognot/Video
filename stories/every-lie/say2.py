import sys, time, torch, soundfile as sf, os
from chatterbox.tts import ChatterboxTTS
from story import LINES
G=[(0,5),(5,8),(8,10),(10,13),(13,18),(18,21),(21,24)]
os.makedirs("/tmp/v2",exist_ok=True); torch.set_num_threads(2); m=ChatterboxTTS.from_pretrained("cpu")
for a in sys.argv[1:]:
    g,s=map(int,a.split(":")); i,j=G[g]; torch.manual_seed(s); t=time.time()
    w=m.generate(" ".join(l for _,l in LINES[i:j]), exaggeration=.55, cfg_weight=.35, temperature=.7)[0].numpy(); sf.write(f"/tmp/v2/g{g}_s{s}.wav",w,m.sr); print(a,round(len(w)/m.sr,2),round(time.time()-t),flush=True)
