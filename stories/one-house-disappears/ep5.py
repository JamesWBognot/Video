from town import *
from ep3 import openroom,darkstreet,moon
NIGHT={"hook","left","roof","turn","died","tried","books","lay","tries","here","stopped","face","there","picked","window","count","eleven"}
NOCAP={"here"}
CAPY={"there":.87}
LINES=[
("hook","The box was closing, and our house had no lights.",.15),
("left","In one minute, my mom and I would be left behind, forever.",.2),
("roof","I had one flashlight, so I climbed onto the roof, and waved it.",.2),
("turn","Lily didn't even turn around.",.2),
("died","And then the battery died.",.3),
("tried","My mom said, it's okay, Max. We tried.",.25),
("books","But then I saw my notebooks, forty six of them, all those white pages.",.2),
("lay","So we tore them out, and laid them down the middle of the street.",.15),
("tries","Forty six tries, one giant word.",.25),
("here","It said, here!",.6),
("stopped","The tape stopped.",.3),
("face","And a giant face came down from the sky.",.15),
("there","And whispered, there you are.",.3),
("picked","She picked us up so gently, my mom didn't even spill her coffee.",.2),
("newroom","New room, new window, twelve houses, and Mia's right next door.",.2),
("threw","So I threw away my list.",.2),
("window","But that night, I looked past the town, past Lily, and out of her window.",.15),
("count","And I counted the houses on her street, twelve.",.35),
("eleven","This morning, there were eleven.",1.1),
]
# ENDLINES
SOLO=[i for i in range(12) if i!=6]; MPJ=dict(MOM,shirt="F3A0B0",pants="F3A0B0")
def roomnight(e=1.2): S=toyroom(True,gone=SOLO,lit=()); sun(e,(.9,-.3,0),.2,(.85,.82,1)); return S
class Closing:
    def __init__(s): s.b=carton(-6,50,-15,2.6,"TOWN"); s.f=[box((13,20.8,.5),(0,0,0),"D9AE78",None,.1) for _ in (0,1)]; s.t=box((30,3.2,.3),(0,0,0),"F0D9A8",None,.05,emit=.15)
    def set(s,x,y):
        for q,o in zip((-1,1),s.f): a=lerp(1.9,0,x)*q; o.location=(-6+q*(13-6.5*math.cos(a)),50,5.9+6.5*abs(math.sin(a))); o.rotation_euler=(0,a,0)
        s.t.location=(lerp(-46,-6,y),50,6.6)
def hook(T,cue):
    roomnight(); area((10,20,30),14000,10,(1,.87,.62),to=(-4,56,16)); c=Cam(48); g=Char(**LILY,at=(-4,66)); B=Closing(); k=Char(**PJ,at=(2.4,-3),face=pi-.2); m=Char(**MPJ,at=(.4,-2.4),face=pi); s=cue("And"); area((-6,-16,10),900,5,(.8,.85,1),to=(1,-3,2))
    def up(t):
        x=ease(t/s); g.m="flat"; g.b=-.7; g.look=(0,-.9); g.pose(t,z=-.75,head=(.2,0,0),arms={-1:(1.0,-.1),1:(1.0,-.1)}); B.set(x,ease((t-s*.6)/1.0)); [p.pose(t,still=True,head=(-.3*(t<s),0,0),face=(pi if t<s else lerp(pi,.1,ramp(t,s,.35)))) for p in (k,m)]
        for p in (k,m): p.b=-1; p.m="open"
        y=ramp(t,s,.4); c.set((lerp(0,1.2,y),lerp(-15,-9.6,y),lerp(3,2.7,y)),(lerp(-1.5,1.4,y),lerp(20,-2.6,y),lerp(8.8,2.4,y)))
    return up
