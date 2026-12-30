"""Episode 11: Sam got there first. He has the cookie, the joke and the geese, and he isn't letting her look away."""
from props11 import *; from show import *; import sys
R=Track('hs1z fi3z hs2z fi4z hm1z hm2z hs3z fi2b hm3z hm4z hs4z hm5z hi2z fi1z hs5z hm6z fm6z hi3z hm8z hi4z hs6z'.split()); A=R.A; E=R.end; at=R.at
def after(n,p,k): R.put(n,E(p)+k)
R.put('hs1z',.12)
for n,p,k in (('fi3z','hs1z',.35),('hs2z','fi3z',.4),('fi4z','hs2z',.95),('hm1z','fi4z',1.2),('hm2z','hm1z',.55),('hs3z','hm2z',.6),('fi2b','hs3z',.35),('hm3z','fi2b',.45),('hm4z','hm3z',.45),('hs4z','hm4z',1.5),('hm5z','hs4z',1.25),
    ('hi2z','hm5z',1.55),('fi1z','hi2z',2.2),('hs5z','fi1z',1.3),('hm6z','hs5z',1.1),('fm6z','hm6z',.75),('hi3z','fm6z',.7),('hm8z','hi3z',.45),('hi4z','hm8z',.6),('hs6z','hi4z',1.7)): after(n,p,k)
