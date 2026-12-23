"""Episode 5: trying to beat 3:03. Starts in the middle, no recap, one new thing every few seconds."""
from props5 import *; from show import *; import sys
R=Track('n1 p1 p2 n2 p3 p4 n3 p5 n4 q1b n5 q2 n6a n6b n7 n8 n9 q3b p6 p7 p8 p9'.split()); A=R.A; E=R.end; at=R.at
def after(n,p,k): R.put(n,E(p)+k)
R.put('n1',.0); after('p1','n1',.0); after('p2','p1',.05); after('n2','p2',.0); after('p3','n2',-.02); after('p4','p3',.85); after('n3','p4',.65); after('p5','n3',.1)
after('n4','p5',.1); after('q1b','n4',.05); after('n5','q1b',.0); after('q2','n5',-.05); after('n6a','q2',.35); after('n6b','n6a',.1); flip=A['n6b']+1.75
R.put('n7',flip+1.25); after('n8','n7',.25); after('n9','n8',1.0); after('q3b','n9',.45); after('p6','q3b',1.1); after('p7','p6',.1); after('p8','p7',.15); after('p9','p8',.35); T=E('p9')+1.5
BLUE='#9CCBFF'; C=R.captions({k:BLUE for k in A if k[0]=='n'})
for c in C:
    if c[2]=='Twenty three.': c[2]='Twenty-three.'
# the chant: one word at a time, and the last one never finishes
C=[c for c in C if not A['n6b']-.05<=c[0]<flip]; ws=R.words('n6b')
for i,(w,a,b) in enumerate(ws): C.append([a,(ws[i+1][1]-.05 if i<len(ws)-1 else flip-.32),'Ma—' if i==len(ws)-1 else 'Max.',BLUE])
C.sort(key=lambda c:c[0]); R.C=C
mk={n:R.mouths(n,r) for n,r in (('n1','smile'),('n2','open'),('n3','smile'),('n4','none'),('q1b','flat'),('n5','none'),('q2','soft'),('n6a','flat'),('n6b','open'),('n7','smile'),('n8','none'),('n9','none'),('q3b','flat'))}
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
def clk(ck,cc,k): return f'<g transform="translate(540 210) scale({k})"><rect x="-330" y="-92" width="660" height="184" rx="34" fill="#0B0A16" stroke="#2B2846" stroke-width="8"/><text x="0" y="50" text-anchor="middle" font-family="PM" font-size="138" fill="{cc}" stroke="{cc}" stroke-width="3">{ck}</text></g>' if k>0 else ''
# cuts
p1=A['p1']-.06; gear=at('p1','tonight')-.05; cof=A['p2']-.05; ncl=A['n2']-.05; shout=at('n2','max',1)-.05; wr=A['p3']-.05; evy=at('p3','everything')-.1; both=E('p3')+.0; tp=A['p4']-.05; rr=at('p4','tape')-.05; sm=A['n3']-.12; ph=A['p5']-.05; bel=at('p5','so')-.05
qt=A['n4']-.05; q23=A['q1b']-.05; kp=A['n5']-.05; w_=A['q2']-.05; six=A['n6a']-.15; ch=A['n6b']-.08; ta=A['n8']-.08; pk=E('n8')+.25; who=A['n9']-.05; nob=E('n9')+.12; rip=E('q3b')+.45; al=A['p6']-.06; cd_=at('p6','slow')-.1; rc=A['p7']-.05; three=at('p7','three')-.05; paid=at('p7','already')-.05; two=at('p7','and')-.05; bk=A['p8']-.05; tr=at('p8','try')-.08; ask=A['p9']-.05; emp=at('p9','sitting')-.1
JUMP=[(0,'1:03'),(cof,'1:18'),(wr,'1:40'),(tp,'2:05'),(ph,'2:20'),(qt,'2:41')]
def clock(t):
    if t>=flip: return clk('3:03:00','#FF4A4A',1.18-.18*s5((t-flip)/.35)) if t<ta else ''
    if t>=six: return clk(f'3:02:{max(0,int(60-(flip-t)-.001)):02d}','#FFB65C',pop(t,six)*(1+.10*(max(0,1-((flip-t)%1)*0-((t-flip)%1)/.3)) if t>ch else 1))
    a,h=[j for j in JUMP if t>=j[0]][-1]; return clk(f'{h}:{int(12+t)%60:02d}','#FFB65C',1 if a==0 else pop(t,a))
