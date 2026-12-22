from town import *
LINES=[
("hook","In this town, every night, one house disappears.",.12),
("nobody","And nobody notices.",.18),
("count","On Monday, there were twelve houses on my street. On Tuesday, there were eleven.",.15),
("askmom","I asked my mom, what happened to the Parkers?",.12),
("who","She said, who are the Parkers?",.3),
("sixyears","They lived next door. For six years.",.2),
("teacher","On Wednesday, my teacher was gone too. Her desk was just a plant.",.12),
("plant","And the whole class said good morning to it.",.25),
("list","So I made a list. Every house. Every name.",.15),
("awake","And on Thursday night, I stayed awake to see who was taking them.",.15),
("clock","Midnight. Nothing. One o'clock. Nothing.",.2),
("lights","Then, at three oh three, every streetlight went out.",.2),
("down","And a hand came down from the sky.",.2),
("bigger","It was bigger than my house.",.2),
("miahouse","It went straight to number two. Mia's house. My best friend.",.15),
("lift","And it picked it up, like a toy.",.2),
("scream","I ran outside and screamed her name.",.2),
("stopped","The hand stopped.",.4),
("points","Then one finger pointed right at me.",.45),
("morning","I woke up in my bed. Eight houses left.",.2),
("twowords","And on my list, next to Mia's name, were two new words. In my handwriting.",.25),
("stop","Stop counting.",1.0),
]
# ENDLINES
GONE1=(7,); GONE2=(7,8); GONE3=(7,8,9)
def hook(T,cue):
    S=Street(True); c=Cam(42); s=cue("disappears")-.05; h=S.h[8]; P=poof((6.7,18.4,1.5),16,2.6)
    def up(t):
        x=(t-s)/.22; k=1 if x<0 else max(.001,1-x); h.e.scale=(k,k,k if x<0 else k*1.3); P(t-s)
        fl=t>s-.5 and t<s and int(t*22)%2==0; h.lights(not fl and t<s)
        y=ease(t/T); c.set((-1.8,lerp(-9,-2,y),lerp(3.2,4.2,y)),(4.6,16,lerp(3.6,3.2,y)))
    return up
def nobody(T,cue):
    S=Street(False,gone=GONE2); c=Cam(38); a=Char(**MAN,at=(1.6,5)); b=Char(**GAL,at=(-.8,1.0)); m=cyl(.03,3,(0,0,-1.3),"8A5A3A",None)
    def up(t):
        a.m="smile"; a.pose(t,y=8-t*2.6,x=2.6,walk=1.3); b.m="smile"; b.b=-.3; b.pose(t,x=-1.0,y=6.5-t*2.4,walk=1.4,arms={1:(0,2.4+.3*math.sin(t*12))})
        c.set((.2,-8.5,3.1),(1.4,8,2.5))
    return up
def count(T,cue):
    S=Street(False); c=Cam(40); s=cue("Tuesday")+.1; h=S.h[7]; P=poof((6.7,10.2,1.5),14,2.4)
    N=[(text(str(i+1),2.0,(hh.pos[0],hh.pos[1]-.4,8.2),"FFFFFF",font="Anton-Regular.ttf",rot=(.95,0,0),emit=.5),i) for i,hh in enumerate(S.h)]
    def up(t):
        for o,i in N:
            x=(t-.15-i*.1)/.18; k=max(.001,back(x)) if x>0 else .001; o.scale=(k,)*3
            if i==7 and t>s: o.scale=(.001,)*3
        k=1 if t<s else max(.001,1-(t-s)/.2); h.e.scale=(k,k,k); P(t-s)
        y=ease(t/T); c.set((0,lerp(-24,-20,y),lerp(27,25,y)),(0,16.5,1))
    return up
def table():
    box((4.6,2.2,.16),(0,-.6,1.55),"C98F5B",None,.06); [box((.2,.2,1.5),(x,y,.75),"A8713F",None,.03) for x in (-2,2) for y in (-1.4,.2)]
    e=empty((-.55,-1.1,1.64)); cyl(.42,.05,(0,0,.03),"FFFFFF",e); [ball((.22,.22,.1),(.12*math.cos(i*1.3),.12*math.sin(i*1.3),.1),"E9B44C",e,12) for i in range(5)]
