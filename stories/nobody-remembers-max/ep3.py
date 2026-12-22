"""Episode 3: the sandwich song. One timeline drives the voices, captions, sounds and pictures."""
from props3 import *; from show import *; import sys
SM=json.load(open(V+'song.meta.json')); ON=SM['on']; BT=SM['beat']; SL=SM['len']
R=Track('c1 c2 c3 c4 k1 c5 c6 x1 a1 c7a c7b c8 k2'.split()); A=R.A; E=R.end; at=R.at
S0=.10; slam=S0+ON[7]-.12                                                    # cold open: half the song, then the window
R.put('c1',slam+.62); R.put('c2',E('c1')+.30); S1=E('c2')+.12; R.put('c3',S1+SL+.42); HM=E('c3')+.05
R.put('c4',HM+ON[6]+.75); R.put('k1',E('c4')+.12); R.put('c5',E('k1')+.75); R.put('c6',E('c5')+2.0); R.put('x1',E('c6')-.35); R.put('a1',E('x1')+.12)
R.put('c7a',E('a1')+.35); H1=E('c7a')+.45; R.put('c7b',H1+ON[7]+.12); H2=E('c7b')+.12; R.put('c8',H2+ON[7]-.1-(0)); R.put('k2',E('c8')+.25); H3=E('k2')+.75; T=H3+SL+.35
BLUE='#9CCBFF'; SONG='#FFE08A'; C=R.captions({'k1':BLUE,'a1':BLUE,'k2':BLUE})
LY=[(0,2,'Sandwich,'),(2,4,'sandwich,'),(4,7,'don’t be sad.'),(7,10,'You’re the best lunch'),(10,14,'I ever had!')]
def sung(a,rows,off=0): return [[a+ON[i]-off+.02,a+ON[j]-off-.34,s,SONG] for i,j,s in rows]
C+=sung(S0,LY[:3])+sung(S1,LY)+[[HM+.05,HM+ON[6]+.1,'mm-mm, mm-mm…',SONG],[H1+.05,H1+ON[7]-.45,'mm-mm, mm-mm…',BLUE],[H2+.05,H2+ON[7]-.55,'mm-mm, mm-mm…',BLUE],[H3+.05,H3+SL-.3,'mm-mm, mm-mm…',BLUE]]; C.sort(key=lambda x:x[0])
SY=['ah','ee','ah','ee','oh','ee','ah','oh','ee','ah','ah','ee','small','ah']
def sing(t,a,rest='soft',n=14):
    u=t-a; k=[i for i in range(n) if u>=ON[i]-.03]
    return rest if not k or u>ON[n]-.08 else SY[k[-1]]