def stick(o=1,k=1.): return note5(rot=6,x=20,y=-128,k=.92*k,flip=-1) if o else ''
def cups(n,full=1): return ''.join(creamers(x,y,h) for x,y,h in ((265,1486,3),(845,1486,2),(345,1486,2),(762,1486,1))[:n-2])+mug(130,1440,.72,full)+mug(960,1436,.72,full)     # one mug each, whatever else piles up
def duo(t,mi,m,n=2,sam=1,on=1,sip=0,front='',cup=0,full=1): return diner(sam,on,sip,cup)+mi+m+front+cups(n,full)+tabletop()
def frame(t):
    c=R.cap(t); br=f'translate(0 {.7*math.sin(t*1.5):.2f})'; ck=clock(t); mx=lambda **k:max__(302,130,mB=br,**k); mi_=lambda **k:mia_(778,130,**k)
    if t<p1:                                                                         # it's on my face
        sl=s5(t/.10); q=1+.05*max(0,1-abs(t-.14)/.06)
        mi=mi_(mouth=say(t,mk['n1'],'smile','smile'),turn=key(t,.35,(2.45,.1,.2)),lx=key(t,.6,(.75,-.0,.1),(2.4,.0,.1)),ly=key(t,-.7,(.8,.0,.12),(2.45,-.95,.12)),o=1.02*blink(t,[.85]),by=-7,bq=0,rot=key(t,4,(.12,-3,.08),(2.4,4,.25)),extra=stick(1,(1.35-.35*sl)*q))
        m=mx(mt=.75,ml=.95,mv=.1,mm='flat' if t<1.7 else 'soft',mo=blink(t,[1.6]),mb=-3,mq=4,mr=2)
        return svg(duo(t,mi,m),top=ck,cam=zoom(690,1010,1.42+.05*s5(t/3.5),540,860),**c)
    if t<gear:                                                                       # one line of what's at stake
        f=at('p1','forgets'); mi=mi_(mouth='smile',turn=.75,lx=.7,ly=.7,o=1,by=-4,rot=8,extra=stick())
        m=mx(mt=-.6,ml=-.1,mv=0,mm='flat' if t<at('p1','exist')+.4 else 'soft',mo=blink(t,[p1+1.3]),mb=0,mq=key(t,3,(f,7,.3)),mr=key(t,1,(f,4,.4)))
        return svg(duo(t,mi,m),top=ck,cam=zoom(450,980,1.22+.08*s5((t-p1)/4),540,820),**c)
    if t<cof:                                                                        # weapons
        k=[pop(t,gear+.02+.22*i) for i in range(4)]
        return svg(formica()+g(cup(0,0,1.15),f'translate(300 560) scale({k[0]:.2f})')+g(marker(0,0,-24,1.5),f'translate(770 560) scale({k[1]:.2f})')+g(roll(0,0,1.05,-10),f'translate(300 1130) scale({k[2]:.2f})')+g(note5(rot=6,k=1.7),f'translate(800 1130) scale({k[3]:.2f})'),top=ck,**c)
    if t<ncl:                                                                        # step one
        n=2+min(4,int(max(0,t-at('p2','coffee')+.05)/.13)); mi=mi_(mouth='calm',turn=.2,lx=0,ly=0,o=key(t,.9,(at('p2','coffee')+.2,1.15,.3)),by=key(t,-2,(at('p2','coffee')+.2,-12,.3)),extra=stick(),rot=0)
        m=mx(mt=.75,ml=.95,mv=.1,mm='flat',mo=blink(t,[cof+.6]),mb=-3,mr=3); return svg(duo(t,mi,m,n,sip=1),top=ck,cam=zoom(540,960,1.06,540,860),**c)
    if t<wr:                                                                         # I can hear the lights
        sh_=t>=shout; j=(3 if not sh_ else 8)*math.sin(t*(70 if sh_ else 52)); z=1.62 if not sh_ else 1.95
        mi=mi_(mouth=say(t,mk['n2'],'small','open'),turn=.1 if not sh_ else 0,lx=(.9 if int(t*2.6)%2 else -.9) if not sh_ else 0,ly=-.8 if not sh_ else 0,o=1.22 if sh_ else 1.14,pr=.55,by=-14,bq=4,rot=key(t,-5,(shout,3,.1)),extra=stick())
        m=mx(mt=.7,ml=.9,mv=.2,mm='flat',mo=1,mb=-8,mr=-4); return svg(duo(t,mi,m,6),top=ck,cam=zoom(772+j,1055,z,540,880),**c)
    if t<both:                                                                       # step two
        n=1+min(5,int(max(0,t-at('p3','two'))/.36)); return svg(everything(n),top=ck,cam=zoom(540,900,1+.05*s5((t-wr)/3),540,900),**c)
    if t<tp:                                                                         # everything
        mi=mi_(mouth='smile',turn=.7,lx=.95,ly=-.5,o=1,by=-6,rot=4,extra=stick())
        m=mx(mt=-.2,ml=0,mv=-.95 if t<both+.45 else 0,mm='flat',mo=blink(t,[both+.45])*.9,mb=1,mq=1,mr=0); st=note5('THIS','GUY',-5,1.02,350,735+130)
        return svg(duo(t,mi,m,6)+'' if 0 else diner()+mi+m+st+cups(6)+tabletop(),top=ck,cam=zoom(470,900,1.3,540,780),**c)
    if t<sm:                                                                         # step three
        if t<rr: 
            mi=mi_(mouth='smile',turn=.3,lx=.4,ly=.3,o=1,by=-8,bq=-3,rot=-3,extra=stick()); m=mx(mt=.7,ml=.9,mv=.3,mm='flat',mo=1.08,mb=-9,mr=-2); lf=s5((t-tp)/.2)
            return svg(diner()+mi+m+cups(6)+roll(545,1385+400*(1-lf),.56,-98)+fist(590,1450+400*(1-lf),-20,SKM,.9)+tabletop(),top=ck,cam=zoom(560,1000,1.1,540,840),**c)
        w=min(1,(t-rr)/.55); return svg(formica()+g(taped(590,1330),'translate(540 860) scale(1.9) translate(-590 -1420)')+g(roll(0,0,.95,-10+300*w),f'translate({200+680*w:.0f} {1010-60*math.sin(w*3.1):.0f})'),top=ck,**c)
    if t<ph:                                                                         # I still can't leave
        lv=at('n3','leave'); u=6*math.sin(t*16)*(lv<=t<lv+.5); mi=mi_(mouth=say(t,mk['n3'],'smile','smile'),turn=key(t,.7,(lv,.8,.2)),lx=.9,ly=key(t,.6,(at('n3','you'),-.3,.15)),o=key(t,1,(lv,.82,.2)),by=-5,bq=-3,rot=key(t,-3,(lv,6,.25)),extra=stick())
        m=mx(mt=.7,ml=key(t,.5,(at('n3','i',1),.95,.1)),mv=key(t,.95,(at('n3','i',1),.1,.1)),mm='flat' if t<lv else 'soft',mo=blink(t,[sm+1]),mb=-6,mr=2)
        return svg(diner(sip=1)+mi+m+cups(4)+taped(590,1310,jx=u)+tabletop(),top=ck,cam=zoom(570,1010,1.12,540,850),**c)
    if t<bel: return svg(formica()+strip(540,930+1500*(1-s5((t-ph)/.25)),3,.9),top=ck,cam=zoom(540,900+120*s5((t-ph-.4)/1.8),1+.35*s5((t-ph-.4)/1.8),540,900),**c)
    if t<qt:
        ac=at('p5','actually')-.05; mi=mi_(mouth='smile',turn=key(t,.4,(ac,.75,.25)),lx=key(t,.2,(ac-.03,.95,.1)),ly=key(t,.8,(ac-.03,-.4,.1)),o=blink(t,[ac-.02]),by=-5,rot=key(t,3,(ac,6,.3)),extra=stick())
        m=mx(mt=key(t,-.6,(ac+.5,.7,.3)),ml=key(t,-.1,(ac+.47,.95,.1)),mv=0,mm='soft',mo=blink(t,[bel+.9]),mb=-4,mq=4,mr=2)
        return svg(diner()+mi+m+cups(4)+taped(590,1330)+tabletop(),top=ck,cam=zoom(530,970,1.12+.05*s5((t-bel)/3),540,820),**c)
    if t<six:                                                                        # the quiet part
        onmax=q23<=t<kp or t>=w_; jt=at('n5','keep')
        mi=mi_(mouth=say(t,mk['n5'] if t>=kp else mk['n4'],'none','none') if t<w_ else 'smile',turn=.75,lx=key(t,.9,(jt-.5,.2,.12),(jt,.95,.12)),ly=key(t,-.3,(jt-.5,.7,.12),(jt,-.4,.12)),o=blink(t,[qt+1,kp+1.3]),by=-6,bq=key(t,2,(kp,6,.2),(w_+1.6,0,.3)),rot=key(t,2,(qt+.8,6,.4),(w_+2,-3,.4)),extra=stick())
        wm=at('q2','worth')
        m=mx(mt=key(t,.7,(q23+.1,-.1,.3),(kp,.6,.3),(w_+.2,.0,.3),(wm,.75,.3)),ml=key(t,.95,(q23+.05,.1,.1),(kp,.9,.1),(w_+.15,-.1,.1),(wm,.95,.1)),mv=key(t,0,(q23+.05,.8,.1),(kp,.1,.1),(w_+.15,.7,.1),(wm,0,.1)),mm=say(t,mk['q2'],'soft','soft') if t>=w_ else say(t,mk['q1b'],'soft','flat') if t>=q23 else 'soft',mo=blink(t,[q23+.03,kp+1,wm-.02]),mb=-3,mq=key(t,3,(q23,6,.3)),mr=key(t,2,(q23,6,.4),(kp,2,.4),(w_,6,.4),(wm,0,.4)))
        cx=key(t,680,(q23-.05,430,.22),(kp-.05,680,.22),(w_-.05,430,.22),(wm+.35,540,.6)); z=key(t,1.25,(wm+.35,1.12,.8)); return svg(diner(sip=t<q23,tilt=key(t,0,(kp+.4,7,.5),(w_+1.4,-5,.6)))+mi+m+cups(4,0)+taped(590,1330)+tabletop(),top=ck,cam=zoom(cx,1010,z,540,850),**c)
    if t<al:
        off=t-flip; gone=off>=0; dk=0 if not gone else .93 if off<.30 else .20*(1-s5((off-.3)/1.0))
        if not gone:
            n=sum(t>=a-.03 for _,a,_ in ws) if t>=ch else 0; pa=ws[n-1][1]-.03 if n else 0; hit=max(0,1-(t-pa)/.12) if n else 0
            mi=mi_(mouth=say(t,mk['n6b'],'open','ah') if t>=ch else say(t,mk['n6a'],'flat','flat'),turn=.75,lx=.95,ly=-.3,o=1.12 if t>=ch else blink(t,[six+.9])*1.05,by=-10,bq=key(t,6,(ch,-5,.15)),rot=(3 if n%2 else -2) if n else 1,extra=stick())
            m=mx(mt=.75,ml=.95,mv=.1,mm='flat' if t<ch else 'small',mo=1.06,mb=-9,mq=6,mr=1)
            z=1.1 if not n else 1.1+.10*n+.03*hit; return svg(diner(sip=0,tilt=key(t,-5,(ch-.4,6,.3)))+mi+m+cups(4,0)+taped(590,1330,jx=3*math.sin(t*40)*(t>ch))+tabletop(),top=ck,cam=zoom(560+14*n,1000+4*n,z,540,850),**c)
        sm_=off>.6
        if t>=nob: return svg(diner(0,1,cup=1)+mi_(mouth='none',turn=.3,lx=.2,ly=.6,o=1,by=-8,bq=5)+mx(mt=key(t,.5,(nob+.1,-.1,.4)),ml=key(t,.9,(nob+.1,-.1,.15)),mv=key(t,.1,(nob+.1,.85,.15)),mm=say(t,mk['q3b'],'flat','flat') if t<E('q3b')+.2 else 'frown',mo=.85*blink(t,[nob+.1]),mb=1,mq=8,mr=key(t,2,(nob+.2,8,.6)))+cups(4,0)+taped(590,1330,rip=s5((t-rip)/.14))+tabletop(),cam=zoom(key(t,430,(rip-.05,560,.12)),1000,key(t,1.42,(rip-.05,1.1,.12)),540,850),**c)
        if t>=who: 
            u=s5((t-who+.1)/.25); return svg(diner(0,1,cup=1)+g(note5(rot=0,k=3.3),f'translate(540 {880+500*(1-u):.0f}) rotate({-4+2*math.sin((t-who)*2):.1f})')+g(fist(0,0,60,SKM,1.9),f'translate(250 {1130+500*(1-u):.0f})')+g(fist(0,0,-60,SKM,1.9,-1),f'translate(830 {1130+500*(1-u):.0f})'),cam=(0,0,1),**c)
        pl=s5((t-pk)/.3) if t>=pk else 0
        lx=key(t,.0,(flip+.8,-.9,.12),(E('n7')+.05,.7,.1),(ta+1.3,.95,.12),(pk-.1,0,.1)); ly=key(t,0,(flip+.8,-.2,.12),(E('n7')+.05,.95,.1),(ta+1.3,-.4,.12),(pk-.1,-.95,.1))
        ms='ah' if off<.32 else say(t,mk['n8'],'none','none') if t>=ta else say(t,mk['n7'],'smile','smile')
        ex=stick() if pl==0 else ''; 
        mi=mi_(mouth=ms,turn=key(t,.75,(flip+.6,-.2,.35),(E('n7')+.05,.6,.2)),lx=lx,ly=ly,o=blink(t,[flip+.55,ta+.7])*key(t,1,(E('n7')+.05,1.12,.12)),by=key(t,-5,(E('n7')+.05,-12,.15)),bq=key(t,0,(E('n7')+.05,6,.15)),rot=key(t,0,(flip+.7,5,.3),(ta,-4,.3)),extra=ex)
        m=mx(mt=.75,ml=.95,mv=.1,mm='small' if off<.7 else 'flat' if t<ta else 'frown',mo=blink(t,[flip+1.6,ta+1])*key(t,1.06,(flip+1.1,.85,.4)),mb=key(t,-9,(flip+.9,0,.4)),mq=key(t,5,(flip+.9,8,.4)),mr=key(t,1,(flip+1.2,5,.6)))
        hand=(arm('M900 1720 C960 1600 980 1500 960 1400',JK,94)+fist(955,1330,8,SKM,HAND['mia'],-1)) if flip+1.1<t<E('n7')+.05 and 0 else ''
        pn=(arm(f'M930 1720 C980 1500 960 {1300-200*min(1,(t-pk)/.2):.0f} 850 {1180-150*pl:.0f}',JK,94)+note5(rot=8,x=800,y=960+30*pl,k=1.1)+fist(850,1040-20*pl,-40,SKM,HAND['mia'],-1)) if t>=pk else ''
        z=key(t,1.0,(flip+.6,1.12,.01),(flip+.9,1.24,2.2),(ta,1.12,.02)); return svg(diner(0,off>.45 and not .52<off<.6,cup=1)+mi+m+cups(4,0)+taped(590,1330)+pn+tabletop()+(night(dk) if dk>.01 else ''),top=ck,cam=zoom(key(t,560,(flip+.6,620,.01),(ta,570,.02)),1000,z,540,850),**c)
    if t<rc:                                                                         # alone in the booth
        k=pop(t,cd_); n=1
        m=mx(mt=key(t,.7,(al+1.6,-.6,.4)),ml=key(t,.95,(al+1.57,-.1,.1)),mv=key(t,.3,(al+1.57,0,.1)),mm='frown' if t<al+1.7 or t>cd_ else 'flat',mo=blink(t,[al+.9,al+1.57,cd_+.6])*.84,mb=1,mq=8,mr=key(t,4,(cd_,0,.4)))
        sc=napkin(800,1440,-6,'Max',.42); return svg(diner(0,1,cup=1)+m+cups(4,0)+sc+tabletop(),top=card(17,n,k=k) if k else '',cam=zoom(540,980,1.04+.06*s5((t-al)/5),540,830),**c)
    if t<two:
        u=s5((t-rc)/.3); w=(s5((t-three)/.35) if t>=three else 0)+(s5((t-paid-.1)/.16) if t>=paid+.1 else 0); return svg(formica()+cup(880,1500,.8,c='#E9E2D2')+receipt(540,760+1700*(1-u),-3,1.1,0,w),cam=zoom(540,800,1+.08*s5((t-rc)/4),540,820),**c)
    if t<bk:                                                                         # only two of us
        o2=at('p7','two'); m=mx(mt=key(t,-.1,(o2,-.6,.3)),ml=key(t,0,(o2-.03,-.1,.1)),mv=key(t,.9,(o2-.03,0,.1)),mm='flat',mo=key(t,.8,(o2-.03,1.1,.12))*blink(t,[o2-.1]),mb=key(t,1,(o2,-8,.2)),mq=4,mr=key(t,6,(o2,1,.3)))
        return svg(diner(0,1,cup=1)+m+cups(2,0)+g(receipt(0,0,8,.30),'translate(470 1480)')+fist(395,1440,60,MSK,.98)+tabletop(1560),cam=zoom(430,1000,1.26,540,820),**c)
    if t<ask:                                                                        # same pencil
        u=(t-bk-.15)/.4; sx=1 if u<0 else abs(math.cos(math.pi*min(1,u))); b=u>=.5
        w=0 if t<tr else (1+s5((t-at('p8','mom')+.05)/.15) if t>=at('p8','mom')-.05 else s5((t-tr)/.2))
        return svg(formica()+cup(880,1500,.8,c='#E9E2D2')+receipt(540,760,-3 if not b else 2,1.1,b,w if b else 2,max(.04,sx)),cam=zoom(540,830,1+.12*s5((t-tr+.2)/1.2),540,820),**c)
    bh=at('p9','who')-.05                                                            # go back and look
    if t<emp:
        z=key(t,1.15,(ask+.1,1.45,1.6),(bh,1.7,.25)); m=mx(mt=-.6,ml=-.1,mv=0,mm='flat',mo=key(t,1,(ask+.6,.85,.3),(bh,1.08,.12))*blink(t,[ask+.55]),mb=key(t,-1,(ask+.6,4,.3),(bh,-7,.15)),mq=3,mr=key(t,0,(ask+.3,4,.5)))
        return svg(diner(0,1,cup=1)+m+cups(2,0)+tabletop(),cam=zoom(400,960,z,540,800),**c)
    u=s5((t-emp)/1.6); m=mx(mt=.75,ml=.95,mv=-.4,mm='flat',mo=1.05,mb=-6,mq=5,mr=2)                # what he left
    return svg(diner(0,1,cup=1)+(m if t<emp else '')+(ghost(o=.62*s5((t-E('p9')-.35)/.12)) if E('p9')+.35<t<E('p9')+.8 and 0 else ''),cam=zoom(630,930,1.5+.9*u,540,840),**c)
