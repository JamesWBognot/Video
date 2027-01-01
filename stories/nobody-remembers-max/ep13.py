"""Episode 13: a food fight. What Sam is really angry about."""
from props13 import *; from show import *; import sys
R=Track('km1z km2z km3z ks1z km4z fi1z km5z ks2z ks3z km6z ks4z km7z km8z ks5z km9z ks6z ks7z km10z ks8z km11z'.split()); R.W0['km7z']=[w for w in R.W0['km7z'] if w[0].strip('.')]; A=R.A; E=R.end; at=R.at
def after(n,p,k): R.put(n,E(p)+k)
R.put('km1z',.75)
for n,p,k in (('km2z','km1z',.6),('km3z','km2z',.6),('ks1z','km3z',.45),('km4z','ks1z',.9),('fi1z','km4z',.75),('km5z','fi1z',.45)): after(n,p,k)
R.put('ks2z',A['km5z']+.02)
for n,p,k in (('ks3z','km5z',1.1),('km6z','ks3z',.3),('ks4z','km6z',.55),('km7z','ks4z',.8),('km8z','km7z',1.5),('ks5z','km8z',.75),('km9z','ks5z',.9),('ks6z','km9z',.9),('ks7z','ks6z',1.2),('km10z','ks7z',2.0),('ks8z','km10z',.9),('km11z','ks8z',1.1)): after(n,p,k)
T=E('km11z')+3.4
GRN,PNK='#9BE8C0','#FFB3C7'; R.captions({k:GRN if k[:2]=='ks' else PNK if k[:2]=='fi' else '#fff' for k in A}); R.C=[x for x in R.C if not(x[2].startswith('Not now') and x[3]==GRN)]
for x in R.C:
    if x[2].startswith('Not now'): x[3]='#FFD766'
mk={n:R.mouths(n,r) for n,r in [('fi1z','smile')]+[(k,'flat') for k in A if k!='fi1z']}
def zoom(x,y,z,sx=540,sy=860): return (x-sx/z,y-sy/z,z)
HIT=.28; sam1=A['km1z']-.1; slide=at('km1z','he')-.1; des=at('km1z','i')-.12; days=A['km2z']-.25; miar=at('km2z','mia')-.12; samr=at('km2z','and')-.1; you=A['km3z']-.25; best=at('km3z','you',2)-.1; hers=A['ks1z']-.12; what=A['km4z']-.5; up=A['fi1z']-.55; now=A['km5z']-.08; keep=A['ks3z']-.2; we=A['km6z']-.15; count=A['ks4z']-.3
band=E('ks4z')+.25; two=at('km7z','two')-.1; three=at('km7z','three')-.12; note=A['km8z']-.25; wrote=at('km8z','you')-.1; tho=A['ks5z']-.45; town=A['km9z']-.3; sec=A['ks6z']-.5; first=A['ks7z']-.5; stun=E('ks7z')+.7; cold=A['ks8z']-.4; we2=A['km11z']-.35; tree=E('km11z')+.35
JAM=('#C93A56','#EE7F92'); MUS=('#E9B22E','#FFE08A'); KET=('#D9473F','#F29A8E')
THR=[at('km3z','cookie')-.05,at('km3z','jokes')-.05,at('km3z','friend')-.02]        # when each thing is thrown
def mstain(x,y,t): return splat(x-112,y-92,.60,*JAM,drip=s5((t-HIT)/5),rot=-18)+splat(x+150,y+450,.62,*MUS,drip=s5((t-HIT)/6),rot=12)
def sstain(x,y,t):
    o=''
    if t>THR[0]+.2: o+=splat(x-130,y+430,.66,'#B98345','#E0B57A',drip=s5((t-THR[0])/5),rot=-9)
    if t>THR[1]+.2: o+=splat(x+70,y-150,.60,*MUS,drip=s5((t-THR[1])/5),rot=12)
    if t>THR[2]+.2: o+=splat(x+96,y+520,.66,*KET,drip=s5((t-THR[2])/5),rot=16)
    return o