def left(T,cue):
    roomnight(.9); area((-10,-20,14),4200,8,(.9,.88,1),to=(4,2,2)); c=Cam(44); k=Char(**PJ,at=(2.8,0.2),face=-pi/2+.7); m=Char(**MPJ,at=(2.9,2.4),face=-pi/2+.6); s=cue("left")-.3
    def up(t): x=ease((t-.1)/(T-.2)); k.m=m.m="frown"; k.b=m.b=-1; k.pose(t); m.pose(t); c.set((lerp(-4,24,x),lerp(-13,-74,x),lerp(4,50,x)),(lerp(2.4,0,x),lerp(4,20,x),lerp(4.2,-2,x)))
    return up
def roofset(t0=1):
    S=roomnight(1.0); k=Char(**PJ,at=(6.7,.6),face=pi-.25); tr,o=torch(k.arm[1],(0,-.25,-1.2),1.3); return S,k,tr,o
ZR=5.0
def roof(T,cue):
    S,k,tr,o=roofset(); c=Cam(44); area((2,-10,14),1500,4,(1,.88,.7),to=(6.7,1,6)); g=Char(**LILY,at=(-14,74),face=pi); s=cue("waved")-.35; r=cue("roof")-.3; d=bpy.data.lights.new("s",'SPOT'); d.energy=9000; d.color=(1,.9,.65); d.spot_size=.5; L=link(bpy.data.objects.new("s",d)); L.location=(7,1,9); e=empty((0,70,12)); q=L.constraints.new('TRACK_TO'); q.target=e; q.track_axis='TRACK_NEGATIVE_Z'; q.up_axis='UP_Y'
    def up(t):
        x=ease(t/r) if t<r else 1; w=math.sin((t-s)*11)*(t>s); g.pose(t,z=-1.6); k.pose(t,z=lerp(3.3,7.05,x)/.62*1.0,arms={1:(2.7,.25+.45*w),-1:(2.6 if t<r else .2,.5)},legs=None); e.location=(18*w-6,70,14); y=ease(t/T); c.set((5.2,-11.5+1*y,8.6),(5.2,3,8.2))
    return up
def turn(T,cue):
    S,k,tr,o=roofset(); c=Cam(44); g=Char(**LILY,at=(-3,66),face=pi); B=Closing(); s=T; area((4,-10,14),1200,4,(1,.88,.7),to=(6.7,1,6)); area((10,20,34),9000,10,(1,.87,.7),to=(-4,60,14))
    def up(t): w=math.sin(t*13); B.set(1,1); g.pose(t,z=-1.0,head=(0,0,.1*math.sin(t*3)),arms={1:(.9+.1*math.sin(t*9),0),-1:(.9,0)}); k.pose(t,z=7.05/.62,arms={1:(2.7,.25+.5*w),-1:(2.6,.25-.5*w)}); y=ease(t/T); c.set((5.6,-12,9.2),(3.6,20,11.0))
    return up
def died(T,cue):
    openroom(); c=Cam(26); tr,o=torch(None,(0,0,2.0),2.2); tr.rotation_euler=(.25,0,.5); box((1.0,1.0,1.0),(.35,.7,1.7),"F2B78A",None,.25); d=bpy.data.lights.new("p",'POINT'); d.energy=90; d.color=(1,.88,.6); L=link(bpy.data.objects.new("p",d)); L.location=(.8,-2.2,2.4); area((-3,-5,5),110,2,(.8,.85,1),to=(0,0,2)); s=cue("battery"); f=cue("died")
    def up(t): on=t<f and (t<s or math.sin(t*37)>-.2); d.energy=90 if on else 0; o.data.materials[0]=mat("FFF3C4",emit=8) if on else mat("4A4A44"); c.set((.9,-6.4+.6*ease(t/T),2.7),(.2,0,2.05),shake=.02,t=t)
    return up