def mug(parent,loc): e=empty(loc,parent); cyl(.2,.4,(0,0,0),"E5484D",e); cyl(.17,.02,(0,0,.2),"4A2C1A",e); return e
def askmom(T,cue):
    kitchen(); table(); c=Cam(36); k=Char(**KID,at=(-1.0,.9),face=.45); box((1.1,1.0,1.2),(-1.0,.9,.6),'8A5A3A',None,.1); m=Char(**MOM,at=(1.05,.9),face=-.4); mug(m.arm[-1],(0,-.15,-1.15))
    def up(t):
        k.m="flat"; k.b=-.6; k.look=(.8,.5); k.pose(t,z=1.25,talk=t>cue("what"),arms={-1:(.9,.4),1:(.9,.4)}); m.m="smile"; m.look=(-.5,-.4); m.pose(t,arms={-1:(1.45,-.1),1:(.8,0)})
        y=ease(t/T); c.set((-.3,-11.4+.8*y,3.3),(0,.5,2.65))
    return up
def who(T,cue):
    kitchen(); table(); c=Cam(28); m=Char(**MOM,at=(.2,.9)); mug(m.arm[-1],(0,-.15,-1.15)); s=cue("who")
    def up(t):
        m.m="smile"; m.b=-.5; m.look=(0,0); m.pose(t,talk=s<t<T-.35,arms={-1:(1.3,.1),1:(.6,.1)},head=(0,.12*ramp(t,s,.4),0),still=t>T-.5)
        y=ease(t/T); c.set((0,-9.2+1.2*y,3.2),(.2,.8,2.95))
    return up
def sixyears(T,cue):
    S=Street(False,gone=GONE1); c=Cam(38); k=Char(**KID,at=(3.3,9.6),face=-pi/2); area((-6,8,6),500,4,to=(3.3,9.6,1.5))
    def up(t):
        k.b=-1; k.m="frown"; k.look=(.6*math.sin(t*4),.1); x=ramp(t,.1); k.pose(t,arms={1:(.2,1.3*x),-1:(.2,1.3*x)},head=(0,0,.15*math.sin(t*4)))
        y=ease(t/T); c.set((-4.6+.6*y,10.2,2.9),(6,10.2,1.75))
    return up
def classroom(plant):
    room("FBE7C2","B98352"); box((6.4,.12,3.5),(0,5.75,4.6),"8A5A3A",None,.05); box((6,.14,3.1),(0,5.7,4.6),"2F6B4F",None,.02); text("GOOD MORNING",.72,(0,5.6,5.1),"FFFFFF",font="Anton-Regular.ttf"); text("MISS PINE",.5,(0,5.6,4.2),"FFF3A8",font="Poppins-SemiBold.ttf")
    box((3.4,1.3,.18),(0,.6,1.75),"C98F5B",None,.05); box((3.2,.1,1.6),(0,.1,.85),"A8713F",None,.03)
    e=empty((0,.7,1.84)); cyl(.42,.75,(0,0,.38),"D96B4A",e,r2=.55); cyl(.6,.14,(0,0,.74),"E5805C",e)
    for i in range(9): a=i*.7; box((.3,.08,1.15),(.34*math.cos(a),.34*math.sin(a),1.25+.1*(i%3)),("4DB35A","3E9B4B","6CC24A")[i%3],e,.04,rot=(-.45*math.sin(a),.45*math.cos(a),a))
    return e
def teacher(T,cue):
    e=classroom(1); c=Cam(36); s=cue("plant")-.1; k=Char(**KID,at=(-.75,-4.6),face=pi); g=Char(**KIDS[1],at=(1.1,-4.4),face=pi)
    def up(t):
        x=ramp(t,s-.3,.5); k.b=-.8; k.m="open"; k.pose(t,head=(0,0,0)); g.pose(t); e.scale=(1+.04*math.sin(t*3),)*2+(1,)
        c.set((0,lerp(-13,-7.8,x),lerp(3.6,3.1,x)),(0,.6,lerp(3.0,2.7,x)))
    return up