def MX(t,x=540,sh=150,**k): return max__(x,sh,**{**dict(mt=-.5,ml=-.85,mm='flat',mo=.9,mb=-4,mq=6,mr=0),**k})+mstain(x,828+sh-120,t)
def SM(t,x=540,sh=-20,st=1,**k): return sam_(x,sh,book=0,**{**dict(mouth='flat',turn=.5,lx=.85,ly=0,o=.85,by=4,rot=0),**k})+(sstain(x,852+sh,t) if st else '')
def frame(t):
    c=R.cap(t)
    if t<sam1 or slide<=t<des:                                                       # lunch
        h=t>=HIT; sh_=30*math.exp(-(t-HIT)*7)*math.sin((t-HIT)*55) if h else 0; u=max(0,t-slide)
        m=max__(540,150,mt=-.25,ml=-.3 if not h else 0,mm='smile' if not h else 'flat',mo=1.0 if not h else .1 if t<slide+.9 else .75,mb=-4 if not h else 4,mq=0,mr=0 if not h else key(t,9,(HIT+.3,0,.3)))
        o=mstain(540,858,t) if h else ''
        if not h: o=sandwich(1180-640*(t/HIT),760+40*math.sin(t*12),.62,0,0)
        else: dy=0 if u<.35 else 1500*(u-.35)**2+60*(u-.35); o+=splat(540,890,1.5,*JAM,drip=s5((t-HIT)/1.5)) if dy<260 else ''; o+=slice13(530,880+dy,12+30*min(1,dy/600),1.18) if dy<1500 else ''
        bits=''.join(bit(540+math.cos(i*.9)*900*(t-HIT),820+math.sin(i*.9)*700*(t-HIT)+1100*(t-HIT)**2,i*50,.9,('#7DB84F','#FFC94A')[i%2]) for i in range(7)) if h and t<HIT+.8 else ''
        return svg(caf()+m+o+bits+lunch(),cam=zoom(540+sh_,920,1.18+.10*(h)),**c)
    if t<slide:                                                                      # the thrower
        al,hx,hy=reach('sam',540,-20,-1,250,1120,GRD); return svg(caf()+SM(t,st=0,mouth='flat',o=.66,by=9,bq=-8)+al+palm(hx,hy-60,-30,SKS,.95,-1)+lunch(),cam=zoom(540,920,1.16+.06*(t-sam1)),**c)
    if t<days: return svg(caf()+MX(t,mt=key(t,-.1,(at('km1z','i',1)-.1,-.4,.2)),ml=key(t,0,(at('km1z','i',1)-.12,-.85,.1)),mm=say(t,mk['km1z'],'flat','flat'),mo=.8,mb=2)+lunch(),cam=zoom(540,920,1.3+.03*(t-des)),**c)
    if t<you:                                                                        # nine days
        top=card(9,26,k=pop(t,days+.05))
        if t<miar: return svg(caf()+MX(t,mt=0,ml=0,mm=say(t,mk['km2z'],'flat','flat'),mo=.82)+lunch(),top=top,cam=zoom(540,920,1.16+.03*(t-days)),**c)
        if t<samr: return svg(caf()+mia_(540,60,mouth='smile',turn=.1,lx=.1,ly=.9,o=.8,by=-4,rot=2)+lunch(1500)+sandwich(540,1420,.66),top=top,cam=zoom(540,1040,1.14+.04*(t-miar)),**c)
        return svg(caf()+SM(t,st=0,o=blink(t,[samr+.7])*.62,by=9,bq=-8,turn=.2,lx=.35)+lunch(),top=top,cam=zoom(540,890,1.25+.10*(t-samr)),**c)
    if t<hers:                                                                       # cookie, jokes, best friend
        i=sum(t>=x-.12 for x in THR); tw=max([0]+[math.exp(-max(0,t-x)*6) for x in THR if t>=x-.05]); hit=max([0]+[math.exp(-(t-x-.2)*7) for x in THR if t>=x+.2])
        m=MX(t,300,170,mt=-.7,ml=-.9,mm=say(t,mk['km3z'],'open','open'),mo=.85,mb=10,mq=-8,mr=-4-4*tw); al,hx,hy=reach('max',300,170,1,560+70*tw,1230-210*tw,MC); arm_=al+fist(hx,hy,-30-40*tw,MSK,.98)
        s=SM(t,800,-20,mouth='flat' if hit<.3 else 'ee',o=.9 if hit<.4 else .1,by=6,bq=-4,rot=8*hit); f=''
        for j,x in enumerate(THR):
            u=(t-x)/.2
            if 0<=u<1: px,py=620+([50,240,260][j])*u,1000+([290,-300,360][j])*u-130*math.sin(math.pi*u); f=[halfcookie(px,py,u*300,.72),pudding(px,py,u*260,.9),tomato(px,py)][j]
        return svg(caf()+s+m+arm_+f+lunch(1640),cam=zoom(550+14*hit*math.sin(t*60),970,1.0+.02*(t-you)+.05*(t>=best)),**c)
    if t<what: return svg(caf()+SM(t,mouth=say(t,mk['ks1z'],'open','flat'),o=1.0,by=6,bq=4,rot=key(t,-3,(E('ks1z'),0,.3)))+lunch(1700),cam=zoom(540,880,1.42+.07*(t-hers)),**c)
    if t<up: return svg(caf()+MX(t,mm=say(t,mk['km4z'],'small','small'),mo=blink(t,[what+.25])*1.1,mb=-11,mq=10)+lunch(1700),cam=zoom(540,900,1.38+.04*(t-what)),**c)
    if t<keep:                                                                       # and between them
        r_=s5((t-up)/.3)-s5((t-E('km5z')-.25)/.7); tt=A['fi1z']+.7; mi=g(mia_(540,60,mouth=say(t,mk['fi1z'],'smile','smile') if t<now else 'small',turn=key(t,.5,(tt,-.5,.25)),lx=key(t,.75,(tt-.04,-.8,.1),(now+.3,0,.1)),o=1.0 if t<now else 1.25,by=-8 if t<now else -15,rot=2),f'translate(0 {780*(1-r_):.0f})')
        n_=t>=now; q=dict(mt=-.35,ml=key(t,-.9,(up+.2,-.7,.1)),mv=.1); m=MX(t,110,170,mm=say(t,mk['km5z'],'flat','flat') if n_ else 'flat',mo=.7 if n_ else .95,mb=10 if n_ else -4,mq=-8 if n_ else 3,**q); s=SM(t,970,-20,turn=.45,lx=.7,mouth=say(t,mk['ks2z'],'flat','flat') if n_ else 'flat',o=.66 if n_ else .9,by=10 if n_ else 2,bq=-8 if n_ else 0)
        return svg(caf()+mi+m+s+lunch(1640),cam=zoom(540,966,.90),**c)
    if t<we: return svg(caf(.08)+SM(t,mouth=say(t,mk['ks3z'],'flat','flat'),o=.78,by=8,bq=-3)+lunch(1700),cam=zoom(540,880,1.36+.05*(t-keep)),**c)
    if t<count: return svg(caf(.08)+MX(t,mm=say(t,mk['km6z'],'flat','flat'),mo=blink(t,[at('km6z','we',1)-.1])*.76,mb=3,mq=-3)+lunch(1700),cam=zoom(540,900,1.32+.04*(t-we)),**c)
    if t<band: return svg(caf(.18)+SM(t,mouth=say(t,mk['ks4z'],'flat','flat'),o=.72,by=6,bq=3,turn=.35,lx=.6)+lunch(1700),cam=zoom(540,870,1.5+.07*(t-count)),**c)
    if t<note:                                                                       # one, two
        u=s5((t-three)/.45); j=10*abs(math.sin(t*4.7)); cx,z=(540,.98) if t<A['km7z']-.12 else (330,1.22) if t<two else (720,1.22) if t<three else (530,1.06+.30*s5((t-three-.3)/1.3))
        return svg(den()+banddraw(u)+bandkid(u,b=-j)+kids(-j,'open' if int(t*4.7/math.pi)%2 else 'smile'),cam=zoom(cx,830 if t>=A['km7z']-.12 else 760,z),**c)
    if t<wrote: return svg(wood()+paper(540,860,3,1.08,99,back=1,song=(1,1,1),crease=1,stain=1),cam=zoom(540,850,1.0+.14*(t-note)),**c)
    if t<tho: return svg(caf(.28)+MX(t,mm=say(t,mk['km8z'],'small','small'),mo=1.12,mb=-12,mq=12)+lunch(1700),cam=zoom(540,890,1.42+.06*(t-wrote)),**c)
    if t<town:                                                                       # remember me
        ry=at('ks5z',"you'd")-.1; dn=at('ks5z','if')-.1; return svg(caf(.34)+SM(t,mouth=say(t,mk['ks5z'],'flat','flat'),turn=key(t,.35,(dn,.1,.3),(ry,.4,.3)),lx=key(t,.6,(dn,0,.12),(ry,.8,.12)),ly=key(t,0,(dn,.85,.12),(ry,0,.12)),o=blink(t,[dn,ry])*.95,by=-11,bq=15)+(tear(438,896,s5((t-E('ks5z'))/.9),.9) if t>E('ks5z') else '')+lunch(1700),cam=zoom(540,870,1.46+.06*(t-tho)),**c)
    if t<sec: 
        nf=at('km9z',"that's")-.1; return svg(caf(.30)+SM(t,800,-20,turn=.4,lx=.7,by=-9,bq=13,o=.9)+MX(t,300,170,mt=-.6,ml=key(t,-.9,(nf,-.1,.12)),mm=say(t,mk['km9z'],'flat','flat'),mo=blink(t,[nf])*.9,mb=-5,mq=7)+lunch(1640),cam=zoom(550,960,1.02+.03*(t-town)),**c)
    if t<first: return svg(caf(.46)+SM(t,mouth=say(t,mk['ks6z'],'flat','flat'),turn=.3,lx=.55,o=blink(t,[sec+.25])*.92,by=-10,bq=15)+lunch(1700),cam=zoom(540,870,1.5+.05*(t-sec)),**c)
    if t<stun: 
        q=s5((t-first)/.2); return svg(caf(.62)+SM(t,mouth=say(t,mk['ks7z'],'flat','flat'),turn=.1,lx=.12,o=1.05,by=-11,bq=16)+(tear(438,896,s5((t-E('ks7z')+.1)/1.5),.9) if t>E('ks7z')-.1 else '')+lunch(1800),cam=zoom(540,870,1.9+.07*(t-first)),**c)
    if t<cold: return svg(caf(.55)+MX(t,mt=key(t,-.35,(A['km10z']-.15,-.05,.35)),ml=key(t,-.8,(A['km10z']-.2,0,.12)),mv=key(t,0,(A['km10z']-.2,.6,.12)),mm=say(t,mk['km10z'],'small','small'),mo=blink(t,[stun+.3,A['km10z']-.18])*1.15,mb=-13,mq=14)+lunch(1700),cam=zoom(540,890,1.42+.06*(t-stun)),**c)
    if t<we2:                                                                        # he goes
        lv=E('ks8z')+.15; w=max(0,t-lv); s=SM(t,760+900*w*w,-20-10*abs(math.sin(w*11)),mouth=say(t,mk['ks8z'],'flat','flat'),turn=key(t,.35,(lv-.1,-.7,.25)),lx=key(t,.65,(lv-.12,-.9,.1)),o=.74,by=-3,bq=8)
        return svg(caf(.40)+s+MX(t,290,170,mt=-.65,ml=-.9,mm='small',mo=1.05,mb=-11,mq=12)+lunch(1640),cam=zoom(540,960,1.03),**c)
    if t<tree: return svg(caf(.40)+MX(t,mt=key(t,-.5,(A['km11z']+.5,-.05,.35)),ml=key(t,-.85,(A['km11z']+.45,0,.12)),mm=say(t,mk['km11z'],'flat','small'),mo=blink(t,[A['km11z']+.45])*1.05,mb=-11,mq=10)+lunch(1700),cam=zoom(540,900,1.34+.06*(t-we2)),**c)
    lt=tree+1.75; u=s5((t-tree)/2.8); return svg(treeout(1. if t>lt else 0),cam=zoom(540+30*u,1090-110*u,.84+.24*u),**c)
