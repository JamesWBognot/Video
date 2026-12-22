"""Episode 2: the letter. One timeline drives the voices, captions, sounds and pictures."""
from props2 import *; from show import *; import sys
R=Track('hia a1 b1 b2a i1 m2 i2 m3 i3 b2b b3 b4 j1 b5a b5b b6 b7'.split()); A=R.A; E=R.end; at=R.at
HI=[0.,.6,1.2]; R.put('a1',1.74); R.put('b1',E('a1')+.12); R.put('b2a',E('b1')+.12); R.put('i1',E('b2a')-.35)
R.put('m2',E('i1')+.0); R.put('i2',E('m2')+.05); R.put('m3',E('i2')+.02); R.put('i3',E('m3')+.12); R.put('b2b',E('i3')+.35)
R.put('b3',E('b2b')+.25); R.put('b4',E('b3')+.35); R.put('j1',E('b4')+.02); R.put('b5a',E('j1')+.25); R.put('b5b',E('b5a')+.75); R.put('b6',E('b5b')+1.45); R.put('b7',E('b6')+.75); T=E('b7')+1.3
del R.W0['hia']; BLUE='#9CCBFF'; GOLD='#FFD766'
C=R.captions({'a1':BLUE,'j1':BLUE,'m2':GOLD,'m3':GOLD}); C+=[[a+.08,a+.4,'Hi!',BLUE] for a in HI]; C.sort()
mA,mJ,m2,m3=R.mouths('a1'),R.mouths('j1','open'),R.mouths('m2','none'),R.mouths('m3')
MEET=[(0.,17),(.6,18),(1.2,19),(1.74,20)]
# cuts
desk0=at('b1','so'); cheat=at('b1','cheat'); town0=A['b2a']-.05; flip=at('b2a','three',1)+.12; q0=A['i1']-.02; oh=at('i1','oh'); every=at('i1','every'); day=at('i1','day'); same=at('i1','same')
ask=A['m2']-.05; pics=at('m2','and'); eve=A['i2']-.03; shes=at('i2',"she's"); so=at('i2','so'); dark=at('i3','three',1)+.05; forg=at('i3','forgets'); note=A['b2b']-.12; still=at('b2b',"it's")
wrote=A['b3']-.1; dear=at('b3','dear')-.08; hate=at('b3','you',1)-.05; snort=at('b3','you',2)-.03; terr=at('b3','and')-.03; which=at('b3','which')-.04; hid=at('b3','and',1)-.04
opened=A['b4']-.15; watch=at('b4','and')-.02; read=at('b4','read')-.1; face=at('b4','and',1)-.05; climb=at('b4','then')-.02; yell=at('b4','and',2)-.03; j=A['j1']; spy=at('j1','spying')
loud=A['b5a']-.05; even=at('b5a','even')-.06; honk=E('b5a')+.06; last=A['b5b']-.04; posters=at('b5b','posters'); dug=A['b6']-.15; back=at('b6','and')-.03; three=at('b6','three')-.03; turn=at('b6','words')+.25; try_=at('b6','try'); you=A['b7']-.3; least=at('b7','at')
PO=[(at('b5b','last'),250,640,-5,.72),(at('b5b','bell'),800,760,4,.72),(at('b5b','there'),290,1210,3,.74),(posters-.04,770,1300,-4,.8)]
WORD=[x[1] for x in R.words('b3')][6:]            # when each word of the letter is said
# the letter uses the spoken words from Dear to geese
def badge(txt,k,y=190,w=560): return f'<g transform="translate(540 {y}) scale({k})"><rect x="{-w/2}" y="-76" width="{w}" height="150" rx="30" fill="#14122A" stroke="#FFD766" stroke-width="7"/><text x="0" y="28" text-anchor="middle" font-family="PX" font-size="80" fill="#FFD766">{txt}</text></g>' if k>0 else ''
def clk(ck,cc,k): return f'<g transform="translate(540 210) scale({k})"><rect x="-330" y="-92" width="660" height="184" rx="34" fill="#0B0A16" stroke="#2B2846" stroke-width="8"/><text x="0" y="50" text-anchor="middle" font-family="PM" font-size="138" fill="{cc}" stroke="{cc}" stroke-width="3">{ck}</text></g>' if k>0 else ''
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
def writing(t,on): return (7*math.sin(t*17),4*math.sin(t*23)) if on else (0,0)
def pencil(x,y): return f'<g transform="translate({x} {y}) rotate(38)"><path d="M-9 -150h18v150l-9 26-9-26z" fill="#F2B93B" stroke="{INK}" stroke-width="6"/><rect x="-9" y="-166" width="18" height="24" fill="#F0679A" stroke="{INK}" stroke-width="5"/></g>'
def deskshot(t,words,on,look=0,clock='1:47',**k):
    dx,dy=writing(t,on); 
    m=max_(-10,70,**{**dict(mt=.35,ml=.3,mv=1.05,mm='soft',mo=blink(t,[desk0+.9,wrote+.9])*.8,mb=0,mq=0,mr=5,my=4),**k})
    return bedroom(8)+m+desk(1,clock)+paper(600,1690,-5,.44,words)+arm(f'M530 1330 C{600+dx} 1370 {650+dx} 1460 {630+dx} {1560+dy}','#98693F',104,1)+pencil(596+dx,1628+dy)+fist(618+dx,1590+dy,4,MSK,.92)+LAMP
