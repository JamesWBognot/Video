"""Episode 9: practising on a mop. Sam coaches Max to a perfect first meeting, in plain sight, because she forgets him every time she looks away. He keeps the notes."""
import re; from props9 import *; from show import *; import sys
R=Track('fs1z fm1z fm2z fs2z fm3z fs3z fs4z fm4z fi1z fs5z fi1b fs6z fm5z fi2a fi2b fm6z fi3z fm7z fi4z fi5z fm8z fi6z fm9z fm10z'.split()); A=R.A; E=R.end; at=R.at
def after(n,p,k): R.put(n,E(p)+k)
R.put('fs1z',.12); after('fm1z','fs1z',.35); after('fm2z','fm1z',.45); after('fs2z','fm2z',.35); after('fm3z','fs2z',.5); after('fs3z','fm3z',.4); after('fs4z','fs3z',.75)
after('fi1z','fs4z',2.0); after('fm4z','fi1z',.35); after('fs5z','fm4z',.35); after('fi1b','fs5z',1.55); after('fs6z','fi1b',.4)
after('fm5z','fs6z',1.5); after('fi2a','fm5z',.75); after('fi2b','fi2a',.6); after('fm6z','fi2b',1.55); after('fi3z','fm6z',.45); after('fm7z','fi3z',.5); after('fi4z','fm7z',1.15)
after('fi5z','fi4z',1.1); after('fm8z','fi5z',.55); after('fi6z','fm8z',1.9); after('fm9z','fi6z',.95); after('fm10z','fm9z',.45); T=E('fm10z')+3.3
GOLD,GRN,PNK='#FFD766','#9BE8C0','#FFB3C7'; C=R.captions({k:GRN if k[:2]=='fs' else PNK if k[:2]=='fi' else '#fff' for k in A})
mk={n:R.mouths(n,r) for n,r in (('fs1z','flat'),('fs2z','flat'),('fs3z','flat'),('fs4z','soft'),('fs5z','smile'),('fs6z','smile'),('fm1z','soft'),('fm2z','smile'),('fm3z','small'),('fm4z','small'),('fm5z','small'),('fm6z','soft'),('fm7z','smile'),('fm8z','soft'),('fi1z','smile'),('fi1b','smile'),('fi2a','none'),('fi2b','smile'),('fi3z','flat'),('fi4z','smile'),('fi5z','smile'),('fi6z','soft'))}
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
wide_=A['fm1z']-.15; one=at('fm1z','i')-.08; eager=A['fm2z']-.12; flat1=A['fs2z']-.15; honk=A['fm3z']-.15; flat2=A['fs3z']-.15; off=A['fs4z']-.3; card1=at('fs4z','make')-.08
sch=E('fs4z')+.45; hi1=A['fi1z']-.2; see=A['fm4z']-.12; wait_=A['fs5z']-.15; away=E('fs5z')+.2; back=A['fi1b']-.4; ev=A['fs6z']-.12
goose_=E('fs6z')+.3; tongue=A['fm5z']-.15; worst=A['fi2a']-.2; more=A['fi2b']-.45; swap=E('fi2b')+.35; half_=A['fm6z']-.3; illegal=A['fi3z']-.12; picked=A['fm7z']-.12; hand=E('fm7z')-.25; lol=A['fi4z']-.1
who=A['fi5z']-.25; name=A['fm8z']-.2; arm_=E('fm8z')+.35; look=A['fi6z']-.25; days=A['fm9z']-.15; seat=at('fm9z','and')-.08; perf=A['fm10z']-.1; wrote=at('fm10z','and')-.08; page=E('fm10z')+.35
MJ,MJD=JK,'#455F92'; FLIP=lambda k:{**k}
def sam9(t,x,sh,mop=0,**k): return sam_(x,sh,book=0,front=mopwig(mop-1) if mop else '',**k)
def coach(x,sh,t,card,up=0,dy=0,col=1.,**k):
    """Sam holding a card up for Max to read"""
    ho,hs,sk=(mix('#6E8A86',GRS,col),mix('#526B6C',GRD,col),mix('#C2A596',SKS,col)); cy=1400+dy
    return sam_(x,sh,book=0,col=col,**k)+reach('sam',x,sh,-1,x-205,cy+150,hs)[0]+reach('sam',x,sh,1,x+205,cy+150,ho)[0]+cue(x,cy,-2,card,.72,up)+fist(x-205,cy+90,70,sk,.96)+fist(x+205,cy+90,-70,sk,.96,-1)
