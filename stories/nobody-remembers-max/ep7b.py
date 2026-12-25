"""Episode 7, second cut: three jokes in six seconds, no dead air. He gives up, and somebody says his name. Opens on Mom's note, ends on the boy's face."""
from props7 import *; from show import *; import sys
R=Track('ma1z xa1z ma2z ma3z xa2a xa3a xa2b xa4z xa5b xa6z ia1z xa7z xa8z ia2z xa9z wa1z xb1z xb2z xb3z xb4z wa2z xb5z'.split()); A=R.A; E=R.end; at=R.at
def after(n,p,k): R.put(n,E(p)+k)
R.put('ma1z',.0); after('xa1z','ma1z',.0); after('ma2z','xa1z',.1); after('ma3z','ma2z',.35); after('xa2a','ma3z',.3); after('xa3a','xa2a',.08); after('xa2b','xa3a',.12); after('xa4z','xa2b',.5); after('xa5b','xa4z',.3)
after('xa6z','xa5b',.25); after('ia1z','xa6z',.45); after('xa7z','ia1z',.15); after('xa8z','xa7z',.3); after('ia2z','xa8z',.3); after('xa9z','ia2z',.3); after('wa1z','xa9z',.8); after('xb1z','wa1z',.15)
after('xb2z','xb1z',.7); after('xb3z','xb2z',.2); after('xb4z','xb3z',.15); after('wa2z','xb4z',1.05); after('xb5z','wa2z',.6); T=E('xb5z')+1.25
GOLD,BLUE,GRN='#FFD766','#9CCBFF','#9BE8C0'; C=R.captions({k:GOLD if k[0]=='m' else BLUE if k[0]=='i' else GRN if k[0]=='w' else '#fff' for k in A})

mk={n:R.mouths(n,r) for n,r in (('ma1z','flat'),('xa1z','soft'),('ma2z','none'),('ma3z','flat'),('ia1z','none'),('xa8z','flat'),('ia2z','none'),('wa1z','soft'),('xb1z','flat'),('xb2z','small'),('xb4z','open'),('wa2z','smile'))}
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
# cuts
yes=A['xa1z']-.06; two=A['ma2z']-.06; cmp_=A['ma3z']-.12; rec=A['xa2a']-.1; wrote=A['xa3a']-.05; back_=A['xa2b']-.05; turn3=at('xa2b','three')-.05; quit_=A['xa4z']-.2; binn=at('xa4z','quit')-.12
crb=A['xa5b']-.1; b1=A['xa6z']-.1; land1=at('xa6z','bird')-.25; land2=at('xa6z','birds')-.25; eight=at('xa6z','eight')-.1; dol=at('xa6z','four')-.15
mia1=A['ia1z']-.25; mia2=at('ia1z','do')-.08; mx1=A['xa7z']-.06; arm1=at('xa7z','right')-.1; nope=A['xa8z']-.2; mia3=A['ia2z']-.15; alone=A['xa9z']-.1; pas=A['wa1z']-.70; wait=A['xb2z']-.12; nob=A['xb3z']-.08; hey=A['xb4z']-.1; stop_=E('xb4z')+.1; face=A['wa2z']-.5; up=at('wa2z','bird')-.15; who=A['xb5z']-.1; fin=E('xb5z')-.45
def hook(t):
    """the one thing a stranger has to know, on screen from the first frame"""
    L=lambda y,s,z,col:f'<text x="540" y="{y}" text-anchor="middle" font-family="PX" font-size="{z}" fill="{col}">{s}</text>'
    return f'<g><rect x="90" y="96" width="900" height="236" rx="40" fill="#14122A" stroke="#FF4A4A" stroke-width="8"/>{L(196,"MY MOM FORGETS ME",76,"#fff")}{L(290,"EVERY NIGHT AT 3:03",76,"#FF6A5E")}</g>'
def mom(t,x=800,s=200,**k): return mom_(x,s,**k)
def chip(s,k): return f'<g transform="translate(540 210) scale({k})"><rect x="-250" y="-76" width="500" height="146" rx="34" fill="#14122A" stroke="#FFD766" stroke-width="7"/><text y="34" text-anchor="middle" font-family="PX" font-size="96" fill="#FFD766">{s}</text></g>' if k>0 else ''
def birds(t,n1=1,n2=1,look=0):
    """where the birds sit once they have decided he is furniture"""
    o=''
    for on,a,x,y,k,fl,c,c2 in ((n1,land1,352,572,.95,1,'#5C9BD1','#F2A65E'),(n2,land2,118,1214,.86,-1,'#D97A6C','#F6D9A8')):
        if not on or t<a: continue
        u=s5((t-a)/.4); hop=0 if u<1 else 16*max(0,math.sin((t-a)*2.2))**12
        o+=bird(x+fl*-520*(1-u),y-420*(1-u),k,fl,hop,look,wing=(.5+.5*math.sin(t*42))*(u<1),c=c,c2=c2)
    return o