T=E('hs6z')+3.0
GOLD,GRN,PNK='#FFD766','#9BE8C0','#FFB3C7'; C=R.captions({k:GRN if k[:2]=='hs' else PNK if k[:2] in('hi','fi') else '#fff' for k in A})
mk={n:R.mouths(n,r) for n,r in (('hs1z','smile'),('hs2z','smile'),('hs3z','smile'),('hs4z','smile'),('hs5z','flat'),('hs6z','flat'),('hm1z','flat'),('hm2z','flat'),('hm3z','flat'),('hm4z','flat'),('hm5z','smile'),('hm6z','flat'),('hm8z','small'),('fm6z','soft'),('fi3z','flat'),('fi4z','smile'),('fi2b','smile'),('fi1z','smile'),('hi2z','small'),('hi3z','flat'),('hi4z','soft'))}
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
illegal=A['fi3z']-.15; picked=A['hs2z']-.15; hand=E('hs2z')-.15; lol=A['fi4z']-.1; mine=A['hm1z']-.3; friend=at('hm1z','and')-.1; days=A['hm2z']-.2; six=at('hm2z','i')-.08; never=at('hm2z','sam')-.08
geese=A['hs3z']-.25; more=A['fi2b']-.2; forgot=A['hm3z']-.15; saw=A['hm4z']-.1; eyes=at('hm4z','he')-.08; drop=E('hm4z')+.35; watch=A['hs4z']-.15; plan=A['hm5z']-.35; breath=E('hm5z')+.15; honk=breath+.45; whip=A['hi2z']-.35
drain=E('hi2z')+.25; back=A['fi1z']-.4; crush=A['hs5z']-.75; won=A['hm6z']-.2; again=A['fm6z']-.2; huh=A['hi3z']-.4; whom=A['hm8z']-.15; miss=A['hi4z']-.3; feels=A['hs6z']-.75; same=at('hs6z','same')-.1; page=E('hs6z')+.35
def pair(t,mi,s,b='',z=(560,980,1.02),c={}): return svg(hall()+mi+s+b,cam=zoom(*z,540,860),**c)
def frame(t):
    c=R.cap(t)
    if t<illegal:                                                                    # the same cookie, the wrong boy
        q=s5(t/.2+.5); wn=at('hs1z','warning')-.08; mi=mia_(860,60,mouth='smile',turn=.6,lx=.7,ly=key(t,.7,(wn,0,.1)),o=.9,by=-4,rot=2)
        s=sam_(330,-20,book=0,mouth=say(t,mk['hs1z'],'soft','smile'),turn=-.5,lx=key(t,-.8,(wn,-.6,.1)),ly=0,o=blink(t,[wn])*.9,by=key(t,-7,(wn,2,.15)),rot=-2); return pair(t,mi,s+samcookie(330,-20,1,590,1300+60*(1-q)),z=(560,980,1.04+.04*t),c=c)
    if t<picked: return svg(hall()+mia_(540,60,mouth=say(t,mk['fi3z'],'flat','flat'),turn=.4,lx=.6,ly=0,o=.66,by=5,bq=-6,rot=-2),cam=zoom(540,1010,1.42+.04*(t-illegal),540,860),**c)
    if t<hand:
        s=sam_(540,-20,book=0,mouth=say(t,mk['hs2z'],'soft','smile'),turn=-.45,lx=key(t,-.8,(at('hs2z','picked'),-.4,.1)),ly=0,o=.86,by=-5,rot=-3); return svg(hall()+s+samcookie(540,-20,1,650,1330),cam=zoom(560,930,1.3+.05*(t-picked),540,860),**c)
    if t<lol:                                                                        # his hand this time
        q=s5((t-hand)/.18); h=handful(540,1130+300*(1-q),1.55).replace(MSK,SKS).replace('#C27F5C','#A97C66'); return svg(f'<g transform="translate(-450 -900) scale(2)">{hall()}</g>'+f'<path d="M340 {2300+300*(1-q):.0f} L420 {1400+300*(1-q):.0f} H660 L760 {2300+300*(1-q):.0f}Z" fill="{GRS}" stroke="{INK}" stroke-width="16"/>'+h,cam=zoom(540,1000,1.0+.06*(t-hand),540,960),**c)
    if t<mine:                                                                       # and it works
        sn=E('fi4z')+.05; b=12*abs(math.sin((t-lol)*13))*(t<sn+.3); mi=mia_(860,60-b,mouth='open' if t<sn else 'ee',turn=.4,lx=.5,ly=.1,o=.12 if t<sn else key(t,.12,(sn+.25,1.1,.12)),by=-12,bq=4,rot=key(t,-5,(sn,4,.15)))
        s=sam_(330,-20,book=0,mouth='smile',turn=-.6,lx=-.85,ly=0,o=.86,by=-7,rot=-3); return pair(t,mi,s+samcookie(330,-20,1,590,1300),memory(t,99,lol+.5,x=840),z=(560,960,1.02),c=c)
    if t<days:                                                                       # that's my cookie
        if t<friend:
            a=[A['hm1z'],at('hm1z',"that's",1)]; m=max__(540,150,mt=-.6,ml=-.9,mm=say(t,mk['hm1z'],'small','small'),mo=1.12,mb=-10,mq=13,mr=0); return svg(hall()+m+cookiehand(540,150,-1,360,1400,'#C98A2B',MSK,.98),cam=zoom(540,920,1.28+(.12 if t>=a[1]-.05 else 0)+.03*(t-mine),540,860),**c)
        b=8*abs(math.sin((t-friend)*7)); mi=mia_(860,60-b,mouth='open',turn=.5,lx=.7,o=.12,by=-10,rot=-3); s=sam_(330,-20,book=0,mouth='smile',turn=key(t,-.6,(friend+.7,.3,.25)),lx=key(t,-.85,(friend+.65,.6,.1)),o=.84,by=-7,rot=-3)      # and he sees Max
        return pair(t,mi,s+samcookie(330,-20,1,590,1300),memory(t,99,x=840),z=(590,960,1.08+.10*(t-friend)/2.4),c=c)
    if t<geese:                                                                      # six in the morning
        k=pop(t,days+.05) if t<never else 0
        if t<six: return svg(hall()+max__(540,150,mt=-.3,ml=-.5,mm=say(t,mk['hm2z'],'flat','flat'),mo=.92,mb=-3,mq=11,mr=0),top=card(11,22,k=k),cam=zoom(540,940,1.2,540,860),**c)
        if t<never: return svg(g(hallnight(),f'translate({-((t-six)*900)%172-172:.0f} 0)')+speed(t,8)+runner(540,t),top=card(11,22,k=k),cam=zoom(540,1000,.85,540,860),**c)
        s=sam_(540,-20,book=0,mouth='smile',turn=0,lx=0,ly=0,o=blink(t,[never+.7])*.86,by=-3,rot=2)+samcookie(540,-20,1,650,1330); return svg(hallnight('6:00')+s,cam=zoom(540,860,1.0+.22*s5((t-never)/1.6),540,860),**c)
    if t<more: return svg(hall()+sam_(540,-20,book=0,mouth=say(t,mk['hs3z'],'smile','smile'),turn=-.45,lx=-.75,ly=0,o=blink(t,[at('hs3z','did')-.1])*.9,by=key(t,-4,(at('hs3z','did'),-9,.15)),rot=-2),cam=zoom(540,890,1.36+.05*(t-geese),540,860),**c)
    if t<forgot: return svg(hall()+mia_(540,60,mouth=say(t,mk['fi2b'],'smile','smile'),turn=.55,lx=.7,ly=0,o=1.0,by=-7,rot=4),cam=zoom(540,1010,1.6+.10*(t-more),540,860),**c)
    if t<eyes:                                                                       # he should be gone by now
        m=max__(540,150,mt=key(t,-.6,(saw,-.35,.2)),ml=-.9,mm=say(t,mk['hm3z'] if t<saw else mk['hm4z'],'flat','flat'),mo=key(t,.8,(saw,1.12,.12)),mb=key(t,3,(saw,-11,.12)),mq=6,mr=0); return svg(hall()+m,cam=zoom(540,890,1.34+(.16 if t>=saw else 0)+.03*(t-forgot),540,860),**c)
    if t<drop:                                                                       # he isn't blinking
        l=E('hm4z')-.75; w=.03*math.sin(t*19); a=mia_(540,60,mouth='smile',turn=.0,lx=key(t,.0,(l,-.85,.18),(l+.55,0,.1)),ly=0,o=blink(t,[eyes+.55,eyes+1.3])*.95,by=-5); b=sam_(540,-20,book=0,pen=0,mouth='flat',turn=0,lx=w,ly=0,o=1.22,by=-12,bq=6)
        dr=f'<path d="M0 0 c-22 32 -26 58 0 60 c26 -2 22 -28 0 -60Z" transform="translate(850 {930+min(1,(t-eyes)/1.8)*330:.0f}) scale(1.3)" fill="#9FD8F2" stroke="{INK}" stroke-width="6"/>'; return svg(stare(t,a,b)+dr,cam=zoom(540,860,1.0+.03*(t-eyes),540,860),**c)
    if t<plan:                                                                       # something falls. watch this!
        ck=s5((t-watch)/.2); mi=mia_(860,60,mouth='soft' if t<watch+.4 else 'smile',turn=key(t,.6,(drop+.3,-.1,.25),(watch+.25,.55,.2)),lx=key(t,.8,(drop+.26,-.6,.1),(watch+.2,.8,.08)),ly=key(t,0,(watch+.2,-.45,.1)),o=blink(t,[drop+.27])*1.0,by=-7,rot=0)
        s=sam_(330,-20,book=0,mouth=say(t,mk['hs4z'],'small','smile') if t>=watch else 'small',turn=-.5,lx=-.85,ly=0,o=1.2,by=-13,bq=7,rot=0); wb=3*math.sin(t*9) if t>=watch else 0
        hd=halfcookie(330+wb,612,wb*1.2,.72) if ck>=1 else ''; al,ax,ay=reach('sam',330,-20,-1,70,1130-50*math.sin(t*12),GRD); ar,bx,by_=reach('sam',330,-20,1,590,1130+50*math.sin(t*12),GRS)
        ar=(al+ar+palm(ax,ay-60,-14,SKS,.9,-1)+palm(bx,by_-60,14,SKS,.9)) if ck>=1 else samcookie(330,-20,1,590,1300-300*ck); sh_=10*math.sin(t*60)*math.exp(-(t-drop-.15)*8) if t>drop+.15 else 0
        return pair(t,mi,s+hd+ar,memory(t,99,x=840),z=(560+sh_,940,.98+.02*(t-drop)),c=c)
    if t<breath: return svg(hall()+max__(540,150,mt=-.3,ml=key(t,-.8,(at('hm5z','was')-.1,.1,.12)),mm=say(t,mk['hm5z'],'flat','smile'),mo=key(t,.85,(at('hm5z','was')-.1,.7,.12)),mb=key(t,-3,(at('hm5z','was')-.1,7,.15)),mq=-6,mr=key(t,0,(at('hm5z','was'),-4,.25))),cam=zoom(540,890,1.34+.07*(t-plan),540,860),**c)
    if t<whip:                                                                       # HONK
        h=t>=honk; q=s5((t-breath)/.2); m=max__(540,150,mt=0,ml=0,mm='open' if h else 'small',mo=1.2 if not h else .1,mb=-13 if not h else -2,mq=0,mr=0); ar=''
        for a in (-1,1): r_,x_,y_=reach('max',540,150,a,540+a*(190-40*q),1330-90*q,MC if a>0 else '#C98A2B'); ar+=r_+palm(x_,y_-60,a*-24,MSK,.92,a)
        sh_=22*math.sin(t*70) if h else 0; return svg(hall()+m+ar+(burst(540,430,t,s5((t-honk)/.12)) if h else ''),cam=zoom(540+sh_,900,1.16 if not h else 1.24,540,860),**c)
    if t<crush:                                                                      # gone
        gs=t<back; cl=key(t,1.,(drain,0,.5),(back+.1,1.,.2)); f=max(0,t-drain-.35); cy=612+1900*f*f
        mi=mia_(860,60,mouth=say(t,mk['hi2z'],'small','small') if t<drain+.3 else 'soft' if gs else say(t,mk['fi1z'],'soft','smile'),turn=key(t,.6,(whip+.03,-.8,.12),(back,.55,.25)),lx=key(t,.8,(whip,-.95,.06),(back-.05,.85,.1)),ly=0,o=1.24 if t<drain else blink(t,[back])*1.0,by=key(t,-14,(drain,-6,.2)),bq=key(t,9,(drain,0,.2)),rot=0)
        s=sam_(330,-20,book=0,col=cl,mouth='smile' if t<whip+.35 else 'flat',turn=key(t,-.5,(whip+.3,-.55,.2)),lx=-.85,ly=0,o=blink(t,[drain+.9])*1.0,by=key(t,-9,(whip+.35,-8,.15)),bq=key(t,0,(whip+.35,13,.2)),rot=0)
        return pair(t,mi,s+(halfcookie(330+90*f,cy,140*f,.72) if cy<2300 else ''),memory(t,whip+.12,x=840) if t<back else memory(t,99,A['fi1z']+.1,x=840),z=(560,940,1.0+.02*(t-whip)),c=c)
    if t<won:                                                                        # yeah. I'm new
        s=sam_(540,-20,book=0,mouth=say(t,mk['hs5z'],'flat','soft'),turn=key(t,-.45,(E('hs5z')+.15,-.1,.35)),lx=key(t,-.8,(E('hs5z')+.1,0,.12)),ly=key(t,0,(E('hs5z')+.1,.9,.12)),o=blink(t,[crush+.35,E('hs5z')+.1])*.86,by=-9,bq=14,rot=key(t,0,(E('hs5z')+.1,-3,.4))); return svg(hall()+s,cam=zoom(540,870,1.48+.08*(t-crush),540,860),**c)
    if t<again: return svg(hall()+max__(540,150,mt=key(t,-.4,(at('hm6z','and')-.1,.1,.3)),ml=key(t,-.75,(at('hm6z','and')-.12,.0,.12)),mv=key(t,0,(at('hm6z','and')-.12,.8,.12)),mm=say(t,mk['hm6z'],'flat','flat'),mo=blink(t,[at('hm6z','and')-.1])*.9,mb=-7,mq=13,mr=0),cam=zoom(540,890,1.42+.05*(t-won),540,860),**c)
    if t<huh:                                                                        # his turn
        q=s5((t-again)/.25); wn=at('fm6z','warning')-.08; m=max__(330,170,mt=-.5,ml=key(t,-.8,(wn,-.6,.1)),mm=say(t,mk['fm6z'],'soft','soft'),mo=blink(t,[wn])*.95,mb=-7,mq=6,mr=-2)
        mi=mia_(860,60,mouth='smile' if t<E('fm6z')+.1 else 'flat',turn=.6,lx=.7,ly=key(t,.7,(E('fm6z')+.1,0,.1)),o=.9,by=key(t,-4,(E('fm6z')+.1,4,.15)),rot=2); return svg(hall()+mi+m+cookiehand(330,170,1,590,1300+140*(1-q),MC,MSK,.98),cam=zoom(560,980,1.02+.03*(t-again),540,860),**c)
    if t<whom:                                                                       # somebody already told me that one
        w=at('hi3z','somebody')-.1; return svg(hall()+mia_(540,60,mouth=say(t,mk['hi3z'],'flat','flat'),turn=.4,lx=key(t,.6,(w,-.2,.1)),ly=key(t,0,(w,-.5,.1)),o=blink(t,[w])*.92,by=2,bq=-7,rot=key(t,0,(w,-5,.3))),cam=zoom(540,1010,1.42+.04*(t-huh),540,860),**c)
    if t<miss: return svg(hall()+max__(540,150,mt=-.4,ml=-.75,mm=say(t,mk['hm8z'],'small','small'),mo=1.08,mb=-10,mq=12,mr=0),cam=zoom(540,890,1.55+.05*(t-whom),540,860),**c)
    if t<feels:                                                                      # the boy with no face
        w=at('hi4z','but')-.1; mi=mia_(540,60,mouth=say(t,mk['hi4z'],'soft','soft'),turn=key(t,.4,(w,.05,.3)),lx=key(t,.6,(w,0,.12)),ly=key(t,0,(w,-.75,.12)),o=blink(t,[w])*.95,by=-10,bq=12,rot=key(t,0,(w,3,.4))); return svg(hall()+mi+memory(t,99,w+.25,x=500,who=''),cam=zoom(540,900,1.06+.03*(t-miss),540,860),**c)
    if t<page:                                                                       # now you know
        x0=s5((t-feels)/.6); s=sam_(1500-710*x0,-20+8*abs(math.sin((t-feels)*11))*(x0<1),book=0,mouth=say(t,mk['hs6z'],'flat','flat' if t<same else 'soft'),turn=key(t,.4,(same,.55,.2)),lx=key(t,.6,(same,.8,.1)),ly=0,o=blink(t,[same])*.74,by=key(t,4,(same,-2,.15)),bq=key(t,4,(same,0,.15)),rot=0)
        sx=1500-710*x0; bk=reach('sam',sx,-20,1,sx+90,1450,GRS)[0]+g(samsbook(0,0,.44),f'translate({sx-10:.0f} 1370) rotate(5)')+fist(sx+92,1440,-60,SKS,.96)
        m=max__(300,170,mt=key(t,0,(feels+.35,-.7,.25)),ml=key(t,0,(feels+.3,-.95,.1)),mv=key(t,.8,(feels+.3,0,.1)),mm='flat',mo=blink(t,[feels+.32,E('hs6z')+.1])*.95,mb=-6,mq=12,mr=0); return svg(hall()+s+bk+m,cam=zoom(540,960,1.0+.10*s5((t-feels)/4),540,860),**c)
    a,b=page+.45,page+1.15; n=s5((t-a)/.25)+s5((t-b)/.25); u=(t-page); aw=s5((t-b-.4)/.35)
    px,py=(310+14*s5((t-a)/.25)+430*s5((t-a-.4)/.25),770+150*s5((t-a)/.25)-150*s5((t-a-.4)/.25)+150*s5((t-b)/.25)); hd=drawhand(px+500*aw,py+330*aw).replace(JK,GRS).replace(SKM,SKS)
    return svg(wood('#C98E4A','#A9702E')+score(n)+hd,cam=zoom(560,900,1.0+.04*u,540,840),**c)