def plant(T,cue):
    e=classroom(1); c=Cam(36); A=[Char(**KIDS[i],at=(x,y)) for i,x,y in ((0,-1.5,-2.6),(1,1.5,-2.6),(3,1.0,-1.2))]; k=Char(**KID,at=(0,-3.0)); A.append(Char(**KIDS[2],at=(-1.0,-1.2))); s=cue("good")
    def up(t):
        for i,a in enumerate(A): a.m="grin"; a.b=-.4; a.look=(0,0); a.pose(t,talk=s<t<T-.25,arms={-1:(0,2.5+.3*math.sin(t*11+i)) if i%2==0 else (0,.05),1:(0,2.5+.3*math.sin(t*11+i)) if i%2 else (0,.05)})
        k.b=-1; k.m="flat"; k.look=(.9*math.sin(t*5),0); k.pose(t,head=(0,0,.35*math.sin(t*5)))
        y=ease(t/T); c.set((0,-10.4+.7*y,2.9),(0,-2,1.75))
    return up
NAMELIST=["1  LEE","2  MIA","3  OAK","4  REED","5  COLE","6  HART","7  ME","8  PARKER","9  PINE","10 DIAZ","11 WEST","12 BELL"]
def page():
    world("CFE8FF","FFFFFF",.8); area((-4,-7,6),420,5,to=(0,0,0)); box((20,1,20),(0,1.2,0),"B98352",None,0)
    e,Tx=noteprop(NAMELIST); K=[box((2.0,.03,.08),(-.75,-.13,2.98-i*.56),"E5484D",e,.01,rot=(0,.04*(-1)**i,0)) for i in (7,8,9)]
    for x in Tx: x.location[0]=-.75
    return Tx,K
def lst(T,cue):
    Tx,K=page(); c=Cam(36); p=empty((0,-.3,0)); cyl(.13,2.6,(0,0,1.3),"FFC52E",p); cyl(.0,.35,(0,0,-.15),"F4E3B8",p,r2=.13)
    def up(t):
        i=min(11,max(0,(t-.1)/(T-.4)*12))
        for j,x in enumerate(Tx): x.hide_render=j>i
        for j,x in enumerate(K): x.hide_render=j+7.6>i
        p.location=(-.4+.75*math.sin(t*16),-.35,2.9-.56*i); p.rotation_euler=(-.5,.55+.06*math.sin(t*16),0); y=ease(t/T); c.set((.3,-12.3+1.0*y,.4),(0,0,.0),roll=.05)
    return up
def awake(T,cue):
    bedroom(); windowframe(1.6,4.4,2.6,2.8); bed(0,1.6); c=Cam(34); k=Char(**PJ,at=(0,2.6)); f=empty((0,0,0)); s=cue("see"); b=box((2.7,2.5,1.0),(0,.95,1.45),"E5484D",None,.3)
    d=bpy.data.lights.new("f",'POINT'); d.energy=70; area((0,-7,4.2),170,2.5,(1,.86,.68),to=(0,2.6,2.8)); d.color=(1,.85,.6); L=link(bpy.data.objects.new("f",d)); L.location=(0,-.4,1.9); tor=empty((0,.35,2.1)); cyl(.12,.6,(0,0,0),"2F3442",tor,rot=(pi/2,0,0)); cyl(.17,.12,(0,-.35,0),"FFF3C4",tor,rot=(pi/2,0,0),emit=4)
    def up(t):
        k.m="flat"; k.b=.35; k.look=(.9*math.sin(t*2.4),.1); k.pose(t,z=1.35,head=(0,0,.25*math.sin(t*2.4)),still=True); y=ease(t/T); c.set((-.3+.3*y,-9.4+1.8*y,3.0),(0,2,2.75))
    return up
def clock(T,cue):
    bedroom(); c=Cam(30); e=empty((0,3.5,3.2)); box((4.4,.6,2.1),(0,0,0),"2F3442",e,.25); box((4.0,.1,1.7),(0,-.3,0),"11131C",e,.1); A=text("12:00",1.25,(0,-.4,0),"FF5A4F",e,font="BebasNeue-Regular.ttf",emit=4); B=text("1:00",1.25,(0,-.4,0),"FF5A4F",e,font="BebasNeue-Regular.ttf",emit=4); s=cue("One")-.05; box((9,2.4,.3),(0,3.5,2.0),"8A5A3A",None,.05); k=Char(**PJ,at=(0,.4)); k.base=.62; area((0,-6,3.6),150,2,(1,.7,.6),to=(0,.4,1.6))
    def up(t):
        A.hide_render=t>=s; B.hide_render=t<s; n=max(0,math.sin(min(1,max(0,(t-s)/1.1))*pi)) ; k.b=.2; k.m="flat"; k.look=(0,.1); k.pose(t,z=.1,still=True,head=(.35*n,0,0))
        for q in k.eyes: q.scale=(1,1,1-.75*n)
        c.set((0,-8.4+.25*t,2.7),(0,3,2.45))
    return up
