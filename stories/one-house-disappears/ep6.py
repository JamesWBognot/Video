from town import *
from ep3 import openroom
from ep5 import lilyroom,bigstreet,MPJ
NIGHT={"lastnight","two","lamp","climbed","whose","sleeve","mine"}
CAPY={"hook":.76}
LINES=[
("hook","The giant who saved my town is about to lose hers.",.15),
("lastnight","Last night, a hand took a house from her street, a hand bigger than hers.",.2),
("asked","So this morning, I tried to warn Lily.",.12),
("small","Which is hard, when you're three inches tall.",.2),
("sign","So we made a sign. Your street is disappearing.",.2),
("laughed","She read it, and laughed. She said, what are you talking about?",.2),
("mymom","That's exactly what my mom used to say.",.2),
("rule","And that's when I got it. You never see the hand above your own town.",.15),
("only","Only the tiny people below you can.",.25),
("two","That night, it took two more, with nine houses left.",.2),
("lamp","And Lily sleeps with a night light on.",.25),
("climbed","So I climbed up to her window, to see whose hand it was.",.2),
("whose","Three oh three. It came down, right in front of me.",.2),
("sleeve","It had a blue sleeve. Pajamas.",.35),
("mine","And I looked down, at my own.",1.1),
]
# ENDLINES
BLUE=dict(sleeve="6FA8F5",trim=("6FA8F5","6FA8F5"))
def dayroom(**k): return toyroom(False,wall="8ED8C4",**k)
def hook(T,cue):
    dayroom(); c=Cam(46); g=Char(**LILY,at=(0,66)); k=Char(**KID,at=(.9,-3.2),face=pi); area((-4,-12,8),700,4,to=(1,-3,1.6)); s=cue("about")-.1
    def up(t): g.m="grin"; g.b=-.4; g.look=(.3*math.sin(t*3),-.5); g.pose(t,z=-1.05,head=(.1,.12*math.sin(t*4),0)); x=ramp(t,s,.3); k.b=-1; k.m="frown"; k.pose(t,face=lerp(pi,.1,x)); y=ease(t/T); c.set((.3*x,-13+3.4*x,lerp(2.8,2.2,x)),(lerp(0,.9,x),lerp(30,0,x),lerp(13,3.0,x)))
    return up
def lastnight(T,cue):
    import ep5; return ep5.eleven(T,lambda w,k=0:cue("took"))
def asked(T,cue):
    dayroom(); c=Cam(44); g=Char(**LILY,at=(0,60)); k=Char(**KID,at=(0,-1.5),face=pi); s=cue("tried")
    def up(t): g.m="smile"; g.b=-.2; g.look=(.9,.5); g.pose(t,z=-1.05,head=(-.05,0,.15*math.sin(t*2))); w=math.sin(t*16); k.pose(t,z=.5*abs(math.sin(t*7))/.62,arms={-1:(0,2.6+.4*w),1:(0,2.6-.4*w)}); c.set((0,-11+.8*ease(t/T),2.0),(0,30,10.5))
    return up
def small(T,cue):
    dayroom(); c=Cam(36); k=Char(**KID,at=(-.9,2)); r=box((1.5,.16,9.4),(1.1,2.4,4.7),"FFD84D",None,.03); area((-4,-6,7),600,4,to=(0,2,1.6)); s=cue("three")-.1
    for i in range(37): box((.7 if i%4==0 else .4,.04,.05),(.36+(.35 if i%4==0 else .2),2.3,.02+i*.25),"3A3F52",None,0)
    for i in range(1,10): text(str(i),.62,(1.35,2.28,i*1.0*1.0-.3),"3A3F52",font="Anton-Regular.ttf")
    a=cyl(.0,.5,(0,0,-9),"E5484D",r2=.28); a.rotation_euler=(0,-pi/2,0)
    def up(t): x=ramp(t,s,.2); k.b=.6; k.m="flat"; k.look=(.9*x,.3*x); k.pose(t,arms={-1:(.5,.8),1:(.5,.8)}); y=ease(t/T); c.set((0,-7.6+.8*y,2.4),(.05,2,2.0))
    return up
def sign(T,cue):
    dayroom(); c=Cam(38); e=empty((0,1.4,3.3)); box((5.2,.16,2.9),(0,0,.1),"FFFDF2",e,.06); s=cue("Your")-.05; L=[(text(a,z,(0,-.12,h),q,e,font="Poppins-ExtraBold.ttf"),cue(w)-.03) for a,z,h,q,w in (("YOUR STREET",.62,.72,"27324F","Your"),("IS",.62,.0,"27324F","is"),("DISAPPEARING",.62,-.75,"D3202B","disappearing"))]
    A=[Char(**KID,at=(-1.75,1.6)),Char(**KIDS[1],at=(0,1.9)),Char(**MIA,at=(1.75,1.6))]; area((-4,-8,8),800,4,to=(0,2,2.4))
    def up(t):
        for i,a in enumerate(A): a.m="grin"; a.b=.1; a.pose(t+i*.2,arms={-1:(0,2.9),1:(0,2.9)})
        for o,q in L: o.hide_render=t<q; k=1+.3*max(0,1-(t-q)/.12); o.scale=(k,)*3
        e.location[2]=3.75+.05*math.sin(t*6); c.set((0,-11.6+.8*ease(t/T),2.8),(0,1.6,2.7))
    return up