def bills(t):
    o=''
    for i,(x,y,rt) in enumerate(((-60,1886,7),(790,1882,-8),(-170,1846,-14),(850,1840,12))):
        a=dol+.13*i
        if t>=a: u=min(1,(t-a)/.45); o+=bill(x+70*math.sin(u*6)*(1-u),y-900*(1-s5(u)),rt+50*(1-u))
    return o
def scene(t,m,back='',front='',c=None,z=(352,1150,.95),top='',**kw): return svg(morning()+back+curb()+m+front,top=top,cam=zoom(*z),**(c or {}))
def frame(t):
    c=R.cap(t); mx=lambda x=300,s=130,**k:max__(x,s,**k)
    hk=hook(t) if t<cmp_ else ''
    if t<yes:                                                                        # Mom, already mid-question
        q=.55+.45*s5(t/.14); lk=at('ma1z','have')-.05
        mo=mom_(800,170,wm=say(t,mk['ma1z'],'flat','none'),wt=key(t,.6,(lk,.05,.2)),wl=key(t,.9,(lk-.03,0,.1)),wv=key(t,.5,(lk-.03,0,.1)),wr=key(t,-4,(lk,3,.25)),wo=key(t,.95,(lk,1.12,.12)),wb=key(t,-4,(lk,-9,.15)),wq=6)
        nt=limb([(820,2100),(700,1700),(540,1500)],MB,100)+g(sonnote(0,0,0,.78),f'translate({330-60*(1-q):.0f} {1130+260*(1-q):.0f}) rotate({-5+5*(1-q):.1f})')+fist(560,1440+0*q,-50,MS,HAND['mom']*1.05)
        return svg(kit()+mo+nt+ktable(1800),top=hk,cam=zoom(540,1080,1.10+.16*s5((t-lk)/.18)+.03*t,540,960),**c)
    if t<two:                                                                        # he thinks this is it
        m=mx(540,130,mt=.5,ml=.8,mv=0,mm=say(t,mk['xa1z'],'soft','smile'),mo=1.05,mb=-9,mq=5,mr=4)
        return svg(kit()+m,top=hk,cam=zoom(540,960,1.45+.10*s5((t-yes)/.8),540,900),**c)
    if t<cmp_:                                                                       # it is not
        mo=mom_(600,170,wm=say(t,mk['ma2z'],'none','none'),wt=.6,wl=.7,wv=-.1,wr=key(t,0,(two+.1,7,.3)),wo=1.0,wb=-7,wq=10)
        return svg(kit()+mo,top=hk,cam=zoom(530,1010,1.42+.1*s5((t-two)/1.3),540,920),**c)
    if t<rec:                                                                        # nothing like you
        lk=at('ma3z','looks')-.08; sw=int((t-cmp_)/.26)%2 if t<lk else 0
        mo=mom_(870,200,wm=say(t,mk['ma3z'],'small','flat'),wt=.7,wl=(.3 if sw else .95) if t<lk else .9,wv=.0,wr=key(t,-4,(lk,4,.25)),wo=.72 if t<lk else blink(t,[lk])*.95,wb=-6,wq=-3)
        m=mx(230,130,mt=.4,ml=.9,mv=.1,mm='flat',mo=blink(t,[lk+.8])*.86,mb=2,mq=8,mr=key(t,3,(cmp_+.1,-2,.3)))
        nt=limb([(1010,1760),(820,1560),(640,1390)],MB,100)+g(sonnote(0,0,0,.46),f'translate(560 {1130+500*(1-s5((t-cmp_)/.16)):.0f}) rotate(-3)')+fist(600,1330+500*(1-s5((t-cmp_)/.16)),-40,MS,HAND['mom'])
        return svg(kit()+mo+m+nt+ktable(1600),cam=zoom(520,960,1.08+.10*s5((t-lk)/.2),540,820),**c)
    if wrote<=t<back_:                                                               # last night she wrote it down
        w_=min(1,(t-wrote)/1.45); hx=160+260*w_+8*math.sin(t*30); hy=1345-10*w_+14*math.sin(t*23)
        return svg(wood('#6B4A3C','#573B31')+sonnote(540,800,-2,1.3,w_)+limb([(1100,2400),(900,1900),(hx+215,hy-20)],MB,120)+marker(hx+92,hy-117,128,.95).replace('#D93B36','#2B4C8C')+fist(hx+150,hy-110,-50,MS,1.25)+night(.12),cam=zoom(540,900,1.03+.06*w_,540,900),**c)
    if t<quit_:                                                                      # last night, 3:03
        of=t-turn3; gone=of>=0; dk=0 if not gone else .9 if of<.14 else .25*(1-s5((of-.14)/.5)); u=1-s5((of-.35)/.4) if gone else 1
        mo=mom(t,800-130*u,200,wm='soft' if not gone else 'flat',wt=.7,wl=.9,wv=key(t,.2,(turn3+.4,0,.1)),wr=2+9*u,wo=-1 if not gone else 1.05,wb=-5,wq=9 if not gone else -2)
        m=mx(300+90*u,130,mt=.6,ml=.8,mv=.1,mm='soft' if of<.5 else 'flat',mo=-1 if of<.3 else .9*blink(t,[turn3+.9]),mb=-2,mq=9,mr=5+8*u)
        ar=limb([(930-50*u,1390),(900-60*u,1530),(860-400*u,1500-50*u+260*(1-u))],MB,104,1)+fist(850-440*u,1494-58*u+260*(1-u),-78,MS,HAND['mom']) if u>.02 else ''
        k=pop(t,rec+.1) if t<wrote else 1; return svg(nightkit()+mo+m+ar+ktable(1560)+night(dk),top=clk7('3:03' if gone else '3:02','#FF4A4A' if gone else '#FFB65C',k),cam=zoom(505,960,1.2+.05*s5((t-rec)/4),540,840),**c)
    if t<binn:                                                                       # so today
        q=s5((t-binn+.35)/.25); m=mx(540,130,mt=-.3,ml=0,mv=key(t,0,(quit_+.7,.9,.15)),mm='flat',mo=blink(t,[quit_+.7])*.78,mb=2,mq=5,mr=3,front=g(sticker(),f'translate({40*q:.0f} {-20*q:.0f}) rotate({-7*q:.1f} 420 1200)'))
        hd=limb([(735,2400),(750,1660+330*(1-q)),(708,1440+330*(1-q))],MC,104)+fist(706,1370+330*(1-q),-60,MSK,HAND['max']) if q>0 else ''
        return svg(hall()+m+hd,cam=zoom(560,1040,1.25,540,840),**c)
    if t<crb:                                                                        # I quit
        u=min(1,(t-binn)/.34); y=250+900*u*u; bk=morning()+curb()
        st_=g(sticker(),f'translate(540 {y:.0f}) rotate({-20+130*u:.0f}) scale(1.6) translate(-420 -1200)') if u<1 else ''
        return svg(g(bk,'translate(0 -200)')+st_+bin_(540,1030+(10*math.sin((t-binn-.34)*40)*math.exp(-(t-binn-.34)*9) if u>=1 else 0),1.5),**c)
    if t<b1:                                                                         # the curb
        u=s5((t-crb)/.3); lk=at('xa5b','anybody')-.1; m=seated(mt=key(t,-.4,(lk,.8,.3),(lk+.8,-.8,.35)),ml=key(t,0,(lk-.03,.95,.1),(lk+.77,-.95,.1)),mv=key(t,.4,(lk,0,.1)),mm='flat',mo=blink(t,[lk-.02,lk+.78])*.88,mb=1,mq=5,mr=2,dy=-240*(1-u)+(18*math.sin(min(1,(t-crb-.3)/.2)*math.pi) if u>=1 else 0))
        return scene(t,m,c=c,z=(352,1180,.70+.06*s5((t-crb)/5)))
    if t<mia1:                                                                       # furniture
        m=seated(mt=-.4,ml=0,mv=key(t,.2,(land1+.35,-.95,.1),(eight+.2,.2,.12),(land2+.35,.7,.1)),mm='flat',mo=blink(t,[eight])*.86,mb=key(t,0,(land1+.35,-6,.15),(eight,1,.2)),mq=4,mr=0,dy=7*math.exp(-abs(t-land1-.4)*14)*(t>land1+.38))
        k=pop(t,b1+.1); s_='7:00 AM' if t<eight else '8:00 AM'; return scene(t,m,front=birds(t)+bills(t),c=c,z=(352,1035,.85),top=chip(s_,k if t<eight else pop(t,eight)))
    if t<mia2:                                                                       # she stops
        lk=mia1+.45; mi=mia_(930,-1180,1,mouth=say(t,mk['ia1z'],'none','none'),turn=.7,lx=.9,ly=.85,rot=key(t,2,(A['ia1z']+.8,7,.4)),o=blink(t,[A['ia1z']+.7]),by=-4,bq=5)
        m=seated(mt=key(t,-.4,(lk,.75,.35)),ml=key(t,0,(lk-.03,.9,.1)),mv=key(t,.7,(lk-.03,-.9,.1)),mm='flat',mo=key(t,.85,(lk,1.08,.15)),mb=key(t,1,(lk,-9,.2)),mq=5,mr=key(t,0,(lk,5,.4)))
        return svg(morning()+mi+curb()+m+birds(t)+bills(t),cam=zoom(560,790,.72,540,850),**c)
    if t<mx1:                                                                        # do you know anybody named Max?
        up_=s5((t-at('ia1z','anybody')+.1)/.4); mi=mia_(560,60,mouth=say(t,mk['ia1z'],'none','none'),turn=.35,lx=.4,ly=key(t,.6,(at('ia1z','max')+.4,.75,.2)),o=1.02,by=-5,bq=7,rot=key(t,4,(at('ia1z','named'),-3,.4)))
        return svg(g(morning(),'translate(-200 -60)')+mi+limb([(424,1424),(350,1650)],'#455F92',122,1)+mia_arm(.68,350,1650,84-122*up_),cam=zoom(560,1180,1.34,540,880),**c)
    if t<nope:                                                                       # it was right there
        if t>=arm1: return svg(f'<rect x="-500" y="-400" width="2100" height="2800" fill="{JK}"/>'+''.join(f'<path d="M{x} -400V2400" stroke="#3F5E8A" stroke-width="10"/>' for x in (60,1010))+armtop(500,820,-8,1.5),cam=zoom(540,820,1+.10*s5((t-arm1)/1.8),540,820),**c)
        m=seated(mt=.6,ml=.7,mv=-.8,mm='small',mo=1.06*blink(t,[mx1+.7]),mb=-8,mq=9,mr=5); return scene(t,m,front=birds(t),c=c,z=(360,860,1.35+.08*s5((t-mx1)/2)))
    if t<mia3:                                                                       # nope
        lk=A['xa8z']-.1; m=seated(mt=key(t,.6,(lk,-.4,.35)),ml=key(t,.7,(lk-.03,0,.1)),mv=key(t,-.8,(lk-.03,.9,.1)),mm=say(t,mk['xa8z'],'small','frown'),mo=blink(t,[lk-.02])*.82,mb=key(t,-6,(lk,2,.2)),mq=10,mr=key(t,5,(lk,-4,.4)))
        return scene(t,m,front=birds(t),c=c,z=(352,860,1.42))
    if t<alone:                                                                      # tell him I'm looking
        il=at('ia2z','tell')-.05; mi=mia_(560,60,mouth=say(t,mk['ia2z'],'none','soft'),turn=.35,lx=key(t,.4,(il+.7,.9,.1)),ly=key(t,.9,(il,.6,.15)),o=blink(t,[il-.02,il+.7])*.95,by=-2,bq=8,rot=key(t,-3,(il,5,.4)))
        return svg(g(morning(),'translate(-200 -60)')+mi+limb([(424,1424),(350,1650)],'#455F92',122,1)+mia_arm(.68,350,1650,-38+122*s5((t-mia3-.5)/.5)),cam=zoom(560,1160,1.38+.06*s5((t-mia3)/4),540,880),**c)
    if t<pas:                                                                        # one more in me
        ju=at('xa9z','i')-.08; k=pop(t,ju+.1); m=seated(mt=-.4,ml=0,mv=.8,mm='flat',mo=blink(t,[alone+.9,alone+3.1])*.72,mb=3,mq=9,mr=-3)
        return scene(t,m,front=birds(t)+bills(t),c=c,z=(352,870,1.42+.10*s5((t-alone)/2.4)) if t<ju else (352,1060,.80-.06*s5((t-ju)/2)),top=card(15,5,k=k) if k else '')
    if t<wait:                                                                       # morning, Max
        x=352+1050*((t-pas)/1.75-.62)*1.35; gone=E('xb1z')
        m=seated(mt=-.35,ml=.1,mv=.9,mm=say(t,mk['xb1z'],'flat','flat') if t>=A['xb1z']-.05 else 'flat',mo=.70 if t<gone+.35 else key(t,.7,(gone+.35,1.12,.15)),mb=key(t,2,(gone+.35,-6,.15)),mq=6,mr=-3)
        return svg(morning()+(passing(x,t) if x<1500 else '')+curb()+m+birds(t)+bills(t),cam=zoom(352,1000,1.02,540,830),**c)
    if t<nob:                                                                        # wait
        m=seated(mt=-.3,ml=0,mv=0,mm=say(t,mk['xb2z'],'flat','small'),mo=1.14,pr=.6,mb=-14,mq=4,mr=1); return scene(t,m,front=birds(t),c=c,z=(352,800,1.5+.45*s5((t-wait)/.2)))
    if t<hey:                                                                        # nobody knows my name
        n2=at('xb3z','nobody',1)-.05; m=seated(mt=key(t,-.3,(n2,.75,.25)),ml=key(t,0,(n2-.03,.95,.1)),mv=0,mm='small',mo=1.08*blink(t,[nob+1.2]),mb=-10,mq=6,mr=key(t,0,(n2,4,.3)))
        return scene(t,m,front=birds(t),c=c,z=(352,800,1.95-.25*s5((t-n2)/.3)+.10*s5((t-nob)/2)))
    if t<face:                                                                       # hey!
        st=t>=stop_; wk=0 if st else 12*abs(math.sin(t*7.4)); dy=0 if st else 1; q=s5((t-hey)/.18)
        m=max__(300,40+500*(1-q),mt=.7,ml=.9,mv=0,mm='ah' if t<at('xb4z','hey')+.42 else say(t,mk['xb4z'],'open','small'),mo=1.1,mb=-10,mq=5 if t>E('xb4z') else -2,mr=key(t,6,(E('xb4z'),2,.3)))
        pm=limb([(120,1900),(40,1560),(150,1300)],MC,104)+palm(170,1230,14,MSK,1.05) if t>hey+.1 else ''
        b_=bird(300,609,.95,1,40*max(0,math.sin((t-hey)*9))*(t<hey+.7),1,wing=.8*(t<hey+.7))
        return svg(g(morning(),'translate(0 -80)')+m+(b_ if q>.9 else '')+(pm if 0 else '')+ghost(860,1010-wk,tilt=key(t,0,(stop_+.15,-7,.3)),k=1.25),cam=zoom(560,960,1.0+.05*s5((t-hey)/2),540,860),**c)
    if t<up or up+1.0<=t<who:                                                        # so that's what he looks like
        col=s5((t-face-.25)/.6); wv=s5((t-E('wa2z')-.0)/.3) if t>=up+1.0 else 0
        sm_=sam_(540,-20,col=col,wave=wv,book=0,mouth=say(t,mk['wa2z'],'soft','smile'),turn=key(t,-.9,(face+.15,.45,.35)),lx=key(t,-.9,(face+.1,.5,.12),(up+.9,.5,.1)),ly=key(t,0,(A['wa2z']+.3,-.5,.15),(up+.9,0,.1)),o=blink(t,[face+.2,up+1.2]),by=-6,bq=-2,rot=key(t,-6,(face+.15,3,.4),(up+1.0,-4,.3)))
        return svg(g(morning(),'translate(-260 -80)')+g(curb(),'translate(0 -80)')+sm_,cam=zoom(540,960,1.16+.06*s5((t-face)/2),540,840),**c)
    if t<who:                                                                        # there is a bird on his head
        m=max__(540,150,mt=0,ml=0,mv=-1.0,mm='flat',mo=1.05,mb=-9,mq=3,mr=0); return svg(g(morning(),'translate(-100 0)')+m+bird(540,718,1.0,1,0,1),cam=zoom(540,840,1.3,540,840),**c)
    yh=at('xb5z','and')-.1                                                            # who is he?
    if t<yh:
        return svg(g(morning(),'translate(-260 -80)')+sam_(540,-20,wave=1,book=0,mouth='smile',turn=.45,lx=.5,ly=0,o=blink(t,[who+.8]),by=-5,bq=-2,rot=-4),cam=zoom(520,930,1.22+.2*s5((t-who)/1.6),540,840),**c)
    if t<fin:
        m=max__(540,130,mt=-.4,ml=0,mv=.0,mm='flat',mo=blink(t,[yh+.9])*1.02,mb=-7,mq=7,mr=2); return svg(g(morning(),'translate(-100 0)')+m+bird(540,698,1.0,1,0,1),cam=zoom(540,880,1.15+.15*s5((t-yh)/2),540,840),**c)
    u=s5((t-fin)/1.7); bx=sam_(540,-20,book=1,mouth='soft',turn=.45,lx=.5,ly=.2,by=-3,bq=0,rot=-2)   # the same label
    return svg(g(morning(),'translate(-260 -80)')+g(curb(),'translate(0 -80)')+bx,cam=zoom(540+82*u,1000+345*u,1.12+1.0*u,540,860),**c)
