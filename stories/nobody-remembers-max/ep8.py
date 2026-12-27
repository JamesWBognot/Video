"""Episode 8: there's a boy in my bathroom. Starts mid-trouble; Mom can see Max and cannot notice Sam. Ends on a page that already says MIA."""
from props8 import *; from show import *; import sys
R=Track('ea1z eb1z eb2z ec1z ea2z ea3z ea4z eb3z ec2z da1z eb4z ec3z eb5z'.split()); A=R.A; E=R.end; at=R.at
def after(n,p,k): R.put(n,E(p)+k)
R.put('ea1z',.05); after('eb1z','ea1z',.15); after('eb2z','eb1z',.12); after('ec1z','eb2z',.3); after('ea2z','ec1z',.5); after('ea3z','ea2z',3.6); after('ea4z','ea3z',1.0)
after('eb3z','ea4z',.75); after('ec2z','eb3z',.45); after('da1z','ec2z',1.55); after('eb4z','da1z',6.2); after('ec3z','eb4z',.7); after('eb5z','ec3z',.45); T=E('eb5z')+1.3
GOLD,GRN='#FFD766','#9BE8C0'; C=R.captions({k:GOLD if k[:2]=='ea' else GRN if k[:2] in('ec','da') else '#fff' for k in A})
mk={n:R.mouths(n,r) for n,r in (('ea1z','flat'),('ec1z','smile'),('ea2z','open'),('ea3z','soft'),('ea4z','none'),('eb3z','small'),('ec2z','soft'),('da1z','open'),('ec3z','smile'),('eb2z','flat'))}
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
ins=A['eb1z']-.08; forg=at('eb1z','forgot')-.06; two=at('eb2z',"there's")-.06; rel=A['ec1z']-.1; burst=A['ea2z']-.22; hands=E('ea2z')+.25; wave=hands+1.0; wet=wave+1.35; give=A['ea3z']-.35; gone=A['ea4z']-.75; how=A['eb3z']-.3; seven=A['ec2z']-.35; siren=E('ec2z')+.65; runs=E('da1z')+.12
grab=runs+1.3; lift=grab+.85; bald=lift+.75; off=bald+1.35; lone=A['eb4z']-.2; month=at('eb4z',"i'd")-.06; he=at('eb4z',"he'd")-.06; so=A['ec3z']-.35; told=A['eb5z']-.1; page=at('eb5z',"it's")-.08
def hook(k=1):
    L=lambda y,s,col:f'<text x="540" y="{y}" text-anchor="middle" font-family="PX" font-size="72" fill="{col}">{s}</text>'
    return f'<g><rect x="70" y="96" width="940" height="226" rx="40" fill="#14122A" stroke="#FF4A4A" stroke-width="8"/>{L(192,"MY MOM FORGETS ME","#fff")}{L(282,"EVERY NIGHT AT 3:03","#FF6A5E")}</g>'
