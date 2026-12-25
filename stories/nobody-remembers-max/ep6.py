"""Episode 6: Max tells his mom. Opens mid-argument, ends on the biggest question so far."""
from props6 import *; from show import *; import sys
R=Track('r1 s1 t1 t2 r2 t3 r3 t4 r4 t5 r5 t6 r6 t7 r7 t8'.split()); A=R.A; E=R.end; at=R.at
def after(n,p,k): R.put(n,E(p)+k)
R.put('r1',.0); after('s1','r1',.0); after('t1','s1',.25); after('t2','t1',.2); after('r2','t2',.05); after('t3','r2',.15); after('r3','t3',.05); after('t4','r3',.25); after('r4','t4',.75)
after('t5','r4',.35); after('r5','t5',.55); after('t6','r5',2.3); after('r6','t6',.45); after('t7','r6',.45); after('r7','t7',.45); after('t8','r7',.35); T=E('t8')+1.6
GOLD='#FFD766'; C=R.captions({k:GOLD for k in A if k[0]=='r'})
mk={n:R.mouths(n,r) for n,r in (('r1','open'),('s1','soft'),('r2','flat'),('r3','flat'),('r4','none'),('r5','frown'),('r6','none'),('r7','none'))}
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
t1=A['t1']-.1; note0=at('t1','but')-.08; tri=at('t1','so')-.05; sing=at('t2','sings')-.35; ev=A['r2']-.06; cry=at('t3','cried')-.3; com=at('t3','cereal')-.05; sad=A['r3']-.06; knee=A['t4']-.08; fall=at('t4','fell')-.35; car=at('t4','and')-.08; blk=at('t4','eleven')-.05
hush=E('t4')+.12; rn=A['r4']-.05; flash=at('r4',"you'd")-.12; nev=A['t5']-.05; two=A['r5']-.2; pl=at('r5','every')-.15; mind=at('r5','i',1)-.1; hug=E('r5')+.25; ac=A['t6']-.1; wash=at('t6','and',1)-.1; st=A['r6']-.1; three=A['t7']-.12; hers=at('t7',"one's")-.05; mine=at('t7',"one's",1)-.05; third=E('t7')+.15; r7=A['r7']-.05; tiny=A['t8']-.08; nei=at('t8','and')-.08; so=at('t8','so')-.08; did=at('t8','did')-.1; fin=E('t8')+.9
def mom(t,x=800,s=200,front='',arms='',**k): return mom_(x,s,front=front,**k)+arms
def pals(d=0): return palm(200,1310+d,-14,MSK,1.05)+palm(560,1300+d,14,MSK,1.05,-1)
def slv(d,w=104): return arm(d,MC,w)
def frame(t):
    c=R.cap(t); br=f'translate(0 {.7*math.sin(t*1.5):.2f})'; mx=lambda x=300,s=130,**k:max__(x,s,mB=br,**k)
    if t<t1:                                                                         # the middle name
        sp=t<A['s1']-.05; soft_=at('s1',"you're")-.05; j=4*math.sin(t*34) if t<E('r1') else 0
        mo=mom(t,wm=say(t,mk['r1'],'open','open') if sp else 'none',wt=.7,wl=.9,wv=.1,wr=key(t,2,(.45,7,.2),(soft_,0,.4)),wo=1.12 if t<soft_ else blink(t,[soft_+.9]),wb=key(t,-12,(soft_,-3,.4)),wq=key(t,-9,(soft_,5,.4)),pr=.75)
        lo=300*s5((t-E('s1')+.35)/.5); ar=arm(f'M930 1720 C1030 1600 1050 1440 {1000+j:.0f} {1270+lo:.0f}',CD,104)+spatula(990+j,1190+lo,-16,.95)+fist(996+j,1222+lo,-10,MS,HAND['mom'],-1)
        m=mx(mt=.75,ml=.95,mv=-.1,mm=say(t,mk['s1'],'flat','soft') if not sp else 'flat',mo=blink(t,[1.2,soft_-.1])*key(t,1.08,(soft_,.92,.3)),mb=key(t,-9,(soft_,-3,.3)),mq=key(t,3,(soft_,6,.3)),mr=key(t,-2,(soft_,4,.4)))
        hd=slv(f'M110 1700 C90 1580 130 1480 190 1400')+slv('M600 1700 C630 1560 600 1460 570 1380')+pals(6*math.sin(t*3)) 
        z=key(t,1.16,(A['s1']-.05,1.26,.35)); return svg(kit()+mo+m+hd+ar+flapjack(330,1500,.8)*0+ktable(1560),cam=zoom(key(t,600,(A['s1']-.05,470,.35)),930,z,540,820),**c)
    if t<note0:                                                                      # every night
        o=at('t1','three')-.05; m=mx(560,110,mt=-.6,ml=-.1,mv=0,mm='flat',mo=blink(t,[t1+1.5]),mb=key(t,0,(o,-6,.2)),mq=5,mr=key(t,0,(at('t1','forgets'),4,.3)))
        k=pop(t,o); ck=f'<g transform="translate(540 230) scale({k})"><rect x="-330" y="-92" width="660" height="184" rx="34" fill="#0B0A16" stroke="#2B2846" stroke-width="8"/><text x="0" y="50" text-anchor="middle" font-family="PM" font-size="138" fill="#FF4A4A" stroke="#FF4A4A" stroke-width="3">3:03</text></g>' if k else ''
        return svg(bedroom(0,1)+m,top=ck,cam=zoom(560,940,1.2+.06*s5((t-t1)/3),540,820),**c)
    if t<tri:                                                                        # the note
        u=s5((t-note0)/.28); return svg(formica()+receipt(540,760+1600*(1-u),2,1.1,1,2),cam=zoom(540,760,1+.10*s5((t-note0-.4)/2.6),540,800),**c)
    if t<sing:                                                                       # so I tried
        mo=mom(t,wm='none',wt=.7,wl=.9,wv=0,wr=2,wo=blink(t,[tri+1.0]),wb=-8,wq=-3); m=mx(mt=.75,ml=.95,mv=-.1,mm='small' if int(t*7)%2 and t>tri+.25 else 'soft',mo=1,mb=-6,mq=3,mr=3)
        return svg(kit()+mo+m+ktable(1560),cam=zoom(550,930,1.1,540,820),**c)
    if t<ev:                                                                         # to her plants
        b=(t-sing)*7; mo=mom(t,540,230,wm=['oh','ah','open','oh'][int((t-sing)*4)%4],wt=.2,wl=.5,wv=-.5,wo=-1,wr=5+5*math.sin(b),wb=-8,wq=0)
        N_=notes([(300+60*math.sin(i*2),900-190*((t*.7+i*.33)%1),.8,10-20*(i%2),1-((t*.7+i*.33)%1)) for i in range(3)],GOLD)
        return svg(sill()+mo+plant(140,1370,1.0,7*math.sin(b))+plant(880,1400,.86,-7*math.sin(b))+f'<rect x="-500" y="1550" width="2100" height="900" fill="#FFF6E6" stroke="{INK}" stroke-width="9"/>'+N_,**c)
    if t<cry or sad<=t<knee:                                                         # caught
        a=t>=sad; n='r3' if a else 'r2'; s0=sad if a else ev
        mo=mom(t,wm=say(t,mk[n],'flat','flat'),wt=key(t,.6,(s0+.15,.1,.2),(E(n)-.1,.7,.2)),wl=key(t,.9,(s0+.1,-.7,.1),(E(n)-.12,.9,.1)),wv=key(t,0,(s0+.1,-.4,.1),(E(n)-.12,.1,.1)),wr=-3 if a else 3,wo=blink(t,[s0+.12]),wb=-6,wq=-2 if not a else 4)
        m=mx(mt=.75,ml=.95,mv=-.1,mm='soft' if not a else 'side',mo=blink(t,[s0+1.2]),mb=-6 if a else -4,mq=2,mr=3)
        h=60*(1-s5((t-s0)/.3)); cr=limb([(1010,1660),(850,1470+h)],MB,100)+fist(806,1430+h,-60,MS,HAND['mom']) if a else ''  # hand on her heart
        return svg(kit()+mo+cr+m+ktable(1560),cam=zoom(674,930,1.34,540,820),**c)
    if t<sad:                                                                        # lonely loops
        if t>=com and t<com+.85: return svg(cereal(1+.05*math.sin(t*9)),cam=zoom(540,850,1.05+.1*s5((t-com)/.9),540,850),**c)
        f=.5+.5*math.sin(t*11); sb=8*abs(math.sin(t*10)); mo=mom(t,560,230-sb,wm='frown',wt=.6,wl=.7,wv=.2,wr=6,wo=-1,wb=-9,wq=11)
        tr=tear(388,1128,(t*1.3)%1,1.2)+tear(494,1106,(t*1.3+.5)%1,1.2)
        return svg(sofa(f)+couch()+mo+tr+limb([(900,1760),(690,1420)],MB,100)+f'<path d="M600 1330 C560 1250 590 1200 640 1190 C650 1160 710 1180 706 1220 C750 1250 720 1320 690 1350Z" fill="#fff" stroke="{INK}" stroke-width="7"/>'+fist(652,1366,-10,MS,HAND['mom']),cam=zoom(520,1040,1.42,540,820),**c)
    if t<fall:                                                                       # then the knee
        mo=mom(t,wm='none',wt=.7,wl=.9,wv=0,wr=1,wo=.95,wb=-3,wq=-1); m=mx(mt=.7,ml=key(t,.95,(knee+.5,.3,.12)),mv=key(t,0,(knee+.5,.8,.12)),mm='flat',mo=blink(t,[knee+.5])*.9,mb=-2,mq=6,mr=key(t,2,(knee+.5,6,.4)))
        return svg(kit()+mo+m+ktable(1560),cam=zoom(440,930,1.34,540,820),**c)
    if t<hush:                                                                       # eleven blocks
        if t<car:
            u=t-fall; kid=fallen(mm='frown',mo=.75,mq=9,mt=.3,ml=.5,mv=.9,mr=8)
            bk=f'<g transform="translate(190 1600) rotate(-14)"><circle cx="-150" cy="0" r="130" fill="none" stroke="{INK}" stroke-width="34"/><circle cx="-150" cy="0" r="130" fill="none" stroke="#8C97A8" stroke-width="10"/><circle cx="190" cy="0" r="130" fill="none" stroke="{INK}" stroke-width="34"/><path d="M-150 0 L-40 -170 H140 L190 0M-40 -170 L40 0 L140 -170M140 -170 L120 -230 L60 -236M-40 -170 L-60 -210" stroke="{INK}" stroke-width="32" fill="none"/><path d="M-150 0 L-40 -170 H140 L190 0M-40 -170 L40 0 L140 -170M140 -170 L120 -230 L60 -236M-40 -170 L-60 -210" stroke="#D9473F" stroke-width="17" fill="none"/><g transform="translate(190 0) rotate({t*200:.0f})"><path d="M-120 0H120M0 -120V120" stroke="#8C97A8" stroke-width="8"/></g></g>'
            return svg(rainy(3.1,wet=0)+bk+kid,cam=zoom(565,1130,1.10+.04*u,540,900),**c)
        return svg(rainy(t,wet=0)+carried(t),cam=zoom(560,960,1.06+.08*s5((t-car)/3),540,930),**c)
    if t<two:                                                                        # she finishes the story
        if flash<=t<nev-.12:                                                         # and it really was raining
            u=t-flash; return svg(rainy(t)+carried(t)+rainy(t,1)+f'<rect x="-500" y="-400" width="2100" height="2800" fill="#fff" opacity="{max(0,.7-u*3):.2f}"/>',cam=zoom(560-150*s5((u-.2)/.9),960+330*s5((u-.2)/.9),1.06+.62*s5((u-.2)/.9),540,930),**c)
        th=at('t5','rain')
        if t<nev-.12:
            mo=mom(t,wm=say(t,mk['r4'],'none','none') if t>=rn else 'none',wt=key(t,.7,(hush+.3,.2,.4)),wl=key(t,.9,(hush+.25,-.1,.12)),wv=key(t,0,(hush+.25,.3,.12)),wr=key(t,1,(hush+.3,-5,.5)),wo=blink(t,[hush+.25])*.92,wb=key(t,-3,(hush+.3,2,.4)),wq=key(t,-1,(hush+.3,6,.4)),pr=1)
            m=mx(mt=.75,ml=.95,mv=-.1,mm='flat',mo=1,mb=-4,mq=4,mr=2); return svg(kit()+mo+m+ktable(1560),cam=zoom(665+60*s5((t-hush)/2.4),930,1.31+.23*s5((t-hush)/2.4),540,820),**c)
        m=mx(mt=key(t,.75,(at('t5','told'),-.55,.35)),ml=key(t,.95,(at('t5','told')-.03,-.1,.1)),mv=-.05,mm='small' if t<nev+.5 else 'flat',mo=1.1*blink(t,[at('t5','told')-.03]),mb=-10,mq=6,mr=key(t,-2,(at('t5','told'),2,.4)))
        mo=mom(t,wm='none',wt=.1,wl=-.2,wv=.6,wr=-5,wo=.8,wb=1,wq=7); return svg(kit()+mo+m+ktable(1560),cam=zoom(410,930,1.38+.12*s5((t-nev)/2.4),540,820),**c)
    if t<ac:
        if pl<=t<mind:                                                               # two plates
            k=s5((t-pl-.05)/.3); return svg(wood('#B9703F','#9A5A30')+plateset(540,560,1.05,1)+g(plateset(0,0,1.05,0),f'translate({540+700*(1-k):.0f} 1130)'),cam=zoom(540,860,1.0+.06*s5((t-pl)/1.3),540,860),**c)
        if t<hug:
            q=t>=mind; mo=mom(t,wm=say(t,mk['r5'],'none','frown'),wt=key(t,.3,(two+.35,.7,.3)),wl=key(t,.2,(two+.3,.95,.1)),wv=key(t,.7,(two+.3,-.05,.1)),wr=key(t,-4,(two+.35,3,.4),(mind+.4,6,.5)),wo=blink(t,[two+.3,mind+.8])*(.86 if q else .92),wb=-4,wq=11)
            tr=tear(732,1078,(t-two)%1.5/1.1,1.15)
            m=mx(mt=.75,ml=.95,mv=-.1,mm='flat' if not q else 'frown',mo=.9*blink(t,[mind+.5]),mb=-3,mq=9,mr=3); return svg(kit()+mo+tr+m+ktable(1560),cam=zoom(700,940,1.42,540,820),**c)
        u=s5((t-hug)/.4); sw=1.6*math.sin((t-hug)*1.8)*u                              # and that is all he needed
        mo=mom(t,800-130*u,200,wm='soft',wt=.7,wl=.9,wv=.2,wr=4+7*u,wo=-1 if u>.5 else .9,wb=-5,wq=9)
        m=mx(300+90*u,130,mt=.6,ml=.8,mv=.3,mm='soft',mo=-1 if u>.6 else .8,mb=-3,mq=9,mr=5+8*u)
        ar=limb([(930-50*u,1390),(900-60*u,1530),(860-400*u,1500-50*u)],MB,104,1)+fist(850-440*u,1494-58*u,-78,MS,HAND['mom'])
        return svg(kit()+g(mo+m+ar,f'rotate({sw:.2f} 540 1700)')+ktable(1560),cam=zoom(500,960,1.2+.12*s5((t-hug)/2.4),540,820),**c)
    if t<st:                                                                         # across town
        if t<wash:
            k=at('t6','name')-.1; mi=mia_(560,60,mouth='none',turn=.2,lx=.1,ly=key(t,-.4,(k-.3,.95,.15)),o=key(t,.55,(k-.3,1.12,.15)),by=key(t,0,(k-.3,-12,.15)),bq=5,rot=key(t,8,(k-.3,-5,.3)))
            up=s5((t-k+.4)/.45); return svg(bathroom()+mi+limb([(424,1424),(350,1650)],'#455F92',122,1)+mia_arm(.68,350,1650,84-122*up),cam=zoom(560,1180,1.34,540,880),**c)
        k=pop(t,at('t6','wash')-.05); pc=1 if t<at('t6','wash')+.35 else min(5,2+int((t-at('t6','wash')-.35)/.12)); return svg(sinkarm(t),top=card(16,pc,k=k) if k else '',cam=zoom(540,960,1.0+.08*s5((t-wash)/1.8),540,900),**c)
    if t<three:                                                                      # something she kept
        w=at('r6','never'); mo=mom(t,wm=say(t,mk['r6'],'none','none'),wt=key(t,.6,(w,.7,.2)),wl=key(t,.2,(w-.03,.95,.1)),wv=key(t,.6,(w-.03,0,.1)),wr=key(t,-3,(w,3,.4)),wo=blink(t,[w-.03])*.92,wb=-2,wq=6)
        m=mx(mt=.75,ml=.95,mv=-.1,mm='flat',mo=blink(t,[st+1.4]),mb=-6,mq=4,mr=2); return svg(bathroom()+mo+m,cam=zoom(620,930,1.22+.06*s5((t-st)/3),540,820),**c)
    if t<tiny:
        n=3; lift=s5((t-r7-.2)/.5); gin=s5((t-r7+.12)/.28); fo=hers<=t<mine; fm=mine<=t<third; bg=bathroom()+counter()+f'<g opacity=".95">{cupset(3,.95*lift if t>=r7 else 0,glow=s5((t-third)/.5))}</g>'
        hx,hy=560+700*(1-gin),1012-532*lift; bg+=(limb([(1330,1500),(hx+70,hy+40)],CD,100)+fist(hx,hy,-80,MS,HAND['mom'])) if gin>0 else ''   # Mom lifts it out
        x=540; tag=lambda s,cx,cy,a,col:f'<g transform="translate({cx} {cy}) scale({pop(t,a)}) rotate(-5)"><rect x="-150" y="-62" width="300" height="118" rx="22" fill="#14122A" stroke="{col}" stroke-width="8"/><text y="24" text-anchor="middle" font-family="PX" font-size="76" fill="{col}">{s}</text></g>' if t>=a else ''
        tg=tag('MOM',300,560,hers+.15,'#F0A9BC')+tag('MAX',800,560,mine+.15,'#8FB2DC')
        if t>=r7: tg=''
        z=key(t,1.0,(third,1.12,.4),(r7,1.0,.4)); return svg(bg+tg,cam=zoom(540,960,z,540,900),**c)
    if t<nei:                                                                        # tiny, and old, and somebody's
        u=(t-tiny); return svg(formica().replace('#E9DEC4','#C5E3DD').replace('#D3C5A4','#AFD3CC')+g(brush(0,0,0,'#8FA78C','#C4D3B8',1.55,560,1,'S',1),f'translate(560 420) rotate({-7+2*math.sin(t):.1f})')+fist(390,1150,70,MSK,1.35)*0,cam=zoom(540,900+160*s5((t-tiny)/2.4),1+.18*s5((t-tiny)/2.4),540,860),**c)
    if t<so:
        lk=nei+.5; mo=mom(t,wm='none',wt=key(t,.3,(lk,.7,.3)),wl=key(t,.3,(lk-.03,.95,.1)),wv=key(t,.8,(lk-.03,0,.1)),wr=2,wo=blink(t,[lk-.03]),wb=-5,wq=8); m=mx(mt=key(t,.6,(lk+.2,.75,.3)),ml=key(t,.6,(lk+.17,.95,.1)),mv=key(t,.8,(lk+.17,-.1,.1)),mm='flat',mo=blink(t,[lk+.17]),mb=-6,mq=6,mr=3)
        return svg(bathroom()+mo+m+g(brush(0,0,0,'#8FA78C','#C4D3B8',.5,560,1,'S',1),'translate(560 1230) rotate(6)')+limb([(960,2200),(860,1700),(630,1480)],MB,100)+fist(572,1440,-10,MS,HAND['mom']),cam=zoom(555,980,1.12,540,820),**c)
    z=key(t,1.3,(so+.1,1.5,2.2),(did,1.72,1.6)); dk=.55*s5((t-so-.3)/2.2)              # who else
    if t<fin:
        m=mx(540,110,mt=key(t,.3,(so+.35,-.6,.4)),ml=key(t,.4,(so+.32,-.1,.1)),mv=key(t,.8,(so+.32,0,.1)),mm='flat',mo=1.0*blink(t,[so+.32,did+.7]),mb=key(t,-2,(did,-7,.3)),mq=6,mr=2)
        return svg(bathroom()+m+f'<rect x="-500" y="-400" width="2100" height="2800" fill="#101440" opacity="{dk:.2f}" style="mix-blend-mode:multiply"/>',cam=zoom(545,960,z,540,830),**c)
    return svg(formica().replace('#E9DEC4','#C5E3DD').replace('#D3C5A4','#AFD3CC')+g(brush(0,0,0,'#8FA78C','#C4D3B8',1.55,560,1,'S',1),'translate(560 420) rotate(-6)'),cam=zoom(585,1090,1.75+.1*(t-fin),540,900),**c)
