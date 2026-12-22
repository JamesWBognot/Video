import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; P=json.load(open("/home/user/out/plan.json")); T=P["total"]+.4; N=int(T*SR); R=np.random.default_rng(5)
S={s["name"]:s for s in P["shots"]}
def cue(n,w): return next(x[1] for x in S[n]["words"] if x[0].strip('.,!?').lower()==w.lower())
st=lambda n:S[n]["start"]; en=lambda n:S[n]["end"]
mus=np.zeros((N+SR*3,2)); fx=np.zeros((N+SR*3,2))
def put(b,x,t,g=1,pan=0):
    i=int(max(0,t)*SR); x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.41; b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.41
tt=lambda d:np.arange(int(d*SR))/SR
def filt(x,a,b=None,k='low'): return sosfilt(butter(2,a if b is None else (a,b),k if b is None else 'band',fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
def pizz(m,d=.7):
    f=hz(m); n=int(SR/f); b=filt(R.uniform(-1,1,n*3),4200)[-n:]; L=int(d*SR); y=np.zeros(L); y[:n]=b; k=.5; dec=.9965 if m<60 else .992
    for i in range(n,L,n): 
        prev=y[i-n:i]; sh=np.concatenate(([y[i-n-1] if i>n else 0],prev[:-1])); q=dec*(k*prev+k*sh); e=min(n,L-i); y[i:i+e]=q[:e]
    return y*np.exp(-tt(d)[:L]*3.2)
def marimba(m,d=.6): t=tt(d); f=hz(m); return (np.sin(6.283*f*t)*np.exp(-t*7)+.35*np.sin(6.283*3.93*f*t)*np.exp(-t*22)+.12*np.sin(6.283*9.2*f*t)*np.exp(-t*45))*.8
def bass(m,d=.32): t=tt(d); f=hz(m); return np.tanh(1.5*np.sin(6.283*f*t)+.3*np.sin(12.566*f*t))*np.exp(-t*6)*np.minimum(1,t*300)
def tuba(m,d=.3): t=tt(d); f=hz(m); x=sum(np.sin(6.283*f*k*t)/k**1.3 for k in range(1,7)); return x*np.minimum(1,t*60)*np.exp(-t*5)*.6
def hat(d=.05): return filt(R.normal(0,1,int(d*SR)),7000,k='high')*np.exp(-tt(d)*80)
def clap(): t=tt(.14); return filt(R.normal(0,1,len(t)),900,3800)*np.exp(-t*32)
def kick(): t=tt(.22); return np.sin(6.283*(48*t+9*(1-np.exp(-t*32))/1.6))*np.exp(-t*15)
BPM=116; b=60/BPM
def groove(t0,t1,chords,mel,full=True,g=1):
    """Two-bar loops of a sneaky, bouncy tune."""
    t=t0; bar=0
    while t<t1-.05:
        root,ch=chords[bar%len(chords)]
        for q in range(4):
            x=t+q*b
            if x>=t1-.05: break
            put(mus,tuba(root-(0 if q%2==0 else 5)),x,.30*g)
            for c in ch: put(mus,pizz(c,.35),x+b/2,.16*g,.3)
            if full: put(mus,kick() if q%2==0 else clap(),x,.34*g if q%2==0 else .10*g); put(mus,hat(),x+b/2,.05*g,-.3)
        for p,m in mel[bar%len(mel)]:
            if t+p*b<t1-.05: put(mus,pizz(m,.6),t+p*b,.42*g,-.2); put(mus,marimba(m),t+p*b,.20*g,.15)
        t+=4*b; bar+=1
Am=(45,(60,64,69)); Dm=(50,(62,65,69)); E7=(40,(59,62,68)); F=(41,(60,65,69)); C=(48,(60,64,67)); Gm=(43,(59,62,67))
sneaky=[[(0,69),(.5,72),(1,76),(2,75),(2.5,76),(3.5,72)],[(0,74),(.5,77),(1,81),(2,80),(3,77)],[(0,76),(.5,74),(1,72),(1.5,71),(2,68),(3,71)],[(0,69),(1,64),(1.5,69),(2.5,72),(3,69)]]
sad=[[(0,69),(1.5,72),(2.5,71)],[(0,65),(1.5,69),(2.5,67)]]
win=[[(0,72),(.5,76),(1,79),(2,84),(3,79)],[(0,77),(.5,81),(1,84),(2,83),(3,79)]]
groove(.1,st("me"),[Am,Dm,E7,Am],sneaky)
groove(st("me"),st("mayor"),[Am,F],sad,False,.8)
groove(st("mayor"),st("vault"),[C,Gm],[[(0,72),(.75,72),(1,76),(2,79),(3,76)],[(0,74),(.75,74),(1,79),(2,83),(3,79)]],True,.95)
def drone(t0,t1,m,g):
    t=tt(t1-t0); env=np.minimum(1,t/.4)*np.minimum(1,(t1-t0-t)/.08); x=sum(np.sin(6.283*hz(m+k)*(1+d)*t) for k in (0,7,12) for d in (-.002,.003))/6; put(mus,(x+.4*filt(np.sign(np.sin(6.283*hz(m)*t)),320))*env,t0,g)
    u=t0
    while u<t1-.1: put(mus,kick(),u,.5); put(mus,kick(),u+.2,.32); u+=.86
drone(st("vault"),st("wait"),38,.16)
a,z=st("wait"),st("same"); t=tt(z-a); f=np.linspace(300,620,len(t)); put(mus,sum(np.sin(6.283*np.cumsum(f*k)/SR) for k in (1,1.06,1.5))/3*(t/t[-1])**1.6*np.minimum(1,(t[-1]-t)/.03),a,.12)  # riser that cuts to silence
groove(st("wind")+.1,cue("stilts","stilts"),[Dm,E7],[[(0,62),(1,65),(2,64),(3,62)]],False,.55)
groove(st("chicken"),st("hero"),[Am,Dm,E7,Am],sneaky)
groove(st("hero"),st("why"),[C,F],win,True,1.1)
groove(st("why"),cue("why","so")-.05,[C],[[(0,72),(1,71),(2,69)]],False,.5)
# ---- effects ----
def slide(f0,f1,d,v=0): t=tt(d); f=f0*(f1/f0)**(t/d)*(1+v*np.sin(6.283*28*t)); x=np.sin(6.283*np.cumsum(f)/SR); return (x+.25*x**3)*np.minimum(1,t*80)*np.minimum(1,(d-t)*40)
def pop(f=420): t=tt(.12); return np.sin(6.283*np.cumsum(f*np.exp(t*9))/SR)*np.exp(-t*38)
def puff(d=.35): t=tt(d); return filt(R.normal(0,1,len(t)),300,2400)*np.minimum(1,t*150)*np.exp(-t*11)
def whoosh(d=.3,lo=400,hi=3500): t=tt(d); n=R.normal(0,1,len(t)); m=np.sin(np.pi*t/d)**2; return (filt(n,lo,hi)*m)*.8
def boom(d=.9): t=tt(d); return np.tanh(2*np.sin(6.283*(42*t+10*(1-np.exp(-t*18)))))*np.exp(-t*5)+.3*filt(R.normal(0,1,len(t)),1200)*np.exp(-t*30)
def ding(f=1760,d=.9): t=tt(d); return sum(a*np.sin(6.283*f*k*t)*np.exp(-t*e) for k,a,e in ((1,1,5),(2.76,.4,9),(5.4,.2,15)))
def voices(d,vow,f0,n=9,seed=1,rise=0):
    """A small crowd: detuned voiced tones through vowel filters."""
    r=np.random.default_rng(seed); t=tt(d); o=np.zeros(len(t))
    for i in range(n):
        f=f0*r.uniform(.75,1.7)*(1+rise*t/d+.012*np.sin(6.283*r.uniform(4,6)*t+i)); ph=np.cumsum(f)/SR; src=2*(ph%1)-1+.25*r.normal(0,1,len(t)); y=sum(filt(src,c*.88*(w:=r.uniform(.95,1.1)),c*1.12*w)*g for c,g in vow); s=int(r.uniform(0,.09)*SR); o[s:]+=y[:len(y)-s]
    return o/n*np.minimum(1,t*14)*np.minimum(1,(d-t)*5)
AH=((800,1),(1250,.7),(2700,.25)); OH=((480,1),(850,.6),(2500,.15)); YAY=((560,1),(1900,.6),(2600,.4))
def shrinkfx(t,g=1): put(fx,slide(1500,260,.36,.03),t-.02,.16*g); put(fx,pop(),t+.30,.4*g); put(fx,puff(),t,.35*g)
shrinkfx(cue("lie","shorter")); shrinkfx(cue("dentist","bit")); shrinkfx(cue("teacher","easy")); shrinkfx(cue("uncle","shark")+.28,1.15)
t=tt(cue("dentist","bit")-st("dentist")-.05); put(fx,filt(np.sign(np.sin(6.283*(520+25*np.sin(6.283*9*t))*t)),900,4200)*np.minimum(1,t*10),st("dentist")+.02,.035,-.3)  # drill
for i in range(3): put(fx,whoosh(.13,900,4000),cue("uncle","wrestled")+i*.22,.16)
put(fx,whoosh(.4),cue("me","shortest")-.3,.28); put(fx,pop(300),cue("me","shortest")+.15,.25)
put(fx,whoosh(.5,250,1800),cue("lunch","nobody")-.3,.28); put(fx,whoosh(.35),cue("secret","never")-.25,.3); put(fx,boom(.6),cue("secret","never")+.02,.22)
put(fx,whoosh(.9,200,1500),cue("mayor","mayor")-.9,.32); put(fx,ding(1320),cue("mayor","mayor")+.1,.10)
d=en("believe")-st("believe"); put(fx,voices(d,YAY,210,12,3),st("believe"),.38)
for i in range(60): put(fx,clap()*R.uniform(.4,1),st("believe")+R.uniform(0,d-.15),.035,R.uniform(-.8,.8))
put(fx,boom(),st("vault")+.02,.4); t=tt(1.4); put(fx,filt(R.normal(0,1,len(t)),2500,7000)*(.5+.5*np.sin(6.283*13*t))*np.exp(-t*1.2),st("vault")+.2,.05,-.2); put(fx,ding(2300,.5),st("vault")+1.65,.12)
put(fx,voices(.75,AH,230,8,4,.12),cue("vault","gone")-.05,.42)
put(fx,whoosh(.2,700,5000),cue("point","pointed")-.18,.45); put(fx,boom(.7),cue("point","pointed")-.02,.5)
for i in range(7): put(fx,whoosh(.2,400,2600),cue("turn","turned")-.12+i*.035,.12,(i%3-1)*.6)
put(fx,boom(.5),cue("turn","turned")+.2,.4)
x=S["wait"]["words"][-1][2]; [put(fx,marimba(96,.08),x+.12+i*.3,.12) for i in range(3)]
put(fx,ding(1050,.5),st("same")+.42,.16); put(fx,voices(.7,OH,240,9,6,.2),cue("same","exactly")+.05,.45)
d=en("stilts")-st("wind"); t=tt(d); put(fx,filt(R.normal(0,1,len(t)),250,1100)*(.55+.45*np.sin(6.283*.45*t-1))*np.minimum(1,t*2)*np.minimum(1,(d-t)*2),st("wind"),.20)
for i in range(5): put(fx,whoosh(.12,200,1500),cue("wind","coat")-.1+i*.09,.5-.07*i)
put(fx,voices(1.0,AH,250,12,8,.15),cue("wind","blew")+.1,.5)
t=tt(1.2); put(fx,filt(2*((t*(95+30*np.sin(6.283*1.7*t)))%1)-1,500,1600)*(np.sin(6.283*1.7*t)>.2),st("stilts")+.1,.07); put(fx,ding(700,.8),cue("stilts","stilts"),.14)
def cluck(f=700,d=.11): t=tt(d); return filt(2*((np.cumsum(f*(1+.9*np.sin(np.pi*t/d)))/SR)%1)-1,900,3600)*np.sin(np.pi*t/d)**.7
c=cue("chicken","chicken"); [put(fx,cluck(620+40*i,.09),c+.36+i*.13,.28,.4) for i in range(3)]; put(fx,cluck(820,.34),c+.80,.32,.4)
put(fx,puff(.25),cue("chicken","sitting")+.1,.25); [put(fx,ding(2000+300*i,.3),cue("chicken","money")+i*.06,.06) for i in range(4)]
u=st("run")+.05
while u<en("run")-.1: put(fx,marimba(84+(int(u*12)%2)*3,.06),u,.10,.2); u+=.105
put(fx,slide(380,520,.5,.02),cue("run","hour")+.1,.05)
d=en("hero")-st("hero"); put(fx,pop(200),st("hero")+.03,.6); put(fx,voices(d+.25,YAY,230,14,9,.08),st("hero"),.55)
for i in range(70): put(fx,clap()*R.uniform(.4,1),st("hero")+R.uniform(0,d),.04,R.uniform(-.8,.8))
x=cue("six","I'm"); put(fx,boom(1.2),S["six"]["words"][-1][2]+.10,.55); put(fx,pop(260),x-.1,.18)
# ---- mix ----
ir=R.normal(0,1,(int(.35*SR),2))*np.exp(-np.arange(int(.35*SR))/SR*14)[:,None]; ir/=np.sqrt((ir**2).sum(0)); 
wet=lambda x,g: x+g*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in (0,1)],1)
mus,fx=wet(mus,.14)[:N],wet(fx,.16)[:N]
import librosa
v,sr=sf.read("/home/user/out/voice.wav"); v=librosa.resample(v,orig_sr=sr,target_sr=SR); v=np.pad(v,(0,max(0,N-len(v))))[:N]
# voice polish: presence, air, gentle compression
v=v+.35*filt(v,2500,5200)+.22*filt(v,7500,k='high')-.18*filt(v,220,420); e=np.sqrt(np.maximum(1e-9,filt(v**2,18))); g=np.minimum(1,(.11/np.maximum(e,1e-4))**.45); v=v*g; v/=np.abs(v).max(); v*=.85
env=np.convolve(np.abs(v),np.ones(int(.12*SR))/int(.12*SR),"same"); duck=1-.55*np.clip(env/.08,0,1)
mus/=np.sqrt((mus**2).mean())/.075; fx*=.9
mix=v[:,None]+mus*duck[:,None]*.62+fx*(1-.3*np.clip(env/.08,0,1))[:,None]
f=int(.25*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]; mix=np.tanh(mix*.95); sf.write("/home/user/out/mix_raw.wav",mix,SR)
for n,x in (("voice",v),("music",mus*duck[:,None]*.72),("fx",fx)): print(n,round(20*np.log10(np.sqrt((x**2).mean())),1),"dB rms, peak",round(float(np.abs(x).max()),2))
