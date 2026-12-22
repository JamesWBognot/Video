from town import *
from ep3 import openroom
from ep5 import bigstreet,MPJ
from ep6 import sill,BLUE
LINES=[
("hook","There's a giant outside my window, and the giant is me.",.2),
("raised","I raised my hand, he raised his.",.15),
("fist","I spun around, he spun around.",.2),
("ran","So I ran home and asked my mom, what's in my closet?",.12),
("toys","She said, just your old toys. You've been packing them away, one every night.",.3),
("onenight","One, every night.",.25),
("opened","So I opened the closet.",.25),
("tiny","And there was a tiny street, with nine tiny houses.",.2),
("girl","And in the middle, a tiny girl with pigtails was holding something up.",.15),
("close","I got really, really close.",.2),
("sign","It was a sign, and it said, please stop.",.3),
("sky","I whispered, Lily? And outside, the whole sky whispered, Lily?",.25),
("mytown","Because my town is in Lily's bedroom.",.15),
("hertown","And Lily's town is in my closet.",.3),
("touched","So I reached down, and touched her roof.",.35),
("mine","And something touched mine.",1.2),
]
# ENDLINES
NIGHT={n[0] for n in LINES}
BIGMAX=dict(PJ,scale=11); TINYLILY=dict(LILY,scale=.62); CL="4E6FA8"
GONEL=(7,8,10)
def closet(**k): S=toyroom(True,gone=k.pop("gone",GONEL),lit=k.pop("lit",(0,2,3,4,5,9,11)),wall=CL,**k); return S
def giantout(): 
    H=sill(); g=Char(**dict(PJ,scale=70),at=(10,620)); area((-300,100,300),3.2e6,90,(.8,.87,1),to=(10,600,110)); return H,g
def hook(T,cue):
    H,g=giantout(); c=Cam(48); k=Char(**PJ,at=(-1.2,101.2),face=pi); s=cue("me")-.15
    def up(t): x=ease(t/1.3); g.b=-1; g.m="open"; g.look=(-.2,-.5); g.pose(t,z=lerp(-2.6,-.66,x),still=True,head=(.1,0,0)); k.b=-1; k.m="open"; q=ramp(t,s,.2); k.pose(t,z=2/.62,still=True,face=lerp(pi,.25,q),head=(-.25*(1-q),0,0)); c.set((0,lerp(89.5,91.5,ease(t/T)),4.4),(1,150,19))
    return up
def raised(T,cue):
    H,g=giantout(); c=Cam(48); k=Char(**PJ,at=(-1.0,101.2),face=pi); a=cue("raised")-.05; b=cue("raised",1)-.05
    def up(t): x=ramp(t,a,.25); y=ramp(t,b,.25); g.b=-.8; g.m="flat"; g.look=(-.1,-.5); g.pose(t,z=-.66,arms={-1:(0,2.55*y)},still=True); k.pose(t,z=2/.62,arms={1:(0,2.55*x)},still=True); c.set((0,91-.6*ease(t/T),4.4),(1,150,19))
    return up
def fist(T,cue):
    H,g=giantout(); c=Cam(48); k=Char(**PJ,at=(-1.0,101.2),face=pi); a=cue("spun")-.05; b=cue("spun",1)-.05
    def up(t): x=ease((t-a)/.55) if t>a else 0; y=ease((t-b)/.55) if t>b else 0; g.b=-.8; g.m="open"; g.look=(-.1,-.5); g.pose(t,z=-.66,face=2*pi*y,arms={-1:(0,1.2),1:(0,1.2)} if 0<y<1 else None,still=True); k.pose(t,z=2/.62,face=pi+2*pi*x,arms={-1:(0,1.2),1:(0,1.2)} if 0<x<1 else None,still=True); c.set((0,91-.6*ease(t/T),4.4),(1,150,19))
    return up
def ran(T,cue):
    openroom(); bed(-3.2,3.0); c=Cam(34); area((0,-5,5),190,2,(1,.85,.7),to=(0,.4,1.8)); m=Char(**MPJ,at=(1.0,.9),face=-.6); k=Char(**PJ,at=(-1,.3),face=.6); s=cue("asked")
    def up(t): x=min(1,t/(s*.9)); k.b=-1; k.m="open"; k.look=(.4,.6); k.pose(t,x=lerp(-4.5,-1.0,x),walk=2.4 if x<1 else 0,face=pi/2 if x<1 else .7,talk=t>s,arms=None if x<1 else {1:(1.5,.2)}); m.m="smile"; m.look=(-.5,-.5); m.pose(t); c.set((-.1,-9.2+.9*ease(t/T),2.7),(0,.5,2.1))
    return up