def lights(T,cue):
    S=Street(True,gone=GONE3); c=Cam(42); a=cue("every")-.1; n=len(S.lamps); o=sorted(range(n),key=lambda i:-S.lamps[i][0]); k=Char(**PJ,at=(.4,-5.5),face=pi)
    def up(t):
        for r,i in enumerate(o): S.lamp(i,t<a+r*.17)
        for h in S.h: h.lights(t<a+(5-h.pos[1]/8.2)*.17+.05)
        k.pose(t); y=ease(t/T); c.set((0,-13+1.2*y,3.6),(0,8,3.7))
    return up
DARK=tuple(range(12))
def down(T,cue):
    S=Street(True,gone=GONE3,dark=DARK); [S.lamp(i,False) for i in range(len(S.lamps))]; area((10,-14,26),5200,9,(.6,.72,1),to=(-2,12,10)); c=Cam(46); H=Hand(k=.72); k=Char(**PJ,at=(.8,-5.2),face=pi-.15); s=cue("hand")-.4
    def up(t):
        y=ease((t-s)/(T-s-.1)); H.set((-.8,17,lerp(38,13.5,y)),.35+.1*math.sin(t*3),.8+.2*math.sin(t*2),(0,0,.12*math.sin(t*1.4))); k.pose(t,head=(-.4*ramp(t,s,.5),0,0))
        c.set((0,-13,2.4),(0,8,lerp(6,10.2,ease(t/T))))
    return up
def bigger(T,cue):
    S=Street(True,gone=GONE3,dark=DARK); [S.lamp(i,False) for i in range(len(S.lamps))]; area((12,-10,26),5200,9,(.6,.72,1),to=(-2,12,10)); c=Cam(44); H=Hand(k=.72); k=Char(**PJ,at=(1.2,-3.6),face=.25)
    def up(t):
        k.b=-1; k.m="open"; k.look=(-.6,.9); k.pose(t,head=(-.15,0,.0),arms={-1:(.3,.5),1:(.3,.5)}); y=ease(t/T); H.set((-2.4-1.6*y,12.5-2*y,11.6),.5-.35*math.sin(t*2.2),1,(0,0,.4*y)); c.set((.5,-11.2,1.3),(-.5,4,6.3))
    return up
def miahouse(T,cue):
    S=Street(True,gone=GONE3,dark=[i for i in DARK if i!=1]); [S.lamp(i,False) for i in range(len(S.lamps))]; area((16,2,24),4600,8,(.6,.72,1),to=(-6,10,6)); c=Cam(46); H=Hand(k=.72); m=Char(**MIA,at=(-3.6,8.6),face=pi/2-.5); s=cue("Mia's")-.2
    def up(t):
        y=ease(t/(T*.75)); H.set((-6.4,10.2,lerp(21,11.8,y)),lerp(.2,.5,y),1.2,(0,0,pi/2)); x=ramp(t,s,.4); m.b=-1; m.m="open" if t>s else "flat"; m.look=(0,.9*x); m.pose(t,head=(-.45*x,0,0)); c.set((lerp(3.6,3.0,x),lerp(-5.5,-2.5,x),lerp(3.2,2.0,x)),(-5.4,10,lerp(6.4,5.3,x)))
    return up
def lift(T,cue):
    S=Street(True,gone=GONE3,dark=[i for i in DARK if i!=1]); [S.lamp(i,False) for i in range(len(S.lamps))]; area((16,2,24),5200,8,(.6,.72,1),to=(-6,10,8)); c=Cam(50); H=Hand(k=.72); s=cue("picked")-.05; h=S.h[1]; r=random.Random(3); D=[(box((.3,.3,.3),(0,0,-50),("7A5A3C","5FAE58")[i%2],None,.05),r.uniform(-9,-4),r.uniform(8,12.5),r.uniform(0,.7)) for i in range(22)]
    def up(t):
        x=max(0,t-s); z=9*ease(x/1.5)+(.12*math.sin(t*40) if 0<x<.3 else 0); w=.10*math.sin(t*5)*min(1,x*2); H.set((-6.7,10.2,8.5+z),.62,.5,(0,w,pi/2)); h.e.location[2]=z; h.e.rotation_euler=(0,w,pi/2)
        for o,a,b,d in D: q=x-d*.8; o.location=(a,b,max(-3,z*.9-6*q*q)) if x>0 and q>0 else (0,0,-50); o.rotation_euler=(q*5,q*3,0)
        y=ease(t/T); c.set((5.2,-6.8,2.6),(-4.6,10,lerp(5.2,9.5,y)),shake=.09 if 0<x<.4 else 0,t=t)
    return up