def street(dx=0,dy=-60): return g(morning(),f'translate({dx} {dy})')
def light(t): u=(t-siren)*1.25; k=u%1; a=.20*math.sin(math.pi*min(1,k*2 if k<.5 else (k-.5)*2)); return f'<rect x="-500" y="-400" width="2100" height="2900" fill="{"#FF3B3B" if k<.5 else "#3B6BFF"}" opacity="{a:.2f}"/>'
def mombust(x,s,**k): return mom_(x,s,**k)
def frame(t):
    c=R.cap(t); B=lambda x,y,**k:bird(x,y,.95,**k)
    if t<ins:                                                                        # outside the door
        lk=at('ea1z',"there's")-.1; mo=mom_(600,170,wm=say(t,mk['ea1z'],'flat','flat'),wt=key(t,.1,(lk,.6,.2)),wl=key(t,-.2,(lk-.03,.95,.1)),wv=0,wr=key(t,3,(lk,-3,.25)),wo=1.06,wb=-10,wq=8)
        ph=limb([(850,2100),(900,1620),(792,1170)],MB,100)+cell(770,1040,14,1.0)+fist(790,1090,-14,MS,HAND['mom']); pl=limb([(380,2100),(310,1700),(300,1480)],MB,100)+plung(250,860,-6,1.)+fist(322,1440,10,MS,HAND['mom'])
        return svg(landing()+pl+mo+ph,top=hook(),cam=zoom(540,1000,1.02+.05*t,540,900),**c)
    if t<two:                                                                        # inside. that's my mom
        cl=t>=forg; m=max__(540,150,mt=key(t,.6,(ins+.75,0,.25)),ml=key(t,.9,(ins+.7,0,.1)),mv=0,mm=say(t,mk['eb2z'],'flat','flat') if t>=A['eb2z'] else 'flat',mo=blink(t,[ins+.7,A['eb2z']-.05])*.9,mb=2 if t<A['eb2z'] else -6,mq=6,mr=0)
        return svg(bathroom()+m+B(540,718),top=hook() if t<A['eb2z']-.05 else '',cam=zoom(540,920,1.12+.03*(t-ins),540,960) if not cl else zoom(540,900,1.38+.03*(t-forg),540,1000),**c)
    if t<rel:                                                                        # there's two of us
        a=two+.5; m=max__(330,170,mt=key(t,0,(a,-.7,.2)),ml=key(t,0,(a-.04,-.95,.1)),mm=say(t,mk['eb2z'],'flat','flat'),mo=1.0,mb=-6,mq=8,mr=0)
        return svg(bathroom()+brushing(760,t,-20,mouth='flat',turn=.35,lx=.4,o=.9)+m+B(330,738),cam=zoom(540,960,1.0+.03*(t-two),540,900),**c)
    if t<burst:                                                                      # she won't notice me
        dn=limb([(760,2300),(800,1700),(700,1420)],mix(HOG,'#5FA08C',1),104)+g(brush(0,0,0,'#8FA78C','#C4D3B8',.62,560,1,'S',1),'translate(640 1140) rotate(-12)')+fist(690,1400,-40,SKS,.98)
        s=sam_(520,-20,book=0,mouth=say(t,mk['ec1z'],'soft','smile'),turn=.4,lx=.5,ly=0,o=blink(t,[rel+1.2])*.88,by=key(t,-3,(at('ec1z','she'),-9,.15)),rot=key(t,-3,(at('ec1z','she'),4,.3)))
        return svg(bathroom()+s+dn,cam=zoom(540,960,1.16+.03*(t-rel),540,860),**c)
    if t<hands:                                                                      # don't move!
        u=s5((t-burst)/.16); mo=mom_(560,150,wm=say(t,mk['ea2z'],'small','ah'),wt=.3,wl=.4,wv=.1,wr=-3,wo=1.12,wb=-2,wq=-10)
        arm_=limb([(850,2100),(940,1760),(770,1660)],MB,108)+plung(420,1290,-42,1.15)+limb([(330,2100),(300,1880),(570,1530)],MB,108)+fist(606,1496,40,MS,1.0)+fist(740,1640,-50,MS,1.0)
        sh_=14*math.sin(t*60)*math.exp(-(t-burst)*7); return svg(doorway(u)+mo+arm_,cam=zoom(540+sh_,1000,.92+.26*u,540,900),**c)
    if t<wave:                                                                       # hands up. Sam doesn't bother
        q=s5((t-hands)/.12); m=max__(340,170,mt=-.2,ml=-.2,mm='ah' if t<hands+.5 else 'small',mo=1.14,mb=-13,mq=5,mr=0); pa=''.join(limb([(340+a*196,1350),(340+a*300,1590),(340+a*285,1330-60*q)],MC,100,1)+palm(340+a*285,1240-60*q,a*8,MSK,.95,a) for a in (-1,1))
        return svg(bathroom()+brushing(810,t,-20,mouth='flat',turn=.2,lx=.1,o=.8)+m+pa+B(340,738),cam=zoom(560,980,.92,540,900),**c)
    if t<gone:                                                                       # in front of her nose
        lk=0; mo=mom_(790,170,wm=say(t,mk['ea3z'],'flat','soft') if t>=A['ea3z']-.05 else 'flat',wt=.7,wl=.95,wv=0,wr=-3,wo=1.05 if t<give else .92,wb=-1 if t<give else -6,wq=-9 if t<give else 3)
        if t<wet:                                                                    # hello?
            w=18*math.sin((t-wave)*9); hd=limb([(420,2100),(560,1650),(600,1240)],mix(HOG,'#5FA08C',1),104)+palm(610,1130,w,SKS,1.0)
            s=sam_(250,-20,book=0,mouth='smile',turn=-.7,lx=-.9,ly=0,o=.95,by=-6,rot=3)
            return svg(doorway()+mo+plung(940,1240,-8,.9)+limb([(1000,2200),(1080,1900),(990,1640)],MB,104)+fist(980,1600,-20,MS,HAND['mom'])+s+hd,cam=zoom(520,980,1.05+.04*(t-wave),540,860),**c)
        q=s5((t-give)/.35); s=sam_(250,-20,book=0,mouth='soft',turn=-.7,lx=-.9,ly=key(t,.6,(give+.2,.7,.1)),o=blink(t,[wet+.6])*.95,by=-4,rot=2)
        dr=''.join(f'<path d="M{x} {1500+((t*420+o)%260):.0f}c-14 22 -14 34 0 36c14 -2 14 -14 0 -36z" fill="#8FD0EE" stroke="{INK}" stroke-width="4"/>' for x,o in ((452,0),(520,130))) if t<give+.2 else ''
        hs=limb([(330,2200),(330,1720),(430,1480)],mix(HOG,'#467A70',1),100)+limb([(420,2200),(470,1760),(540,1490)],mix(HOG,'#5FA08C',1),100)+palm(440,1440,-20,SKS,.9)+palm(546,1450,16,SKS,.9)
        tx=1240-700*q; tw=towel(tx-20,1380,4,.9)+limb([(1000,2100),(960,1720),(tx+90,1430)],MB,104)+fist(tx+30,1384,-60,MS,HAND['mom']) if t>=give else ''
        return svg(doorway()+mo+(plung(940,1240,-8,.9)+limb([(1000,2200),(1080,1900),(990,1640)],MB,104)+fist(980,1600,-20,MS,HAND['mom']) if t<give else '')+s+hs+dr+tw,cam=zoom(520,1010,1.05+.05*s5((t-give)/1.5),540,860),**c)
    if t<how:                                                                        # who did I just give that to?
        dn=gone+.35; mo=mom_(560,170,wm=say(t,mk['ea4z'],'none','none'),wt=key(t,.7,(dn,.1,.25),(at('ea4z','give'),.5,.25)),wl=key(t,.9,(dn-.03,.1,.1),(at('ea4z','give')-.03,.6,.1)),wv=key(t,0,(dn-.03,1.0,.1),(at('ea4z','give')-.03,.1,.1)),wr=key(t,-3,(dn,7,.3)),wo=blink(t,[dn,at('ea4z','give')]),wb=-9,wq=12)
        return svg(doorway()+mo+limb([(850,2100),(830,1700),(640,1470)],MB,104)+palm(600,1400,-24,MS,1.0),cam=zoom(560,1010,1.22+.06*(t-gone),540,860),**c)
    if t<seven:                                                                      # how long
        m=max__(300,170,mt=-.8,ml=-.95,mm=say(t,mk['eb3z'],'small','small'),mo=1.05,mb=-9,mq=11,mr=-2); s=sam_(770,-20,book=0,mouth='soft',turn=.2,lx=.1,ly=.7,o=.8,by=-3,rot=4,front='')
        return svg(bathroom()+s+towel(700,1330,-6,1.0)+fist(630,1390,60,SKS,.96)+fist(770,1390,-60,SKS,.96,-1)+m+B(300,738),cam=zoom(520,960,1.02+.04*(t-how),540,860),**c)
    if t<siren:                                                                      # seven years
        s=sam_(540,-20,book=0,mouth=say(t,mk['ec2z'],'soft','soft'),turn=.35,lx=key(t,.1,(A['ec2z']-.1,.5,.12)),ly=key(t,.7,(A['ec2z']-.1,.05,.12)),o=blink(t,[E('ec2z')+.25])*.86,by=-4,rot=key(t,3,(A['ec2z'],-2,.4)))
        return svg(bathroom()+s,cam=zoom(540,850,1.45+.12*(t-seven),540,820),**c)
    if t<runs:                                                                       # siren
        m=max__(300,170,mt=key(t,-.7,(siren+.2,.8,.15)),ml=key(t,-.9,(siren+.16,.95,.1)),mm='small',mo=1.14,mb=-13,mq=8,mr=0); s=sam_(770,-20,book=0,mouth=say(t,mk['da1z'],'small','open') if t>=A['da1z']-.05 else 'flat',turn=.7 if t<A['da1z']-.15 else .3,lx=.8 if t<A['da1z']-.15 else .6,o=1.1,by=-8,rot=-2)
        return svg(bathroom()+s+m+B(300,738)+light(t),cam=zoom(530,960,1.06+.1*s5((t-A['da1z'])/.15),540,860),**c)
    if t<grab: return svg(street(300-1000*(t-runs),0)+speed(t)+runner(860-60*(t-runs),t+.12,'sam')+runner(330,t),cam=zoom(560,1000,.8,540,900),**c)
    if t<lift:                                                                       # got you
        q=s5((t-grab)/.12); m=max__(560+60*q-40*math.sin(min(1,(t-grab)/.4)*math.pi),190,mt=-.6,ml=-.9,mv=-.2,mm='ah',mo=1.15,mb=-13,mq=5,mr=-7*q)
        sf=sheriff8(250,30,1,mouth='smile',turn=-.6,lx=-.8,o=.8,by=3,bq=-5); return svg(street(-250)+sf+m+B(560,758,hop=50*math.sin(min(1,(t-grab)/.5)*math.pi),wing=.8)+limb([(60,2200),(120,1700),(395,1280)],SFU,112)+fist(425,1240,30,SFS,1.05),cam=zoom(470,1000,1.0+.08*q,540,860),**c)
    if t<off:                                                                        # Sam borrows a hat
        o_=t>=lift+.18; u=s5((t-lift-.18)/.3); hy=-20-430*u; look=bald
        go=700*s5((t-bald-.3)/.25); m=max__(720+go,190,mt=-.4,ml=-.8,mv=-.4,mm='small',mo=1.12,mb=-12,mq=4) if t<bald+.6 else ''
        sf=sheriff8(420,30,0 if o_ else 1,mouth='smile' if t<bald else 'small',turn=key(t,-.6,(bald,.2,.2)),lx=key(t,-.8,(bald-.03,0,.1)),ly=key(t,0,(bald-.03,-.9,.1)),o=.8 if t<bald else 1.15,by=3 if t<bald else -12,bq=-5 if t<bald else 6)
        ht=hat(424,905+hy,10*u) if o_ else ''; hx,hh=(330,760) if not o_ else (330,770+hy+20)
        sm=limb([(-60,1500),(80,900+hy*.6),(hx-70,hh+20)],mix(HOG,'#5FA08C',1),104)+fist(hx-40,hh,60,SKS,.98) if t<bald+.5 else ''
        fe=limb([(200,2200),(260,1760),(560,1330)],SFU,112)+fist(590,1290,30,SFS,1.05) if t<bald+.3 else ''
        return svg(street(-250)+sf+m+(B(720+go,758) if m else '')+ht+fe+sm,cam=zoom(470,930,1.06 if t<bald else 1.06+.35*s5((t-bald)/.2),540,900),**c)
    if t<lone: return svg(street(300-1000*(t-off),0)+speed(t)+runner(860,t+.12,'sam')+runner(330,t),cam=zoom(560,1000,.8,540,900),**c)
    if t<month:                                                                      # the roof
        m=max__(330,170,mt=.1,ml=.1,mv=.1,mm=say(t,R.mouths('eb4z','flat'),'small','flat') if 0 else 'soft',mo=blink(t,[lone+1.4])*.86,mb=-4,mq=9,mr=2); s=sam_(790,-20,book=0,mouth='soft',turn=.6,lx=.9,ly=0,o=.9,by=-2,rot=-3)
        return svg(roofday()+s+m+B(330,738)+ledgeday(1500)+hat(560,1560,-4,1.0),cam=zoom(550,1010,.95+.05*(t-lone)/3,540,900),**c)
    if t<he:
        m=max__(540,150,mt=-.6,ml=-.9,mv=0,mm='flat',mo=blink(t,[month+.7])*.95,mb=-7,mq=11,mr=-2); return svg(roofday()+m+B(540,718)+ledgeday(1420),cam=zoom(540,900,1.35+.05*(t-month),540,880),**c)
    if t<so:                                                                         # seven years of looking in
        q=g(nightkit()+'<rect x="-500" y="-300" width="2100" height="2700" fill="#FFC76B" opacity=".38"/>'+mom_(760,170,wm='smile',wt=.6,wl=.8,wo=.9)+max__(330,170,mt=-.5,ml=-.8,mm='smile',mo=.9)+ktable(1480),'translate(150 80) scale(.70)'); return svg(outside(t,q),cam=zoom(540,850,1.0+.10*s5((t-he)/2.8),540,860),**c)
    if t<told:                                                                       # tell me everything
        op=E('ec3z')-1.0; m=max__(300,170,mt=-.7,ml=-.95,mm='soft',mo=blink(t,[so+1.6])*.95,mb=-6,mq=4,mr=-2); bx=limb([(1010,2300),(960,1700),(820,1470)],mix(HOG,'#5FA08C',1),104)+g(samsbook(0,0,.44),'translate(760 1370) rotate(5)')+fist(860,1440,-60,SKS,.96)
        s=sam_(770,-20,book=0,mouth=say(t,mk['ec3z'],'smile','smile'),turn=.45,lx=.7,ly=0,o=blink(t,[at('ec3z','tell')-.1])*.95,by=-7,rot=key(t,3,(at('ec3z','tell'),-3,.3)))
        return svg(roofday()+s+bx+m+B(300,738)+ledgeday(1640),cam=zoom(530,980,1.03+.05*(t-so)/3,540,880),**c)
    if t<page:                                                                       # and I did
        q=s5((t-told)/.25); m=max__(470,330,mt=.1,ml=.2,mv=-.5,mm=('ah','smile','ee')[int(t*7)%3],mo=1.0,mb=-9,mq=0,mr=4*math.sin(t*5)); mi=g(mia_(0,0,mouth='smile',turn=.3,lx=.3,o=.95),'translate(700 400) scale(.62) translate(0 -950)')
        bb=f'<g transform="translate(700 420) scale({q:.2f}) translate(-700 -420)"><circle cx="650" cy="880" r="24" fill="#fff" stroke="{INK}" stroke-width="8"/><circle cx="672" cy="780" r="40" fill="#fff" stroke="{INK}" stroke-width="8"/><clipPath id="bbl"><ellipse cx="700" cy="430" rx="300" ry="250"/></clipPath><ellipse cx="700" cy="430" rx="300" ry="250" fill="#FFF6DC"/><g clip-path="url(#bbl)">{mi}</g><ellipse cx="700" cy="430" rx="300" ry="250" fill="none" stroke="{INK}" stroke-width="10"/></g>'
        return svg(roofday()+m+B(470,898)+bb+ledgeday(1640),cam=zoom(560,860,1.0,540,860),**c)
    u=s5((t-page)/2.6); w=min(1,max(0,(t-page-.2)/1.7)); px=240+600*w+7*math.sin(t*31); py=742+12*math.sin(t*24)                 # it already says MIA
    hd=pencil8(px,py,-52+90,.0) if 0 else pencil8(px,py,42,.95)+limb([(1250,2300),(1150,1500),(px+270,py+250)],mix(HOG,'#5FA08C',1),120)+fist(px+150,py+140,-30,SKS,1.25)
    return svg(wood('#B98A78','#97695C')+mianote(w)+hd,cam=zoom(540-10*u,880-60*u,1.0+.10*u,540,840),**c)
