"""Episode 1 after the hook: birthday, school, Mia, the sign, the freezer, and back round to 3:03."""
import json,re,subprocess,numpy as np
import os; from cast import *; from open2 import s5,key,blink; import mias
LOOK=os.environ.get('MIA','E')   # which Mia, see mias.py
F=30; V='/home/user/out/voice/'
W0={n:json.load(open(V+n+'.words.json')) for n in 'v1 v2 v3 v4 v5 m1 x1 a1'.split()}
A={'v1':.1}; end=lambda n:A[n]+W0[n][-1][2]
A['m1']=end('v1')+.05; A['v2']=end('m1')+.3; A['x1']=end('v2')-.42; A['a1']=end('x1')-.02; A['v3']=end('a1')+.75; A['v4']=end('v3')+.35; A['v5']=end('v4')+.55
WD={n:[(a,b+A[n],c+A[n]) for a,b,c in W0[n]] for n in A}
at=lambda n,w,k=0:[x[1] for x in WD[n] if re.sub(r"[^\w']",'',x[0].lower())==w][k]
FL=end('v5')+.45; T=FL+.75
COL={'m1':'#FFD766','a1':{'A':'#CBB8FF','B':'#8FE3AC','C':'#FF9FC6','D':'#FFA3AC','E':'#9CCBFF'}[LOOK]}
def chunks(ws,c):
    out=[];cur=[]
    for k,x in enumerate(ws):
        cur.append(x)
        if k==len(ws)-1 or x[0][-1] in '.,?!' or len(' '.join(q[0] for q in cur)+' '+ws[k+1][0])>19: out.append([cur[0][1],cur[-1][2],' '.join(q[0] for q in cur).replace('...','').replace("'",'’'),c]); cur=[]
    # no lonely little words
    k=1
    while k<len(out):
        a,b=out[k-1],out[k]
        if len(b[2].split())==1 and len(a[2]+b[2])<21 and b[0]-a[1]<.35 and a[2][-1] not in '.?!': out[k-1]=[a[0],b[1],a[2]+' '+b[2],c]; del out[k]
        else: k+=1
    return out
C=sorted(sum([chunks(WD[n],COL.get(n,'#fff')) for n in A],[]))
def cap(t):
    for k,(a,b,s,c) in enumerate(C):
        if a-.04<=t<min(b+.3,C[k+1][0]-.04 if k+1<len(C) else 999): return dict(cap=s,capc=c)
    return dict(cap='')
def mouths(n,rest='smile'):
    al=json.load(open(V+n+'.json'))['alignment']; out=[];tag=0
    for c,a in zip(al['characters'],al['character_start_times_seconds']):
        if c=='[': tag=1
        if tag: tag=c!=']'; continue
        m={'a':'ah','i':'ee','e':'ee','o':'oh','u':'oh','r':'small','w':'oh','m':'calm','b':'calm','p':'calm',' ':None,'y':None,'x':'ee',',':'calm','.':rest,'?':'none','!':'smile'}.get(c.lower(),'small')
        if m and (not out or a+A[n]-out[-1][0]>=.085): out.append((a+A[n],m))
    return out
def say(t,ms,before,after=None):
    m=before
    for a,x in ms:
        if t>=a: m=x
    return after if after and t>ms[-1][0]+.25 else m
