"""Episode 4: the best day. One timeline drives the voices, captions, sounds and pictures."""
from props4 import *; from show import *; import sys
R=Track('h1 h2 e1 h3 e2 e3 h4 e4 e5 h5 e6 e7 e8 h6 e9 h1b h7 e10 e11 e12 h8'.split()); A=R.A; E=R.end; at=R.at
SM=json.load(open(V+'song.meta.json')); ON=SM['on']
def after(n,p,k): R.put(n,E(p)+k)
R.put('h1',.0); after('h2','h1',.05); after('e1','h2',.40); after('h3','e1',.10); after('e2','h3',.05); after('e3','e2',.30); after('h4','e3',.0); after('e4','h4',.45)
after('e5','e4',1.0); after('h5','e5',1.35); after('e6','h5',.55); after('e7','e6',.35); after('e8','e7',.35); HU=E('e8')+.35; R.put('h6',HU+ON[7]+.1); after('e9','h6',.25); after('h1b','e9',.25)
flip=E('h1b')+.02; R.put('h7',flip+1.75); after('e10','h7',.30); after('e11','e10',.85); after('e12','e11',.75); after('h8','e12',.45); T=E('h8')+2.5
BLUE='#9CCBFF'; C=R.captions({k:BLUE for k in ('h1','h3','h4','h5','h6','h1b','h7','h8')})
for c in C: c[2]=c[2].replace('ideaaaa','idea')
C+=[[HU+.05,HU+ON[7]-.4,'mm-mm, mm-mm…',BLUE]]; C.sort(key=lambda x:x[0])
for i,c in enumerate(C):
    if abs(c[0]-A['h1b'])<4 and c[1]>flip-.6 and c[0]<flip: c[2]=c[2].replace('forget','for—'); c[1]=min(c[1],flip-.3)
mk={n:R.mouths(n,r) for n,r in (('h1','smile'),('h3','smile'),('h4','open'),('h5','open'),('h6','smile'),('h1b','open'),('h7','none'),('e10','flat'),('h8','none'))}
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
def clk(ck,cc,k): return f'<g transform="translate(540 210) scale({k})"><rect x="-330" y="-92" width="660" height="184" rx="34" fill="#0B0A16" stroke="#2B2846" stroke-width="8"/><text x="0" y="50" text-anchor="middle" font-family="PM" font-size="138" fill="{cc}" stroke="{cc}" stroke-width="3">{ck}</text></g>' if k>0 else ''
def note_(t,a,x,y,n=7,col=BLUE,k=.9):
    L=[]
    for i in range(n):
        u=(t-a-ON[i])/1.1
        if 0<=u<1: L.append((x+30*u*(1+.6*(i%3))+(i%2)*46,y-230*s5(u)-(i%3)*26,k*(.55+.45*min(1,u*6)),(-12,10,-4)[i%3],min(1,(1-u)*3)))
    return notes(L,col)
# cuts
cam0=A['h2']-.03; hall1=A['e1']-.2; asked=at('e1','asked')-.05; mia1=A['h3']-.05; lst=at('h3','list')-.12; known=A['e2']-.04; hill0=A['e3']-.12; go=A['h4']-.08
bth=A['e4']-.15; FL=[at('e4','take')+.15,at('e4','picture')+.35,at('e4','blinks')+.35,at('e4','us')+.05]; stp=FL[3]+.75
gs=A['e5']-.15; gclose=at('e5','look')-.05; ghonk=E('e5')+.45; mh=A['h5']-.04; won=A['e6']-.12; walk_=A['e7']-.08; snort=at('e7','laughed')-.35; sw=at('e7','and',1)-.05
rf=A['e8']-.12; dark=flip; look2=A['h7']-.12; e10=A['e10']-.05; bed=A['e11']-.2; only=at('e11','and')-.05; cd_=at('e11','remembers')-.2; hall2=A['e12']-.12; see=at('e12','but')-.06; wait_=at('e12','waiting'); h8=A['h8']-.06; pic=at('h8','why')-.06; you=at('h8','with')-.35; end_=E('h8')+1.75
HD=[(go+2.0,1),(stp+.35,2),(won+.35,3)]
def hd_(t):
    n=sum(t>=a for a,_ in HD); k=pop(t,HD[n-1][0]) if n else 1; return hud(n,k if n else 1)
