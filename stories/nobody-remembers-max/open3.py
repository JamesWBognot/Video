"""Episode 1 opening with the 3:03 hook. Voices, sound effects and pictures all come off one timeline."""
import json,math,re,sys; from types import SimpleNamespace as N; import numpy as np
import toon3 as toon
from open2 import s5,key,blink
F=30; V='/home/user/out/voice/'
FLIP=5.45; A={'hk1':0-.12,'hk2':FLIP-2.56,'hk3':FLIP+1.05,'hk4':FLIP+1.05+2.75}
WD={n:[(a,b+o,c+o) for a,b,c in json.load(open(V+n+'.words.json'))] for n,o in A.items()}
at=lambda n,w:[x[1] for x in WD[n] if re.sub(r"\W",'',x[0].lower())==w][0]
T=WD['hk4'][-1][2]+1.0
def chunks(ws,who):
    out=[];cur=[]
    for k,x in enumerate(ws):
        cur.append(x)
        if k==len(ws)-1 or x[0][-1] in '.,?!' or len(' '.join(c[0] for c in cur)+' '+ws[k+1][0])>19: out.append([cur[0][1],cur[-1][2],' '.join(c[0] for c in cur).replace('...',''),who]); cur=[]
    return out
C=sorted(sum([chunks(WD[n],'#FFD766' if n in('hk2','hk3') else '#fff') for n in A],[]))
C=[c for c in C if c[2]!='Max.']; [c.__setitem__(2,'I love you, Ma-') for c in C if c[2].startswith('I love you')]
def cap(t):
    for k,(a,b,s,w) in enumerate(C):
        if a-.04<=t<min(b+.3,C[k+1][0]-.04 if k+1<len(C) else 99) and not(FLIP<=t<A['hk3']): return s,w
    return '','#fff'
def mouths(n):
    al=json.load(open(V+n+'.json'))['alignment']; out=[];tag=0
    for c,a in zip(al['characters'],al['character_start_times_seconds']):
        if c=='[': tag=1
        if tag: tag=c!=']'; continue
        m={'a':'ah','i':'ee','e':'ee','o':'oh','u':'oh','r':'small','w':'oh','m':'calm','b':'calm','p':'calm',' ':None,'y':None,',':'calm','?':'smile','!':'oh'}.get(c.lower(),'small')
        if m and (not out or a+A[n]-out[-1][0]>=.085): out.append((a+A[n],m))
    return out
LAUGH=A['hk2']; L0=A['hk2']+1.29
MS=[(0,'smile'),(LAUGH,'open'),(LAUGH+.25,'ah'),(LAUGH+.42,'open'),(LAUGH+.7,'smile')]+[m for m in mouths('hk2') if L0<=m[0]<FLIP]+[(FLIP,'ah'),(FLIP+.22,'none')]+mouths('hk3')
oh=A['hk3']; lost=at('hk3','are'); h4=A['hk4']; MS.append((oh+2.35,'smile'))
forg=at('hk4','forgets'); andt=at('hk4','and'); called=at('hk4','called'); sher=at('hk4','sheriff'); help_=at('hk4','help'); moth=at('hk4','mother')
MS+=[(called-.1,'small'),(called+.15,'calm'),(called+.35,'ee'),(called+.55,'calm'),(moth-.3,'smile')]; MS.sort()
# shots: start, world point, screen point, zoom from, zoom to, end
SH=[(0,(750,790),(610,900),1.5,1.72,FLIP),(FLIP,(750,790),(590,860),2.0,2.0,oh),(oh,(0,0),(0,0),1,1,h4),(h4,(352,840),(545,800),1.95,1.95,andt),(andt-.05,(0,0),(0,0),1,1,T)]
def pose(t):
    s=[x for x in SH if t>=x[0]][-1]; u=min(1,(t-s[0])/(s[5]-s[0])); z=s[3]+(s[4]-s[3])*u
    if FLIP<=t<oh: z=1.72+.28*s5((t-FLIP)/.16)
    wide=s[1]==(0,0); fx,fy=(0,130) if False else (s[2][0],s[2][1]+130)
    if wide: fx=fy=0
    wm='smile'
    for a,m in MS:
        if t>=a: wm=m
    pre=t<FLIP; tight=h4<=t<andt-.05; off=t-FLIP
    dk=0 if off<0 else (1 if off<.3 else 1-s5((off-.3)/.12))
    left=max(0,FLIP-t); clock='3:03:00' if not pre else f'3:02:{min(59,int(60-left)):02d}'
    txt,cc=cap(t); br=math.sin(t*1.5)*.7
    lean=key(t,0,(lost+.3,-5,.5),(h4-.35,0,.5)); 
    wl=key(t,-6,(FLIP+.32,30,.25),(lost-.25,8,.5)) if t<h4 else (150 if tight else key(t,26,(moth-.4,14,.6)))
    wr=key(t,9,(LAUGH,2,.25),(L0-.1,10,.4),(FLIP+.05,0,.15),(oh-.3,-7,.35),(lost-.25,7,.45)) if t<h4 else key(t,-4,(moth-.4,6,.6))
    ha=pre and LAUGH<=t<L0+.45
    mr=key(t,3,(oh+.1,3,.1),(lost+.3,-2,.5),(h4-.45,3,.5),(forg,5,.4),(andt-.1,0,.1),(sher+.1,-2,.4),(moth-.1,2,.45))
    return N(t=t,cap=txt,capc=cc,cx=s[1][0],cy=s[1][1],fx=fx,fy=fy,z=z,sx=0,sy=0,sr=0,dk=dk,phone=t>=andt-.05,shf=key(t,0,(help_-.1,1,.5)),pol=key(t,0,(sher-.1,.6,.3)),
     clock=clock,ck=1 if t<oh-.05 else max(0,1-(t-oh+.05)/.2),cs=1 if pre or off>.35 else 1.18-.18*s5(off/.35),cc='#FF4A4A' if not pre else '#FFB65C',
     mB=f'rotate({lean*.14:.3f} 340 1540) translate(0 {br:.2f})',wB=f'translate({wl:.2f} {br*.8:.2f}) rotate({-(40-min(40,wl))*.05:.3f} 800 1540)',
     mx=0,my=key(t,0,(forg,6,.4),(andt-.1,0,.1)),mr=mr,mt=key(t,.7,(h4-.45,-.75,.45),(andt-.1,-.6,.1),(sher+.1,.0,.4),(moth-.1,-.75,.4)),mp=0,mh=0,
     ml=key(t,1.,(h4-.5,-.1,.1),(sher+.05,-.9,.1),(moth-.15,-.1,.1)),mv=key(t,-.3,(h4-.5,0,.1),(sher+.05,-.8,.1),(moth-.15,0,.1)),
     mo=blink(t,[1.6,h4-.55,forg+.3,sher,moth-.2,moth+.75])*key(t,.9,(oh+.2,.72,.2),(sher,1.,.15),(moth,.74,.3)),mb=key(t,0,(oh+.2,2,.2),(sher,-8,.2),(moth,3,.3)),mq=key(t,3,(sher,5,.2),(moth,-1,.3)),
     mm='soft' if pre else 'flat' if t<andt else 'side' if t<sher else 'flat',
     wx=key(t,6,(FLIP+.3,14,.2),(lost-.25,4,.5)),wy=key(t,0,(LAUGH,-10,.18),(L0-.1,4,.35),(FLIP+.05,-6,.15),(oh-.3,0,.3),(lost-.25,7,.45)),wr=wr,wt=.6 if t<andt or t>moth-.4 else -.3,wp=.1,wh=0,
     wl=.6 if t<andt or t>moth-.4 else -.4,wv=.2,wo=-1 if ha else (1.1 if 0<=off<oh-FLIP+.3 else .95)*blink(t,[1.0,oh-.42,lost-.2,andt+.9,moth-.45]),pr=1 if pre else key(t,.55,(oh,1.,.5)),
     wb=key(t,-2,(FLIP,-13,.08),(FLIP+.5,0,.3),(lost-.2,-6,.4),(andt,0,.1)),wq=key(t,1,(FLIP,0,.1),(lost-.2,8,.4),(andt,4,.1)),wm=wm,pa=0)