def sound():
    m=Mix(T)
    for n,a in A.items(): m.voice(n,a,.105 if n in('n2','n6b') else .095)
    d=flip; u=m.U(d); m.put((np.sin(2*np.pi*120*u)+.4*np.sin(2*np.pi*240*u))*np.minimum(1,u/.3),0,.0035)      # the lights really do hum
    u=m.U(T-flip-.6); m.put((np.sin(2*np.pi*120*u)+.4*np.sin(2*np.pi*240*u))*np.minimum(1,u/.3),flip+.6,.0035)
    m.thud(.08,.22); m.tick(.09,1,.10)
    for i in range(4): m.blip(gear+.02+.22*i,.06)
    m.ding(cof,.04)
    for i in range(4): m.tick(at('p2','coffee')-.05+.13*(i+1),0,.09)
    u=m.U(shout-ncl); m.put((np.sin(2*np.pi*120*u)+.7*np.sin(2*np.pi*1200*u)*.3)*np.linspace(0,1,len(u)),ncl,.02); m.whoosh(shout-.08,.2,.05,2600)
    m.ding(wr,.04)
    for i in range(1,6): m.scratch(at('p3','two')+.36*i-.02,at('p3','two')+.36*i+.12,.03)
    m.whoosh(both-.06,.18,.05,3000); m.thud(both+.02,.10); m.ding(tp,.04)
    d=.62; u=m.U(d); m.put(m.air(d,2600)*(.6+.4*np.sign(np.sin(2*np.pi*38*u)))*np.minimum(1,u/.02)*np.minimum(1,(d-u)/.03),rr,.10)
    m.thud(sm+.02,.08); m.whoosh(ph-.02,.28,.05,2400)
    for a,_ in JUMP[1:]: m.tick(a+.02,1,.05)
    m.blip(six,.05); k=0
    while flip-k*.5>six+.2: m.tick(flip-k*.5,k%2,.045) if k else None; k+=1
    for i,(w,a,b) in enumerate(ws): m.thud(a-.02,.08+.03*i)
    d=flip-ch; u=m.U(d); m.put(np.sin(2*np.pi*(90*u+38*u*u))*(u/d)**2,ch,.06)
    m.boom(flip,.38); m.tick(flip+.46,1,.05); m.tick(flip+.61,1,.05)
    for f,g_ in ((110,.022),(164.8,.013)): u=m.U(3.6); m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.7)*np.minimum(1,(3.6-u)/1.6),ta,g_)
    u=m.U(.2); m.put(m.air(.2,3000)*np.exp(-u*14),pk+.02,.05); m.whoosh(who-.1,.25,.04,2600)
    d=.16; u=m.U(d); m.put(m.air(d,3400)*np.minimum(1,u/.01)*(1-u/d),rip-.02,.20); m.thud(rip+.02,.10)
    m.blip(cd_,.06); m.whoosh(rc-.02,.3,.05,2400); m.scratch(three,three+.33,.05); m.thud(paid+.12,.26); m.whoosh(bk+.13,.36,.05,3000); m.scratch(tr,tr+.25,.05); m.scratch(at('p8','mom')-.05,at('p8','mom')+.15,.05)
    for f,g_ in ((98,.03),(146.8,.018),(207.6,.012)): d=T-ask-.05; u=m.U(d); m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/1.5)*np.minimum(1,(d-u)/.15),ask,g_)
    m.tick(E('p9')+.5,0,.10)                                                       # a mug, put down
    return m.out
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills':
        q=[float(x) for x in sys.argv[2].split(',')]; json.dump([frame(x) for x in q],open('/tmp/q.json','w'))
    else:
        w=int(sys.argv[2]) if len(sys.argv)>2 else 0; N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            print({k:round(globals()[k],2) for k in 'p1 gear cof ncl shout wr evy both tp rr sm ph bel qt q23 kp w_ six ch flip ta pk who nob rip al cd_ rc three paid two bk tr ask emp'.split()}); print([(round(a,2),s) for a,b,s,c in C])