def scream(T,cue):
    S=Street(True,gone=GONE3+(1,),dark=DARK); [S.lamp(i,False) for i in range(len(S.lamps))]; area((-6,-14,12),2200,7,(.6,.72,1),to=(0,-4,1)); c=Cam(34); k=Char(**PJ,at=(0,0)); s=cue("screamed")-.1
    def up(t):
        x=min(t,s); k.b=-1; k.m="open"; k.look=(0,.9); k.pose(t,y=4-x*6.5,walk=2.4 if t<s else 0,arms=None if t<s else {-1:(0,1.4),1:(0,1.4)},talk=t>s,head=(-.25*ramp(t,s,.15),0,0)); yy=4-x*6.5; c.set((.4,yy-6.6+.9*ramp(t,s,.2),1.7),(0,yy,1.45),shake=.03,t=t)
    return up
def stopped(T,cue):
    S=Street(True,gone=GONE3+(1,),dark=DARK); [S.lamp(i,False) for i in range(len(S.lamps))]; area((16,-6,26),6000,8,(.6,.72,1),to=(-2,12,14)); c=Cam(44); H=Hand(k=.72); h=house(-1,14,*PAL[1],face=0,w=5.2); s=cue("stopped"); k=Char(**PJ,at=(.6,-6),face=pi)
    def up(t):
        q=math.exp(-max(0,t-s)*5); z=10.5+min(t,s)*2.2; w=.09*math.sin(t*9)*q if t>s else .08*math.sin(t*6); H.set((-1,14,z+8.6),.62,.5,(0,w,0)); h.location=(-1,14,z); h.rotation_euler=(0,w,0); k.pose(t,head=(-.45,0,0),still=True); c.set((.3,-13.5+.6*ease(t/T),2.0),(0,8,9.0))
    return up
def points(T,cue):
    S=Street(True,gone=GONE3+(1,),dark=DARK); [S.lamp(i,False) for i in range(len(S.lamps))]; area((8,-16,16),5200,7,(.6,.72,1),to=(0,4,7)); c=Cam(46); H=Hand(k=.85); s=cue("pointed")-.15; k=Char(**PJ,at=(0,-6.6),face=pi)
    def up(t):
        x=ramp(t,s-.25,.35); z=ramp(t,s+.35,1.2); H.set((0,lerp(15,6.5,z),lerp(14.5,9.4,z)),.5,.4,(lerp(0,-.5,x),0,0),point=t>s-.2); k.pose(t,head=(-.4,0,0),still=True); c.set((0,-13.5+.8*z,2.2),(0,4,lerp(8,6.6,z)),shake=.05 if s<t<s+.2 else 0,t=t)
    return up
def morning(T,cue):
    bedroom(False); windowframe(1.8,4.6,2.6,2.8,night=False); bed(0,1.6); c=Cam(36); k=Char(**PJ,at=(0,2.7)); b=box((2.7,2.6,.9),(0,.75,1.3),"E5484D",None,.3); s=cue("Eight")-.1
    def up(t):
        x=back(t/.25) if t<.3 else 1; k.b=-1; k.m="open"; k.look=(.8*math.sin(t*4),0); k.pose(t,z=1.35*x,head=(0,0,.4*math.sin(t*4) if t>.4 else 0),arms={-1:(.9,.3),1:(.9,.3)}); y=ease(t/T); c.set((0,-9.8+.9*y,3.3),(.2,2,2.75))
    return up
def twowords(T,cue):
    page(); c=Cam(36); s=cue("two")
    def up(t): z=ramp(t,s-.2,1.0); y=ease(t/T); c.set((.3+.2*z,lerp(-12.3,-10.6,z),lerp(.4,1.5,z)),(.4*z,0,lerp(0,1.2,z)),roll=.05)
    return up