def sound():
    m=Mix(T)
    for n,a in A.items(): m.voice(n,a,.11 if n in('ea2z','da1z') else .095)
    def chirp(a,g_=.03,n=2):
        for i in range(n): u=m.U(.09); m.put(np.sin(2*np.pi*(3000*u+9000*u*u*(1 if i%2 else -1)))*np.sin(np.pi*u/.09),a+.13*i,g_)
    def feet(a,b,r=13.,g_=.09):
        while a<b: m.thud(a,g_); a+=math.pi/r
    m.whoosh(ins-.05,.2,.05,2600); m.tick(forg,1,.08); m.whoosh(two-.05,.2,.05,2600); m.scratch(two+.05,rel-.1,.016); m.boom(two+.5,.16); m.boom(burst,.42); m.thud(burst+.02,.35); m.whoosh(burst-.05,.3,.09,1800); m.whoosh(hands,.15,.05,2800); m.scratch(hands+.5,wave,.02)
    for i in range(3): m.whoosh(wave+.1+.35*i,.25,.03,2600)
    for i in range(4): m.blip(wet+.15+.28*i,.03)
    m.whoosh(give,.35,.05,2000); m.thud(give+.35,.08); m.boom(gone+.35,.2)
    for f,g_ in ((196,.012),(293.7,.010),(392,.007)): u=m.U(siren-seven+.2); d=siren-seven+.2; m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.5)*np.minimum(1,(d-u)/.4),seven,g_)
    d=lone-siren; u=m.U(d); f=700+220*np.sin(2*np.pi*.8*u); m.put(np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,u/.4)*np.minimum(1,(d-u)/.6),siren,.022)
    m.whoosh(runs,.35,.06,2200); feet(runs,grab); m.thud(grab+.05,.3); m.whoosh(grab-.05,.2,.06,2600); chirp(grab+.1,.03,3); m.whoosh(lift+.18,.35,.06,3000); m.blip(lift+.2,.07); m.tick(bald,1,.09); m.boom(bald+.05,.2); m.whoosh(off,.35,.05,2200); feet(off,lone)
    d=so-he+.3; u=m.U(d)
    for f,g_ in ((174.6,.014),(261.6,.010),(349.2,.007)): m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.5)*np.minimum(1,(d-u)/.5),he,g_)
    m.whoosh(so,.25,.03,2400); m.thud(so+.3,.08); m.ding(told+.05,.03); m.boom(page,.34); m.scratch(page+.2,page+1.9,.03); m.boom(E('eb5z')+.25,.3); return m.out
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills': json.dump([frame(float(x)) for x in sys.argv[2].split(',')],open('/tmp/q.json','w'))
    else:
        N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': w=int(sys.argv[2]); n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            K='ins forg two rel burst hands wave wet give gone how seven siren runs grab lift bald off lone month he so told page'.split(); print({k:round(globals()[k],2) for k in K}); z=[0]+[globals()[k] for k in K]+[T]
            print(','.join(f'{(a+(b-a)*.6):.2f}' for a,b in zip(z,z[1:])))