def sound():
    import subprocess; sr=48000; n=int(T*sr); out=np.zeros(n); rng=np.random.default_rng(1); t=np.arange(n)/sr
    def put(x,a,g=1): 
        i=int(a*sr); x=x[-i:] if i<0 else x; i=max(0,i); x=x[:n-i]; out[i:i+len(x)]+=x*g
    for k,a in A.items():
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+k+'.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
        if k=='hk2': c=int(2.56*sr); x=x[:c]; x[-240:]*=np.linspace(1,0,240)
        x*=.095/np.sqrt((x[np.abs(x)>.02]**2).mean()); put(x,a)
    def env(d,a=.002,k=6): u=np.arange(int(d*sr))/sr; return u,np.minimum(1,u/a)*np.exp(-u*k/d)
    for j in range(1,6):                                    # the clock ticking down
        u,e=env(.05); put((np.sin(2*np.pi*(2100 if j%2 else 1700)*u)+.5*rng.standard_normal(len(u)))*e,FLIP-j,.035+.012*(5-j))
    r=(t>FLIP-2.6)&(t<FLIP); u=(t[r]-FLIP+2.6)/2.6; out[r]+=.05*u**2*np.sin(2*np.pi*(70*u*2.6+30*u*u*2.6))   # tension rising
    u,e=env(1.1,.004,5); put(np.sin(2*np.pi*(38*u+22*np.exp(-u*9)*-1/9*-1*-1))*e+.12*rng.standard_normal(len(u))*np.exp(-u*40),FLIP,.34)      # lights-out thump
    u=np.arange(int(.55*sr))/sr; f=420*np.exp(-u*5)+45; put(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-u*5),FLIP,.10)   # power dropping
    u,e=env(.06); put(rng.standard_normal(len(u))*e,FLIP+.3,.05)                                                  # lamp clicks back on
    u=np.arange(int(1.25*sr))/sr; f=700+260*np.sin(2*np.pi*1.6*u-np.pi/2); put(np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,u/.1)*np.minimum(1,(1.25-u)/.4),sher+.55,.022)   # far-off siren
    np.clip(out,-.99,.99).astype(np.float32).tofile('/tmp/o3.f32')
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','/tmp/o3.f32','-af','alimiter=limit=0.84:level=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo',V+'hook_mix.wav'],check=True)
if __name__=='__main__':
    json.dump([toon.scene(pose(k/F)) for k in range(int(T*F))],open('/tmp/o3.json','w')); sound(); print(round(T,2),dict(oh=oh,lost=lost,h4=h4,andt=andt,sher=sher,help=help_,moth=moth)); print(C)