def cookiehand(x,sh,side,hx,hy,col,sk,k): return halfcookie(hx,hy-60,-8,.72)+reach('max',x,sh,side,hx,hy+14,col)[0]+fist(hx,hy,-20*side,sk,k,side)
def frame(t):
    c=R.cap(t)
    if t<wide_:                                                                      # ew
        s=sam9(t,540,-20,mop=1+14*math.exp(-t*5)*math.cos(t*14),mouth=say(t,mk['fs1z'],'flat','flat'),turn=.35,lx=.5,ly=0,o=key(t,.62,(at('fs1z','who')-.05,.85,.15)),by=key(t,6,(at('fs1z','who')-.05,-4,.15)),bq=-8)
        return svg(closet()+s,cam=zoom(540,890,1.5+.10*t,540,820),**c)
    if t<one:                                                                        # that's Sam
        m=max__(290,170,mt=key(t,-.6,(at('fm1z',"he's")-.1,.1,.2)),ml=key(t,-.9,(at('fm1z',"he's")-.15,0,.1)),mm=say(t,mk['fm1z'],'flat','flat'),mo=blink(t,[at('fm1z',"he's")-.1])*.9,mb=-4,mq=4,mr=0)
        s=sam9(t,790,-20,mop=1,mouth='flat',turn=.4,lx=.8,ly=0,o=.62,by=6,bq=-8); ar=reach('sam',790,-20,-1,860,1480,GRD)[0]+reach('sam',790,-20,1,720,1500,GRS)[0]+fist(712,1490,80,SKS,.96)
        return svg(closet()+s+ar+m,cam=zoom(540,960,.98+.03*(t-wide_),540,860),**c)
    if t<eager:                                                                      # one shot
        m=max__(540,150,mt=.1,ml=key(t,.1,(at('fm1z','so'),-.8,.1)),mm=say(t,mk['fm1z'],'soft','soft'),mo=blink(t,[at('fm1z','today')])*.95,mb=-9,mq=8,mr=0)
        return svg(closet()+m,cam=zoom(540,900,1.4+.05*(t-one),540,860),**c)
    if t<flat1:                                                                      # hi!
        q=s5((t-eager)/.15); hx=770; hy=1130-60*q; m=max__(520,150,mt=-.3,ml=-.3,mm=say(t,mk['fm2z'],'smile','smile'),mo=1.2,mb=-15,mq=0,mr=-3)
        return svg(closet()+m+reach('max',520,150,1,hx,hy+70,MC)[0]+palm(hx,hy,14*math.sin(t*15),MSK,.95),cam=zoom(560,920,1.15+.2*q,540,860),**c)
    if t<honk or flat2<=t<off:                                                       # creepy. worse.
        a,n=(flat1,'fs2z') if t<honk else (flat2,'fs3z'); z=1.45 if t<honk else 1.75; bl=6*math.exp(-(t-a)*6)*math.sin((t-a)*30)
        s=sam9(t,540,-20,mop=1+bl,mouth=say(t,mk[n],'flat','flat'),turn=.35,lx=.5,ly=0,o=blink(t,[E(n)+.12])*.55,by=8,bq=-6); return svg(closet()+s,cam=zoom(540,890,z,540,840),**c)
    if t<flat2:                                                                      # geese?
        g_=at('fm3z','geese')-.1; m=max__(540,150,mt=-.4,ml=key(t,.3,(g_,-.7,.1)),mm=say(t,mk['fm3z'],'small','ee'),mo=1.02,mb=-10,mq=12,mr=key(t,-2,(g_,4,.2)))
        return svg(closet()+m,cam=zoom(540,890,1.42+.06*(t-honk),540,860),**c)
    if t<sch:                                                                        # stop telling her
        u=s5((t-off-.05)/.22); ln=t>=card1; q=s5((t-card1)/.2); m=max__(290,170,mt=-.75,ml=-.95,mm='flat' if not ln else 'soft',mo=blink(t,[at('fs4z','who')])*.95,mb=-6,mq=8 if not ln else 0,mr=-2)
        hx,hy=960,1330; mp=g(g(mopwig(0),'translate(-355 -620)'),f'translate({hx} {hy-60}) rotate(172) scale(.62)') if u>.5 else ''
        s=sam9(t,770,-20,mop=0 if u>.5 else 1,mouth=say(t,mk['fs4z'],'flat','smile'),turn=.45,lx=.8,ly=0,o=blink(t,[card1])*.92,by=key(t,2,(card1,-8,.15)),bq=0,rot=key(t,0,(card1,3,.25)))
        ar=(reach('sam',770,-20,1,hx,hy+40,GRS)[0]+mp+fist(hx,hy+10,-30,SKS,.96)) if u>.5 else reach('sam',770,-20,1,900,1000,GRS)[0]+fist(890,980,20,SKS,.96)
        return svg(closet()+m+s+ar,cam=zoom(540,960,.98+.06*q,540,860),**c)
    if t<see:                                                                        # the real one. Sam is right there
        n=t>=hi1; mi=mia_(510,60,1,mouth=say(t,mk['fi1z'],'soft','smile'),turn=key(t,.5,(hi1,-.7,.2)),lx=key(t,.6,(hi1-.05,-.95,.1)),ly=key(t,.5,(hi1-.05,0,.1)),o=blink(t,[hi1])*(.95 if n else .85),by=-4,rot=0)
        s=coach(960,-20,t,'HI.',col=key(t,.35,(hi1+.05,1.,.2)),mouth='smile',turn=.4,lx=.8,ly=0,o=.95,by=-6,rot=3)
        m=max__(80,170,mt=-.7,ml=-.95,mm='small',mo=1.1,mb=-12,mq=8,mr=0)
        return svg(hall()+locker(1300)+mi+s+m,cam=zoom(575,1032,.855+.035*s5((t-sch)/3.),540,860),**c)
    if t<wait_:                                                                      # she can see you!
        m=max__(500,150,mt=-.6,ml=-.9,mm=say(t,mk['fm4z'],'small','ee'),mo=1.22,mb=-15,mq=9,mr=-3); hx=745
        return svg(hall()+m+reach('max',500,150,1,hx,1150,MC)[0]+palm(hx-6,1070,-16,MSK,.95),cam=zoom(560,900,1.35+.08*(t-see),540,860),**c)
    if t<goose_:                                                                     # the whole rule, in one shot
        gone=away<=t<back; cl=key(t,1.,(away+.35,0,.45),(back+.1,1.,.2))
        mi=mia_(330,60,mouth=say(t,mk['fi1b'],'soft','smile') if t>=back else 'smile' if not gone else 'soft',turn=key(t,-.7,(away,.75,.25),(back,-.7,.25)),lx=key(t,-.95,(away-.05,.9,.1),(back-.05,-.95,.1)),ly=key(t,0,(away-.05,.3,.1),(back-.05,0,.1)),o=blink(t,[away+.05,back+.05])*(.95 if not back<=t<back+.6 else 1.1),by=key(t,-4,(away,1,.2),(back,-9,.15)),rot=0)
        nm='fs5z' if t<A['fi1b'] else 'fs6z'; s=sam_(800,-20,book=0,col=cl,mouth=say(t,mk[nm],'smile','smile'),turn=key(t,.2,(E('fs5z')+.1,.6,.2),(ev,.1,.2)),lx=key(t,.2,(E('fs5z')+.05,.9,.1),(ev-.04,.1,.1)),ly=0,o=blink(t,[ev])*.9,by=-5,rot=3)
        fz=''.join(f'<circle cx="{800+a*math.cos(i*2.4)*(330+60*((t*1.6+i*.17)%1)):.0f}" cy="{980+a*math.sin(i*2.4)*(430+60*((t*1.6+i*.17)%1)):.0f}" r="{9+i%3*4}" fill="#fff" opacity="{(1-(t*1.6+i*.17)%1)*(1-cl):.2f}"/>' for i in range(14) for a in (1,))
        return svg(hall()+locker(-330)+s+fz+mi+(memory(t,away+.32) if t<back+.2 else memory(t,99,A['fi1b']+.1)),cam=zoom(560,960,.98+.02*(t-wait_),540,860),**c)
    if t<tongue:                                                                     # a card, upside down
        r=s5((t-goose_)/.2); s=coach(540,-20,t,'GEESE',up=1,dy=260*(1-r),mouth='smile',turn=.3,lx=.5,ly=0,o=.95,by=-9,rot=3); return svg(hall()+s,cam=zoom(540,1010,1.18+.04*(t-goose_),540,860),**c)
    if t<worst:                                                                      # they have teeth
        tn=at('fm5z','on')-.08; m=max__(540,150,mt=key(t,-.7,(at('fm5z','have')-.1,-.35,.2)),ml=key(t,-.95,(at('fm5z','have')-.1,-.5,.1),(tn,-.1,.1)),mm=say(t,mk['fm5z'],'small','ee'),mo=key(t,.95,(tn,1.15,.15)),mb=-11,mq=11,mr=0)
        return svg(hall()+m,cam=zoom(540,890,1.38+.06*(t-tongue),540,860),**c)
    if t<swap:                                                                       # tell me more
        q=s5((t-more)/.35); mi=mia_(540,60,mouth=say(t,mk['fi2a'],'none','flat') if t<more else say(t,mk['fi2b'],'smile','smile'),turn=key(t,.4,(more,.55,.3)),lx=key(t,.6,(more,.7,.2)),ly=0,o=1.18 if t<more else 1.0,by=-13 if t<more else -6,bq=11 if t<more else -2,rot=key(t,-3,(more,5,.3)))
        return svg(hall()+mi,cam=zoom(540,1010,1.32+.38*q,540,860),**c)
    if t<half_:                                                                      # next card
        r=s5((t-swap-.25)/.2); d=300*s5((t-swap)/.2) if t<swap+.25 else 300*(1-r); s=coach(540,-20,t,'GEESE' if t<swap+.25 else 'COOKIE',up=t<swap+.25,dy=d,mouth='smile',turn=.3,lx=.5,ly=0,o=blink(t,[swap+.2])*.95,by=-6,rot=2); return svg(hall()+s,cam=zoom(540,1010,1.2,540,860),**c)
    if t<illegal:                                                                    # want half?
        q=s5((t-half_)/.25); wn=at('fm6z','warning')-.08; m=max__(330,170,mt=-.5,ml=key(t,-.8,(wn,-.6,.1)),mm=say(t,mk['fm6z'],'soft','soft'),mo=blink(t,[wn])*.95,mb=key(t,-8,(wn,3,.15)),mq=2,mr=-2)
        mi=mia_(860,60,mouth='smile',turn=.6,lx=.7,ly=.7,o=.9,by=-4,rot=2); return svg(hall()+mi+m+cookiehand(330,170,1,590,1300+140*(1-q),MC,MSK,.98),cam=zoom(560,980,1.02+.03*(t-half_),540,860),**c)
    if t<picked:                                                                     # should be illegal
        mi=mia_(540,60,mouth=say(t,mk['fi3z'],'flat','flat'),turn=.4,lx=.6,ly=0,o=.66,by=5,bq=-6,rot=-2); return svg(hall()+mi,cam=zoom(540,1010,1.42+.04*(t-illegal),540,860),**c)
    if t<hand:                                                                       # that's why
        m=max__(540,150,mt=-.4,ml=key(t,-.7,(at('fm7z','picked'),-.2,.1)),mm=say(t,mk['fm7z'],'soft','smile'),mo=.9,mb=-5,mq=5,mr=-3)
        return svg(hall()+m+cookiehand(540,150,1,730,1390,MC,MSK,.98),cam=zoom(560,930,1.3+.05*(t-picked),540,860),**c)
    if t<lol:                                                                        # a handful of raisins
        q=s5((t-hand)/.18); return svg(f'<g transform="translate(-450 -900) scale(2)">{hall()}</g>'+f'<path d="M340 {2300+300*(1-q):.0f} L420 {1400+300*(1-q):.0f} H660 L760 {2300+300*(1-q):.0f}Z" fill="{MC}" stroke="{INK}" stroke-width="16"/>'+handful(540,1130+300*(1-q),1.55),cam=zoom(540,1000,1.0+.06*(t-hand),540,960),**c)
    if t<who:                                                                        # she laughs until she snorts
        sn=E('fi4z')+.05; b=12*abs(math.sin((t-lol)*13))*(t<sn+.3); mi=mia_(720,60-b,mouth='open' if t<sn else 'ee',turn=.3,lx=.4,ly=.1,o=.12 if t<sn else key(t,.12,(sn+.25,1.15,.12)),by=-12,bq=4,rot=key(t,-5,(sn,4,.15)),pitch=0)
        hd='' ; m=max__(250,170,mt=-.7,ml=-.9,mm='ah' if t<sn+.3 else 'smile',mo=.98,mb=-9,mq=6,mr=0); return svg(hall()+mi+hd+m,cam=zoom(key(t,540,(sn,660,.25)),950,key(t,1.05,(sn,1.35,.25)),540,860),**c)
    if t<name:                                                                       # who are you?
        mi=mia_(540,60,mouth=say(t,mk['fi5z'],'smile','soft'),turn=.35,lx=.55,ly=0,o=blink(t,[who+.2])*1.0,by=-7,bq=5,rot=key(t,2,(at('fi5z','who'),-5,.3))); return svg(hall()+mi,cam=zoom(540,1000,1.4+.05*(t-who),540,860),**c)
    if t<arm_:                                                                       # Max
        m=max__(540,150,mt=-.3,ml=-.5,mm=say(t,mk['fm8z'],'flat','soft'),mo=1.0,mb=-8,mq=11,mr=0); return svg(hall()+m,cam=zoom(540,890,1.55+.06*(t-name),540,860),**c)
    if t<days:                                                                       # his name is on her arm
        up=s5((t-arm_-.1)/.45); mi=mia_(560,60,mouth=say(t,mk['fi6z'],'none','soft') if t>=look else 'none',turn=.25,lx=key(t,.1,(look,.6,.12)),ly=key(t,.95,(look,0,.12)),o=1.05,by=-10,bq=8,rot=-3)
        return svg(hall()+mi+reach('mia',560,60,-1,376,1655,MJD,118)[0]+mia_arm(.68,372,1655,84-122*up),cam=zoom(560,1170,1.30+.05*s5((t-arm_)/3),540,880),**c)
    if t<wrote:                                                                      # lunch
        k=pop(t,days+.1) if t<perf else 0; pc=min(14,5+int(max(0,t-days-.5)/.12)); sd=t>=seat; m=max__(300,110,mt=-.6,ml=-.85,mm=('smile','ah','smile')[int(t*3)%3],mo=blink(t,[seat+.8])*.85,mb=-8,mq=4,mr=-2)
        mi=mia_(770,20,mouth=('open','smile','ah')[int(t*3+1)%3],turn=.6,lx=.8,ly=0,o=blink(t,[days+1.2,perf+.4])*.85,by=-7,rot=3+2*math.sin(t*5)); pr=cookie9(540,1440)
        return svg(cafe()+m+mi+table(1470,panel=1)+pr,top=card(13,pc,k=k) if k else '',cam=zoom(540,960,1.0+.05*s5((t-days)/5),540,860),**c)
    if t<page:                                                                       # and Sam
        q=s5((t-wrote)/.5); bk_=max__(230,330,mt=-.6,ml=-.85,mm='smile',mo=.85,mb=-8)+mia_(560,250,mouth='smile',turn=.6,lx=.8,o=.85,by=-7)
        jit=5*math.sin(t*26); s=sam_(760,60,book=0,mouth=key(t,'soft',(E('fm10z')-.3,'flat',.01)) if 0 else 'flat',turn=.35,lx=key(t,.2,(wrote+.9,.95,.15)),ly=key(t,.9,(wrote+.9,.15,.15)),o=.82,by=2,bq=3,rot=-2)
        bk=g(samsbook(0,0,.50),'translate(690 1560) rotate(-8)')+reach('sam',760,60,-1,560,1640,GRD)[0]+fist(560,1620,60,SKS,.96)+reach('sam',760,60,1,886+jit,1350,GRS)[0]+pencil8(772+jit,1386,-34,.52)+fist(868+jit,1330,-40,SKS,.96)
        return svg(cafe()+g(bk_,'translate(60 200) scale(.72)')+g(table(1470,panel=1),'translate(60 200) scale(.72)')+s+bk,cam=zoom(key(t,470,(wrote,620,.4)),980,1.0+.12*q,540,860),**c)
    u=s5((t-page)/2.6); w=min(1,max(0,(t-page-.75)/1.35)); aw=s5((t-page-2.15)/.35); wr=1-aw; px=250+500*w+8*math.sin(t*31)*wr+520*aw; py=1300+16*math.sin(t*24)*wr+260*aw
    hd=pencil8(px,py,42,.95)+limb([(px+1000,py+786),(px+230,py+200)],GRS,220)+fist(px+178,py+158,-30,SKS,1.8)
    return svg(wood('#C98E4A','#A9702E')+page9(w)+hd,cam=zoom(560,900+40*u,1.0+.10*u,540,840),**c)
