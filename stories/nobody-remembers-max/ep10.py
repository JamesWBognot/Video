"""Episode 10: Mia dreamed about a boy, and it wasn't Max. A birthday nobody came to, and the name he was waiting for."""
from props10 import *; from show import *; import sys
R=Track('gi1z gm1z gi2z gm2z gi3z gm3z gi4z gm4z gi5z gs1z gi6z gi7z gi8z gm5z gi9z gm6z gs2z gm7z gs3z gm8z gs4z gm9z gs5z'.split()); A=R.A; E=R.end; at=R.at
def after(n,p,k): R.put(n,E(p)+k)
R.put('gi1z',.12)
for n,p,k in (('gm1z','gi1z',.3),('gi2z','gm1z',.45),('gm2z','gi2z',.75),('gi3z','gm2z',.55),('gm3z','gi3z',.4),('gi4z','gm3z',.55),('gm4z','gi4z',.4),('gi5z','gm4z',.6),('gs1z','gi5z',2.15),('gi6z','gs1z',1.35),('gi7z','gi6z',.45),('gi8z','gi7z',.6),('gm5z','gi8z',.45),('gi9z','gm5z',.55),
    ('gm6z','gi9z',3.6),('gs2z','gm6z',.7),('gm7z','gs2z',.5),('gs3z','gm7z',1.4),('gm8z','gs3z',1.3),('gs4z','gm8z',1.0),('gm9z','gs4z',1.1),('gs5z','gm9z',1.9)): after(n,p,k)
T=E('gs5z')+2.1
GOLD,GRN,PNK='#FFD766','#9BE8C0','#FFB3C7'; C=R.captions({k:GRN if k[:2]=='gs' else PNK if k[:2]=='gi' else '#fff' for k in A})
_i=[k for k,q in enumerate(C) if q[2]=='He said Max.'][0]; _q=C[_i]; _m=at('gi9z','max'); C[_i:_i+1]=[[_q[0],_m-.05,'He said',_q[3]],[_m,_q[1],'Max.',_q[3]]]        # the name lands with the voice, not before
mk={n:R.mouths(n,r) for n,r in (('gi1z','soft'),('gi2z','flat'),('gi6z','soft'),('gi8z','soft'),('gi9z','soft'),('gm1z','smile'),('gm2z','smile'),('gm3z','smile'),('gm4z','ee'),('gm5z','small'),('gm6z','flat'),('gm7z','flat'),('gm8z','flat'),('gm9z','flat'),('gs1z','small'),('gs2z','soft'),('gs3z','soft'),('gs4z','flat'),('gs5z','smile'))}
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
me=A['gm1z']-.15; no=A['gi2z']-.2; days=A['gm2z']-.2; good=at('gm2z','i')-.08; hair=A['gi3z']-.25; mine=A['gm3z']-.12; hood=A['gi4z']-.2; almost=A['gm4z']-.12; pen_=A['gi5z']-.2; behind=E('gi5z')+.3; ohno=A['gs1z']-.45; hide=E('gs1z')+.05
dream=A['gi6z']-.35; bday=at('gi6z','and')-.08; nob=A['gi7z']-.2; came=at('gi7z','and')-.1; door_=A['gi8z']-.2; asked=at('gi8z','so')-.08; what=A['gm5z']-.15; said=A['gi9z']-.2; mx=at('gi9z','max')-.12; stun=E('gi9z')+.9; gone=stun+1.15
roof_=A['gm6z']-.45; dodge=A['gs2z']-.15; little=A['gm7z']-.12; quiet=E('gm7z')+.2; wait_=A['gm8z']-.15; cold=A['gs4z']-.55; shut=A['gs4z']-.25; alone=A['gm9z']-.35; whoof=at('gm9z','twentytwo',1)-.1; lock=A['gs5z']-1.0; cook=E('gs5z')+.1
MJD='#455F92'
def seatpad(x,sh,n):
    """her sketch pad, flat on her knees; only its top edge shows"""
    return g(pad(n,0,0,.42),f'translate({x-70} 1650) rotate(-4)')+reach('mia',x,sh,1,x+110,1600,JK)[0]+fist(x+104,1590,-50,SKM,.9)