def reading(t,x=800,y=1300,k=.46,rot=3): return paper(x,y,rot,k,back=1)+fist(x-400*k*.98,y+60,70,WSK,.85)+fist(x+400*k*.98,y+50,-70,WSK,.85,-1)
def M(x,y,**k): return mias.pieces('E',x,y,**k)
def frame(t):
    c=R.cap(t); br=f'translate(0 {.7*math.sin(t*1.5):.2f})'
    if t<desk0-.06:                                                                  # meeting her, again and again
        k=[i for i,x in enumerate(MEET) if t>=x[0]][-1]; a,n=MEET[k]; hold=t>=E('a1'); u=t-a
        tone=[('#C97B5A','#EFE2CC'),('#6C86B8','#E9E3D2'),('#7FA06A','#EFE6CF'),('#4E9AA0','#F0DFC0')][k]
        ms=say(t,mA,'smile','smile') if k==3 else ('ah' if .1<u<.26 else 'ee' if .26<=u<.42 else 'smile')
        b_,bo,h=M(772,860,mouth=ms,turn=.7,lx=.9,ly=-.35,o=blink(t,[2.9,4.9,6.6])*.98,by=key(u,0,(.02,-7,.12)),bq=1,rot=key(u,-2,(0,3,.18)))
        tw=at('b1','met'); q=['soft','soft','flat','flat'][k]
        m=max_(-50,110,mB=br,ml=[.95,.95,.9,key(t,.8,(tw,-.1,.12))][k],mv=key(t,.3,(tw,0,.2)),mt=key(t,.7,(tw,-.6,.4)),mm=q,mo=[1,.92,.85,1][k]*(blink(t,[tw-.02,5.9])*.8 if k==3 else 1),mq=[2,3,4,key(t,5,(tw,-1,.3))][k],mr=key(t,2,(tw,-3,.4)) if k==3 else 2)
        tn=at('b1','twenty'); kk=pop(t,a-.12) if t<tn else 1+.14*max(0,1-abs(t-tn-.12)/.12)
        z=key(t,1.22,(tw,1.34,.6)); return svg(hall(shift=0,sam=.55,tone=tone)+g(b_+g(bo,'translate(430 90)')+h,'translate(0 150)')+m+g(sticker(),'translate(-50 110)'),top=badge(f'MEETING #{n}',kk,w=640),cam=zoom(key(t,540,(tw,470,.6)),700,z,540,700),**c)
    if t<town0:                                                                      # deciding to cheat
        return svg(deskshot(t,2,desk0+.2<t<cheat-.5,mt=key(t,.35,(cheat-.35,-.7,.35)),ml=key(t,.3,(cheat-.4,-.1,.1)),mv=key(t,1.05,(cheat-.4,0,.1)),mm='soft' if t<cheat-.1 else 'side',mb=key(t,0,(cheat-.1,-9,.2)),mq=key(t,0,(cheat-.1,-3,.2))),cam=zoom(480,1000,key(t,1.12,(cheat-.3,1.3,.45))),**c)
    if t<q0:                                                                         # 3:03 from the window
        off=t-flip; lit=8 if off<0 else max(0,7-int(off/.13)); left=max(0,flip-t); ck='3:03:00' if off>=0 else f'3:02:{min(59,int(60-left)):02d}'
        return svg(bedroom(lit)+f'<rect width="1080" height="2300" fill="#070922" opacity="{.0 if off<0 else .35*min(1,off/.9):.2f}"/>',top=clk(ck,'#FF4A4A' if off>=0 else '#FFB65C',1.18-.18*s5(off/.35) if off>=0 else pop(t,town0-.12)),cam=zoom(830,600,1.75+.12*s5((t-town0)/3.5),540,860),**c)
    if t<every-.05:                                                                  # you're probably wondering
        m=max_(180,110,mB=br,mt=key(t,-.68,(oh+.05,.3,.3)),ml=key(t,-.1,(oh,.75,.1),(oh+1.2,-.1,.1)),mv=0,mm='flat' if t<oh else 'side',mo=blink(t,[q0+1.5,oh-.02,oh+1.2])*.86,mb=key(t,0,(at('i1','kick')-.2,-9,.2),(oh,-3,.3)),mq=key(t,2,(oh,4,.3)),mr=key(t,-2,(oh,3,.3)))
        return svg(bedroom(0,1)+m,cam=zoom(540,980,1.06,540,980),**c)
    if t<ask or t<pics-.05:                                                          # mom in his doorway, every day
        n,a=(18,every-.05) if t<day-.05 else (19,day-.05) if t<same-.05 else (20,same-.05); u=t-a; sp=t>=ask
        p=parts(wB='translate(0 20)',wm=say(t,m2,'none') if sp else 'none',wt=key(t,.7,(ask+.4,.1,.35),(ask+1.1,.7,.3)),wl=key(t,.6,(ask+.35,-.5,.1),(ask+1.05,.9,.1)) if sp else [.5,-.3,.8][n-18],wv=.1 if sp else [.9,-.2,.2][n-18],wr=key(u,8,(0,3,.25)),wb=-5,wq=7,wo=blink(t,[ask+.36,ask+1.05]))
        m=max_(-200,240,mB=br,mt=.8,ml=.95,mv=-.4,mm='flat',mo=[1,.85,.7][n-18],mq=[4,2,-1][n-18],mr=[2,3,5][n-18])
        return svg(bedroom(0,1)+g(p.mom_body.replace('1540','2300'),'translate(0 20)')+p.mom_head+hoodie_(720,1330,.86)+fist(585,1212,20,'#EDB493',1.0)+fist(862,1212,-20,'#EDB493',1.0,-1)+m,top=badge(f'DAY {n}',pop(t,a-.12) if u<.3 else 1),cam=(0,60,1),**c)
    if t<eve: return svg(portrait(1.0+.1*s5((t-pics)/1.6)),**c)                       # why are you in my pictures
    if t<note:                                                                       # it gets late
        off=t-dark; dk=0 if off<0 else 1 if off<.32 else 1-s5((off-.32)/.12); tight=t>=so-.05 and t<A['i3']-.06; mx_=shes-.08<=t<so-.05
        gone=off>=0; mm_='soft' if not gone else 'flat' if off<.9 else 'frown'
        p=parts(t=t,mB=br,wB=f'translate(0 {.6*math.sin(t*1.4):.2f})',mt=key(t,.7,(dark+1.5,.2,.5)),ml=1 if t<dark+1.45 else .3,mv=key(t,-.25,(dark+1.45,.9,.15)),mm=mm_,mo=blink(t,[eve+1.3,shes+.7,dark+1.4])*key(t,.88,(dark+.5,.72,.3)),mb=key(t,-2,(dark+.4,2,.3)),mq=key(t,3,(dark+.4,7,.4)),
          wm=(say(t,m3,'smile','smile') if not gone else 'none'),wl=key(t,.7,(so+.2,.75,.1)),wv=.2,wt=.6,wr=key(t,7,(A['m3'],11,.4),(dark+.05,0,.15)),wx=key(t,6,(A['m3'],0,.4),(dark+.3,14,.2)),wo=(1.1 if 0<=off<1.4 else .95)*blink(t,[eve+2,so+.5,A['m3']+1.75,dark+1.6]),pr=1 if not gone else .6,wb=key(t,-3,(dark+.02,-10,.08)),wq=key(t,5,(dark,0,.1)),dk=dk)
        s=kitchen(p)+p.lamp+p.mom_body+p.mom_head+g(p.max_body,br)+p.max_head+p.mom_arm+p.table+g(p.max_arm,br)+p.bowl+p.light
        top='' ; ti='11:52' if t<shes-.08 else ''
        if off>=-1.1: top=clk('3:03:00' if gone else '3:02:59','#FF4A4A' if gone else '#FFB65C',(1.18-.18*s5(off/.35)) if gone else pop(t,dark-1.08))
        elif ti: top=clk(ti+' PM','#FFB65C',.86*pop(t,at('i2','gets')-.15)).replace('font-size="138"','font-size="112"')
        cam=(0,130,1) if not(tight or mx_) else zoom(750,800,1.72+.1*s5((t-so)/3.4),590,800) if tight else zoom(352,860,1.75,520,800)
        if t>=A['i3']-.06: cam=zoom(560,860,1.1,540,800)
        return svg(s,top=top,cam=cam,**c)
    if t<wrote-.02:                                                                  # writing stays
        d=s5((t-still+.1)/.35); w=at('b2b','write'); n=sum(t>=w+.16*i for i in range(3)); dx,dy=writing(t,w-.1<t<w+.75)
        px=[300,430,560,740][n]
        pg=f'<g transform="translate(540 820) rotate(-3) scale(1.06)"><path d="M-400 -300 H400 V300 H-400Z" fill="#FDFBF2" stroke="{INK}" stroke-width="8"/>'+''.join(f'<path d="M-380 {y}H380" stroke="#A9C4DE" stroke-width="4"/>' for y in (-190,-100,-10,80,170,250))+'<text x="-300" y="60" font-family="MH" font-size="132" fill="#26386E">'+''.join(f'<tspan fill-opacity="{int(i<n)}">{q} </tspan>' for i,q in enumerate(('I','was','here.')))+'</text></g>'
        hand=g(pencil(px+dx,900+dy)+arm(f'M1180 1500 C1000 1300 {px+260} 1080 {px+90+dx} {960+dy}','#98693F',150)+fist(px+50+dx,915+dy,-30,MSK,1.4),f'translate({700*s5((t-w-1.0)/.4):.0f} {300*s5((t-w-1.0)/.4):.0f})')
        night=f'<rect width="1080" height="2300" fill="#101440" opacity="{.42*(1-d):.3f}"/><path d="M700 0 L1080 0 V900 L300 2300 H-200Z" fill="#FFE9A8" opacity="{.38*d:.3f}"/>'
        return svg(wood()+pg+hand+night,top=clk('7:15 AM' if d>.5 else '3:03 AM','#FFE9A8' if d>.5 else '#FF4A4A',.86).replace('font-size="138"','font-size="112"'),**c)
    if t<dear: return svg(deskshot(t,0,t>wrote+.5,clock='1:48',mm='soft'),cam=zoom(480,1040,1.15),**c)
    if t<hate:                                                                       # the letter itself
        n=sum(t>=w-.05 for w in WORD[:11]); return svg(wood()+paper(540,1010,-2,1.18,min(11,n)),cam=zoom(520,800,1.3+.08*s5((t-dear)/4),540,740),**c)
    if t<snort:                                                                      # raisins
        rz=at('b3','raisins'); fl=s5((t-rz-.38)/.3); b_,bo,h=M(660,900,mouth='smile' if t<hate+.25 else 'frown' if t<rz+.38 else 'none',turn=key(t,.8,(rz-.1,-.75,.25),(rz+.5,.5,.3)),lx=key(t,.8,(hate+.2,.9,.1),(rz-.1,-.9,.1),(rz+.5,.9,.1)),ly=.1,o=key(t,1,(rz-.05,.55,.15),(rz+.5,.9,.2)),bq=key(t,1,(hate+.25,-6,.2)),rot=key(t,2,(rz-.1,-9,.25),(rz+.5,2,.3)))
        fly=''.join(f'<ellipse cx="{330-220*fl*(1+.2*i)+i*30}" cy="{900-420*math.sin(min(1,fl*1.0)*2.2)+i*34+500*fl*fl}" rx="22" ry="16" fill="#5A3040" stroke="{INK}" stroke-width="5" transform="rotate({i*40} 330 900)"/>' for i in range(6)) if fl>0 else ''
        return svg('<rect width="1080" height="2300" fill="#F0B7A8"/><circle cx="600" cy="900" r="620" fill="#F6CBBE"/>'+b_+g(bo,'translate(300 130)')+h+fly+raisins(key(t,-200,(hate,300,.25))-560*fl,1080-120*fl,-8-50*fl,1.2),cam=zoom(520,1000,1.22,540,860),**c)
    if t<terr:                                                                       # the snort
        sn=at('b3','snort'); L=at('b3','laugh'); lau=t>=sn-.1; bob=10*abs(math.sin((t-sn)*13))*(sn-.1<t<L+.45)
        b_,bo,h=M(540,920+bob,mouth='smile' if not lau else ('open' if int((t-sn)*13/math.pi)%2 else 'ah'),turn=.1,lx=.1,o=-1 if lau else .9,by=-6,bq=-1,rot=key(t,2,(sn-.1,-6,.15)))
        k=pop(t,L-.05); tx=f'<g transform="translate(560 540) rotate(-7) scale({k})"><text text-anchor="middle" font-family="PX" font-size="180" fill="#FFD766" stroke="{INK}" stroke-width="30" paint-order="stroke">SNRK!</text></g>' if k else ''
        return svg('<rect width="1080" height="2300" fill="#8FC7C2"/><circle cx="540" cy="940" r="640" fill="#A9D8D2"/>'+b_+g(bo,'translate(185 150)')+h+tx,cam=zoom(540,1000,1.22,540,880),**c)
    if t<hid:                                                                        # geese
        ge=at('b3','geese'); pr=t>=which; pm=at('b3','promise')
        b_,bo,h=M(655,510,k=.82,mouth=('none' if t<ge else 'ee') if not pr else ('small' if int(t*7)%3 else 'flat'),turn=key(t,-.2,(ge-.2,.55,.2)) if not pr else .1,lx=key(t,.2,(ge-.2,.75,.1)) if not pr else 0,ly=.75 if not pr else 0,o=1.12 if not pr else key(t,1.05,(pm,.72,.2)),pr=.6 if not pr else .85,by=-10 if not pr else 4,bq=6 if not pr else -7,rot=-3)
        s=park()+in_tree(b_,g(bo,'translate(655 812) scale(.76) translate(-355 -1160)'),h)
        go=goose(270,1590,1.05,look=1,honk=ge+.55<t<ge+.85 and not pr)
        if pr:
            up=s5((t-pm+.25)/.25); s+=g(arm('M505 900 C450 890 400 820 415 740',DEN,84,0)+fist(412,690,0,WSK,.95,up=1),f'translate(0 {260*(1-up):.0f})')
            return svg(s,cam=zoom(590,620,1.75+.12*s5((t-which)/2.6),560,820),**c)
        return svg(s+go,**c)
    if t<opened:                                                                     # into the lunchbox
        it=at('b3','it'); lb=at('b3','lunchbox'); d=s5((t-it+.25)/.35); lid=1-s5((t-lb-.12)/.16); sq=1-.03*max(0,1-abs(t-lb-.3)/.08)
        return svg(wood('#E9A24C','#D48F3C')+g(lunchbox(540,1050,lid,1.25)+(folded(500,430+320*d,-14+8*d,1.2) if lid>.35 else '')+lunchbox(540,1050,lid,1.25,front=1),f'translate(0 {1250*(1-sq):.1f}) scale(1 {sq})'),**c)
    if t<climb:                                                                      # she reads it
        if watch<=t<read:
            m=max_(180,130,mB=br,mt=.8,ml=.95,mv=.1,mm='soft',mo=1.05,mb=-9,mq=6,mr=key(t,0,(watch,6,.4)))
            return svg(cafeteria()+m+table(1500,panel=1),cam=zoom(560,1000,1.15,540,900),**c)
        tight=t>=read; pl=s5((t-face-.35)/1.1); un=s5((t-at('b4','opened')+.05)/.25); sc=.55*math.sin(t*5.2) if t<face+.2 else 0
        b_,bo,h=M(720,840,mouth='smile' if t<read else 'none' if t<face+.5 else 'small',turn=key(t,.1,(face+.9,.0,.2)),lx=sc if tight else 0,ly=.95,o=key(t,.82,(face+.3,1.16,.35)),pr=key(t,1,(face+.3,.5,.4)),by=key(t,0,(face+.3,-13,.3)),bq=key(t,0,(face+.3,3,.3)),rot=-2,pale=.62*pl); bo=bo.replace(WSK,mias.mix(WSK,'#F4F2F2',.62*pl))
        pap=reading(t,720,1330,.5,2) if un>.05 else folded(720,1330,0,1.)
        if .05<un<1: pap=g(pap,f'translate(0 {1330*(1-(.4+.6*un)):.1f}) scale(1 {.4+.6*un:.3f})')
        mk=g(max_(0,0,mt=.8,ml=.95,mm='soft',mo=1.,mb=-7,mq=5),'translate(-40 520) scale(.62)')
        return svg(cafeteria()+mk+table(1400,-40,520,1)+b_+g(bo,'translate(365 90)')+h+table(1540,panel=1)+lunchbox(200,1446,1,.58)+lunchbox(200,1446,1,.58,front=1)+pap,cam=(0,60,1) if not tight else zoom(730,900,1.45+.5*s5((t-read)/3.6),540,800),**c)
    if t<loud:                                                                       # up on the table
        up=s5((t-climb-.12)/.5); wide=t<yell; sh_=(6*math.sin(t*61),5*math.sin(t*47)) if spy<=t<spy+.36 else (0,0)
        b_,bo,h=M(355,900,mouth='none' if t<j-.02 else say(t,mJ,'none','open'),turn=key(t,.2,(j+.75,-.6,.2),(spy,.5,.2)),lx=key(t,.2,(j+.7,-.7,.1),(spy,.6,.1)),o=1.08,pr=.8,by=5,bq=-9,rot=key(t,0,(yell,-5,.3),(j,2,.15),(spy,-3,.12)),pale=.62*(1-s5((t-climb)/.8)))
        ar=arm('M585 1230 C720 1170 760 1010 740 890',DEN,112,1)+paper(790,670,9,.36,6)+fist(745,850,0,WSK,1.25)
        st_=standing(h,bo,560,1410+560*(1-up),armx=ar,back=b_)
        s=cafeteria()+f'<clipPath id="tp"><rect y="-400" width="1080" height="1800"/></clipPath>'+g(st_,'')+table(1400)+(crowd(1650,lambda i:key(t,60,(climb+.35+.06*i,0,.2))) if wide else '')
        return svg(s,cam=(0,0,1) if wide else (lambda q:(q[0]+sh_[0],q[1]+sh_[1],q[2]))(zoom(565,720,key(t,1.5,(j-.02,1.75,.14),(spy-.02,2.1,.12)),540,820)),**c)
    if t<even:                                                                       # out loud, and he sinks
        sk=key(t,0,(at('b5a','entire')-.1,330,1.3)); mth=['ah','ee','oh','small','open'][int(t*8)%5]
        b_,bo,h=M(355,900,mouth=mth,turn=.1,lx=.35*math.sin(t*5),ly=.5,o=.8,by=2,bq=-6,rot=-3)
        ar=reading(t,355,1290,.42,-2)
        m=max_(170,430+sk,mB=br,mt=-.68,ml=-.1,mv=key(t,0,(at('b5a','cafeteria')+.3,-.4,.2)),mm='flat' if t<at('b5a','entire') else 'frown',mo=blink(t,[loud+.9])*key(t,.95,(at('b5a','entire'),.75,.5)),mq=key(t,3,(loud+1.2,8,.5)),mr=-3)
        return svg(cafeteria()+standing(h+ar,bo,300,1210,k=.52,back=b_)+table(1200)+m+f'<path d="M-20 1760H1100V2300H-20Z" fill="#E9A24C" stroke="{INK}" stroke-width="8"/>',cam=(0,0,1),**c)
    if t<last:                                                                       # the goose part
        k=pop(t,honk-.02); b_,bo,h=M(355,900,mouth=['ah','ee','oh','small'][int(t*8)%4] if t<honk-.1 else 'none',turn=key(t,.1,(honk+.05,-.6,.15)),lx=key(t,0,(honk,-.8,.08)),ly=key(t,.6,(honk,.5,.08)),o=key(t,.85,(honk,1.1,.1)),by=key(t,2,(honk,-8,.1)),bq=key(t,-6,(honk,3,.1)),rot=0)
        tx=f'<g transform="translate(390 1180) rotate(-9) scale({k})"><text text-anchor="middle" font-family="PX" font-size="165" fill="#fff" stroke="{INK}" stroke-width="30" paint-order="stroke">HONK!</text></g>' if k else ''
        return svg(cafeteria()+standing(h+reading(t,355,1290,.42,-2),bo,600,1410,back=b_)+table(1400)+crowd(1650,lambda i:-70*s5((t-honk+.12)/.12) if i==1 else 0)+tx,**c)
    if t<dug:                                                                        # posters
        ps=''.join(poster(x,y,r,k*pop(t,a)) for a,x,y,r,k in PO if t>=a); lk=posters+.45; cd=pop(t,posters+1.0)
        m=max_(180,key(t,1500,(lk-.25,760,.35)),mt=key(t,.6,(lk+.45,-.68,.3)),ml=key(t,.7,(lk+.4,-.1,.1)),mv=key(t,-.8,(lk+.4,0,.1)),mm='flat',mo=blink(t,[lk+.42])*.82,mq=3) if t>=lk-.25 else ''
        return svg(hall()+ps+m,top=card(20,0,k=cd) if cd else '',**c)
    if t<back:                                                                       # the trash
        up=key(t,0,(at('b6','dug')-.05,1,.5)); tr=at('b6','trash'); sm=at('b6','to')+.1; u=(t-sm)/.8; sam=430+680*u if 0<=u<=1 else None
        m=max_(10,620-400*up,mB=br,mt=key(t,.3,(tr+.5,.1,.4)),ml=.4,mv=.7,mm='flat' if t<tr+.5 else 'frown',mo=blink(t,[tr+.45,sm+.9])*.85,mq=key(t,2,(tr+.5,7,.4)),mr=6)
        hd=g(paper(610,960,8,.34,99,crease=1,stain=1)+arm('M540 1560 C640 1480 660 1340 630 1200','#98693F',112)+fist(618,1130,0,MSK,1.1),f'translate(80 {70+1500*(1-s5((t-at("b6","letter")+.1)/.35)):.0f})')
        return svg(classroom(sam)+m+hd+bin_(470,1480,1.5),**c)
    if t<three:                                                                      # something on the back
        w=at('b6',"didn't"); m=max_(180,60,mB=br,mt=key(t,-.2,(w,0,.2)),ml=0,mv=.95,mm='flat' if t<w else 'small',mo=key(t,.8,(at('b6','something'),.95,.2),(w,1.12,.2))*blink(t,[back+.4]),mb=key(t,0,(w,-12,.2)),mq=key(t,4,(w,3,.2)),mr=2)
        return svg(classroom()+m+paper(540,1560,-3,.62,99,crease=1,stain=1)+fist(290,1570,70,MSK,1.15)+fist(790,1550,-70,MSK,1.15,-1),cam=zoom(540,1000,1.12+.12*s5((t-back)/3.2),540,860),**c)
    if t<you:                                                                        # try the song
        f=(t-turn)/.36; bk=f>=.5; sx=max(.03,abs(math.cos(math.pi*max(0,min(1,f)))))
        z=1+.2*s5((t-turn-.3)/3.2); return svg(wood('#6E5A6A','#5C4858')+paper(540,860,3,1.08,99,back=bk,song=(1,1,1),crease=1,stain=1,sx=sx)+'<path d="M1080 0 V2300 H820 L480 0Z" fill="#FFC890" opacity=".18"/>',cam=zoom(560,850,z,540,850),**c)
    lk=least+.15; em=at('b7','thought')-.05                                          # at least, I thought you were
    m=max_(-20,240,mB=br,mt=key(t,-.7,(lk,.85,.5)),ml=key(t,-.1,(lk-.05,1,.1)),mv=key(t,0,(lk,-.35,.2)),mm='flat' if t<em or t>E('b7')+.1 else 'small',mo=blink(t,[you+1.2,lk-.03,em+.7])*key(t,.84,(lk,1.05,.3)),mb=key(t,0,(lk,-6,.3)),mq=key(t,4,(lk,5,.3)),mr=key(t,-2,(lk,3,.5)))
    return svg(classroom()+m,cam=zoom(key(t,340,(lk+.1,600,1.0)),key(t,1050,(lk+.1,860,1.0)),key(t,1.6,(lk+.1,1.22,1.0)),540,800),**c)