def memory(t,gone,born=0):
    """Sam, in a bubble over Mia's head. It bursts when she looks away"""
    if t<born: return ''
    q=s5((t-born)/.2) if born else 1; u=(t-gone)/.3
    if u>=1: return ''
    if u>0: return ''.join(f'<path d="M{330+math.cos(i*.785)*(150+110*u):.0f} {440+math.sin(i*.785)*(130+110*u):.0f} L{330+math.cos(i*.785)*(215+130*u):.0f} {440+math.sin(i*.785)*(190+130*u):.0f}" stroke="#fff" stroke-width="{22*(1-u)+3:.0f}"/>' for i in range(8))
    f=g(sam_(0,0,book=0,mouth='smile',turn=.2,lx=.2,o=.9),'translate(330 470) scale(.52) translate(0 -900)')
    return f'<g transform="translate(330 640) scale({q:.2f}) translate(-330 -640)"><circle cx="336" cy="690" r="17" fill="#fff" stroke="{INK}" stroke-width="7"/><circle cx="352" cy="640" r="27" fill="#fff" stroke="{INK}" stroke-width="7"/><clipPath id="mem"><ellipse cx="330" cy="440" rx="215" ry="180"/></clipPath><ellipse cx="330" cy="440" rx="215" ry="180" fill="#FFF6DC"/><g clip-path="url(#mem)">{f}</g><ellipse cx="330" cy="440" rx="215" ry="180" fill="none" stroke="{INK}" stroke-width="10"/></g>'