def sound():
    m=Mix(T); w=lambda d,f,a,g_,at_=.5,rl=1.:(lambda u:m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/at_)*np.minimum(1,np.maximum(0,d-u)/rl),a,g_))(m.U(d))
    for n,a in A.items(): m.voice(n,a,.095)
    m.whoosh(.0,.22,.07,2600); m.ding(t1,.03); m.tick(at('t1','three')-.03,1,.09); m.tick(at('t1','three')+.2,0,.09); m.whoosh(note0-.02,.28,.05,2400); m.ding(tri,.03)
    for i,f in enumerate((523,659,784,659)): u=m.U(.3); m.put(np.sin(2*np.pi*f*u)*np.exp(-u*9),sing+.05+.28*i,.022)
    m.whoosh(ev-.04,.16,.04,3000); m.ding(cry,.03); m.whoosh(sad-.04,.16,.04,3000)
    for f in (392,494,587): w(.8,f,com,.012,.03,.6)
    def rain(a,b,g_): d=b-a; u=m.U(d); m.put(m.air(d,5200)*np.minimum(1,u/.12)*np.minimum(1,(d-u)/.12),a,g_)
    rain(flash,nev-.12,.045); m.thud(fall+.05,.16); m.tick(fall+.1,0,.08)
    for k in range(6): m.thud(car+.25+.68*k,.045) if car+.25+.68*k<hush else None
    m.boom(flash,.12)
    for f,g_ in ((220,.012),(277.2,.009),(329.6,.009)): w(ac-two+.1,f,two,g_,1.2,1.2)
    m.tick(pl+.33,1,.12); m.thud(pl+.33,.08); m.thud(hug+.35,.06)
    m.ding(ac,.03); d=st-wash; u=m.U(d); m.put(m.air(d,3800)*np.minimum(1,u/.1)*np.minimum(1,(d-u)/.1),wash,.035); m.blip(at('t6','wash')-.05,.06)
    for i in range(4): m.tick(at('t6','wash')+.35+.12*i,1,.05)
    m.ding(st,.03); m.tick(hers+.15,1,.07); m.tick(mine+.15,1,.07); m.thud(third,.22); m.whoosh(r7+.12,.45,.04,3000); m.tick(r7+.2,0,.09)
    for f,g_ in ((98,.03),(146.8,.018),(207.6,.012)): w(fin-so,f,so,g_,1.4,.1)
    m.boom(fin,.30)
    return m.out
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills':
        q=[float(x) for x in sys.argv[2].split(',')]; json.dump([frame(x) for x in q],open('/tmp/q.json','w'))
    else:
        w=int(sys.argv[2]) if len(sys.argv)>2 else 0; N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            print({k:round(globals()[k],2) for k in 't1 note0 tri sing ev cry com sad knee fall car blk hush rn flash nev two pl mind hug ac wash st three hers mine third r7 tiny nei so did fin'.split()}); print([(round(a,2),s) for a,b,s,c in C])