NOCAP=set()
def laughed(T,cue):
    dayroom(); c=Cam(40); g=Char(**LILY,at=(0,50)); s=cue("laughed")-.1; v=cue("what")
    def up(t): h=s<t<v-.1; g.m="flat" if t<s else "grin"; g.b=-.3 if t<v else -.7; g.look=(0,-.7); g.pose(t,z=-1.0+(.02*abs(math.sin(t*14)) if h else 0),head=(.16-(.2*abs(math.sin(t*9)) if h else 0),.12*ramp(t,v,.3),0),talk=t>v and t<T-.3); c.set((0,lerp(-8,0,ease(t/T)),9),(0,48,17.5))
    return up
def mymom(T,cue):
    import ep1; return ep1.who(T,lambda w,k=0:cue("say")-.3)
def rule(T,cue):
    S=lilyroom(); H=bigstreet(); c=Cam(60); A=Hand(k=4.4,**BLUE); [setattr(H[j],'scale',(.001,)*3) for j in (8,)]; g=Char(**LILY,at=(-9,78),face=pi); s=cue("never")-.1
    def up(t): x=ease((t-s)/(T-s)) if t>s else 0; g.pose(t,z=-1.5,arms={1:(0,2.4+.3*math.sin(t*8))}); A.set((54+4*math.sin(t*2),300,lerp(270,75,x)),.25+.15*math.sin(t*4),.8,(0,0,.1)); c.set((lerp(3,6,ease(t/T)),lerp(-6,6,ease(t/T)),24),(3,300,48))
    return up
def only(T,cue):
    toyroom(False,wall="8ED8C4"); stranger(.15,10.5); c=Cam(38); A=[Char(**KIDS[0],at=(-1.7,3.0)),Char(**KID,at=(0,2)),Char(**MIA,at=(1.6,2.6)),Char(**MAN,at=(-1.3,5)),Char(**GAL,at=(1.2,5.2))]; area((-4,-6,9),900,4,to=(0,3,2))
    def up(t):
        for i,a in enumerate(A): a.b=-1; a.m="open" if i%2 else "flat"; a.look=(0,.95); a.pose(t+i,head=(-.32,0,0),still=True)
        c.set((0,-8.0+.8*ease(t/T),4.8),(0,3,2.0))
    return up
def two(T,cue):
    S=lilyroom(); H=bigstreet(); c=Cam(58); A=[Hand(k=4.0,**BLUE),Hand(k=4.0,**BLUE)]; H[8].scale=(.001,)*3; s=(cue("took")-.05,cue("two")+.1); J=(7,10); p=[H[j].location.copy() for j in J]
    def up(t):
        for A_,j,q0,q in zip(A,J,s,p): x=max(0,t-q0); z=190*ease(x/1.2); A_.set((q[0],q[1],(q[2]+45+z) if x else lerp(250,q[2]+45,ease(t/q0))),.6 if x else .25,.5,(0,0,0)); H[j].location=(q[0],q[1],q[2]+z); H[j].rotation_euler=(0,.09*math.sin(t*4+j)*(x>0),0)
        c.set((0,lerp(0,6,ease(t/T)),30),(0,300,36),shake=.05 if any(0<t-q<.3 for q in s) else 0,t=t)
    return up
def lamp(T,cue):
    toyroom(True,wall="4F8F86"); sun(.5,(.9,-.3,0),.2,(.7,.78,1)); c=Cam(46); e=empty((-20,86,-36)); box((30,16,42),(0,0,21),"F5E6D0",e,.8); ball((13,13,13),(0,0,52),"FFE08A",e,emit=3.2); [ball((4,4,5),(q*4.2,0,59),"FFE08A",e,16,emit=3.2) for q in (-1,1)]; [ball((1.3,.8,1.8),(q*2.4,-6.3,53),"3A2418",e,12) for q in (-1,1)]
    d=bpy.data.lights.new("p",'POINT'); d.energy=160000; d.color=(1,.78,.4); d.shadow_soft_size=6; L=link(bpy.data.objects.new("p",d)); L.location=(-10,66,24); g=Char(**LILY,at=(10,72),face=-.1)
    def up(t): g.m="smile"; g.b=-.2; g.pose(t,z=-1.35+.012*math.sin(t*2),still=True,head=(.28,.3,0)); [setattr(q,'scale',(1,1,.08)) for q in g.eyes]; c.set((0,-22+3*ease(t/T),13),(-1.5,60,14.5))
    return up
def sill(gone=(8,7,10)):
    S=None; world("0B1530","22355F",.55); H=bigstreet(); [setattr(H[j],'scale',(.001,)*3) for j in gone]; box((90,5,2),(0,102,1),"FFFFFF",None,.3); box((3,4,80),(-26,102.5,40),"FFFFFF",None,.3); box((3,4,80),(26,102.5,40),"FFFFFF",None,.3); area((-6,86,14),900,5,(1,.86,.68),to=(0,101,3)); return H