def sound():
    m=Mix(T)
    for n,a in A.items(): m.voice(n,a,.095)
    for k in (illegal,picked,mine,geese,more,forgot,saw,plan,won,again,huh,whom,miss): m.whoosh(k-.05,.18,.03,2600)
    m.tick(at('hs1z','warning')-.08,1,.05); m.boom(hand,.18)
    for i in range(6): m.tick(hand+.12+.05*i,i%2,.04)
    sn=E('fi4z')+.05; u=m.U(.34); m.put(m.air(.34,700)*(.5+.5*np.sign(np.sin(2*np.pi*46*u)))*np.sin(np.pi*u/.34),sn,.08)
    m.boom(mine,.30); m.boom(friend,.22)
    a=six
    while a<never: m.thud(a,.09); a+=math.pi/13
    m.boom(never,.26); m.boom(eyes,.24)
    a=eyes+.2
    while a<drop: m.thud(a,.13); m.thud(a+.16,.08); a+=.62
    m.thud(drop+.12,.40); m.tick(drop+.14,0,.10); m.thud(drop+.32,.18); m.whoosh(watch,.25,.06,2400)
    u=m.U(.42); m.put(m.air(.42,1500)*(u/.42)**2,breath+.03,.045); m.honk(honk,.20,250,.62); m.whoosh(whip,.18,.07,2800); m.thud(whip+.12,.2); m.tick(whip+.12,1,.12)
    u=m.U(.8); m.put(np.sin(2*np.pi*(820*u-380*u*u))*np.sin(np.pi*u/.8),drain,.035); m.thud(drain+1.2,.12); m.blip(A['fi1z']+.1,.04)
    d=won-crush; u=m.U(d)
    for f,g_ in ((174.6,.013),(207.7,.009)): m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.4)*np.minimum(1,(d-u)/.4),crush,g_)
    d=feels-miss; u=m.U(d)
    for f,g_ in ((392,.008),(523.3,.007)): m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.8)*np.minimum(1,(d-u)/.5),miss,g_)
    m.blip(at('hi4z','but')+.15,.04)
    for i in range(3): m.thud(feels+.05+.2*i,.10)
    m.boom(page,.30); m.scratch(page+.45,page+.70,.05); m.scratch(page+1.15,page+1.40,.05); m.boom(page+1.45,.36); return m.out
K='illegal picked hand lol mine friend days six never geese more forgot saw eyes drop watch plan breath honk whip drain back crush won again huh whom miss feels same page'.split()
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills': json.dump([frame(float(x)) for x in sys.argv[2].split(',')],open('/tmp/q.json','w'))
    else:
        N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': w=int(sys.argv[2]); n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            print({k:round(globals()[k],2) for k in K}); z=[0]+[globals()[k] for k in K]+[T]
            print(','.join(f'{(a+(b-a)*.6):.2f}' for a,b in zip(z,z[1:])))