def strum(t,a): u=(t-a)/BT; return math.cos(math.pi*u) if u>=0 else 1.
def beat(t,a,s=1): return s*(1 if int(max(0,t-a)/(2*BT))%2 else -1)
def note_(t,a,x,y,n=14,col='#FFD766',dx=60,k=1.):
    """a note jumps out on every syllable"""
    L=[]
    for i in range(n):
        u=(t-a-ON[i])/1.1
        if 0<=u<1: L.append((x+dx*u*(1+.6*(i%3))+(i%2)*46,y-230*s5(u)-ON[i]*0-(i%3)*26,k*(.55+.45*min(1,u*6)),(-12,10,-4)[i%3],min(1,(1-u)*3)))
    return notes(L,col)
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
def clk(ck,cc,k): return f'<g transform="translate(540 210) scale({k})"><rect x="-330" y="-92" width="660" height="184" rx="34" fill="#0B0A16" stroke="#2B2846" stroke-width="8"/><text x="0" y="50" text-anchor="middle" font-family="PM" font-size="138" fill="{cc}" stroke="{cc}" stroke-width="3">{ck}</text></g>' if k>0 else ''
def maxu(x,s,st=0,uk=1,fret=0,**k): return max__(x,s,**k)+g(playing(st,uk,fret),f'translate({x-352} {s})')
def shake(t,a,n=9): u=t-a; return (0,0) if not 0<=u<.3 else (n*math.sin(u*70)*(1-u/.3),n*.8*math.sin(u*90)*(1-u/.3))
# cuts
bed=at('c1','but')-.3; pap=at('c1','it')-.08; back=at('c1','and')-.12; one=at('c1','only'); band0=A['c2']-.1; swc=at('c2',"it's")-.05; good=at('c2','and',1)-.05; conc=S1-.10
yard0=A['c3']-.12; window=at('c3','window'); bus0=at('c3','i',1)-.08; gym0=at('c3','i',2)-.08; until=at('c3','until'); took=at('c3','took'); hum0=at('c3','and')-.06
mob0=A['c4']-.12; look_=at('c4','and')-.05; k1=A['k1']; three=A['c5']-.45; flip=at('c5','three',1)+.05; again=at('c5','stranger'); hall0=A['c6']-.12
x1=A['x1']; a1=A['a1']; turn=A['c7a']-.02; walk=at('c7a','turned'); h1=H1; whip=A['c8']-.06; stop_=at('c8','stopped'); quiet=at('c8','quiet'); k2=A['k2']; cardt=H3-.35; dark_=T-1.55
mk1,ma1,mx1,mk2=R.mouths('k1','flat'),R.mouths('a1'),R.mouths('x1','soft'),R.mouths('k2','none')
def mob(t,mad,wave=0,mia_k=None):
    """everybody, at one size, before and after 3:03"""
    e=dict(mouth='flat',bq=-9,by=4,lx=-.1,o=.86) if mad else dict(mouth='smile',bq=2,by=-5,lx=-.1,o=1.02); w=lambda i:14*math.sin((t-flip)*7+i) if wave else 0
    up=s5((t-wave)/.3) if wave else 0; hd=lambda x,y,sk,i,k=1.,f=1:(arm(f'M{x-f*40} {y+640} C{x} {y+400} {x+6} {y+200} {x} {y+70}',{0:'#5B7A56',1:'#A68A58',2:'#A8455A',3:'#A8334A',4:'#8E7CC3',5:'#4C6E9E'}[i],100)+palm(x,y+20,w(i),sk,k,f)) if up else ''
    rise=(1-up)*700
    bk=teacher_(300,-330,**{**e,'mouth':'frown' if mad else 'smile'})+sheriff_(780,-360,**e)+mom_(1230,-350,wm='flat' if mad else 'smile',wq=-9 if mad else 3,wb=5 if mad else -4,wl=.6,wo=.9)+pal('D',1650,-330,**{**e,'mouth':'small' if mad else 'smile'})
    sg=placard(300,120,-4,['NO MORE','SANDWICH','SONG'],.92,stick=1100)+placard(1010,60,2,['MAKE IT','STOP'],.92,stick=1200)+placard(1490,100,4,['PLEASE.'],.92,'#FFF6DF','#33406A',stick=1200)
    mk={**e,**(mia_k or {})}
    fr=pal('A',360,110,**e)+pal('B',1440,110,**{**e,'mouth':'frown' if mad else 'smile'})+mia_(900,120,**mk)
    fh=g(hd(610,900,'#C98B63',1,1.05)+hd(1440,960,'#EDB493',2,1.),f'translate(0 {rise:.0f})')
    ff=g(hd(1190,1130,'#F3C6A2',5,.95)+hd(130,1130,'#F0C09A',4,.95,-1),f'translate(0 {rise:.0f})')
    return P(sg+(fh if up else '')+bk+(ff if up else '')+fr,.62,0,360)