def toys(T,cue):
    openroom(); c=Cam(30); area((0,-5,5),190,2,(1,.85,.7),to=(0,.4,2.4)); m=Char(**MPJ,at=(0,.9)); mg=empty((0,-.15,-1.15),m.arm[-1]); cyl(.2,.4,(0,0,0),"E5484D",mg); cyl(.17,.02,(0,0,.2),"4A2C1A",mg); s=cue("One")
    def up(t): m.m="smile"; m.b=-.4; m.look=(0,-.2); m.pose(t,talk=t<T-.3,arms={-1:(1.3,.1)},head=(0,.14*ramp(t,s,.4),0)); c.set((0,lerp(-9.4,-7.0,ease(t/T)),2.9),(0,.9,2.7))
    return up
def onenight(T,cue):
    S=closet(gone=(),lit=range(12)); sun(1.0,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(44); q=[cue("One"),cue("Every"),cue("Night")]; J=(7,8,10)
    def up(t):
        for a,j in zip(q,J): x=t-a+.02; k=1 if x<0 else max(.001,1-x/.14); S.h[j].e.scale=(k,)*3
        n=sum(t>a for a in q); c.set((-5+1.5*n,-12+4*n,11-1.0*n),(4.5,20,2.5),shake=.07 if any(0<t-a<.12 for a in q) else 0,t=t)
    return up
def opened(T,cue):
    openroom(); c=Cam(38); box((4.6,.3,7.2),(0,3.2,3.6),"6A4A30",None,.05); D=[]
    for q in (-1,1): e=empty((q*2.1,2.95,0)); box((2.05,.18,6.6),(-q*1.02,0,3.4),"FFFFFF",e,.06); ball((.22,.22,.22),(-q*1.8,-.2,3.2),"FFC52E",e,12); D.append((q,e))
    g=box((4.0,.06,6.4),(0,3.06,3.4),"FFD98A",None,0,emit=.7); k=Char(**PJ,at=(0,-.6),face=pi); s=cue("opened")-.05; a=area((0,2.6,3.4),0,3,(1,.8,.45),to=(0,-4,1)); d=bpy.data.lights[-1] if False else [l for l in bpy.data.lights if l.type=='AREA'][-1]
    L=a.data if hasattr(a,"data") else d
    def up(t):
        x=ramp(t,s,.7)
        for q,e in D: e.rotation_euler=(0,0,q*1.9*x)
        L.energy=700*x; k.pose(t,arms={-1:(1.4,.5*x),1:(1.4,.5*x)}); c.set((0,-9.2+1.4*ease(t/T),3.3),(0,2,2.9))
    return up
def tiny(T,cue):
    closet(); sun(1.2,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**BIGMAX,at=(0,66)); s=.1
    def up(t): x=ease((t-s)/1.0); g.b=-1; g.m="open"; g.look=(.5*math.sin(t*2.2),-.7); g.pose(t,z=lerp(-3.6,-1.05,x),head=(.16,.1*math.sin(t*2),0)); c.set((0,lerp(-14,-17,ease(t/T)),lerp(7,12,ease(t/T))),(0,30,10))
    return up
def girl(T,cue):
    closet(); stranger(-2.9,19); sun(.9,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(42); k=Char(**TINYLILY,at=(0,8)); area((-4,0,9),900,4,(1,.9,.8),to=(0,8,1.5)); b=box((2.6,.1,1.5),(0,7.6,-9),"FFFDF2",None,.04); s=cue("tiny")
    def up(t): x=ease(t/(T*.75)); k.b=-1; k.m="open"; k.pose(t,arms={-1:(0,2.85),1:(0,2.85)},z=.25*abs(math.sin(t*8))); b.location=(0,7.75,2.95+.12*abs(math.sin(t*8))); b.rotation_euler=(0,.08*math.sin(t*9),0); b.data.materials[0]=mat("C9C3B0"); c.set((0,lerp(-20,1.2,x),lerp(20,4.0,x)),(0,lerp(12,8,x),lerp(0,2.0,x)))
    return up
def close(T,cue):
    closet(); sun(1.0,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**BIGMAX,at=(0,60)); k=Char(**TINYLILY,at=(0,-3.4),face=pi)
    def up(t): x=ease(t/T); g.b=-.7; g.m="flat"; g.look=(0,-.5); g.pose(t,y=lerp(64,34,x),z=lerp(-1.05,-1.35,x),head=(.12,0,0)); k.pose(t,still=True,head=(-.35,0,0)); c.set((0,-12.5,2.6),(0,30,12))
    return up
def sign(T,cue):
    closet(); sun(.9,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(34); k=Char(**TINYLILY,at=(0,8)); area((-4,0,9),900,4,(1,.9,.8),to=(0,7.6,2)); e=empty((0,7.5,3.1)); box((3.4,.12,2.0),(0,0,0),"FFFDF2",e,.05); W=[(text(a,.72,(0,-.1,z),q,e,font="Poppins-ExtraBold.ttf"),cue(w)-.03) for a,z,q,w in (("PLEASE",.32,"27324F","please"),("STOP",-.48,"D3202B","stop"))]
    def up(t):
        k.b=-1; k.m="frown"; k.pose(t,arms={-1:(0,2.9),1:(0,2.9)})
        for o,q in W: o.hide_render=t<q; r=1+.35*max(0,1-(t-q)/.12); o.scale=(r,)*3
        c.set((0,lerp(-1.6,.2,ease(t/T)),2.7),(0,8,2.35))
    return up
def sky(T,cue):
    v=cue("Lily",1); closet(); sun(1.0,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**BIGMAX,at=(0,48)); k=Char(**TINYLILY,at=(.2,-3.4),face=pi); a=cue("Lily")-.1
    def up(t): z=ramp(t,v-.7,.5); g.b=-1; g.m="open" if a<t<a+.4 or v-.05<t<v+.45 else "flat"; g.look=(0,-.6); g.pose(t,z=-1.1,head=(.15,0,0),still=True); k.b=-1; k.m="open"; k.pose(t,face=lerp(pi,.1,z)); c.set((0,lerp(-12.5,-8.6,z),lerp(2.8,2.1,z)),(0,lerp(30,-3.4,z)+(20*z),lerp(12,7.5,z)),shake=.05 if v<t<v+.4 else 0,t=t)
    return up
def mytown(T,cue):
    toyroom(True,lit=(6,),wall="4F8F86"); sun(1.1,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**LILY,at=(0,60)); k=Char(**PJ,at=(0,-3.2),face=.0)
    def up(t): g.b=-.6; g.m="smile"; g.look=(0,-.7); g.pose(t,z=-1.05,head=(.15,0,0)); k.b=-1; k.m="flat"; k.pose(t); c.set((0,-12.2,2.6),(0,26,lerp(10.5,11.5,ease(t/T))))
    return up
def hertown(T,cue):
    closet(); sun(1.1,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**BIGMAX,at=(0,60)); k=Char(**TINYLILY,at=(0,-3.2),face=.0)
    def up(t): g.b=-.8; g.m="flat"; g.look=(0,-.7); g.pose(t,z=-1.05,head=(.15,0,0)); k.b=-1; k.m="flat"; k.pose(t); c.set((0,-12.2,2.6),(0,26,lerp(10.5,11.5,ease(t/T))))
    return up
def touched(T,cue):
    S=closet(lit=(0,2,3,4,5,9,11,6)); sun(1.0,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**BIGMAX,at=(-6,64)); H=Hand(k=.72,**BLUE); s=cue("touched"); area((-8,-14,16),3000,6,(1,.9,.8),to=(5,3,5))
    def up(t): x=ease((t-.15)/(s-.15)); d=t-s; g.b=-1; g.m="flat"; g.look=(.5,-.8); g.pose(t,z=-1.05,head=(.2,0,0)); H.set((7.6,2.2,lerp(24,10.5,x)),.5,.4,(0,0,-pi/2+.5),point=True); S.h[6].e.scale=(1,1,1-.06*math.exp(-d*5)*math.cos(d*25) if d>0 else 1); c.set((lerp(1.0,2.0,ease(t/T)),-15.5,4.4),(5.4,6,7.6),shake=.05 if 0<d<.25 else 0,t=t)
    return up
def mine(T,cue):
    s=cue("touched"); openroom(); bed(-2.6,2.6); k=Char(**PJ,at=(0,.6)); area((0,-5,5),170,2,(1,.85,.7),to=(0,.4,1.8)); c=Cam(38); r=random.Random(4); D=[(ball((.12,.12,.12),(0,0,-9),"FFFFFF",None,8),r.uniform(-2.5,2.5),r.uniform(-1,3),r.uniform(0,.5),r.uniform(2,5)) for _ in range(40)]; X=300
    # outside view, set far away from the bedroom
    h=house(X,2,*PAL[6],face=0,w=5.2); box((60,40,1),(X,8,-.5),"5FAE58",None,0); H=Hand(k=.8); H.set((X,0,200)); area((X-8,-14,18),4200,7,(.8,.87,1),to=(X,2,6)); [tree(X+q*5.5,7,1.1,"4DB35A") for q in (-1,1)]; box((200,1,120),(X,60,30),"4F8F86",None,0); e=s+.62
    def up(t):
        d=t-s
        if t<e:
            k.b=-1; k.m="flat" if d<0 else "open"; k.look=(0,.95 if d>0 else 0); k.pose(t,still=True,head=(-.4*ramp(t,s,.12),0,0))
            for o,x,y,q,v in D: z=7.6-v*max(0,d-q*.3); o.location=(x,y,z) if d>q*.3 and z>0 else (0,0,-9)
            c.set((0,-7.6,2.7),(0,1,3.1),shake=.12*math.exp(-d*4) if d>0 else 0,t=t)
        else:
            x=(t-e)/(T-e); H.set((X+.9,1.6,11.25),.5,.4,(0,.05*math.sin(t*3),.35),point=True); c.set((X-1,lerp(-15,-19,ease(x)),4),(X,2,lerp(7.6,8.8,ease(x))))
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    put(rumble(en("fist")),0,.42); put(boom(1.2,33),.7,.6); put(stab(1),cue("hook","me"),.12); put(whoosh(.25),cue("raised","raised")-.05,.2); put(whoosh(.9,60,600),cue("raised","raised",1)-.1,.6); put(whoosh(.45),cue("fist","spun")-.05,.25); put(whoosh(1,60,600),cue("fist","spun",1)-.1,.65); D.night(0,en("fist"),.014)
    [put(step(),st("ran")+i*.11,.26) for i in range(int((cue("ran","asked")-st("ran"))*.9/.11))]; put(rustle(.2),st("toys")+.2,.06); [put(boom(.8,40),cue("onenight",w),.65) for w in ("One","Every","Night")]; [put(puff(.3),cue("onenight",w)+.02,.3) for w in ("One","Every","Night")]
    put(creak(.8,130),cue("opened","opened")-.05,.35); put(ding(1046,1.2),cue("opened","closet"),.08); put(ding(1568,1.2),cue("opened","closet")+.12,.05); put(rumble(1.6),st("tiny"),.35); put(whoosh(1.4,120,900),st("girl")+.1,.35); [put(voices(.25,AH,520,1,6,.1),st("girl")+1.6+i*.4,.03) for i in range(3)]; put(whoosh(1,50,500),st("close")+.1,.5)
    put(pop(520),cue("sign","please"),.3); put(boom(.7,44),cue("sign","stop"),.55); put(boom(1.6,30),cue("sky","Lily",1)-.05,.8); put(rumble(1.2),cue("sky","Lily",1)-.4,.5); put(whoosh(.4,100,900),st("mytown")-.1,.35); put(whoosh(.4,100,900),st("hertown")-.1,.35)
    x=cue("touched","touched"); put(whoosh(.8,80,700),x-.7,.35); put(tock(),x,1.0); put(boom(.5,70),x,.45); x=cue("mine","touched"); put(boom(1.6,34),x,1.0); put(tock(),x,.9); put(creak(1.0,60),x+.1,.3); put(rustle(.6),x+.1,.14); put(rumble(1.6),x,.5); put(stab(1.2),x+.62,.12)
# ENDEFFECTS