mM,mX,mA=mouths('m1'),mouths('x1','soft'),mouths('a1')
blew=at('v1','blew'); cand=at('v1','candles'); bed=at('v1','bed'); morn=at('v1','and',1); down=at('v1','down'); who=A['m1']+.25
kid=at('v2','new'); my=at('v2','my'); tour=at('v2','tour'); nine=at('v2','nineteen'); andm=at('v2','and'); best=at('v2','best'); isay=at('v2','and',1); hi=WD['x1'][0][1]; him=WD['a1'][0][1]
today=A['v3']; sign=at('v3','sign'); shes=at('v3',"she's"); twenty=at('v3','twenty'); youc=at('v3','and'); miss=at('v3','miss')
home=A['v4']; opened=at('v4','opened'); bec=at('v4','because'); there=at('v4','and',1); withm=at('v4','with'); people=at('v4','people'); but=at('v4','but'); you=A['v5']; so=at('v5','so')
TOUR=[(my-.05,1),(my+(tour-my)*.42,2),(my+(tour-my)*.78,3),(tour+.12,7),(tour+.36,11),(tour+.58,15),(nine-.02,19)]
pop=lambda t,a:0 if t<a else (1+.0 if t>a+.3 else 1.12*s5((t-a)/.16) if t<a+.16 else 1.12-.12*s5((t-a-.16)/.14))
def frame(t):
    c=cap(t); br=f'translate(0 {.7*math.sin(t*1.5):.2f})'
    if t<morn-.05:                                                                   # the birthday
        blow=blew-.05<=t<cand+.3; out=t>=cand+.12; dk=key(t,.10,(cand+.12,.62,.12),(bed+.1,1.,.5))
        p=parts(mB=br,wB=br,ml=.1 if t<blew else 0,mv=1.1,mt=.45,my=key(t,0,(blew-.35,-8,.25),(blew-.05,14,.18),(cand+.4,0,.4)),mr=key(t,2,(blew-.05,7,.2),(cand+.4,2,.4)),mm='oh' if blow else 'soft',mo=(-1 if t<blew-.4 and t>.5 else 1)*(.9 if not blow else .7),mb=-3,mq=1,wm='open' if out else 'smile',wo=-1 if out else .95,wr=5,wx=14,dk=dk)
        glow='' if out else f'<circle cx="540" cy="1310" r="560" fill="url(#cg)" style="mix-blend-mode:screen"/>'
        smoke='' if not out else ''.join(f'<path d="M{a} {1300-60*(t-cand)} q14 -30 0 -60 q-14 -30 0 -60" fill="none" stroke="#DDE" stroke-width="7" opacity="{max(0,.5-.45*(t-cand)):.2f}"/>' for a in (420,480,540,600,660))
        d='<defs><radialGradient id="cg"><stop offset="0" stop-color="#FFB850" stop-opacity=".6"/><stop offset="1" stop-color="#FF9A40" stop-opacity="0"/></radialGradient></defs>'
        return svg(d+kitchen(p)+p.lamp+g(p.mom_body,br)+p.mom_head+g(p.max_body,br)+p.max_head+p.table+cake(not out,key(t,0,(blew,26,.15)) if blow else 0)+smoke+p.light+glow.replace('r="560"','r="640"'),cam=(0,130,1),**c)
    if t<A['v2']-.12:                                                                # the morning after
        look=t>=who-.35; mx=key(t,-560,(down-.25,-20,.75))
        p=parts(mB=br,wB='translate(20 0)',wv=1 if not look else .1,wl=.35 if not look else .7,wt=.35 if not look else .7,wr=key(t,12,(who-.4,1,.4)),wp=.9 if not look else 0,wq=6,wb=key(t,-2,(who-.3,-8,.25)),wm=say(t,mM,'calm','none'),wo=blink(t,[morn+1.1,who-.42]))
        q=['soft','flat','frown'][round(key(t,0,(down+.9,1,.01),(who+.55,2,.01)))]
        mh=parts(mB=br,ml=key(t,.6,(who,1,.1)),mv=.2,mt=.7,mr=key(t,2,(who+.6,-3,.5)),mm=q,mo=blink(t,[down+.7,who+.55])*key(t,.8,(who+.2,1.08,.15)),mb=key(t,0,(who+.2,-8,.2)),mq=key(t,2,(who+.6,7,.3)))
        return svg(kitchen(p,1)+g(p.mom_body,'translate(20 0)')+p.mom_head+g(p.mom_arm,'translate(20 0)')+g(g(mh.max_body,br)+mh.max_head,f'translate({mx} 0)')+p.table+cake(0,x=600),cam=(0,130,1),**c)
    if t<my-.05:                                                                     # the new kid
        m=max_(180,60,mB=br,mt=-.7,ml=-.1,mv=0,mm='flat',mo=blink(t,[A['v2']+1.0,kid+.5])*.85,mq=key(t,4,(kid+.1,0,.3)),mr=key(t,-2,(kid+.1,3,.4)))
        st=pop(t,kid-.02)
        return svg(hall()+g(m,'')+(g(g(sticker(),'translate(-420 -1200)'),f'translate(620 1270) scale({st*1.25})') if st else ''),cam=(0,0,1),**c)
    if t<andm-.05:                                                                   # nineteen tours
        k=[i for i,x in enumerate(TOUR) if t>=x[0]][-1]; a,n=TOUR[k]; u=t-a
        ms=['ah','ee','oh','open','small'][int(t*8)%5]; big=n==19; same=n>=3
        tn=[('#4E9AA0','#F0DFC0'),('#C97B5A','#EFE2CC'),('#6C86B8','#E9E3D2')][k%3]
        hd=max_(-30,110,mB='',mt=[.8,.7,.4,-.6,-.7,-.7,-.75][k],ml=[.9,.9,.6,-.1,-.1,-.1,-.1][k],mm=(ms if same else 'soft') if not big else ('flat' if t>a+.5 else ms),mo=[1,.95,.85,.75,.65,.6,.55][k],mq=[4,3,1,-1,-1,-1,-2][k])
        tc=teacher(752,870,flip=1,mouth=ms if not big or t<a+.9 else 'smile',turn=.5,rot=key(u,-4,(0,4,.25)),o=.95,by=-5)
        badge=f'<g transform="translate(540 190) scale({pop(t,a-.12)})"><rect x="-250" y="-76" width="500" height="150" rx="30" fill="#14122A" stroke="#FFD766" stroke-width="7"/><text x="0" y="32" text-anchor="middle" font-family="PX" font-size="92" fill="#FFD766">TOUR #{n}</text></g>'
        return svg(hall(shift=k*61,tone=tn)+teacher_body(420,70)+tc+hd+g(sticker(),'translate(-30 110)'),top=badge,**c)
    if t<today-.1:                                                                   # Mia
        mx=key(t,-640,(andm+.15,-50,1.0)); sad=him+.95
        md=say(t,mX,'soft','soft') if t<sad else ('flat' if t<sad+.35 else 'frown')
        m=max_(mx,110,mB=br,ml=.95,mv=.3,mt=.7,mm=md,mo=blink(t,[andm+1.3,hi-.3,sad])*key(t,.95,(sad,.75,.3)),mq=key(t,2,(sad,7,.35)),mb=key(t,-2,(hi-.1,-6,.2),(sad,1,.3)),mr=key(t,2,(hi-.1,-2,.3),(sad,5,.5)))
        turned=t>=hi-.15
        mb_,mbod,mi=mias.pieces(LOOK,key(t,790,(hi-.3,772,.4)),860,mouth=say(t,mA,'calm' if not turned else 'smile','smile'),turn=key(t,-.8,(hi-.35,.7,.45)),lx=key(t,-.7,(hi-.45,.9,.12)),ly=key(t,0,(hi-.45,-.35,.12)),o=blink(t,[andm+.8,hi-.42,him+1.2])*.98,by=key(t,0,(him-.1,-6,.2)),bq=1,rot=key(t,-4,(hi-.35,3,.45)))
        k=pop(t,best-.06)*(1-s5((t-isay+.1)/.22)); ph=photo(k*1.12,girl=mias.small(LOOK)) if k>.01 else ''
        dim=f'<rect width="1080" height="1920" fill="#14122A" opacity="{.45*min(1,k)}"/>' if k>.01 else ''
        z=key(t,1,(hi-.45,1.22,.5)); 
        return svg(hall(sam=.55)+g(mb_+g(mbod,'translate(430 90)')+mi,'translate(0 150)')+m+g(sticker(),f'translate({mx} 110)'),top=dim+ph,cam=(540-540/z,700-700/z,z),capy=1570,**c)
    if t<home-.1:                                                                    # the sign
        close=sign-.05<=t<shes-.1
        a=twenty-.06; b=miss-.1
        m=max_(-60,240,mB=br,ml=.95 if t<youc else key(t,.95,(youc,-.1,.12)),mv=.1,mt=.8 if t<youc else key(t,.8,(youc,-.7,.5)),mm='soft' if t<sign else 'frown',mo=blink(t,[today+.9,twenty+.8,youc-.1,miss+1.0])*key(t,.95,(youc,.78,.4)),mq=key(t,2,(shes,8,.2)),mb=-2,mr=key(t,0,(shes,4,.5)))
        cam=(0,0,1) if not close else (770-540/1.9,1210-800/1.9,1.9)
        s=sold(rot=key(t,0,(sign-.04,-5,.07),(sign+.05,3,.1),(sign+.17,0,.15)))
        top=card(21,0,k=pop(t,a),b=min(1,pop(t,b))) if t>=a else ''
        return svg(street()+s+('' if close else m),top=top,cam=cam,**c)
    if t<opened-.12:                                                                 # home, alone
        p=parts(mB=br,mt=key(t,-.3,(home+.75,.8,.45)),ml=key(t,0,(home+.7,1,.1)),mv=key(t,1,(home+.7,-.1,.12)),mr=key(t,6,(home+.75,0,.5)),mm='flat',mo=blink(t,[home+.66])*.82,mq=5,dk=.3)
        return svg(kitchen(p)+p.lamp+g(p.max_body,br)+p.max_head+p.table+g(p.max_arm,br)+p.bowl+p.light,cam=(0,130,1),**c)
    if t<there-.08 or people-.08<=t<but+.3:                                          # inside the freezer, looking out
        later=t>=people-.1; up=t>=but
        p=parts(dk=.35)
        m=max_(0,0,mB=br,mt=-.55,ml=0 if later else key(t,.1,(bec,.7,.1),(there-.5,0,.1)),mv=key(t,.1,(there-.5,.7,.12)) if not later else key(t,.6,(but,0,.12)),mm='flat' if not up else 'soft',mo=blink(t,[opened+.5,bec-.05,people+.7])*(.85 if not later else key(t,.8,(but,1.08,.2))),mq=key(t,5,(but,2,.3)) if later else 4,mb=0 if not later else key(t,0,(but,-8,.25)),mr=2)
        body=f'<rect width="1080" height="2300" fill="#141735"/><rect x="700" width="500" height="2300" fill="#1C2148"/>'+g(m,'translate(20 -190) scale(1.42)')
        cold='<defs><radialGradient id="cold" cx=".5" cy=".75" r=".8"><stop offset="0" stop-color="#BFE6FF" stop-opacity=".2"/><stop offset="1" stop-color="#3C6FC0" stop-opacity=".14"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#cold)" style="mix-blend-mode:screen"/>'
        return svg(body+cold+freezer(p,1 if later else key(t,0,(opened-.1,1,.4))),**c)
    if t<you-.2:                                                                     # the slice
        z=1.45+.35*s5((t-withm+.1)/1.0) if t<people else 1.8
        bg='<defs><radialGradient id="ice"><stop offset="0" stop-color="#EAF6FF"/><stop offset="1" stop-color="#7FAAD0"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#ice)"/><path d="M0 1120H1080V1920H0Z" fill="#A9CBE4"/><path d="M0 0H1080V120 C980 230 900 110 800 190 C700 250 640 120 520 180 C400 240 330 120 220 190 C130 240 60 150 0 200Z" fill="#F6FCFF"/>'
        gl=max(0,1-abs(t-withm-1.3)/.9); return svg(bg+slice_(z,540,960)+(f'<circle cx="540" cy="860" r="430" fill="#fff" opacity="{.18*gl:.3f}"/>' if gl else ''),**c)
    # you're the only one who remembers me
    off=t-FL; dk=0 if off<0 else 1
    p=parts(mB=br,mt=-.72,ml=-.1,mv=0,mr=key(t,3,(so-.1,-1,.6)),mm='flat' if t<so else 'soft' if off<0 else 'flat',mo=blink(t,[you+1.35,so-.12])*.86,mq=key(t,4,(so,2,.4)),dk=dk)
    left=max(0,FL-t); ck='3:03:00' if off>=0 else f'3:02:{min(59,int(60-left)):02d}'; ko=pop(t,you+.35)
    if off>=0: ko=1.18-.18*s5(off/.35)
    cc='#FF4A4A' if off>=0 else '#FFB65C'
    clk=f'<g transform="translate(540 210) scale({ko})"><rect x="-330" y="-92" width="660" height="184" rx="34" fill="#0B0A16" stroke="#2B2846" stroke-width="8"/><text x="0" y="50" text-anchor="middle" font-family="PM" font-size="138" fill="{cc}" stroke="{cc}" stroke-width="3">{ck}</text></g>'
    z=1.95; return svg(kitchen(p)+p.lamp+g(p.max_body,br)+p.max_head+p.table+g(p.max_arm,br)+g(cake(0,x=300,y=1650,k=.01),'')+p.light,top=clk,cam=(352-545/z,840-800/z,z),**c)