def night(o): return f'<rect x="-300" y="-300" width="1700" height="2700" fill="#0D1138" opacity="{o:.2f}"/>'
def frame(t):
    c=R.cap(t); br=f'translate(0 {.7*math.sin(t*1.5):.2f})'
    if t<bed:                                                                        # under her window
        sh_=s5((t-slam+.06)/.08); done=t>=slam; sx,sy=shake(t,slam,12); after=t>slam+.55
        mi=P(mia_(0,0,mouth='flat' if t<slam-.5 else 'small',turn=.6,lx=.8,ly=.9,o=.8,bq=-8,by=5,rot=key(t,0,(slam-.35,5,.2))),.62,775,-230)
        m=maxu(0,0,strum(t,S0) if not done else 0,mB='',mt=key(t,.8,(slam+.45,-.68,.3)),ml=key(t,.95,(slam+.42,-.1,.1)),mv=key(t,-.9,(slam+.42,0,.1)),mm=sing(t,S0,'soft',7) if not done else ('small' if t<slam+.5 else 'flat'),mo=blink(t,[slam+.44,slam+2.4])*(1 if t<slam else 1.1 if t<slam+.4 else .88),mb=key(t,-7,(slam,-12,.06),(slam+.45,0,.2)),mq=key(t,0,(slam+.45,4,.2)),mr=(beat(t,S0,3) if not done else 1))
        lit=1+int(t>S0+.9)+int(t>S0+1.6)+int(t>slam-.1); s=yard(mi if not done else mi+f'<rect x="560" y="120" width="430" height="560" fill="#E2674E" opacity="{sh_:.2f}"/><path d="M640 140V660M730 140V660M820 140V660M910 140V660" stroke="#B94A38" stroke-width="16"/>',sh_,lit)
        z=key(t,1.0,(slam+.5,1.28,.7)); q=zoom(key(t,540,(slam+.5,400,.7)),key(t,800,(slam+.5,900,.7)),z,540,800)
        return svg(s+P(m,.72,290,330)+note_(t,S0,520,650,7,dx=70,k=.95)*(t<slam+.3)+bushes(),cam=(q[0]+sx,q[1]+sy,z),**c)
    if t<pap:                                                                        # somebody left a clue
        hd=s5((t-at('c1','left')+.1)/.3); m=max_(180,60,mB=br,mt=key(t,-.68,(at('c1','clue'),.1,.3)),ml=key(t,-.1,(at('c1','clue')-.05,0,.1)),mv=key(t,0,(at('c1','clue')-.05,.8,.1)),mm='flat',mo=blink(t,[bed+.6,at('c1','clue')-.04])*.95,mb=-3,mq=2)
        return svg(bedroom(0,1)+m+g(paper(540,1400,-3,PAPER,99,back=0,crease=1,stain=1)+fist(352,1460,70,MSK,HAND['max'])+fist(728,1442,-70,MSK,HAND['max'],-1),f'translate(0 {900*(1-hd):.0f})'),cam=zoom(540,1000,1.1,540,860),**c)
    if t<back: z=1+.12*s5((t-pap)/2); return svg(wood()+paper(540,860,3,1.08,99,back=1,song=(1,1,1),crease=1,stain=1),cam=zoom(560,850,z,540,850),**c)
    if t<band0:                                                                      # the only song it could be
        pan=s5((t-one-.25)/.6); wall=g(f'<path d="M0 -190V-120" stroke="{INK}" stroke-width="10"/><circle cy="-196" r="13" fill="#C4CCD8" stroke="{INK}" stroke-width="5"/>','translate(1330 480)')+uke(1330,780,-82,1.25)+''.join(f'<path d="M{a} {b} q26 -16 52 0" stroke="#E8EDF8" stroke-width="5" fill="none" opacity=".8"/>' for a,b in ((1270,900),(1330,840),(1290,760)))
        m=max_(180,60,mB=br,mt=key(t,-.5,(one,.85,.35)),ml=key(t,0,(one-.05,1,.12)),mv=key(t,.2,(one-.05,-.2,.12)),mm='flat',mo=blink(t,[one-.02])*key(t,.9,(one+.3,.72,.4)),mq=4,mb=key(t,-2,(one+.3,2,.3)),mr=2)
        return svg(bedroom(0,1)+wall+m,cam=(520*pan-20,40,1),**c)
    if t<swc:                                                                        # six years old
        z=1.18+.05*s5((t-band0)/2.4); return svg(den()+kids(0,'smile',0,3)+stagebox(),cam=zoom(540,560,z,540,700),**c)
    if t<good: return svg(den()+stagebox()+stool(540,1500)+sandwich(540,1390,.8),cam=zoom(540,1310,1.95+.1*s5((t-swc)/1.6),540,900),**c)
    if t<conc:
        go=at('c2','goes')-.35; m=maxu(532,60,0,mB=br,mt=-.68,ml=-.1,mv=0,mm='flat' if t<go+.7 else 'soft',mo=blink(t,[good+.7,go])*.84,mq=4,mr=key(t,0,(go,-4,.25)),mb=key(t,1,(go,-6,.2)))
        return svg(bedroom(0,1)+m,cam=zoom(540,1040,1.0,540,880),**c)
    if t<yard0:                                                                      # the song
        u=t-S1; ms=sing(t,S1,'open'); hp=u>=ON[8]; tight=ON[4]-.04<=u<ON[7]-.04; r=beat(t,S1,5); hop=-12*abs(math.sin(math.pi*max(0,u)/(2*BT))) if 0<u<SL else 0
        fin=u>ON[13]; s=den()+kids(hop,ms,r if not fin else 0,-r if not fin else 0)+stagebox()+note_(t,S1,470,560,dx=20,k=.9)+stool(540,1500)+sandwich(540,1390-(14*abs(math.sin(math.pi*u/(2*BT))) if hp and not fin else 0),.8,hp)
        return svg(s,cam=zoom(540,1310,2.0,540,900) if tight else zoom(540,1310,1.7,540,900) if ON[8]-.02<=u<ON[10]-.03 else zoom(540,760,1.0+.04*s5(u/5),540,722),**c)
    U0=yard0+.12
    if t<bus0:                                                                       # outside her window, again
        hit=window+.42; f=(t-hit+.45)/.45; sx,sy=shake(t,hit,8)
        fly=shoe(760-300*f,520+430*f*f,-300*f) if 0<f<1 else shoe(470-60*(t-hit)/.3,960+700*((t-hit)/.45)**2,-300-160*(t-hit)) if 1<=f<2.4 else ''
        mi=P(mia_(0,0,mouth='flat' if t<hit-.45 else 'ah',turn=.6,lx=.8,ly=.9,o=.8,bq=-9,by=6),.62,775,-230)
        m=maxu(0,0,strum(t,U0) if t<hit else 0,mt=.8,ml=.95,mv=-.9,mm=sing(t,U0) if t<hit else 'ee',mo=1 if t<hit else -1,mb=-6,mr=beat(t,U0,3) if t<hit else -11)
        return svg(yard(mi,.0,5)+P(m,.72,290,330)+(note_(t,U0,520,650,dx=70,k=.95) if t<hit else '')+fly+bushes(),cam=(sx,sy,1),**c)
    if t<gym0:                                                                       # on the bus
        jo=5*math.sin(t*9); e=dict(bq=-9,by=5,lx=.0,ly=.7,o=.72)
        sam=f'<g fill="#5E6584" opacity=".8" transform="translate(1225 800)"><circle cx="0" cy="-60" r="118"/><path d="M-170 900 V240 C-160 110 -80 80 0 80 C80 80 160 110 170 240 V900Z"/></g>'
        kd=pal('A',300,-330,mouth='flat',**{**e,'lx':-.8})+sam+pal('B',860,-330,mouth='frown',**e)+pal('D',1560,-330,mouth='flat',**{**e,'lx':.9})
        m=maxu(900,290,strum(t,U0),mt=-.4,ml=-.1,mv=0,mm=sing(t,U0),mo=1,mb=-6,mr=beat(t,U0,4))
        return svg(bus(t)+P(kd,.6,0,150+jo)+seats(1000+jo)+P(m,.6,0,150+jo*1.2)+note_(t,U0,700,700,dx=60,k=.9)+seats(1590+jo,((540,'#2F574A'),(-60,'#2F574A'),(1140,'#2F574A')),560),**c)
    if t<hum0:                                                                       # in gym class
        gr=s5((t-until-.02)/.28); lift=s5((t-took+.02)/.42); gone=t>=took-.02; e=dict(mouth='flat',bq=-9,by=4,lx=.6,ly=.2,o=.85,rot=3)
        st=strum(t,U0) if t<until+.2 else 0; m=max__(420,20,mt=key(t,.0,(until+.2,.8,.2)),ml=key(t,-.1,(until+.18,1,.1)),mv=key(t,0,(until+.18,.4,.1),(took+.05,-1,.15)),mm=sing(t,U0) if t<until+.15 else 'small' if t<took+.7 else 'flat',mo=1.05,mb=key(t,-5,(until+.2,-9,.1),(took+.8,0,.2)),mq=key(t,0,(took+.6,6,.2)),mr=beat(t,U0,4) if t<until+.2 else key(t,2,(took+.05,-5,.3)))
        hands=g(playing(st,0),'translate(68 20)'); sz=seized(lift,gr)
        s=gym()+P(teacher_(1010,-20,**e)+m,.86,-60,60)
        return svg(s+P((sz+hands if not lift else hands+sz),.86,-60,60)+(note_(t,U0,560,640,dx=60) if t<until+.2 else ''),**c)
    if t<mob0:                                                                       # just the hum
        w=at('c3','hummed'); m=max__(420,20,mt=key(t,.1,(w-.15,-.68,.25)),ml=key(t,0,(w-.18,-.1,.1)),mv=0,mm='flat' if t<w-.05 else 'soft',mo=blink(t,[hum0+.5])*key(t,.9,(w,.62,.2)),mb=key(t,0,(w,-9,.15)),mq=key(t,5,(w,0,.2)),mr=beat(t,HM,5) if t>HM else 0)
        return svg(gym()+P(teacher_(1010,-20,mouth='flat' if t<w+.3 else 'frown',bq=key(t,-6,(w+.25,-10,.15)),by=key(t,0,(w+.25,7,.15)),lx=.7,o=key(t,.85,(w+.3,.6,.15)))+m+g(playing(0,0),'translate(68 20)')+seized(1),.86,-60,60)+note_(t,HM,470,640,dx=70),cam=zoom(420,780,1.25+.12*s5((t-hum0)/3),500,800),**c)
    if t<three:                                                                      # the whole town
        jab=0 if t>look_ else 9*abs(math.sin((t-mob0)*7)); tight=t>=look_; sp=t>=k1-.03
        mk=dict(mouth=say(t,mk1,'flat','flat') if sp else 'flat',turn=.05,lx=0,ly=0,o=key(t,.86,(k1-.3,.7,.15)),bq=-10,by=6,rot=key(t,0,(k1+.6,-3,.2),(at('k1','much')-.05,3,.15)))
        z=2.0+.25*s5((t-look_)/5); return svg(street()+g(mob(t,1,0,mk),f'translate(0 {-jab:.1f})')+('' if tight else bushes('#4E7F52')),cam=zoom(558,960,z,540,790) if tight else (0,0,1),**c)
    if t<hall0:                                                                      # 3:03, and nobody knows why they are holding signs
        off=t-flip; dk=off>=0 and off<.34; ck='3:03:00' if off>=0 else f'3:02:{min(59,max(57,int(60+off))):02d}'; w=again-.1
        s=street()+night(.62)+f'<g fill="#DDE3FF"><circle cx="120" cy="420" r="5"/><circle cx="330" cy="330" r="4"/></g>'+mob(t,off<0,w if t>=w else 0)+night(.14)+bushes('#2C5148')+(night(.93) if dk else '')
        return svg(s,top=clk(ck,'#FF4A4A' if off>=0 else '#FFB65C',1.18-.18*s5(off/.35) if off>=0 else pop(t,three+.05)),**c)
    # the hallway
    TN=('#4E9AA0','#F0DFC0'); away=t>=walk+.35 and t<whip
    if t<whip:
        fl=0 if t>=walk else 1; hu=(H1<=t<H1+ON[7]) or t>=H2; hs=H1 if t<H2 else H2; ms=say(t,ma1,'none','smile') if t>=a1 else 'none'
        mi=mia_(720,110,flip=fl,mouth='calm' if hu else ms if t<walk else 'calm',turn=.7 if fl else .75,lx=.9 if fl else .8,ly=-.35 if fl else -.2,o=blink(t,[x1+.4,walk-.05,walk+.05])*(1 if not hu else .8),by=0,bq=2,rot=(beat(t,hs,4) if hu else 0))
        if t<walk+.35:
            m=max_(-70,150,mB=br,mt=key(t,.3,(x1-.1,.7,.2),(turn,.2,.4)),ml=key(t,.5,(x1-.1,.95,.1),(turn+.1,.3,.2)),mv=key(t,.6,(x1-.1,.2,.1),(turn,.8,.3)),mm=say(t,mx1,'flat','soft') if t<a1+.3 else 'flat',mo=blink(t,[hall0+1.4,turn])*.7,mq=6,mb=1,mr=key(t,7,(x1-.1,3,.2),(turn+.1,8,.4)))
            return svg(hall(sam=.55,tone=TN)+locker()+mi+m,**c)
        u=t-walk-.35; hx=max(0,1-u/1.0); fz=t>=H1+.45; wo=at('c7b','humming'); xo=-150*s5(u/1.1); bob=10*abs(math.sin(u*7))*(u<1.1)
        m=max_(0,190,mt=key(t,.5,(H1+.5,.75,.2)),ml=key(t,.6,(H1+.45,-.95,.08)),mv=key(t,.8,(H1+.45,0,.08)),mm='flat' if not fz else 'none' if 'none' in toon3.MM else 'flat',mo=.7 if not fz else key(t,.7,(H1+.45,1.1,.1)),mb=key(t,1,(H1+.45,-11,.1)),mq=key(t,6,(H1+.45,2,.1)),mr=key(t,9,(H1+.45,2,.15)))
        s=hall(sam=.55,tone=TN)+locker()+mi+(note_(t,hs,770,720,7,BLUE,30,.9) if t>=H1 else '')+g(m,f'translate({640+xo:.0f} {bob:.1f}) scale(-1 1)')
        return svg(s,cam=zoom(key(t,540,(H1+.6,400,1.6)),key(t,800,(H1+.6,930,1.6)),key(t,1.0,(H1+.6,1.32,1.8)),540,800),**c)
    if t<k2-.06:                                                                     # where did you hear that
        hu=t<stop_-.02; q=t>=stop_
        mi=mia_(760,110,flip=0 if t<stop_+.25 else 1,mouth='calm' if hu else 'none',turn=.75 if t<stop_+.25 else key(t,.7,(quiet,.1,.5)),lx=.8 if t<stop_+.25 else key(t,.9,(quiet,.2,.3)),ly=-.2 if hu else key(t,-.3,(quiet,.9,.4)),o=key(t,.8,(stop_,1.12,.08),(quiet,.82,.4))*blink(t,[stop_+.25,quiet]),by=key(t,0,(stop_,-10,.1)),bq=key(t,2,(quiet,6,.4)),rot=beat(t,H2,4) if hu else 0)
        m=max_(-30,110,mt=.8,ml=1,mv=0,mm=('small' if int((t-A['c8'])*8)%2 else 'oh') if at('c8','where')-.04<t<at('c8','that')+.35 else 'flat',mo=1.1,mb=-9,mq=5,mr=key(t,-2,(at('c8','where')-.1,5,.12)))
        qz=s5((t-stop_-.3)/1.6); return svg(hall(sam=.55,tone=TN)+locker()+mi+(note_(t,H2,810,720,7,BLUE,30,.9) if hu else '')+m,cam=zoom(540+120*qz,800+60*qz,1+.22*qz,540,800),**c)
    if t<dark_:                                                                      # it makes me miss somebody
        ms_=at('k2','miss'); lo=t>=E('k2')+.2; hu=t>=H3
        HANDC=arm('M560 1262 C690 1440 560 1500 438 1350',JK,100,1)+fist(410,1306,-30,SKM,HAND['mia'],-1)
        mi=mia_(600,30,mouth=say(t,mk2,'none','none') if t<H3 else 'calm',turn=.1,lx=key(t,.1,(ms_,-.5,.4)),ly=key(t,.8,(ms_-.4,.1,.3),(E('k2')+.1,.8,.4)),o=key(t,.85,(ms_,.98,.3),(H3,.7,.4))*blink(t,[k2+1.3,ms_+1.1]),by=-4,bq=key(t,4,(ms_,8,.3)),rot=key(t,-4,(H3,-7,.6)),front=HANDC)
        cd=pop(t,cardt+.35); n=0 if t<cardt+1.1 else min(3,1+int((t-cardt-1.1)/.35)); kk=1+.10*max(0,1-abs(t-cardt-1.25)/.15)
        return svg(hall(sam=.55,tone=TN)+locker(900)+mi+(note_(t,H3,760,640,14,BLUE,30,.9) if hu else ''),top=card(19,n,k=cd*kk) if cd else '',cam=zoom(590,930,1.28+.14*s5((t-k2)/6),540,800),**c)
    return svg('<rect width="1080" height="1920" fill="#0B0A16"/>',top=card(19,3)+note_(t,H3,480,1060,14,BLUE,30,1.1),**c)