TN=('#4E9AA0','#F0DFC0')
POCK=strip(880,1480,9,.22)
def night(o): return f'<rect x="-500" y="-400" width="2100" height="2900" fill="#080A24" opacity="{o:.2f}"/>'
def frame(t):
    c=R.cap(t); br=f'translate(0 {.7*math.sin(t*1.5):.2f})'
    if t<hall1:                                                                      # four minutes left
        sp=t<cam0; sec=int(t); ck=f'2:59:{min(59,sec+4):02d}'; bite=at('h1','never')
        mi=mia_(778,110,mouth=say(t,mk['h1'],'open','smile'),turn=key(t,.7,(bite-.1,.2,.3),(cam0,.65,.3)),lx=key(t,.8,(bite-.1,.1,.15),(cam0,-.3,.2)),ly=key(t,-.3,(bite-.1,-.9,.2)),o=1.02*blink(t,[1.75,5.6]),by=-7,bq=1,rot=key(t,4,(.7,-3,.3),(bite,5,.4)))
        m=max__(302,110,mB=br,mt=key(t,.7,(cam0+.1,-.68,.3)),ml=key(t,.95,(cam0+.07,-.1,.1)),mv=key(t,.2,(cam0+.07,0,.1)),mm='soft' if t<cam0+.75 else 'flat',mo=blink(t,[cam0+.08,cam0+2.2])*key(t,1,(cam0+.9,.82,.2)),mb=key(t,-3,(cam0+.2,1,.2)),mq=key(t,2,(cam0+.2,5,.2)),mr=2)
        z=key(t,1,(cam0+.1,1.2,.6)); return svg(roof()+mi+POCK+m+half(548,1392,0,.66)+ledge(),top=clk(ck,'#FFB65C',pop(t,.12) if t<1 else 1),cam=zoom(key(t,540,(cam0+.1,450,.6)),1300,z,540,1300),**c)
    if t<lst:                                                                        # this morning, at the lockers
        aft=t>=mia1; ask=t>=asked
        mi=mia_(778,110,flip=0 if t<asked+.15 else 1,mouth=say(t,mk['h3'],'none','smile') if aft else 'none' if ask else 'calm',turn=.7 if t<asked+.15 else key(t,.7,(at('h3','weird')-.3,.2,.2),(at('h3','but'),.7,.2)),lx=key(t,.8,(at('h3','weird')-.35,-.9,.1),(at('h3','but')-.03,.8,.1)),ly=key(t,-.2,(at('h3','weird')-.35,.6,.1),(at('h3','but')-.03,-.3,.1)),o=blink(t,[asked+.12,mia1+2.4]),by=key(t,0,(asked+1.2,-9,.2)),bq=key(t,2,(mia1+.2,5,.2)),rot=key(t,0,(mia1+.6,-5,.3),(at('h3','but'),4,.3)))
        m=max__(302,110,mB=br,mt=key(t,-.68,(asked-.1,.75,.3)),ml=key(t,-.1,(asked-.12,.95,.1)),mv=key(t,0,(asked-.12,.2,.1)),mm=('flat' if t<asked else ('small' if int(t*8)%2 else 'soft') if t<E('e1')+.05 else 'soft'),mo=blink(t,[hall1+1.6,asked-.1,mia1+1.5]),mb=key(t,-1,(asked+.3,-6,.3)),mq=2,mr=key(t,0,(asked,4,.3)))
        z=key(t,1.0,(mia1,1.28,.35)); return svg(hall(sam=.55,tone=TN)+locker()+mi+m,cam=zoom(key(t,540,(mia1,620,.35)),key(t,800,(mia1,930,.35)),z,540,800),**c)
    if t<known: z=1+.07*s5((t-lst)/1.6); return svg(wood()+thelist(0,540,820+1500*(1-s5((t-lst+.05)/.28))),cam=zoom(540,850,z,540,850),**c)
    if t<hill0:
        w=at('e2','we')-.05; m=max__(560,90,mB=br,mt=key(t,.5,(at('e2','was')-.1,-.6,.3)),ml=key(t,.6,(at('e2','was')-.13,-.1,.1)),mv=key(t,.4,(at('e2','was')-.13,0,.1)),mm='soft',mo=blink(t,[at('e2','was')-.12])*key(t,.95,(w,.8,.3)),mb=-2,mq=3,mr=3)
        return svg(hall(tone=TN)+m,cam=zoom(560,930,1.14+.08*s5((t-known)/4),540,800),**c)
    if t<go:                                                                         # the big hill
        u=t-hill0; big=at('e3','biggest'); lean=key(t,0,(go-.4,8,.4))
        mi=mia_(790,90,mouth='smile' if t<big-.2 else 'ee',turn=.1,lx=.35,ly=key(t,.1,(big-.2,.9,.2)),o=key(t,1,(big-.1,1.12,.2)),by=key(t,-3,(big-.1,-12,.2)),bq=key(t,0,(big-.1,6,.2)),rot=key(t,0,(big,-5,.3)))
        m=max__(302,90,mt=.3,ml=.5,mv=.3,mm='open',mo=1,mb=-7,mq=0,mr=5)
        return svg(hilltop()+g(mi+m,f'rotate({lean:.1f} 540 1900)')+g(tray(),f'translate(540 {1700+30*math.sin(u*2):.0f}) scale(.98)')+'<path d="M-400 1800 C200 1770 800 1775 1500 1800 V2700 H-400Z" fill="#5F9A55" stroke="%s" stroke-width="7"/>'%INK,top=hd_(t),cam=(0,0,1),**c)
    if t<bth:                                                                        # ...was a terrible idea
        u=t-go; b=16*math.sin(u*23)+9*math.sin(u*37); r=19+2.2*math.sin(u*17)
        ms=say(t,mk['h4'],'open','open'); la=t>at('h4','ideaaaa')+.75
        people=P(mia_(800,0,mouth=ms if not la else ('open' if int(u*8)%2 else 'ah'),turn=.3,lx=.6,o=-1 if la else 1.12,by=-14,bq=4,rot=-9)+max__(330,0,mm='open' if int(u*6)%3 else 'ah',mo=-1 if la else 1.05,mt=.3,ml=.4,mb=-9,mr=-6),.66,-380,-1085)
        s=slope(u)+g(tray(0)+'<clipPath id="trc"><rect x="-900" y="-1600" width="1800" height="1660"/></clipPath><g clip-path="url(#trc)">'+people+'</g>'+tray(),f'translate({500+20*math.sin(u*3):.0f} {1215+b:.0f}) rotate({r:.1f})')
        ln=''.join(f'<path d="M{(i*337-u*3400)%1700-300:.0f} {200+i*190} l260 94" stroke="#fff" stroke-width="10" opacity=".75"/>' for i in range(7))
        return svg(s+ln,top=hd_(t),**c)
    if t<stp:                                                                        # nobody blinks
        k=max(0,sum(t>=f for f in FL)-1); f=FL[k] if t>=FL[0] else -9; fl=max(0,1-(t-f)/.28) if t>=f else 0
        if t<FL[0]: s=booth(3)
        else: s=booth(k,k==3)
        z=1.04 if t<FL[0] else 1.04+.03*s5((t-f)/.6)
        return svg(s,top=flash(.85*fl)+hd_(t),cam=zoom(540,900,z,540,860),**c)
    if t<gs: u=t-stp; return svg(wood()+strip(540,930-1700*(1-s5(u/.35)),4,.98),top=hd_(t) if u>.3 else '',**c)
    if t<won:                                                                        # the goose
        hk=ghonk<=t<ghonk+.42; my=t>=mh; j=5*math.sin(t*60)*(hk or mh<=t<mh+.7); tight=t>=gclose
        gone=s5((t-mh-.75)/.5)
        go_=goose(300,1430,2.0,look=1,honk=hk,blink_=mh+.12<t<mh+.75) if gone<=0 else g(goose(0,0,2.0,look=1),f'translate({300-1100*gone:.0f} {1430+12*math.sin(t*20):.0f}) scale(-1 1)')
        mi=mia_(820,0,mouth='flat' if not my else ('ah' if t<mh+.6 else 'flat'),turn=.9,lx=1,ly=.0,bq=key(t,-7,(gclose+.4,-10,.3)),by=key(t,3,(gclose+.4,9,.3),(mh,-4,.08)),o=key(t,.85,(gclose+.4,.55,.5),(mh,1.1,.08)),rot=key(t,0,(gclose+.3,4,.6),(mh,9,.1),(mh+.8,2,.3)))
        k=pop(t,ghonk); tx=f'<g transform="translate(330 480) rotate(-8) scale({k})"><text text-anchor="middle" font-family="PX" font-size="130" fill="#fff" stroke="{INK}" stroke-width="28" paint-order="stroke">HONK</text></g>' if hk else ''
        if my and t<mh+1.0: tx=f'<g transform="translate(560 480) rotate(5) scale({pop(t,mh)})"><text text-anchor="middle" font-family="PX" font-size="230" fill="{BLUE}" stroke="{INK}" stroke-width="36" paint-order="stroke">HONK!</text></g>'
        z=key(t,1.0,(gclose,1.3,2.4),(mh,1.0,.12)); q=zoom(key(t,540,(gclose,560,2.4),(mh,540,.12)),key(t,800,(gclose,930,2.4),(mh,800,.12)),z,540,800)
        return svg(pond()+go_+mi,top=hd_(t)+tx,cam=(q[0]+j,q[1],z),**{**c,**(dict(cap='') if my else {})})
    if t<walk_:
        u=t-won; mi=mia_(778,110,mouth='smile',turn=.1,lx=0,o=key(t,.8,(won+.3,1,.2)),by=-5,bq=-3,rot=key(t,-4,(won+.3,2,.3)))
        m=max__(302,110,mt=.8,ml=.95,mv=.1,mm='open',mo=1.08,mb=-10,mq=2,mr=5); return svg(pond()+m+mi,top=hd_(t),cam=zoom(540,850,1.08,540,800),**c)
    if t<snort:                                                                      # walking home, not asking anymore
        bob=lambda k:9*abs(math.sin(t*5+k)); s=street()
        mi=mia_(778,110,mouth='smile' if int(t*5)%3 else 'open',turn=.75,lx=.9,ly=-.2,o=1,by=-5,rot=key(t,2,(walk_+1.6,6,.5)))
        m=max__(302,110,mt=.75,ml=.95,mv=.15,mm='soft',mo=blink(t,[walk_+1.5]),mb=-4,mr=3)
        return svg(s+g(mi,f'translate(0 {-bob(1):.1f})')+g(m,f'translate(0 {-bob(0):.1f})'),top=hd_(t),cam=zoom(560+30*(t-walk_),800,1.04,540,800),**c)
    if t<sw:
        L=at('e7','laughed'); sn=at('e7','snorted'); bob=10*abs(math.sin((t-L)*13))
        k=pop(t,sn-.05); tx=f'<g transform="translate(560 420) rotate(-7) scale({k})"><text text-anchor="middle" font-family="PX" font-size="180" fill="#FFD766" stroke="{INK}" stroke-width="30" paint-order="stroke">SNRK!</text></g>' if k else ''
        return svg('<rect x="-500" width="2100" height="2300" fill="#E58F86"/><circle cx="540" cy="940" r="640" fill="#F0B49A"/>'+mia_(540,-40+bob,mouth='open' if int((t-L)*13/math.pi)%2 else 'ah',turn=.1,lx=.1,o=-1,by=-6,bq=-1,rot=key(t,-6,(sn-.05,8,.15)))+tx,cam=zoom(540,1000,1.22,540,880),**c)
    if t<rf:                                                                         # half of her sandwich
        gv=s5((t-sw)/.45); m=max__(302,110,mt=.75,ml=.8,mv=key(t,.2,(sw+.2,.9,.2)),mm='soft',mo=key(t,1,(sw+.9,.85,.3))*blink(t,[sw+.95]),mb=-6,mq=5,mr=key(t,2,(sw+.8,6,.4)))
        mi=mia_(778,110,mouth='smile',turn=.75,lx=.9,ly=key(t,.6,(sw+.7,-.2,.2)),o=1,by=-4,rot=3)
        x=760-260*gv; hd=arm(f'M655 1700 C670 1610 {x+150:.0f} 1520 {x+50:.0f} 1400','#475488',96,1)+half(x,1300,-6,.95)+fist(x+30,1392,-70,SKM,.84)
        return svg(street()+m+mi+hd,top=hd_(t),cam=zoom(540,900,1.1,540,800),**c)
    if t<bed:                                                                        # the roof
        off=t-flip; gone=off>=0; hu=HU<=t<HU+ON[7]; s6=A['h6']-.05; hop=A['e9']; nv=A['h1b']-.05
        lit=99 if not gone else 0; dk=0 if not gone else .9 if off<.30 else .22*(1-s5((off-.3)/1.2))
        if t<HU+.0 and t<A['h6']-3: ck='2:58:41'
        a=A['h6']; rem=max(0,flip-t); ck='3:03:00' if gone else f'3:02:{max(0,int(60-rem-.001)):02d}'
        cl=clk(ck,'#FF4A4A' if gone else '#FFB65C',(1.18-.18*s5(off/.35)) if gone else pop(t,a)) if t>=a else hud(3) if t<E('e8')-.5 else hud(4,pop(t,E('e8')-.5))
        if off>3.2: cl=''
        tight=look2<=t
        if not gone:
            ms='calm' if hu else say(t,mk['h6'],'smile','smile') if s6<=t<hop else say(t,mk['h1b'],'smile','open') if t>=nv else 'smile'
            mi=mia_(778,110,mouth=ms,turn=key(t,.15,(s6+.2,.7,.3),(hop+.3,.2,.4),(nv,.7,.2)),lx=key(t,.0,(s6+.15,.85,.1),(hop+.3,.0,.1),(nv-.03,.85,.1)),ly=key(t,-.9,(s6+.15,-.3,.1),(hop+.3,-.9,.2),(nv-.03,-.3,.1)),o=(1.0 if not hu else .8)*blink(t,[rf+1.6,s6+.15,hop+1.9,nv-.05]),by=-5,bq=2,rot=(4*(1 if int((t-HU)/.66)%2 else -1) if hu else key(t,-3,(s6+.2,4,.4),(nv,6,.2))))
            m=max__(302,110,mB=br,mt=key(t,.3,(HU+.4,.75,.3),(hop+.1,.1,.4),(nv,.7,.2)),ml=key(t,.2,(HU+.35,.95,.1),(hop+.1,.2,.1),(nv-.03,.95,.1)),mv=key(t,-.8,(HU+.35,.2,.1),(hop+.1,-.8,.2),(nv-.03,.2,.1)),mm='soft',mo=blink(t,[HU+.33,s6+1.8,hop+1.5])*.98,mb=-4,mq=key(t,3,(hop+.6,6,.5)),mr=3)
        else:
            g2=t>=e10; ms='open' if off<.32 else say(t,mk['h7'],'none','none')
            mi=mia_(778,110,mouth=ms,turn=key(t,.7,(flip+.9,.1,.35),(look2-.1,.75,.3)),lx=key(t,.85,(flip+.85,-.7,.1),(flip+1.35,.85,.12)),ly=key(t,-.3,(flip+.85,.3,.1),(flip+1.35,-.3,.1)),o=blink(t,[flip+.45])*key(t,1,(flip+1.4,1.14,.15)),pr=.7,by=key(t,-5,(flip+.7,-11,.3)),bq=key(t,2,(flip+.7,7,.3)),rot=key(t,6,(flip+.6,-2,.4),(look2,-5,.3)))
            m=max__(302+-10*s5((off-2)/1),110,mB=br,mt=key(t,.7,(e10+.9,-.2,.4)),ml=key(t,.95,(e10+.95,.1,.1)),mv=key(t,.2,(e10+.95,.8,.2)),mm='soft' if off<.8 else ('small' if g2 and any(a<=t<b for _,a,b in R.words('e10')) and int(t*7)%2 else 'flat' if off<2.6 else 'frown'),mo=blink(t,[e10+.9])*key(t,1,(flip+.8,.85,.4)),mb=key(t,-4,(flip+.6,1,.4)),mq=key(t,3,(flip+.6,8,.4)),mr=key(t,3,(e10+.9,8,.5)))
        s=roof(lit)+mi+POCK+m+half(548,1392,0,.66)+ledge()+(note_(t,HU,820,720) if hu else '')+(night(dk) if dk>.01 else '')
        z=key(t,1.0,(s6,1.12,3.5),(nv,1.24,.9),(flip+.33,1.0,.05),(e10,1.14,1.6)); return svg(s,top=cl,cam=zoom(key(t,540,(e10,480,1.6)),1300,z,540,1300),**c)
    if t<hall2:                                                                      # the only one who has it
        cd=pop(t,cd_); n=3 if t<cd_+.5 else 2 if t<cd_+.8 else 1
        m=max_(180,key(t,170,(only,190,1.)),mB=br,mt=key(t,.75,(only,-.6,.5)),ml=key(t,.9,(only-.03,-.1,.12)),mv=key(t,-.1,(only-.03,.0,.1)),mm='flat' if t<cd_ else 'frown',mo=blink(t,[bed+1.5,only-.03,cd_+.6])*.82,mb=1,mq=7,mr=key(t,-2,(only,4,.6)))
        return svg(bedroom(0,1)+m,top=card(18,n,k=cd) if cd else '',cam=zoom(560,930,1.04+.08*s5((t-bed)/5.5),540,800),**c)
    if t<h8:                                                                         # waiting for him
        if t<see:
            u=t-hall2; b=10*abs(math.sin(u*4.2)); m=max__(420+60*u,150-b,mB='',mt=.4,ml=.5,mv=.9,mm='flat',mo=blink(t,[hall2+1.4])*.68,mq=6,mb=2,mr=9); return svg(hall(shift=int(-90*u),tone=TN)+m,**c)
        rv=s5((t-see-.1)/.7); st_=at('e12','already')
        mi=mia_(778,110,mouth='none',turn=.75,lx=.9,ly=-.3,o=blink(t,[wait_])*1.05,by=-6,bq=6,rot=key(t,0,(wait_,3,.3)),front=g(strip(0,0,6,.31),'translate(330 1258)')+fist(326,1420,-10,SKM,.9))
        m=max__(302,130,mB=br,mt=.75,ml=key(t,.5,(see+.3,.95,.1)),mv=key(t,.8,(see+.3,.2,.1)),mm='flat' if t<wait_ else 'small',mo=key(t,.7,(see+.3,1.12,.12)),mb=key(t,1,(see+.3,-11,.15)),mq=key(t,6,(see+.3,3,.2)),mr=key(t,9,(see+.3,2,.25)))
        return svg(hall(sam=.55,tone=TN)+mi+m,cam=zoom(540+100*(1-rv)*-1,950,1.0+.05*s5((t-see)/3),540,800),**c)
    if t<pic:
        w=at('h8','you')-.03; mi=mia_(600,30,mouth=say(t,mk['h8'],'none','none'),turn=key(t,.5,(w,.1,.3)),lx=key(t,.7,(w,.1,.1)),ly=key(t,-.2,(at('h8','but')-.05,.95,.2)),o=1.02*blink(t,[h8+.9]),by=-6,bq=6,rot=key(t,0,(at('h8','but'),-4,.3)),front=g(strip(0,0,5,.30),'translate(355 1265)')+fist(272,1385,70,SKM,.9)+fist(424,1378,-70,SKM,.9,-1))
        return svg(hall(sam=.55,tone=TN)+mi,cam=zoom(590,1010,1.2+.05*s5((t-h8)/3),540,800),**c)
    if t<end_:                                                                       # look at the last one
        z=1.0+.05*s5((t-pic)/2.4); p=s5((t-you)/1.9)
        return svg(wood('#4E9AA0','#458D93')+strip(540,700,3,.98)+fist(352,1245,70,SKM,1.4)+fist(720,1228,-70,SKM,1.4,-1),cam=zoom(540-14*p,800+305*p,z+1.75*p,540,800),**c)
    return svg('<rect width="1080" height="1920" fill="#0B0A16"/>',**c)