def frame(t):
    c=R.cap(t)
    if t<me or no<=t<days:                                                           # a boy
        if t<me: k=dict(mouth=say(t,mk['gi1z'],'soft','soft'),turn=key(t,.1,(at('gi1z','boy')-.1,.35,.25)),lx=key(t,-.2,(at('gi1z','boy')-.12,.7,.1)),ly=key(t,-.55,(at('gi1z','boy')-.12,0,.1)),o=blink(t,[at('gi1z','boy')-.1])*.9,by=-7,rot=key(t,-4,(at('gi1z','boy')-.1,3,.3))); z=1.34+.05*t
        else: k=dict(mouth=say(t,mk['gi2z'],'soft','flat'),turn=key(t,.4,(E('gi2z')+.1,.1,.2)),lx=key(t,.7,(E('gi2z')+.06,.1,.1)),ly=key(t,0,(E('gi2z')+.06,.95,.1)),o=blink(t,[E('gi2z')+.06])*.86,by=0,rot=0); z=1.5
        return svg(lake()+bench()+mia_(540,60,**k),cam=zoom(540,1010,z,540,860),**c)
    if t<no:                                                                         # me?
        return svg(lake()+bench()+max__(540,150,mt=-.45,ml=-.75,mm=say(t,mk['gm1z'],'smile','smile'),mo=1.15,mb=-14,mq=6,mr=-3),cam=zoom(540,890,1.42+.08*(t-me),540,860),**c)
    if t<hair:                                                                       # twelve days
        k=pop(t,days+.1) if t<good else 0; g2=t>=good; m=max__(290,150,mt=key(t,-.5,(good,.05,.2)),ml=key(t,-.8,(good-.04,.05,.1)),mm=say(t,mk['gm2z'],'flat','flat'),mo=blink(t,[good])*.9,mb=-6,mq=key(t,2,(good,9,.2)),mr=0)
        mi=mia_(810,60,mouth='smile',turn=.1,lx=.2,ly=1.,o=.8,by=-3,rot=2); return svg(lake()+bench()+m+mi+seatpad(810,60,.02)+cookiehand(290,150,1,470,1370,MC,MSK,.98),top=card(12,14,k=k) if k else '',cam=zoom(540,970,1.0+.04*(t-days)/3,540,860),**c)
    for a,b,n0,n1,hx,hy in ((hair,mine,0,1,(330,800),(560,820)),(hood,almost,1,2,(270,790),(1210,1010)),(pen_,behind,2,3,(740,860),(860,640))):
        if a<=t<b:                                                                   # the drawing
            u=s5((t-a-.05)/min(1.1,(b-a)*.75)); jx=16*math.sin(t*23)*(u<1); jy=12*math.sin(t*31)*(u<1); px=hx[0]+(hx[1]-hx[0])*u; py=hy[0]+(hy[1]-hy[0])*u; aw=s5((t-a-min(1.1,(b-a)*.75))/.3) if n1==3 else 0
            return svg('<rect x="-500" y="-400" width="2100" height="2800" fill="#74AC66"/>'+''.join(f'<path d="M{(i*211)%1300-100} {(i*383)%2100} l10 -44 l12 44 l14 -38" fill="none" stroke="#5E9653" stroke-width="8"/>' for i in range(40))+pad(max(.02,n0+(n1-n0)*u))+drawhand(px+jx+500*aw,py+jy+400*aw),cam=zoom(540,900,1.0+.05*(t-a),540,850),**c)
    if t<hood:                                                                       # I have messy hair
        q=s5((t-mine)/.15); m=max__(540,150,mt=-.4,ml=-.75,mm=say(t,mk['gm3z'],'smile','smile'),mo=1.12,mb=-14,mq=4,mr=-4); ha,hx,hy=reach('max',540,150,1,742+14*math.sin(t*16),900+200*(1-q),MC)
        return svg(lake()+bench()+m+ha+fist(hx-6,hy-16,30,MSK,.95),cam=zoom(540,900,1.36,540,860),**c)
    if t<pen_:                                                                       # almost green
        dn=at('gm4z','almost')-.1; m=max__(540,150,mt=-.1,ml=key(t,.1,(dn,-.75,.1)),mv=key(t,.95,(dn,0,.1)),mm=say(t,mk['gm4z'],'flat','ee'),mo=blink(t,[dn])*1.0,mb=-9,mq=9,mr=0); p=6*math.sin(t*9)
        return svg(lake()+bench()+m+reach('max',540,150,1,628+p,1370,MC)[0]+fist(622+p,1360,-60,MSK,.95),cam=zoom(540,960,1.26,540,860),**c)
    if t<ohno:                                                                       # and there he is
        m=max__(230,170,mt=key(t,-.4,(behind+.45,-.05,.25)),ml=key(t,-.8,(behind+.4,-.5,.1)),mm='small',mo=blink(t,[behind+.45])*1.05,mb=-11,mq=9,mr=0); mi=mia_(860,60,mouth='soft',turn=.1,lx=.1,ly=.95,o=.85,by=-3,rot=2)
        s=sam_(0,0,book=0,mouth='flat',turn=.2,lx=.2,ly=.3,o=.9,by=-3)+reach('sam',0,0,1,90,1290,GRS)[0]+halfcookie(70,1190,-14,.55)+fist(80,1262,-30,SKS,.96)
        return svg(lake()+g(s,'translate(545 100) scale(.80)')+bench()+m+mi,cam=zoom(540,960,1.0+.12*s5((t-behind)/.9),540,860),**c)
    if t<dream:                                                                      # oh no
        up=s5((t-E('gs1z')+.15)/.2); dn=s5((t-hide-.35)/.22); pn=t<hide+.35; hx,hy=780,900+dn*560
        s=sam_(540,-20,book=0,pen=pn,mouth=say(t,mk['gs1z'],'small','small'),turn=.05,lx=key(t,0,(hide+.3,.9,.1)),ly=0,o=blink(t,[ohno+.25])*1.2,by=-14,bq=9); ha=''
        if up>0: ar,ax,ay=reach('sam',540,-20,1,hx,1300-400*up if dn==0 else hy,GRS); ha=ar+(pencil8(ax-60,ay-26,24,.40) if not pn else '')+fist(ax,ay-10,30,SKS,.96)
        return svg(lake()+s+ha,cam=zoom(560,930,1.32+.05*(t-ohno),540,860),**c)
    if t<what or mx<=t<stun:                                                         # the dream
        hit=t>=mx; ck='2:58' if t<nob else '3:01' if t<door_ else '3:02'; lit=1. if t<nob else key(t,.75,(came,.0,.3)) if t<door_ else 0
        lk=t>=door_; q=s5((t-door_)/.5)
        s=sam_(600,170,book=0,pen=1,kid=1,mouth=('smile' if t<bday else 'soft' if t<nob else 'flat') if not hit else 'small',turn=key(t,.2,(nob,.1,.2),(door_,.75,.3),(mx,0,.05)),lx=key(t,.2,(nob,0,.1),(door_-.05,.95,.1),(mx,0,.03)),ly=key(t,0,(nob,.8,.15),(door_-.05,0,.1)),o=blink(t,[bday,came+.2,asked])*(.95 if not hit else 1.08),by=key(t,-8,(nob,-2,.2),(mx,-9,.05)),bq=key(t,0,(nob,10,.2)),front=partyhat(345,668,-7,.95))
        p=kidtable()+plate(215,1500,1.)+plate(985,1500,1.)+cake10(lit,600,1540,.92,t)
        if not hit: z=zoom(key(t,540,(door_,450,.7)),key(t,1010,(nob,1130,.6),(door_,1000,.6)),key(t,1.0,(nob,1.3,.7),(door_,1.06,.7))+.03*(t-dream)/6,540,900)
        else: z=zoom(600,900,1.9+.05*(t-mx),540,860)
        return svg(treehouse(ck if not hit else '',.3+.7*(lit>.02))+s+p,top=dreamy(),cam=z,**c)
    if t<said: return svg(lake()+bench()+max__(540,150,mt=-.4,ml=-.7,mm=say(t,mk['gm5z'],'flat','small'),mo=1.05,mb=-9,mq=12,mr=0),cam=zoom(540,890,1.5+.08*(t-what),540,860),**c)
    if t<mx: return svg(lake()+bench()+mia_(540,60,mouth=say(t,mk['gi9z'],'soft','soft'),turn=.4,lx=key(t,.1,(at('gi9z','said'),.7,.1)),ly=key(t,.5,(at('gi9z','said'),0,.1)),o=1.05,by=-9,bq=9,rot=2),cam=zoom(540,1000,1.52+.08*(t-said),540,860),**c)
    if t<gone: return svg(lake()+bench()+max__(540,150,mt=key(t,-.4,(stun+.45,.0,.25)),ml=key(t,-.7,(stun+.4,.9,.1)),mm='small',mo=blink(t,[stun+.42])*1.18,mb=-13,mq=11,mr=0),cam=zoom(540,890,1.5+.14*(t-stun),540,860),**c)
    if t<roof_:                                                                      # nobody there now
        m=max__(230,170,mt=-.75,ml=-.9,mm='small',mo=1.1,mb=-12,mq=10,mr=0); mi=mia_(860,60,mouth='soft',turn=.5,lx=.7,ly=0,o=.95,by=-6,rot=2); return svg(lake()+halfcookie(545,1160,-6,.5)+bench()+m+mi,cam=zoom(540,960,1.05,540,860),**c)
    if t<quiet:                                                                      # the roof
        m=max__(300,170,mt=-.7,ml=-.9,mm=say(t,mk['gm6z'] if t<dodge else mk['gm7z'],'flat','flat'),mo=blink(t,[little])*.95,mb=key(t,-2,(little,-6,.2)),mq=key(t,-2,(little,7,.2)),mr=0)
        s=sam_(790,-20,book=0,mouth=say(t,mk['gs2z'],'soft','soft'),turn=key(t,-.4,(dodge,-.1,.25),(at('gm7z','cake')-.05,.1,.2)),lx=key(t,-.6,(dodge,-.8,.1),(at('gm7z','cake'),0,.08)),ly=key(t,.4,(at('gm7z','cake'),0,.1)),o=blink(t,[dodge+.9])*key(t,.8,(at('gm7z','cake'),1.1,.12)),by=key(t,-3,(at('gm7z','cake'),-9,.12)),bq=key(t,0,(at('gm7z','cake'),8,.12)),rot=0)
        bk=reach('sam',790,-20,1,880,1450,GRS)[0]+g(samsbook(0,0,.44),'translate(780 1370) rotate(5)')+fist(882,1440,-60,SKS,.96)
        return svg(roofday()+s+bk+m+ledgeday(1640),cam=zoom(540,970,1.0+.03*(t-roof_),540,860) if t<dodge else zoom(690,930,1.28+.03*(t-dodge),540,860) if t<little else zoom(540,970,1.06+.05*(t-little),540,860),**c)
    if t<wait_:                                                                      # what kind?
        s=sam_(540,-20,book=0,mouth=say(t,mk['gs3z'],'flat','soft'),turn=key(t,.1,(A['gs3z']-.35,.5,.35)),lx=key(t,-.2,(A['gs3z']-.4,.8,.12)),ly=key(t,.6,(A['gs3z']-.4,0,.12)),o=blink(t,[quiet+.5,E('gs3z')+.6])*.95,by=-10,bq=13,rot=key(t,-3,(A['gs3z']-.35,2,.4)))
        return svg(roofday()+s,cam=zoom(540,870,1.5+.07*(t-quiet),540,860),**c)
    if t<cold: return svg(roofday()+max__(540,150,mt=-.5,ml=-.8,mm=say(t,mk['gm8z'],'flat','flat'),mo=blink(t,[at('gm8z','why')-.1])*1.0,mb=key(t,-3,(at('gm8z','why'),-9,.15)),mq=11,mr=0)+ledgeday(1640),cam=zoom(540,890,1.42+.07*(t-wait_),540,860),**c)
    if t<alone:                                                                      # if you get there first
        ff=at('gs4z','if')-.1; s=sam_(540,-20,book=0,mouth=say(t,mk['gs4z'],'flat','flat'),turn=key(t,.5,(ff,.2,.25)),lx=key(t,.8,(ff,.55,.1)),ly=0,o=blink(t,[shut,ff])*.72,by=key(t,-6,(shut,5,.12)),bq=key(t,10,(shut,-4,.12)),rot=0)
        q=s5((t-shut)/.1); bk=reach('sam',540,-20,1,640,1420,GRS)[0]+g(samsbook(0,0,.46),f'translate(540 {1360+14*math.sin(q*3.14):.0f}) rotate(4)')+fist(642,1410,-60,SKS,.96)
        return svg(roofday()+s+bk+ledgeday(1700),cam=zoom(540,960,1.24+.10*s5((t-ff)/1.6),540,860),**c)
    if t<lock:                                                                       # twenty-two percent of who
        k=pop(t,alone+.3); pc=min(22,14+int(max(0,t-at('gm9z','remembers')-.1)/.11)); m=max__(540,170,mt=key(t,-.6,(whoof,0,.4)),ml=key(t,-.85,(whoof-.05,0,.12)),mv=key(t,0,(at('gm9z','thought'),.4,.1),(whoof-.05,0,.12)),mm=say(t,mk['gm9z'],'flat','flat'),mo=blink(t,[at('gm9z','thought'),whoof])*.95,mb=-6,mq=11,mr=0)
        return svg(roofday()+m+ledgeday(1560),top=card(12,pc,k=k) if k else '',cam=zoom(540,960,1.05+.20*s5((t-alone)/6),540,860),**c)
    cu=s5((t-cook)/.25); s=sam_(540,-20,book=0,mouth=say(t,mk['gs5z'],'flat','smile'),turn=0,lx=0,ly=0,o=blink(t,[lock+.55,cook])*.92,by=key(t,0,(A['gs5z']-.1,-9,.15)),bq=key(t,4,(A['gs5z']-.1,0,.15)),rot=key(t,0,(A['gs5z']-.1,3,.25)))
    ck=halfcookie(720,1250+400*(1-cu),-8,.72)+reach('sam',540,-20,1,720,1330+400*(1-cu),GRS)[0]+fist(720,1310+400*(1-cu),-20,SKS,.98) if cu>0 else ''
    return svg(lockerdoor(g(hall()+s+ck,'translate(40 -110) scale(.92)')),cam=zoom(540,840,1.0+.05*s5((t-lock)/3.5),540,840),**c)