def tried(T,cue):
    openroom(); bed(-3.2,3.0); c=Cam(34); area((0,-5,5),190,2,(1,.85,.7),to=(0,.4,1.8)); m=Char(**MPJ,at=(.75,.7),face=-.55); k=Char(**PJ,at=(-.95,.3),face=.45); s=cue("it's")
    def up(t): m.b=-.9; m.m="smile"; m.look=(-.5,-.6); m.pose(t,talk=s<t<T-.4,arms={-1:(.55,.75)},head=(.12,-.05,0)); k.b=-1; k.m="frown"; k.look=(.2,-.7); k.pose(t,head=(.18,0,0)); c.set((-.1,-8.8+1.1*ease(t/T),2.6),(-.05,.5,2.05))
    return up
def books(T,cue):
    openroom(); O=[notebook((-1.6+(i%6)*.8,2.2-.75*(i//6%3),.05+.22*(i//18)+.07*(i%3)),("C2503F","3E6C8F","4E8C57","7D4F9E","D98A2B")[i%5],math.sin(i*3)*.6,str(i+1),.9) for i in range(46)]; k=Char(**PJ,at=(0,3.4)); c=Cam(36); s=cue("All")-.1; g=area((1.5,4.4,5.4),900,2,(.75,.85,1),to=(.4,1.2,0)); area((0,-6,5),160,2,(1,.85,.7),to=(0,.4,1)); pg=[box((1.05,1.4,.04),(0,0,-9),"FFFFFF",None,.01,emit=.35) for _ in range(6)]
    def up(t):
        x=ramp(t,s,.25); k.b=-.2 if t<s else .3; k.m="open" if t<cue("Forty") else "grin"; k.look=(.6,-.6); k.pose(t,arms={1:(0,2.5*x),-1:(0,2.5*x)},head=(.15*(1-x),0,0))
        for i,p in enumerate(pg): q=t-s-i*.07; p.location=(-1.9+.76*i,1.4+.5*math.sin(i*2),lerp(.9,3.9+.5*math.sin(i*2.4),min(1,q/.5))) if q>0 else (0,0,-9); p.rotation_euler=(1.1,.3*math.sin(t*4+i),.3*math.sin(i))
        y=ease(t/T); c.set((0,-9.0+1.0*y,5.2-.5*y),(0,1.6,1.75))
    return up
FONT=dict(H=("101","101","111","101","101"),E=("111","100","111","100","111"),R=("110","101","110","101","101"))
def pages():
    P=[]; r=random.Random(3); y=41.5; box((7.7,54,.1),(0,21,.16),"39404F",None,.02)
    for ch in "HERE":
        for row in FONT[ch]:
            for i,b in enumerate(row):
                if b=="1": o=box((2.25,1.52,.05),((i-1)*2.36,y,.24),"FFFFFF",None,.01,rot=(0,0,r.uniform(-.05,.05)),emit=.8); P.append(o)
            y-=1.62
        y-=2.7
    return P
def lay(T,cue):
    roomnight(1.0); P=pages(); c=Cam(44); area((-8,-10,16),2600,6,(.9,.9,1),to=(0,8,1)); k=Char(**PJ,at=(1,8)); m=Char(**MPJ,at=(-1,10)); n=len(P); p=[(o,o.location.copy()) for o in P]
    def up(t):
        x=t/T
        for i,(o,l) in enumerate(p): q=(x*1.15-i/n)*n/7; o.location=(l[0],l[1],l[2]+ (0 if q>=1 else 3*(1-max(0,q))**2 if q>0 else -60))
        f=lerp(38,4,x); k.b=.3; m.b=-.2; k.m="open"; m.m="open"; k.pose(t,x=2.0,y=f,walk=2.6,face=.0,arms={-1:(1.2,.2)}); m.pose(t,x=-1.9,y=f+1.6,walk=1.9,face=.0,arms={1:(1.2,.2)}); c.set((0,f-13,6.5),(0,f,1.6))
    return up
def tries(T,cue):
    roomnight(1.1); pages(); c=Cam(44); area((0,-6,20),5200,8,(.9,.9,1),to=(0,12,0)); k=Char(**PJ,at=(3.1,-1.6),face=.2); m=Char(**MPJ,at=(-3.1,-1.4),face=-.2)
    def up(t): x=ease(t/T); k.b=m.b=-.5; k.m=m.m="flat"; [p.pose(t,head=(-.3*x,0,0)) for p in (k,m)]; c.set((0,lerp(-11,-9,x),lerp(3.2,20,x)),(0,lerp(0,13,x),lerp(1.8,0,x)))
    return up
def here(T,cue):
    roomnight(1.1); pages(); c=Cam(44); area((0,10,50),26000,14,(.92,.92,1),to=(0,20,0)); k=Char(**PJ,at=(3.1,-1.6),face=.2); m=Char(**MPJ,at=(-3.1,-1.4),face=-.2)
    def up(t): x=ease(t/T); [p.pose(t,head=(-.4,0,0)) for p in (k,m)]; c.set((0,19.0,lerp(64,56,x)),(0,20.5,0),shake=.12 if t<.18 else 0,t=t)
    return up
def stopped(T,cue):
    roomnight(1.0); c=Cam(46); g=Char(**LILY,at=(-3,66),face=pi); B=Closing(); pages(); s=cue("stopped"); area((10,14,34),11000,10,(1,.87,.7),to=(-4,60,14)); k=Char(**PJ,at=(2.9,-3),face=pi)
    def up(t): x=ramp(t,s+.12,.35); B.set(1,min(1,.55+.6*t) if t<s else 1); g.b=-.9; g.m="open"; g.look=(-.2,-.8); g.pose(t,z=-.95,face=lerp(pi,.35,x),arms={1:(.9,0),-1:(.9,0)},still=True); k.pose(t,still=True,head=(-.3,0,0)); c.set((1,-13,4),(-1.5,24,10.5))
    return up
def face(T,cue):
    roomnight(1.0); pages(); c=Cam(50); g=Char(**LILY,at=(0,52)); area((0,-6,40),15000,12,(1,.88,.7),to=(0,40,14)); k=Char(**PJ,at=(1.2,-2.6),face=pi); m=Char(**MPJ,at=(-1.2,-2.2),face=pi); s=cue("came")-.2
    def up(t): x=ease((t-.1)/(T-.3)); g.m="flat"; g.b=-.8; g.look=(0,-.9); g.pose(t,y=lerp(66,46,x),z=lerp(-.3,-1.0,x),head=(.30*x,0,0)); [p.pose(t,still=True,head=(-.35,0,0)) for p in (k,m)]; c.set((0,-13,2.6),(0,30,lerp(13,14.5,x)))
    return up
def there(T,cue):
    roomnight(1.0); c=Cam(40); g=Char(**LILY,at=(0,46)); area((0,0,40),15000,12,(1,.88,.7),to=(0,40,16)); s=cue("there")
    def up(t): x=ramp(t,s-.1,.3); g.m="flat" if t<s else "grin"; g.b=-1; g.look=(0,-.6); g.pose(t,z=-1.0,head=(.28,.10*x,0),talk=s<t<s+.6); c.set((0,lerp(-10,-2,ease(t/T)),9),(0,44,18.0))
    return up
def picked(T,cue):
    toyroom(True,gone=range(12)); sun(1.2,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(44); c1=empty((0,0,0)); h=house(0,2.0,*PAL[6],face=0,w=5.2,parent=None) if False else house(0,2.0,*PAL[6],face=0,w=5.2); b=box((9,7.5,.5),(0,.5,-.3),"79C75C",None,.2); H=[Hand(k=.8),Hand(k=.8)]; m=Char(**MPJ,at=(1.3,-1.5)); mug_=empty((0,-.15,-1.15),m.arm[-1]); cyl(.2,.4,(0,0,0),"E5484D",mug_); cyl(.17,.02,(0,0,.2),"4A2C1A",mug_); k=Char(**PJ,at=(-1.3,-1.6)); area((-6,-16,20),4200,7,(1,.9,.8),to=(0,0,9)); Z=[h,b]; z0=[0,-.3]
    def up(t):
        z=lerp(5,17,ease(t/T)); w=.03*math.sin(t*2.5)
        for o,q in zip(Z,z0): o.location[2]=z+q; o.rotation_euler=(0,w,0)
        for q,X in zip((-1,1),H): X.set((q*4.5,.6,z+2.2),.35,.4,(0,q*.0+(-q)*.35,0 if q<0 else pi))
        k.m="grin"; k.b=-.4; k.pose(t,z=z/.62,arms={-1:(0,2.6+.2*math.sin(t*9)),1:(0,2.6+.2*math.sin(t*9))}); m.m="smile"; m.b=-.4; m.pose(t,z=z,arms={-1:(1.3,.05)}); c.set((0,-17.5,z+3.4),(0,0,z+2.8))
    return up
def newroom(T,cue):
    S=toyroom(False,wall="8ED8C4"); c=Cam(44); s=cue("Mia's")-.25; g=Char(**LILY,at=(0,68)); k=Char(**KID,at=(2.4,4.6),face=-pi/2+.2); m=Char(**MIA,at=(2.4,7.2),face=-pi/2-.2); a=area((-8,2,9),900,4,to=(3,6,1.5)); d=bpy.data.lights[-1]
    # Mia's house stands next door in the new town
    S.h[7].e.location[2]=-200; q=house(6.7,10.2,*PAL[1],face=-pi/2,w=5.2); S.h[1].e.location[2]=-200; house(-6.7,10.2,*PAL[7],face=pi/2,w=5.2); b=cue("window"); w=cue("Twelve"); stranger(9.8,6.1,-pi/2)
    def up(t):
        g.m="grin"; g.b=-.4; g.look=(0,-.6); g.pose(t,z=-1.1,head=(.12,.08*math.sin(t*4),0)); k.m=m.m="grin"; k.b=m.b=-.4; k.pose(t,arms={1:(0,2.5+.3*math.sin(t*11))}); m.pose(t,arms={-1:(0,2.5+.3*math.sin(t*11+1))})
        if t<b-.2: y=ease(t/b); c.set((-3+2*y,-30,20),(-6,60,20))
        elif t<w-.05: y=(t-b)/(w-b); c.set((-20,10+4*y,34),(-37,100,46))
        elif t<s: y=(t-w)/(s-w); c.set((0,-22+4*y,22),(0,20,1))
        else: S.h[0].hide(); y=ease((t-s)/(T-s)); c.set((-6.6+.8*y,3.6,3.0),(3.0,5.9,1.9))
    return up
def threw(T,cue):
    room("9ADBC9","B98352"); c=Cam(34); k=Char(**KID,at=(-1.0,.6),face=.5); cyl(.8,1.7,(1.3,.6,.85),"8D96A8",r2=.95); cyl(.8,.05,(1.3,.6,1.7),"3A3F4C"); n=notebook((0,0,0),"C2503F",0,"47",.75); s=cue("threw")-.05
    def up(t):
        x=ramp(t,s-.25,.3); q=max(0,min(1,(t-s)/.45)); k.m="grin" if t>s else "smile"; k.b=-.3; k.pose(t,arms={1:(lerp(1.2,2.2,x),.2)}); n.location=(lerp(-.3,1.3,q),-.2+.8*q,1.6+3.4*q*(1-q)*1.4-.9*q) if q<1 else (0,0,-9); n.rotation_euler=(1.0+q*5,.2,q*3); c.set((.1,-11.0+1.0*ease(t/T),2.9),(.1,.6,1.9))
    return up
def lilyroom(lit=True,gone=False,hand=False):
    """New room at night with a real window: a street of giant houses outside."""
    world("0B1530","22355F",.55); S=Street(True,dark=[i for i in range(12) if i not in (6,7)],sky=False); [S.lamp(i,False) for i in range(len(S.lamps))]
    box((36,60,2.4),(0,21,-2.2),"C98F5B",None,.5); w="5FA896"; W=(-34,34,2,66)  # window hole
    box((100,2,220),(-84,104,20),w,None,0); box((100,2,220),(84,104,20),w,None,0); box((70,2,60),(0,104,-28),w,None,0); box((70,2,70),(0,104,101),w,None,0)
    for a in ((72,4,3,0,0.5),(72,4,3,0,67.5),(3,4,70,-35,34),(3,4,70,35,34)): box(a[:3],(a[3],102.5,a[4]),"FFFFFF",None,.3)
    return S
def bigstreet(n=12):
    """Lily's own street outside, seen across a lawn: two rows of six."""
    H=[]; box((1400,900,2),(0,640,-40),"4C8F4A",None,0)
    for i in range(12):
        x=-90+36*(i%6); y=430 if i<6 else 300; z=-38+(62 if i<6 else 0); 
        if i<6: box((330,60,64),(0,455,-8),"5AA056",None,2) if i==0 else None
        c,r=PAL[(i*5+2)%12]; e=house(x,y,c,r,0,w=5.2); e.location[2]=z; e.scale=(5.6,)*3; H.append(e)
        for o in e.children:
            m=o.data.materials[0] if getattr(o.data,"materials",None) else None
            if m and m==M.get(("9AD8FF",.1,0,0,0)): o.data.materials[0]=mat(WARM,emit=2.2)
    sun(1.4,(.9,.25,-.4),.05,(.62,.74,1)); ball((46,46,46),(120,800,330),"FFF6DA",emit=1.6); r=random.Random(5)
    for i in range(50): ball((3,3,3),(r.uniform(-420,420),850,r.uniform(120,560)),"FFFFFF",emit=3,seg=8)
    return H
def window(T,cue):
    S=lilyroom(); bigstreet(); c=Cam(48); k=Char(**PJ,at=(1.0,-3.4),face=pi); g=Char(**dict(LILY,scale=11),at=(19,76),face=.2); area((-6,-14,14),1500,6,(1,.88,.7),to=(0,0,2)); area((-20,20,50),22000,14,(.8,.85,1),to=(20,74,10)); 
    def up(t): g.m="smile"; g.b=-.3; g.pose(t,z=-1.55,still=True,head=(.35,.25,0)); g.eyes and [setattr(q,'scale',(1,1,.08)) for q in g.eyes]; k.pose(t,still=True,head=(-.12,0,0)); x=ease(t/T); c.set((0,lerp(-13,20,x*x),lerp(3,18,x)),(0,100,lerp(20,34,x)))
    return up
def count(T,cue):
    S=lilyroom(); H=bigstreet(); c=Cam(64); s=cue("And"); e=cue("Twelve"); N=[text(str(i+1),20,(h.location[0],h.location[1]-30,h.location[2]+41),"FFE03A",font="Anton-Regular.ttf",emit=1.5) for i,h in enumerate(H)]
    def up(t):
        for i,n in enumerate(N): x=(t-.1-i*(e-.2)/12)/.16; n.scale=(max(.001,back(x)),)*3 if x>0 else (.001,)*3
        c.set((0,lerp(0,8,ease(t/T)),30),(0,300,22))
    return up
def eleven(T,cue):
    S=lilyroom(); H=bigstreet(); c=Cam(44); A=Hand(sleeve="6FA8F5",k=4.4,trim=("6FA8F5","6FA8F5")); s=.15; k=Char(**PJ,at=(.6,-2),face=pi); area((-6,-14,14),1100,6,(1,.88,.7),to=(0,0,2)); area((120,120,260),900000,60,(.7,.8,1),to=(0,300,40)); j=8; p=H[j].location.copy(); e=cue("eleven")
    def up(t):
        x=max(0,t-e+.1); z=170*ease(x/1.7); A.set((p[0],p[1],(p[2]+49+z) if x else lerp(260,p[2]+49,ease(t/(e-.1)))),.6 if x else .25,.5,(0,0,0)); H[j].location=(p[0],p[1],p[2]+z); H[j].rotation_euler=(0,.09*math.sin(t*4)*(x>0),0); k.b=-1; k.pose(t,still=True,head=(-.15,0,0)); y=ease(t/T); c.set((0,lerp(-10,-12,y),2.9),(0,104,lerp(26,33,y)),shake=.05 if 0<x<.4 else 0,t=t)
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    put(boom(.6,50),.3,.5); put(static(.8)*np.linspace(.5,1.3,int(.8*SR)),cue("hook","closing")-.1,.3); put(rumble(en("left")),0,.3); put(stab(.8),cue("hook","no"),.08); put(whoosh(1.6,60,700),st("left")+.2,.5); put(boom(1.2,34),cue("left","Forever"),.6)
    put(click(),cue("roof","flashlight"),.9); [put(step(),st("roof")+.9+i*.12,.26) for i in range(7)]; [put(whoosh(.2,300,2500),cue("roof","waved")-.1+i*.28,.18,(-1)**i*.4) for i in range(3)]; put(static(.5),st("turn")+.3,.14); put(rumble(1.4),st("turn"),.3)
    [put(buzz(.1),cue("died","battery")+i*.13,.13) for i in range(3)]; put(click(),cue("died","died"),1.1); put(boom(.8,40),cue("died","died")+.05,.4); D.night(st("tried"),en("books"),.012); put(rustle(.4),cue("books","All")-.1,.3); put(ding(1320,1),cue("books","All"),.09)
    d=en("lay")-st("lay"); [put(rustle(.16),st("lay")+.05+i*d/12,.3,(-1)**i*.4) for i in range(12)]; [put(step(),st("lay")+i*.13,.18) for i in range(int(d/.13))]; put(whoosh(1.2,80,900),st("tries")+.3,.45); x=cue("here","Here"); put(boom(1.5,34),x-.02,.9); put(ding(880,1.2),x,.10)
    put(static(cue("stopped","stopped")-st("stopped")),st("stopped"),.2); put(tock(),cue("stopped","stopped"),.4); put(rumble(en("face")-st("face")),st("face"),.45); put(whoosh(1.2,60,600),st("face")+.3,.5); put(boom(1,34),en("face")-.2,.4); put(ding(1568,1.2),cue("there","there")+.1,.10); put(ding(2093,1.2),cue("there","there")+.25,.07)
    put(whoosh(1.4,120,900),st("picked")+.1,.35); put(creak(.6,120),st("picked")+.3,.06); D.day(st("newroom"),en("threw"),.045); [put(pop(420+80*i),cue("newroom",w,k),.3) for i,(w,k) in enumerate((("New",0),("New",1),("Twelve",0),("Mia's",0)))]; put(voices(.6,AH,340,3,4,.2),cue("newroom","next"),.06)
    put(whoosh(.3),cue("threw","threw")-.05,.3); put(boom(.3,130),cue("threw","threw")+.45,.5); put(rustle(.2),cue("threw","threw")+.45,.2); D.night(st("window"),en("eleven"),.016); put(whoosh(1.5,80,600),st("window")+.8,.3)
    d=cue("count","Twelve")-st("count"); [put(pop(330+26*i),st("count")+.12+i*(d-.2)/12,.2,(i%6-2.5)*.15) for i in range(12)]; put(rumble(en("eleven")-st("eleven")),st("eleven"),.5); x=cue("eleven","eleven"); put(boom(1.6,30),x-.1,.95); put(creak(1.3,60),x,.2); put(stab(1.4),x,.13)
# ENDEFFECTS