def stop(T,cue):
    page(); c=Cam(36); w=[text(a,.5,(1.2,-.12,z),"D3202B",None,rot=(pi/2,-.09,0),font="Poppins-ExtraBold.ttf") for a,z in (("STOP",2.62),("COUNTING",2.02))]; s=[cue("Stop")-.02,cue("counting")-.02]
    def up(t):
        for x,q in zip(w,s): x.hide_render=t<q; k=1+.35*max(0,1-(t-q)/.12); x.scale=(k,)*3
        c.set((.5,-10.9+.9*ease(t/T),1.6),(.45,0,1.25),roll=.05,shake=.04 if t<.5 else 0,t=t)
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    D.night(0,en("hook")); x=cue("hook","disappears"); [put(buzz(),x-.5+i*.12,.10,.4) for i in range(4)]; put(whoosh(.3,300,2500),x-.15,.4,.4); put(boom(.7),x+.02,.5,.4); put(puff(.5),x+.05,.4,.4)
    D.day(st("nobody"),en("sixyears")); [put(step(),st("nobody")+.1+i*.21,.16,(-1)**i*.4) for i in range(7)]
    [put(pop(500+30*i),st("count")+.15+i*.1,.16,-.6+i*.1) for i in range(12)]; x=cue("count","Tuesday")+.1; put(puff(),x,.45,.3); put(pop(200),x,.4,.3)
    put(ding(2600,.25),st("askmom")+.1,.05); put(stab(.8),en("who")-.42,.05); put(whoosh(.5,150,900),st("sixyears")+.2,.2)
    x=cue("teacher","plant"); put(whoosh(.35),x-.4,.28); put(rustle(.35),x,.14); put(ding(1050,.4),x+.03,.12)
    d=en("plant")-cue("plant","good"); put(voices(d,OH,300,7,3),cue("plant","good"),.18)
    d=en("list")-st("list"); [put(scratch(.17),st("list")+.12+i*(d-.4)/12,.12) for i in range(12)]
    D.night(st("awake"),st("lights")); put(click(),st("awake")+.06,.5); put(creak(.7),cue("awake","taking"),.05,-.5)
    u=st("clock"); 
    while u<en("clock")-.1: put(tick() if int((u-st("clock"))*2+.01)%2==0 else tock(),u,.18); u+=.5
    x=cue("lights","every")-.1; [put(buzz(.14),x+i*.17,.16-.0*i,(-1)**i*.5) for i in range(6)]; [put(boom(.35,55),x+i*.17,.22) for i in range(6)]
    a=st("down"); b=en("lift"); put(rumble(b-a),a,.38); put(whoosh(1.5,80,700),cue("down","hand")-.2,.6); put(boom(1.2,34),cue("down","sky"),.5)
    [put(heart(),st("bigger")+.1+i*.62,.5) for i in range(3)]; put(creak(.8,60),cue("miahouse","straight"),.12); put(voices(.5,AH,420,1,8,.2),cue("miahouse","friend"),.06,-.4)
    x=cue("lift","picked"); put(boom(1.1,38),x-.04,.75); put(creak(1.2,70),x,.22); [put(step(),x+.2+i*.08,.3,-.3) for i in range(10)]
    [put(step(),st("scream")+i*.105,.26) for i in range(int((cue("scream","screamed")-st("scream"))/.105))]; put(voices(.55,AH,430,1,5,.1),cue("scream","screamed")+.0,.10)
    put(rumble(cue("stopped","stopped")-st("stopped")),st("stopped"),.4); x=cue("stopped","stopped"); put(creak(.4,80),x,.14)
    put(whoosh(.35,100,1500),cue("points","pointed")-.35,.6); put(boom(1.3,36),cue("points","pointed"),.75); put(stab(1.2),cue("points","pointed")+.02,.12)
    put(voices(.35,AH,380,1,2,.3),st("morning")+.02,.08); D.day(st("morning"),en("morning"))
    put(rustle(.3),st("twowords")+.05,.14); D.put(rumble(en("stop")-cue("twowords","two")),cue("twowords","two"),.16)
    put(scratch(.35),en("twowords")-.3,.2); x=cue("stop","Stop"); put(boom(1.3,36),x-.02,.7); put(stab(1.3),x,.13)
# ENDEFFECTS