def sound():
    m=Mix(T)
    for n,a in A.items(): m.voice(n,a,.095 if n!='ks2z' else .075)
    def sq(a,g=.3): m.thud(a,g); u=m.U(.22); m.put(m.air(.22,900)*np.exp(-u*16),a,g*.55); m.blip(a+.05,g*.1)
    m.whoosh(.0,.3,.10,2400); sq(HIT,.55); m.boom(HIT,.3)
    sl=slide+.75; u=m.U(.3); m.put(np.sin(2*np.pi*(520*u-560*u*u))*np.sin(np.pi*u/.3),slide+.4,.022); sq(sl+.25,.2)
    for k in (sam1,des,miar,hers,what,keep,we,count,wrote,town,we2): m.whoosh(k-.05,.18,.03,2600)
    m.boom(days,.22); m.blip(days+.08,.06); m.boom(samr,.22)
    for x in THR: m.whoosh(x-.02,.22,.10,2400); sq(x+.2,.45)
    m.boom(hers,.30); m.tick(E('ks1z')+.35,0,.06); m.whoosh(up,.25,.06,2000); m.blip(up+.2,.05)
    u=m.U(.5); m.put(np.sin(2*np.pi*(600*u-420*u*u))*np.sin(np.pi*u/.5),E('km5z')+.3,.025)
    u=m.U(.5); m.put(m.air(.5,900)*np.sin(np.pi*u/.5),band-.1,.05); m.tick(at('km7z','one'),1,.07); m.tick(at('km7z','two'),1,.07); m.boom(three+.1,.40)
    d=note-band; x=np.fromfile(V+'uke.f32',np.float32).astype(float); x=x[:int(d*SR)]*(.035/np.sqrt((x[np.abs(x)>.02]**2).mean())); k=int(.5*SR); x=x.copy(); k=min(k,len(x)); x[-k:]*=np.linspace(1,0,k); m.put(x,band)
    m.scratch(note,note+.25,.05)
    for a,b,g_ in ((tho,town,.010),(sec,cold,.013)):
        d=b-a; u=m.U(d)
        for f,w in ((174.6,1.),(207.7,.7),(261.6,.6)): m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.5)*np.minimum(1,(d-u)/.5),a,g_*w)
    m.boom(at('ks7z','me')+.25,.42); lv=E('ks8z')+.15
    for i in range(4): m.thud(lv+.2+.27*i,.13*(1-.2*i))
    m.boom(tree,.30); u=m.U(3.); m.put(m.air(3.,500)*np.sin(np.pi*u/3.)**2,tree,.035); m.tick(tree+1.75,0,.14); m.boom(tree+1.78,.40); return m.out
K='HIT sam1 slide des days miar samr you best hers what up now keep we count band two three note wrote tho town sec first stun cold we2 tree'.split()
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills': json.dump([frame(float(x)) for x in sys.argv[2].split(',')],open('/tmp/q.json','w'))
    else:
        N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': w=int(sys.argv[2]); n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            print({k:round(globals()[k],2) for k in K}); z=[0]+[globals()[k] for k in K]+[T]
            print(','.join(f'{(a+(b-a)*.6):.2f}' for a,b in zip(z,z[1:])))
