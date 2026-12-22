"""What every episode needs: voices on a timeline, captions, lip-sync, and a small box of sounds."""
import json,re,subprocess,math,numpy as np
from open2 import s5,key,blink
F=30; V='/home/user/out/voice/'; SR=48000
class Track:
    def __init__(s,names): s.W0={n:json.load(open(V+n+'.words.json')) for n in names}; s.A={}
    def put(s,n,a): s.A[n]=a; return s
    def end(s,n): return s.A[n]+s.W0[n][-1][2]
    def words(s,n): return [(a,b+s.A[n],c+s.A[n]) for a,b,c in s.W0[n]]
    def at(s,n,w,k=0): return [x[1] for x in s.words(n) if re.sub(r"[^\w']",'',x[0].lower())==w][k]
    def mouths(s,n,rest='smile'):
        al=json.load(open(V+n+'.json'))['alignment']; out=[];tag=0
        for c,a in zip(al['characters'],al['character_start_times_seconds']):
            if c=='[': tag=1
            if tag: tag=c!=']'; continue
            m={'a':'ah','i':'ee','e':'ee','o':'oh','u':'oh','r':'small','w':'oh','m':'calm','b':'calm','p':'calm',' ':None,'y':None,'x':'ee',',':'calm','.':rest,'?':'none','!':'open'}.get(c.lower(),'small')
            if m and (not out or a+s.A[n]-out[-1][0]>=.085): out.append((a+s.A[n],m))
        return out
    def captions(s,col):
        C=[]
        for n in s.A:
            c=col.get(n,'#fff'); ws=s.words(n); out=[];cur=[]
            for k,x in enumerate(ws):
                cur.append(x)
                if k==len(ws)-1 or x[0][-1] in '.,?!' or len(' '.join(q[0] for q in cur)+' '+ws[k+1][0])>19: out.append([cur[0][1],cur[-1][2],' '.join(q[0] for q in cur).replace('...','').replace("'",'’').replace('?!','?!'),c]); cur=[]
            k=1
            while k<len(out):
                a,b=out[k-1],out[k]
                if len(b[2].split())==1 and len(a[2]+b[2])<21 and b[0]-a[1]<.35 and a[2][-1] not in '.?!': out[k-1]=[a[0],b[1],a[2]+' '+b[2],c]; del out[k]
                else: k+=1
            C+=out
        s.C=sorted(C); return s.C
    def cap(s,t):
        for k,(a,b,x,c) in enumerate(s.C):
            if a-.04<=t<min(b+.3,s.C[k+1][0]-.04 if k+1<len(s.C) else 999): return dict(cap=x,capc=c)
        return dict(cap='')
def say(t,ms,before,after=None):
    m=before
    for a,x in ms:
        if t>=a: m=x
    return after if after and t>ms[-1][0]+.25 else m
pop=lambda t,a:0 if t<a else (1 if t>a+.3 else 1.12*s5((t-a)/.16) if t<a+.16 else 1.12-.12*s5((t-a-.16)/.14))
class Mix:
    def __init__(s,T): s.n=int(T*SR); s.out=np.zeros(s.n); s.rng=np.random.default_rng(2)
    def put(s,x,a,gain=1):
        i=int(a*SR); x=x[:max(0,s.n-i)]; s.out[i:i+len(x)]+=x*gain
    def voice(s,n,a,level=.095):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+n+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); x*=level/np.sqrt((x[np.abs(x)>.02]**2).mean()); s.put(x,a)
    U=staticmethod(lambda d:np.arange(int(d*SR))/SR)
    def air(s,d,lo): x=s.rng.standard_normal(int(d*SR)); k=int(SR/lo); return np.convolve(x,np.ones(k)/k,'same')*np.sqrt(k)
    def blip(s,a,g=.10): u=s.U(.12); s.put(np.sin(2*np.pi*(520*u+900*u*u))*np.exp(-u*34),a,g)
    def ding(s,a,g=.035): u=s.U(.16); s.put((np.sin(2*np.pi*880*u)+.6*np.sin(2*np.pi*1320*u))*np.exp(-u*30),a,g)
    def thud(s,a,g=.3): u=s.U(.4); s.put(np.sin(2*np.pi*(70*u-40*u**2))*np.exp(-u*12)+.2*s.rng.standard_normal(len(u))*np.exp(-u*70),a,g)
    def boom(s,a,g=.34): u=s.U(.75); s.put(np.sin(2*np.pi*(38*u-2.4*np.exp(-u*9)))*np.exp(-u*5)+.12*s.rng.standard_normal(len(u))*np.exp(-u*40),a,g)
    def tick(s,a,hi=1,g=.05): u=s.U(.05); s.put((np.sin(2*np.pi*(2100 if hi else 1700)*u)+.5*s.rng.standard_normal(len(u)))*np.exp(-u*120),a,g)
    def whoosh(s,a,d=.35,g=.05,lo=1400): u=s.U(d); s.put(s.air(d,lo)*np.sin(np.pi*u/d)**2,a,g)
    def scratch(s,a,b,g=.02):
        while a<b:
            d=.07+.06*s.rng.random(); u=s.U(d); x=s.rng.standard_normal(len(u)); s.put(np.diff(x,prepend=0)*np.sin(np.pi*u/d),a,g*(.6+.5*s.rng.random())); a+=d+.02+.05*s.rng.random()
    def honk(s,a,g=.10,f=300,d=.3):
        u=s.U(d); ph=2*np.pi*np.cumsum(f*(1+.25*np.exp(-u*30)-.22*u/d))/SR; x=sum(np.sin(k*ph)*w for k,w in ((1,.3),(2,.7),(3,1.),(4,.8),(5,.35),(6,.2)))/2
        s.put(x*np.minimum(1,u/.015)*np.minimum(1,(d-u)/.06),a,g)