def cafe(): return re.sub(r'<rect x="90" y="300".*?</text>\s*(<text.*?</text>)?','',cafeteria(),flags=re.S,count=1)        # no menu board, the count goes there
def cookie9(x,y): return halfcookie(x-60,y+20,-6,.5)+halfcookie(x+90,y+24,8,.5)
def sound():
    m=Mix(T)
    for n,a in A.items(): m.voice(n,a,.095)
    for k in (wide_,one,eager,flat1,honk,flat2,see,worst,half_,illegal,who): m.whoosh(k-.05,.18,.035,2600)
    m.thud(flat1+.05,.16); m.thud(flat2+.05,.26); m.whoosh(off+.05,.3,.08,1800); m.thud(off+.3,.12); m.ding(card1,.03)
    m.boom(sch,.30); u=m.U(1.1); m.put(sum(np.sin(2*np.pi*f*u) for f in (740,988,1480))*np.exp(-u*2.2)*(.6+.4*np.sign(np.sin(2*np.pi*13*u))),sch+.05,.012)       # school bell
    m.whoosh(hi1-.05,.2,.05,2800); m.whoosh(away-.05,.22,.06,2400); m.thud(away+.32,.16); m.tick(away+.32,1,.10); m.blip(A['fi1b']+.1,.05)
    u=m.U(.7); m.put(np.sin(2*np.pi*(900*u-420*u*u))*np.sin(np.pi*u/.7),away+.35,.035); u=m.U(.3); m.put(np.sin(2*np.pi*(420*u+1300*u*u))*np.sin(np.pi*u/.3),back+.05,.04)   # colour out, colour back
    m.ding(ev,.03); m.whoosh(goose_,.25,.07,2200); m.thud(goose_+.2,.14); m.honk(goose_+.35,.05)
    m.boom(worst+.05,.16); m.whoosh(more,.35,.05,2000); m.whoosh(swap,.2,.06,2400); m.whoosh(swap+.25,.2,.06,2600); m.thud(swap+.45,.12); m.tick(at('fm6z','warning')-.08,1,.05)
    m.boom(hand,.18)
    for i in range(6): m.tick(hand+.12+.05*i,i%2,.04)
    sn=E('fi4z')+.05; u=m.U(.34); m.put(m.air(.34,700)*(.5+.5*np.sign(np.sin(2*np.pi*46*u)))*np.sin(np.pi*u/.34),sn,.08)
    m.boom(name,.12); m.scratch(arm_+.05,arm_+.5,.02); m.boom(arm_+.5,.3)
    for i in range(9): m.blip(days+.5+.12*i,.03)
    m.ding(days+1.6,.05); m.scratch(wrote,page,.022); m.boom(wrote,.2); m.boom(page,.34); m.scratch(page+.7,page+2.15,.034); m.boom(page+2.3,.38); return m.out
K='wide_ one eager flat1 honk flat2 off card1 sch hi1 see wait_ away back ev goose_ tongue worst more swap half_ illegal picked hand lol who name arm_ look days perf wrote page'.split()
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills': json.dump([frame(float(x)) for x in sys.argv[2].split(',')],open('/tmp/q.json','w'))
    else:
        N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': w=int(sys.argv[2]); n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            print({k:round(globals()[k],2) for k in K}); z=[0]+[globals()[k] for k in K]+[T]
            print(','.join(f'{(a+(b-a)*.6):.2f}' for a,b in zip(z,z[1:])))