def sound():
    m=Mix(T)
    for a in HI: m.voice('hia',a)
    for n,a in A.items(): m.voice(n,a)
    for a,_ in MEET: m.ding(a)
    for a in (at('b1','twenty')-.04,at('i2','gets')-.15,posters+1.0): m.blip(a)
    for a in (every-.05,day-.05,same-.05): m.ding(a)
    m.scratch(desk0+.2,cheat-.5,.016); m.scratch(wrote+.5,dear,.016); m.scratch(at('b2b','write')-.1,at('b2b','write')+.75,.022); m.scratch(dear+.05,hate-.5,.010)
    for k in range(1,4): m.tick(flip-k*.62 if flip-k*.62>town0 else town0+.02,k%2,.05); 
    m.boom(flip,.30); [m.tick(flip+.13*i+.05,i%2,.03) for i in range(8)]
    for k in (1.0,.5): m.tick(dark-k,1,.05)
    m.boom(dark,.34); m.tick(dark+.32,1,.06)
    for k,f in enumerate((1047,1319,1568)): u=m.U(.9); m.put(np.sin(2*np.pi*f*u)*np.exp(-u*6),still+.05+.07*k,.02)      # morning
    rz=at('b3','raisins'); m.whoosh(hate,.25,.04); m.whoosh(rz+.36,.35,.07)
    u=m.U(.34); L=at('b3','laugh'); m.put(m.air(.34,700)*(.5+.5*np.sign(np.sin(2*np.pi*46*u)))*np.sin(np.pi*u/.34),L-.05,.09)   # snrk
    m.honk(at('b3','geese')+.55,.05); m.honk(honk,.09,330,.34); m.thud(at('b3','lunchbox')+.28,.22); m.whoosh(at('b3','it')-.25,.35,.03,2500)
    m.whoosh(at('b4','opened')-.05,.25,.04,3000); u=m.U(1.2); m.put(np.sin(2*np.pi*np.cumsum(520*np.exp(-u*1.1))/SR)*np.minimum(1,u/.1)*np.minimum(1,(1.2-u)/.4),face+.35,.018)
    m.thud(climb+.6,.30); m.whoosh(j-.12,.2,.05)
    u=m.U(1.0); m.put(m.air(1.0,500)*np.sin(np.pi*u)**.7,climb+.45,.03); m.put(m.air(1.3,450)*np.exp(-m.U(1.3)*2),honk+.2,.035)           # the room reacting
    for a,*_ in PO: m.thud(a+.02,.14); m.whoosh(a-.08,.16,.03,2600)
    m.whoosh(at('b6','dug')-.1,.6,.04,2200); m.scratch(at('b6','letter')-.1,at('b6','letter')+.35,.02); m.whoosh(turn-.02,.4,.05,2200)
    for f,g_ in ((110,.03),(164.8,.018),(233.1,.014)): u=m.U(2.4); m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/.5)*np.minimum(1,(2.4-u)/1.4),try_,g_)
    u=m.U(1.6); m.put(np.sin(2*np.pi*55*u)*np.minimum(1,u/.4)*np.minimum(1,(1.6-u)/.8),at('b7','were'),.05)
    return m.out
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills':
        q=[float(x) for x in sys.argv[2].split(',')]; json.dump([frame(x) for x in q],open('/tmp/q.json','w'))
    else:
        w=int(sys.argv[2]) if len(sys.argv)>2 else 0; N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else: sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()}); print([(round(a,2),s) for a,b,s,c in C])
