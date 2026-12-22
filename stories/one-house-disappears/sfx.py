"""Synthesised sound effects and room tone. No music."""
import numpy as np; from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; R=np.random.default_rng(5); TAU=2*np.pi
tt=lambda d:np.arange(int(d*SR))/SR
def filt(x,a,b=None,k='low'): return sosfilt(butter(2,a if b is None else (a,b),k if b is None else 'band',fs=SR,output='sos'),x)
def pop(f=420): t=tt(.12); return np.sin(TAU*np.cumsum(f*np.exp(t*9))/SR)*np.exp(-t*38)
def puff(d=.35): t=tt(d); return filt(R.normal(0,1,len(t)),300,2400)*np.minimum(1,t*150)*np.exp(-t*11)
def whoosh(d=.3,lo=400,hi=3500): t=tt(d); return filt(R.normal(0,1,len(t)),lo,hi)*np.sin(np.pi*t/d)**2*.8
def boom(d=.9,f=42): t=tt(d); return np.tanh(2*np.sin(TAU*(f*t+10*(1-np.exp(-t*18)))))*np.exp(-t*5/d*.9)+.3*filt(R.normal(0,1,len(t)),1200)*np.exp(-t*30)
def ding(f=1760,d=.9): t=tt(d); return sum(a*np.sin(TAU*f*k*t)*np.exp(-t*e) for k,a,e in ((1,1,5),(2.76,.4,9),(5.4,.2,15)))
def tick(f=2400): t=tt(.05); return (np.sin(TAU*f*t)+.6*R.normal(0,1,len(t)))*np.exp(-t*130)
def tock(): return tick(1500)
def step(): t=tt(.09); return filt(R.normal(0,1,len(t)),180,1400)*np.exp(-t*50)
def rumble(d): t=tt(d); x=filt(R.normal(0,1,len(t)),70); x/=np.abs(x).max(); return x*np.minimum(1,t*2.5)*np.minimum(1,(d-t)*4)
def creak(d=.8,f=90): t=tt(d); g=f*(1+.5*np.sin(TAU*1.3*t)+.2*np.sin(TAU*3.7*t)); return filt(2*((np.cumsum(g)/SR)%1)-1,350,1700)*np.sin(np.pi*t/d)
def buzz(d=.18): t=tt(d); return filt(np.sign(np.sin(TAU*100*t))+.5*R.normal(0,1,len(t)),200,3000)*np.exp(-t*14)
def click(): t=tt(.03); return filt(R.normal(0,1,len(t)),1200,6000)*np.exp(-t*200)
def crickets(d): 
    t=tt(d); return sum(np.sin(TAU*f*t)*(np.sin(TAU*r*t+p)>.2)*(np.sin(TAU*.7*t*s+p)>-.3) for f,r,p,s in ((4300,17,0,1),(4750,15,2,.8),(3900,19,4,1.2)))/3
def birds(d):
    o=np.zeros(int(d*SR)); x=.2
    while x<d-.4:
        for j in range(R.integers(2,5)): u=tt(.09); f=R.uniform(2600,4200); y=np.sin(TAU*np.cumsum(f*(1+.25*np.sin(np.pi*u/.09)))/SR)*np.sin(np.pi*u/.09); i=int((x+j*.12)*SR); y=y[:len(o)-i]; o[i:i+len(y)]+=y*R.uniform(.3,1)
        x+=R.uniform(.8,1.9)
    return o
def rustle(d=.3): t=tt(d); return filt(R.normal(0,1,len(t)),2500,8000)*np.sin(np.pi*t/d)*(.5+.5*np.sin(TAU*23*t))
def scratch(d=.5): t=tt(d); return filt(R.normal(0,1,len(t)),1800,5200)*(np.abs(np.sin(TAU*7*t))**2)*np.minimum(1,(d-t)*20)
def stab(d=1.1): t=tt(d); return sum(np.sin(TAU*f*t*(1+.003*np.sin(TAU*6*t))) for f in (233,247,349,370))/4*np.minimum(1,t*200)*np.exp(-t*3.2)
def heart(): x=np.zeros(int(.5*SR)); b=boom(.22,50); x[:len(b)]+=b; i=int(.19*SR); x[i:i+len(b)]+=b*.7; return x
def static(d=.4): t=tt(d); return filt(R.normal(0,1,len(t)),900,4200)*(.6+.4*np.sign(np.sin(TAU*11*t)))*np.minimum(1,t*80)*np.minimum(1,(d-t)*80)
AH=((800,1),(1250,.7),(2700,.25)); OH=((480,1),(850,.6),(2500,.15))
def voices(d,vow=AH,f0=250,n=9,seed=1,rise=0):
    r=np.random.default_rng(seed); t=tt(d); o=np.zeros(len(t))
    for i in range(n):
        f=f0*r.uniform(.75,1.7)*(1+rise*t/d+.012*np.sin(TAU*r.uniform(4,6)*t+i)); src=2*((np.cumsum(f)/SR)%1)-1+.25*r.normal(0,1,len(t)); y=sum(filt(src,c*.88,c*1.12)*g for c,g in vow); s=int(r.uniform(0,.09)*SR); o[s:]+=y[:len(y)-s]
    return o/n*np.minimum(1,t*14)*np.minimum(1,(d-t)*5)
class Desk:
    def __init__(s,P): s.S={x["name"]:x for x in P["shots"]}; s.T=P["total"]; s.b=np.zeros((int((s.T+4)*SR),2)); s.dry=np.zeros_like(s.b)
    def st(s,n): return s.S[n]["start"]
    def en(s,n): return s.S[n]["end"]
    def cue(s,n,w,k=0): return [x[1] for x in s.S[n]["words"] if x[0].strip('.,!?…').lower()==w.lower()][k]
    def put(s,x,t,g=1,pan=0,wet=True):
        b=s.b if wet else s.dry; i=int(max(0,t)*SR); x=x[:len(b)-i]; b[i:i+len(x),0]+=x*g*np.cos((pan+1)*np.pi/4)*1.41; b[i:i+len(x),1]+=x*g*np.sin((pan+1)*np.pi/4)*1.41
    def night(s,a,b,g=.012): s.put(crickets(b-a),a,g,.2,False)
    def day(s,a,b,g=.035): s.put(birds(b-a),a,g,-.3,False)
    def mix(s,N):
        if not hasattr(s,"m"): L=int(.5*SR); ir=np.random.default_rng(1).normal(0,1,(L,2))*np.exp(-np.arange(L)/SR*10)[:,None]; ir/=np.sqrt((ir**2).sum(0)); s.m=s.dry+s.b+.22*np.stack([fftconvolve(s.b[:,c],ir[:,c])[:len(s.b)] for c in (0,1)],1)
        return s.m[:N]