def sound():
    sr=48000; n=int(T*sr); out=np.zeros(n); rng=np.random.default_rng(2)
    def put(x,a,gain=1):
        i=int(a*sr); x=x[:max(0,n-i)]; out[i:i+len(x)]+=x*gain
    for k,a in A.items():
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+k+'.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); x*=.095/np.sqrt((x[np.abs(x)>.02]**2).mean()); put(x,a)
    U=lambda d:np.arange(int(d*sr))/sr
    def noise(d,lo):  # soft air
        x=rng.standard_normal(int(d*sr)); k=int(sr/lo); return np.convolve(x,np.ones(k)/k,'same')*np.sqrt(k)
    u=U(.6); put(noise(.6,1500)*np.sin(np.pi*u/.6)**2,blew,.05)                                                   # blowing out candles
    for a in (kid,best-.04,twenty-.04,miss-.08): u=U(.12); put(np.sin(2*np.pi*(520*u+900*u*u))*np.exp(-u*34),a,.10)   # things popping up
    for a,_ in TOUR: put((np.sin(2*np.pi*880*U(.16))+.6*np.sin(2*np.pi*1320*U(.16)))*np.exp(-U(.16)*30),a,.035)      # one ding a tour
    put(np.sin(2*np.pi*(70*U(.4)-40*U(.4)**2))*np.exp(-U(.4)*12)+.2*rng.standard_normal(len(U(.4)))*np.exp(-U(.4)*70),sign-.02,.30)  # SOLD
    u=U(.35); put(noise(.35,900)*np.sin(np.pi*u/.35),opened-.1,.05)                                                # door
    u=U(people+2.6-opened); put((np.sin(2*np.pi*60*u)+.5*np.sin(2*np.pi*120*u))*np.minimum(1,u/.4)*np.minimum(1,(u[-1]-u)/.5),opened,.010)   # freezer hum
    for k,f in enumerate((1568,2093,2637)): put(np.sin(2*np.pi*f*U(.9))*np.exp(-U(.9)*6),there+.05+.07*k,.022)      # there it was
    for j in range(1,int(FL-you)+1): put((np.sin(2*np.pi*(2100 if j%2 else 1700)*U(.05))+.5*rng.standard_normal(len(U(.05))))*np.exp(-U(.05)*120),FL-j,.04+.01*(5-min(5,j)))
    u=U(.75); put(np.sin(2*np.pi*(38*u-2.4*np.exp(-u*9)))*np.exp(-u*5)+.12*rng.standard_normal(len(u))*np.exp(-u*40),FL,.34)
    return out
if __name__=='__main__':
    json.dump([frame(k/F) for k in range(int(T*F))],open('/tmp/r1.json','w')); sound().astype(np.float32).tofile('/tmp/r1.f32')
    print('T',round(T,2),{k:round(v,2) for k,v in A.items()}); print([(round(a,2),s) for a,b,s,c in C])
    print(dict(blew=blew,cand=cand,bed=bed,morn=morn,down=down,who=who,kid=kid,my=my,andm=andm,best=best,hi=hi,him=him,today=today,sign=sign,shes=shes,twenty=twenty,miss=miss,opened=opened,there=there,withm=withm,people=people,but=but,you=you,so=so,FL=FL))