def sound():
    m=Mix(T); w=lambda d,f,a,g_,at_=.5,rl=1.:(lambda u:m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/at_)*np.minimum(1,np.maximum(0,d-u)/rl),a,g_))(m.U(d))
    for n,a in A.items(): m.voice(n,max(0,a),.105 if n=='xb4z' else .095)
    def chirp(a,g_=.03,n=2):
        for i in range(n): u=m.U(.09); m.put(np.sin(2*np.pi*(3000*u+9000*u*u*(1 if i%2 else -1)))*np.sin(np.pi*u/.09),a+.13*i,g_)
    m.whoosh(0,.2,.05,2600); m.thud(.06,.12); m.whoosh(at('ma1z','have')-.08,.2,.05,2600); m.ding(yes,.035); m.thud(two,.16); m.whoosh(cmp_-.02,.2,.05,3000); m.tick(rec+.1,1,.06); m.scratch(wrote+.05,back_-.1,.022); m.boom(turn3,.32)
    m.scratch(binn-.3,binn-.05,.03); m.whoosh(binn,.3,.05,2200); m.thud(binn+.34,.24); m.thud(crb+.28,.2)
    chirp(land1,.03,2); chirp(land1+.45,.03,3); m.whoosh(land1,.35,.04,3400); chirp(land2,.03,2); m.whoosh(land2,.35,.04,3400); m.tick(b1+.1,1,.07); m.tick(eight,1,.07)
    for i in range(4): m.tick(dol+.13*i+.42,1,.05); m.whoosh(dol+.13*i,.3,.015,3600)
    m.ding(mia1+.05,.03); m.whoosh(at('ia1z','anybody')-.1,.3,.04,2600); m.boom(arm1,.10); m.ding(at('xa9z','just')-.05,.03)
    for k in range(9):                                                               # footsteps: they come, they pass, they stop
        a=pas-.55+k*math.pi/7.4; m.thud(a,.05+.07*math.exp(-((a-A['wa1z']-.2)/.6)**2))
    m.boom(wait,.30); chirp(wait+.12,.03,3); d=hey-nob
    for f,g_ in ((98,.03),(146.8,.016)): w(d,f,nob,g_,.8,.1)
    m.whoosh(hey-.05,.22,.06,2400); chirp(hey+.15,.03,3)
    for k in range(3): m.thud(hey+.2+k*math.pi/7.4,.07)
    m.whoosh(face,.45,.05,2200); 
    for i,f in enumerate((523,659,784)): u=m.U(.5); m.put(np.sin(2*np.pi*f*u)*np.exp(-u*6),face+.3+.09*i,.02)
    chirp(up+.2,.04,2); m.whoosh(up+1.0,.2,.03,2800); d=T-fin
    for f,g_ in ((98,.03),(146.8,.018),(207.6,.012)): w(d,f,fin,g_,.4,.3)
    m.boom(fin+.05,.30); return m.out
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills': json.dump([frame(float(x)) for x in sys.argv[2].split(',')],open('/tmp/q.json','w'))
    else:
        N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': w=int(sys.argv[2]); n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            print({k:round(globals()[k],2) for k in 'yes two cmp_ rec wrote back_ turn3 quit_ binn crb b1 land1 eight land2 dol mia1 mia2 mx1 arm1 nope mia3 alone pas wait nob hey stop_ face up who fin'.split()}); print([(round(a,2),s) for a,b,s,c in C])
