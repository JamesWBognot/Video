from tts import *; import soundfile as sf
T="In this town, every night, one house disappears. And nobody notices. On Monday, there were twelve houses on my street. On Tuesday, there were eleven."
print(sorted(v for v in K.get_voices() if v[0]=="a"))
for v in ("am_puck","am_michael","am_adam","am_liam","am_eric","am_echo","am_fenrir"):
    a,w=say(T,v); sf.write(f"voices/{v}.wav",a,SR); print(v,round(len(a)/SR,2),round(len(w)/(len(a)/SR)*60),"wpm")