def sound():
    m=Mix(T)
    for n,a in A.items(): m.voice(n,a,.095)
    for k in (me,no,good,mine,almost,what,said,roof_,wait_,cold): m.whoosh(k-.05,.18,.03,2600)
    m.thud(no+.2,.10)
    for i in range(3): m.tick(days+.15+.1*i,i%2,.03)
    for a,b in ((hair,mine),(hood,almost),(pen_,behind)): m.scratch(a+.05,b-.15,.024)
    m.boom(behind,.30); m.boom(ohno,.16); m.whoosh(hide+.3,.25,.05,2600)
    d=what-dream; u=m.U(d)
    for f,g_ in ((392,.010),(523.3,.008),(659.3,.006)): m.put(np.sin(2*np.pi*f*u+.6*np.sin(2*np.pi*.4*u))*np.minimum(1,u/.6)*np.minimum(1,(d-u)/.5),dream,g_)
    m.whoosh(dream-.25,.6,.06,1500)
    a=nob
    while a<what-.1: m.tick(a,int((a-nob)*2)%2,.035); a+=.5
    m.whoosh(came+.05,.35,.05,1200); m.boom(mx,.42); m.boom(gone,.2)
    d=wait_-quiet; u=m.U(d)
    for f,g_ in ((174.6,.013),(261.6,.010)): m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.5)*np.minimum(1,(d-u)/.4),quiet,g_)
    m.thud(shut,.34); m.boom(alone,.12)
    for i in range(8): m.blip(at('gm9z','remembers')+.1+.11*i,.026)
    m.boom(whoof+.1,.22); u=m.U(.5); m.put(m.air(.5,900)*np.sin(np.pi*u/.5),lock-.05,.03); m.thud(lock+.08,.22); m.tick(lock+.12,0,.06); m.whoosh(cook,.25,.05,2400); m.boom(cook+.25,.40); return m.out
K='me no days good hair mine hood almost pen_ behind ohno hide dream bday nob came door_ asked what said mx stun gone roof_ dodge little quiet wait_ cold shut alone whoof lock cook'.split()
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills': json.dump([frame(float(x)) for x in sys.argv[2].split(',')],open('/tmp/q.json','w'))
    else:
        N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': w=int(sys.argv[2]); n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            print({k:round(globals()[k],2) for k in K}); z=[0]+[globals()[k] for k in K]+[T]
            print(','.join(f'{(a+(b-a)*.6):.2f}' for a,b in zip(z,z[1:])))
