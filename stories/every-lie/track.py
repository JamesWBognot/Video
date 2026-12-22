import json,re,numpy as np,soundfile as sf,subprocess
from story import LINES
G=[(0,5),(5,8),(8,10),(10,13),(13,18),(18,21),(21,24)]; TAKE=["g0_s1","g1_s2","g2_s2","g3_s1","g4_s1","g5_s2","g6_s2"]
GAP=dict(lie=.4,dentist=.4,teacher=.4,uncle=.55,shoebox=.6,me=.35,lunch=.4,secret=.4,mayor=.3,believe=.35,vault=.4,point=.12,tookit=.4,turn=.35,didnt=.3,wait=.95,same=.5,wind=.55,stilts=.6,chicken=.55,run=.9,hero=.45,why=.95,six=1.2)
SR=24000; TEMPO=.94; out=[np.zeros(int(.12*SR))]; pos=.12; shots=[]; words=[]
for (i,j),t in zip(G,TAKE):
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"/tmp/v2/{t}.wav","-af",f"rubberband=tempo={TEMPO}:pitchq=quality:formant=preserved,highpass=f=70","-ar",str(SR),"/tmp/x.wav"],check=True)
    a,_=sf.read("/tmp/x.wav"); W=[(w,s/TEMPO,e/TEMPO) for w,s,e in json.load(open(f"/tmp/v2/{t}.json"))]; k=0; L=[]
    env=np.convolve(np.abs(a),np.ones(480)/480,"same")
    for n,l in LINES[i:j]:
        ws=l.split(); seg=W[k:k+len(ws)]; assert len(seg)==len(ws) and re.sub(r"\W","",seg[0][0]).lower()==re.sub(r"\W","",ws[0]).lower(),(n,seg,ws); k+=len(ws); L.append((n,ws,seg))
    assert k==len(W),(t,W[k:])
    def quiet(x,y):  # quietest instant between two words
        p,q=int(max(0,x-.12)*SR),int(min(len(a)/SR,y+.12)*SR); return (p+int(np.argmin(env[p:q])))/SR
    cuts=[0]+[quiet(L[q][2][-1][2],L[q+1][2][0][1]) for q in range(len(L)-1)]+[len(a)/SR]
    for (n,ws,seg),c0,c1 in zip(L,cuts,cuts[1:]):
        s=a[int(c0*SR):int(c1*SR)].copy(); e=env[int(c0*SR):int(c1*SR)]; v=np.where(e>.006)[0]; x0=max(0,v[0]-int(.03*SR)); x1=min(len(s),v[-1]+int(.06*SR)); s=s[x0:x1]; f=int(.012*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
        rms=np.sqrt(np.mean(s**2)); s*=(.09/rms)**.7 if rms else 1
        off=pos-(c0+x0/SR); wl=[(w,round(max(pos,b+off),3),round(e_+off,3)) for w,(_,b,e_) in zip(ws,seg)]; words+=wl
        shots.append(dict(name=n,start=pos-.06 if shots else 0,words=wl)); out+= [s,np.zeros(int(GAP[n]*SR))]; pos+=len(s)/SR+GAP[n]
for a,b in zip(shots,shots[1:]): a["end"]=b["start"]
shots[-1]["end"]=pos; sf.write("/home/user/out/voice.wav",np.concatenate(out),SR); json.dump(dict(shots=shots,words=words,total=pos),open("/home/user/out/plan.json","w"),indent=1)
print(round(pos,2)); [print(s["name"],round(s["end"]-s["start"],2),end=" | ") for s in shots]