def sound():
    m=Mix(T); raw={}
    def clip(n,a,s=0,e=None,rms=.08,fade=.05):
        if n not in raw: raw[n]=np.fromfile(V+n+'.f32',np.float32).astype(float)
        x=raw[n]; q=rms/np.sqrt((x[np.abs(x)>.02]**2).mean()); x=x[int(s*SR):int(e*SR) if e else None]*q; k=int(fade*SR); x=x.copy(); x[-k:]*=np.linspace(1,0,k); m.put(x,a)
    clip('song',S0,0,slam-S0,.10,.03); clip('uke',S0,0,slam-S0+.02,.055,.03); m.thud(slam,.42); m.boom(slam,.12)
    for n,a in A.items(): m.voice(n,a)
    m.scratch(at('c1','left')-.1,at('c1','left')+.3,.016); m.whoosh(pap-.05,.25,.04,2600); m.whoosh(one+.25,.5,.03,1800); m.ding(band0)
    clip('song',S1,rms=.10); clip('uke',S1,rms=.055)
    U0=yard0+.12; hit=window+.42; clip('uke',U0,0,hit-U0,.03,.02); m.whoosh(hit-.4,.4,.06,1500); m.thud(hit,.34); clip('uke',bus0,0,gym0-bus0,.03,.03); clip('uke',gym0,0,until+.2-gym0,.03,.02)
    u=m.U(gym0-bus0); m.put(m.air(gym0-bus0,160)*np.minimum(1,u/.05)*np.minimum(1,(u[-1]-u)/.05),bus0,.030)
    m.whoosh(took-.06,.45,.07,1700); u=m.U(.5); m.put(sum(np.sin(2*np.pi*f*u) for f in (392,415,523))*np.exp(-u*9),until+.2,.05)
    clip('hum_max',HM,0,ON[7]+.2,.085,.25)
    d=look_-mob0; u=m.U(d); m.put(m.air(d,420)*np.minimum(1,u/.15)*np.minimum(1,(d-u)/.12)*(.7+.3*np.sin(2*np.pi*3.1*u)),mob0,.045)
    for k in range(4): m.thud(mob0+.35+k*.9,.10)
    for k in (.98,.5): m.tick(flip-k,1,.05)
    m.boom(flip,.34); m.tick(flip+.34,1,.06); m.blip(again-.08,.05); m.ding(hall0,.03)
    clip('hum',H1,0,ON[7],.075,.12); clip('hum',H2,0,stop_-H2,.05,.02); m.blip(cardt+.35); m.ding(cardt+1.1,.05); m.ding(cardt+1.45,.03); m.ding(cardt+1.8,.03)
    clip('hum',H3,rms=.075,fade=.3); u=m.U(SL); 
    return m.out
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills':
        q=[float(x) for x in sys.argv[2].split(',')]; json.dump([frame(x) for x in q],open('/tmp/q.json','w'))
    else:
        w=int(sys.argv[2]) if len(sys.argv)>2 else 0; N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()}); print([(round(a,2),s) for a,b,s,c in C])
            print({k:round(globals()[k],2) for k in 'S0 slam bed pap back one band0 swc good conc S1 yard0 window bus0 gym0 until took hum0 HM mob0 look_ k1 three flip again hall0 x1 a1 turn walk H1 H2 whip stop_ quiet k2 H3 cardt dark_'.split()})
