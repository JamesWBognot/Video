"""Episode 1 opening, second pass: 30 drawings a second, whole bodies acting, mouth matched to the words."""
import sys,json,math,re; from types import SimpleNamespace as N; import toon2 as toon
F=30; V='/home/user/out/voice/'; n='chris4'
w=json.load(open(V+n+'.words.json')); mw=json.load(open(V+'mom4.words.json'))
i=next(k for k,x in enumerate(w) if x[0]=='said...'); M=w[i][2]+.22; back2=M+mw[-1][2]+.38; sh=back2-w[i+1][1]
W=[tuple(x) for x in w[:i+1]]+[(a,b+M,c+M) for a,b,c in mw]+[(a,b+sh,c+sh) for a,b,c in w[i+1:]]; T=W[-1][2]+1.1
at=lambda word,k=0:[x[1] for x in W if re.sub(r'\W','',x[0].lower())==word][k]
caps=[];cur=[]
for k,x in enumerate(W):
    cur.append(x)
    if k==len(W)-1 or x[0][-1] in '.,?' or len(' '.join(c[0] for c in cur)+' '+W[k+1][0])>19 or k==i: caps.append((cur[0][1],cur[-1][2],' '.join(c[0] for c in cur).replace('said...','said,').replace('...',''))); cur=[]
def cap(t):
    for k,(a,b,s) in enumerate(caps):
        if a-.04<=t<min(b+.35,caps[k+1][0]-.04 if k+1<len(caps) else 99): return s
    return ''
# mouth shapes from the letters Mom actually says
al=json.load(open(V+'mom4.json'))['alignment']; MS=[];tag=0
for c,a,b in zip(al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']):
    if c=='[': tag=1
    if tag: tag=c!=']'; continue
    m={'a':'ah','i':'ee','e':'ee','o':'oh','u':'oh','r':'small','w':'oh','m':'calm','b':'calm','p':'calm',' ':None,'y':None,',':'calm','?':'smile'}.get(c.lower(),'small')
    if m and (not MS or a+M-MS[-1][0]>=.085): MS.append((a+M,m))
MS+=[(MS[-1][0]+.25,'smile')]
def s5(x): x=max(0,min(1,x)); return x*x*x*(x*(6*x-15)+10)
def key(t,v,*ks):
    """ease from pose to pose; ks=(time,value,seconds)"""
    for a,b,d in ks:
        if t>=a: v=v+(b-v)*s5((t-a)/d)
    return v
def blink(t,ts):
    o=1
    for b in ts:
        d=t-b
        if 0<=d<.26: o=min(o,abs(d-.10)/.10 if d<.10 else (0 if d<.13 else (d-.13)/.13))
    return max(0,min(1,o))
three=at('three'); every=at('everyone'); forg=at('forgets'); morn=at('this'); mom=at('mom'); she=at('she'); sweet=at('sweet'); called=at('called'); sher=at('sheriff'); find=at('find'); L=M+.75
# One clear move per beat, then hold. He looks at us; Mom comes in; he looks at her; he looks back at us.
down=morn+.35; us=called+.25
def mt(t): return key(t,-.75,(down,.25,.9),(L,.75,.7),(us,-.75,.8))
def mr(t): return key(t,-1,(down,5,1.),(L,-1,.75),(us,-1.5,.9))
def wr(t): return key(t,-3,(M-1.0,5,1.1),(us+.3,2,1.1))
def pose(t):
    br=math.sin(t*1.5)*.7; wm='calm' if t<M else 'smile'
    for a,m in MS:
        if t>=a: wm=m
    lean=key(t,0,(L,-6,.9),(us,0,1.)); wl=key(t,230,(morn+.5,40,1.7),(M-1.0,16,1.2)); p=s5((t-morn-.1)/2.1); st=0
    return N(t=t,cap=cap(t),z=1.72-.72*p,cx=110,cy=825,sx=0,sy=0,sr=0,
     mB=f'rotate({lean*.14:.3f} 340 1540) translate(0 {br:.2f})',wB=f'translate({wl:.2f} {br*.8:.2f}) rotate({-(40-min(40,wl))*.05:.3f} 800 1540)',
     mx=0,my=key(t,0,(down,8,1.),(L,0,.75)),mr=mr(t),mt=mt(t),mp=key(t,0,(down,.9,.9),(L,-.3,.7),(us,0,.8)),mh=max(-2,min(2,(mr(t-.13)-mr(t))*.6)),
     ml=key(t,-.1,(down-.05,.15,.12),(L-.1,1.,.1),(us-.1,-.1,.1)),mv=key(t,0,(down-.05,1.,.12),(L-.1,-.3,.1),(us-.1,0,.1)),
     mo=blink(t,[2.75,down-.08,L-.12,us-.13,find+1.2])*key(t,.92,(down,.74,.3),(L,1.,.2),(us,.84,.4)),mb=key(t,0,(down,3,.5),(L,-6,.35),(us,0,.5)),mq=key(t,4,(L,7,.35),(us,1,.5)),mm='flat' if t<us+.45 else 'side',
     wx=key(t,10,(M-1.0,6,1.1)),wy=key(t,0,(M-1.0,8,1.1),(us+.3,4,1.)),wr=wr(t),wt=.6,wp=.1,wh=max(-2,min(2,(wr(t-.15)-wr(t))*.6)),wl=.6,wv=.25,wo=blink(t,[M-.9,she+.5,us+1.2])*.95,wb=key(t,0,(M-.7,-6,.5),(she+.2,-1,.7)),wq=key(t,2,(M-.7,8,.5),(she+.2,4,.7)),wm=wm,pa=0)
if __name__=='__main__': json.dump([toon.scene(pose(k/F)) for k in range(int(T*F))],open('/tmp/o2.json','w')); print(round(T,2),[round(x,2) for x in (three,forg,morn,M,L,she,sweet,called,find)],MS)