def sound():
    m=Mix(T); raw={}
    def clip(n,a,s=0,e=None,rms=.08,fade=.05):
        if n not in raw: raw[n]=np.fromfile(V+n+'.f32',np.float32).astype(float)
        x=raw[n]; q=rms/np.sqrt((x[np.abs(x)>.02]**2).mean()); x=(x[int(s*SR):int(e*SR) if e else None]*q).copy(); k=int(fade*SR); x[-k:]*=np.linspace(1,0,k); m.put(x,a)
    for n,a in A.items(): m.voice(n,a,.11 if n in('h4','h5') else .095)
    def crickets(a,b,gn=.006):
        t=a
        while t<b-.4: 
            for j in range(3): u=m.U(.045); m.put(np.sin(2*np.pi*4300*u)*np.sin(np.pi*u/.045),t+j*.06,gn)
            t+=.55+.35*m.rng.random()
    crickets(.1,hall1); crickets(rf,flip-.05)
    m.tick(.14,1,.05); m.ding(hall1,.03); m.whoosh(lst-.05,.3,.05,2600); m.ding(hill0,.03)
    d=bth-go; u=m.U(d); m.put(m.air(d,900)*np.minimum(1,u/.12)*np.minimum(1,(d-u)/.15)*(.8+.2*np.sin(2*np.pi*5*u)),go,.055); m.whoosh(go-.15,.5,.07,1500)
    for k in range(5): m.thud(go+.35+k*.55,.10)
    for a,_ in HD: m.blip(a,.08)
    m.blip(E('e8')-.5,.08)
    for f in FL: m.tick(f-.01,1,.10); m.tick(f+.06,0,.07); m.whoosh(f,.22,.03,4000)
    m.whoosh(stp,.35,.06,2200); m.honk(ghonk,.10,320,.36); m.thud(mh,.12)
    for k in range(5): m.thud(mh+.8+k*.1,.07)
    m.ding(won,.05); m.ding(won+.12,.04)
    L=at('e7','snorted'); u=m.U(.34); m.put(m.air(.34,700)*(.5+.5*np.sign(np.sin(2*np.pi*46*u)))*np.sin(np.pi*u/.34),L-.05,.07)
    clip('hum',HU,0,ON[7],.055,.15)
    for k in (3,2,1): m.tick(flip-k,1,.035)
    m.boom(flip,.36); m.tick(flip+.32,1,.05)
    for f,g_ in ((110,.03),(164.8,.018),(233.1,.012)): u=m.U(3.4); m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.7)*np.minimum(1,(3.4-u)/1.6),flip+.4,g_)
    m.ding(bed,.03); m.blip(cd_,.06); m.tick(cd_+.5,1,.05); m.tick(cd_+.8,1,.05); m.ding(hall2,.03); m.whoosh(pic-.06,.25,.04,2600)
    for f,g_ in ((98,.035),(146.8,.02),(207.6,.014)): u=m.U(2.0); m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.8)*np.minimum(1,(2.0-u)/.12),you+.3,g_)
    m.thud(end_,.25)
    return m.out
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills':
        q=[float(x) for x in sys.argv[2].split(',')]; json.dump([frame(x) for x in q],open('/tmp/q.json','w'))
    else:
        w=int(sys.argv[2]) if len(sys.argv)>2 else 0; N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()}); print([(round(a,2),s) for a,b,s,c in C])
            print({k:round(globals()[k],2) for k in 'cam0 hall1 asked mia1 lst known hill0 go bth stp gs gclose ghonk mh won walk_ snort sw rf HU flip look2 e10 bed only cd_ hall2 see wait_ h8 pic you end_'.split()},[round(f,2) for f in FL])