def climbed(T,cue):
    sill(); c=Cam(46); k=Char(**PJ,at=(0,100.8),face=pi); s=.8; [ (cyl(.12,30,(x,99.2,-13),"FFC52E")) for x in (-.9,.9)]; [cyl(.09,1.8,(0,99.2,-26+i*1.4),"FFC52E",rot=(0,pi/2,0)) for i in range(20)]
    def up(t): x=ease(t/(T*.62)); k.pose(t,x=0,y=lerp(98.6,101.0,ramp(t,T*.5,.4)),z=lerp(-5.5,2.0,x)/.62,arms={-1:(2.4+.4*math.sin(t*14),.1),1:(2.4-.4*math.sin(t*14),.1)} if x<1 else {-1:(0,.1),1:(0,.1)},legs=None); y=ease(t/T); c.set((lerp(2.5,.6,y),lerp(88,90,y),lerp(1,4.4,y)),(0,102,lerp(0,5.2,y)))
    return up
def whose(T,cue):
    sill(); c=Cam(50); k=Char(**PJ,at=(.9,101.2),face=pi); A=Hand(k=4.4,**BLUE); s=cue("came")-.4; area((-120,20,120),500000,40,(.75,.84,1),to=(0,210,50))
    def up(t): x=ease((t-s)/(T-s-.1)); A.set((-4,200,lerp(190,52,x)),.35+.15*math.sin(t*3),.9,(0,0,.1*math.sin(t*2))); k.pose(t,z=2.0/.62,still=True,head=(-.3*x,0,0)); c.set((0,90.5,4.6),(0,150,lerp(14,24,x)),shake=.04*x,t=t)
    return up
def sleeve(T,cue):
    sill(); c=Cam(44); k=Char(**PJ,at=(.6,101.2),face=pi); A=Hand(k=4.4,**BLUE); area((-100,30,150),650000,40,(.8,.87,1),to=(0,200,90))
    def up(t): A.set((0,200,40+6*ease(t/T)),.4,.7,(0,0,.08*math.sin(t*2))); k.pose(t,z=2.0/.62,still=True,head=(-.5,0,0)); c.set((0,lerp(88,92,ease(t/T)),4.6),(0,200,lerp(52,82,ease(t/T))))
    return up
def mine(T,cue):
    sill(); c=Cam(34); k=Char(**PJ,at=(0,101)); A=Hand(k=4.4,**BLUE); area((-5,92,9),700,4,(1,.88,.75),to=(0,101,3.5)); s=cue("looked")-.1; e=cue("own")
    def up(t): x=ramp(t,s,.35)-ramp(t,e+.35,.25); A.set((-6,185,46),.4+.1*math.sin(t*2),.7,(0,0,0)); k.b=-1; k.m="flat" if t<e+.35 else "open"; k.look=(0,-.9*x); k.pose(t,arms={-1:(1.25*x,.12),1:(1.25*x,.12)},z=2.0/.62,head=(.35*x,0,0),still=True); y=ease(t/T); c.set((0,lerp(93.4,95.2,y),4.3),(0,101,3.55))
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    D.day(0,en("hook")); put(boom(1,36),cue("hook","lose"),.4); put(rumble(en("lastnight")-st("lastnight")),st("lastnight"),.4); x=cue("lastnight","took"); put(boom(1.2,34),x,.7); put(creak(1.1,65),x,.18); D.day(st("asked"),en("only")); put(voices(.5,AH,420,1,8,.1),st("asked")+.2,.06); put(voices(.4,AH,440,1,6,.1),st("asked")+.95,.05)
    put(pop(700),cue("small","three")-.1,.3); put(ding(2400,.3),cue("small","three"),.05); [put(pop(300+80*i),cue("sign",w),.3) for i,w in enumerate(("Your","is","disappearing"))]; put(voices(.8,AH,300,2,4,-.1),cue("laughed","laughed"),.10); put(boom(.5,60),cue("laughed","laughed"),.25); put(whoosh(.4,200,1200),st("mymom"),.2); put(whoosh(1.2,60,600),cue("rule","never"),.45)
    a=st("two"); put(rumble(en("two")-a),a,.4); [put(boom(1,38),x,.7) for x in (cue("two","took"),cue("two","two")+.1)]; D.night(st("lamp"),en("mine"),.014); put(ding(1318,1.2),st("lamp")+.2,.05); put(ding(1568,1.2),st("lamp")+.7,.04)
    [put(tock(),st("climbed")+.1+i*.2,.25,(-1)**i*.3) for i in range(9)]; put(tick(1200),cue("whose","three") if False else st("whose")+.1,.4); put(rumble(en("sleeve")-st("whose")),st("whose"),.5); put(whoosh(1.4,50,600),cue("whose","came")-.2,.6); put(boom(1.1,34),cue("whose","front"),.5)
    put(boom(.9,40),cue("sleeve","Pajamas"),.45); [put(heart(),st("mine")+.05+i*.62,.5) for i in range(3)]; put(boom(1.5,32),cue("mine","own"),.7); put(stab(1.4),cue("mine","own")+.02,.13)
# ENDEFFECTS
