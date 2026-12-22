from town import *
NIGHT={"hook","packing","there","shh","find","porchlight","never","again","fiveatonce","ran","click","dark","tape","toytown","lily","moving","notback"}
CAPY={"lily":.82}
LINES=[
("hook","My best friend disappeared. And tonight, she called me.",.2),
("packing","She said, Max, it isn't taking us. It's packing us.",.2),
("there","The Parkers. My teacher. They were all there. In one giant cardboard box.",.25),
("toytown","Because we don't live in a town. We live in a toy town.",.25),
("lily","And the hand belongs to a girl named Lily. She's eight.",.2),
("moving","Lily is moving away tomorrow. And she wants to take us with her.",.15),
("shh","But she packs at night, because she's supposed to be asleep.",.15),
("find","So she can only find the houses with a light on.",.2),
("porchlight","That's why my mom turned on the porch light.",.2),
("never","And I hid us. Forty six times, I hid us so well that we got left behind.",.2),
("again","And every time, Lily came back, and set the whole town up again.",.2),
("notback","But this time, she isn't coming back.",.3),
("fiveatonce","That night, she took five houses at once.",.15),
("ran","Only mine was left. So I ran to the light switch.",.15),
("click","Click. Nothing.",.25),
("dark","The power was out.",.3),
("tape","And above us, I heard tape. Lily was closing the box.",1.0),
]
# ENDLINES
from ep3 import openroom,darkstreet,moon,GONE2
def hook(T,cue):
    openroom(); c=Cam(30); k=Char(**PJ,at=(-.2,.6)); w,L=walkie((0,0,0),.52); area((0,-5,3),150,2,(1,.85,.7),to=(0,.6,1.6)); s=cue("called")-.1
    def up(t): x=ramp(t,s,.15); k.b=-1; k.m="frown" if t<s else "open"; k.look=(.6*(1-x),.5*(1-x)); k.pose(t,arms={-1:(1.6*x,-.3*x),1:(1.6*x,-.3*x)}); w.location=(-.2,-.38,lerp(-3,.4,x)); w.rotation_euler=(-.1,.06*math.sin(t*50)*x,0); L.scale=(1,)*3 if int(t*12)%2 else (.5,)*3; c.set((-.2,-6.6+1.2*ease(t/T),2.0),(-.2,.6,1.5))
    return up
def packing(T,cue):
    inbox(); c=Cam(38); m=Char(**MIA,at=(0,2)); w,L=walkie((0,0,0),.42); area((-3,-8,8),900,4,(1,.92,.8),to=(0,2,1.5)); s=cue("packing",0)-.2
    def up(t): x=ramp(t,s,.7); m.b=-.6 if t<s else -.2; m.m="open"; m.pose(t,talk=True,arms={-1:(1.5,-.3),1:(1.5*(1-x),lerp(-.3,2.3,x))}); w.location=(-.3,1.0,.5); c.set((0,lerp(-4.2,-13,x),lerp(1.9,7,x)),(0,lerp(2,10,x),lerp(1.5,4.6,x)))
    return up
def there(T,cue):
    inbox(); stranger(4.4,13.5,-.1); c=Cam(40); A=[Char(**MAN,at=(-5.6,8.5),face=.4),Char(**GAL,at=(-2.6,8.0),face=.2),Char(**LADY,at=(2.6,8.4),face=-.2),Char(**GUY,at=(5.4,8.0),face=-.4),Char(**MIA,at=(0,5.2))]; area((-4,-8,12),2300,6,(1,.92,.8),to=(0,8,2)); s=cue("giant")-.3
    def up(t):
        for i,a in enumerate(A): a.m="grin"; a.b=-.3; a.pose(t+i*.3,arms={(-1)**i:(0,2.4+.35*math.sin(t*10+i))})
        x=ramp(t,s,.9); p=t/s; c.set((lerp(-4.5,3.5,ease(p)) if t<s else lerp(3.5,0,x),lerp(-3.5,-22,x),lerp(3.4,23,x)),(lerp(-3.5,2.5,ease(p)) if t<s else lerp(2.5,0,x),9,lerp(2.6,3.0,x)))
    return up
def toytown(T,cue):
    toyroom(True,gone=GONE2,lit=(6,)); sun(1.6,(.8,-.3,0),.2,(1,.85,.75)); c=Cam(44); k=Char(**PJ,at=(.6,2),face=0); s=cue("toy")-.35
    def up(t): k.b=-1; k.m="open"; k.pose(t); x=ease((t-s)/(T-s-.05)) if t>s else 0; y=t/s if t<s else 1; c.set((lerp(1,38,x),lerp(-7+.8*y,-78,x),lerp(2.6,64,x)),(lerp(.6,0,x),lerp(2,22,x),lerp(1.9,-2,x)))
    return up
def lily(T,cue):
    toyroom(True,gone=GONE2,lit=(6,)); sun(1.2,(.9,-.3,0),.2,(1,.85,.75)); c=Cam(46); g=Char(**LILY,at=(0,66)); k=Char(**PJ,at=(.4,-3),face=pi); s=cue("Lily")-.2
    def up(t): y=ease(t/(s+.3)); g.m="smile" if t<s else "grin"; g.b=-.4; g.look=(0,-.6); g.pose(t,z=lerp(-3.9,-1.15,y),head=(.12,.1*math.sin(t*2),0)); k.pose(t,still=True); c.set((0,lerp(-11,-13,t/T),2.6),(0,30,lerp(9,13.5,y)))
    return up
def moving(T,cue):
    toyroom(True,gone=GONE2,lit=(6,)); sun(1.3,(.9,-.35,0),.2,(1,.85,.75)); c=Cam(46); g=Char(**LILY,at=(0,66)); [carton(x,y,z,q,l,r) for x,y,z,q,l,r in ((-42,80,-36,3.2,"BOOKS",.2),(-41,80,-10.4,2.5,"SHOES",.1),(42,82,-36,3.4,"CLOTHES",-.2),(41,82,-8.8,2.4,"TOYS",-.1))]
    H=house(0,0,*PAL[0],face=0,w=5.2); s=cue("she")
    def up(t): g.m="grin" if t>s else "frown"; g.b=-.8; g.look=(0,-.7); x=ramp(t,s,.6); g.pose(t,z=-1.05,head=(.12,.12*math.sin(t*2),0),arms={-1:(1.45*x,-.12),1:(1.45*x,-.12)}); H.location=(0,42,lerp(-60,4.2,x)); H.scale=(1.5,)*3; H.rotation_euler=(0,.1*math.sin(t*4),.2); y=ease(t/T); c.set((0,-17-3*y,13),(0,40,15))
    return up
def shh(T,cue):
    toyroom(True,gone=GONE2,lit=()); sun(.7,(.9,-.35,0),.2,(.75,.8,1)); c=Cam(36); g=Char(**LILY,at=(0,58)); tr,o=torch(g.arm[1],(0,-.25,-1.2),.8); tr.rotation_euler=(1.4,0,0); area((14,8,2),26000,9,(1,.85,.55),to=(0,55,16)); s=cue("supposed")
    def up(t): x=ramp(t,s,.3); g.m="flat" if t>s else "smile"; g.b=-.5; g.look=(.9*math.sin(t*3),0); g.pose(t,z=-1.2,arms={1:(1.45,.0),-1:(lerp(0,2.55,x),lerp(0,-.42,x))},head=(0,.06,0)); y=ease(t/T); c.set((0,-16+6*y,14),(0,58,13.5))
    return up
def find(T,cue):
    S=toyroom(True,gone=(1,8),lit=(9,)); c=Cam(44); sun(.55,(.9,-.3,0),.2,(.7,.78,1)); H=Hand(k=.72); d=bpy.data.lights.new("s",'SPOT'); d.energy=26000; d.color=(1,.9,.65); d.spot_size=.42; d.spot_blend=.35; d.shadow_soft_size=.3; L=link(bpy.data.objects.new("s",d)); L.location=(0,30,34); t0=empty((0,0,0)); q=L.constraints.new('TRACK_TO'); q.target=t0; q.track_axis='TRACK_NEGATIVE_Z'; q.up_axis='UP_Y'; s=cue("light")-.5
    def up(t): x=ramp(t,s,.5); a=(4*math.sin(t*3)-2,lerp(4,20,t/s if t<s else 1),0); t0.location=(lerp(a[0],6.7,x),lerp(a[1],26.6,x),2); H.set((lerp(-3,6.7,x),lerp(33,26.6,x),lerp(17,10.5,x)),.3,.7,(0,0,-pi/2)); y=ease(t/T); c.set((-3,-8+3*y,13),(1.5,20,4))
    return up
def porchlight(T,cue):
    import ep3; return ep3.porch(T,lambda w,k=0:cue("turned"))
def never(T,cue):
    S=toyroom(True,gone=[i for i in range(12) if i!=6],lit=()); sun(1.0,(.9,-.3,.3),.2,(.7,.8,1)); area((-10,-20,14),5200,8,(1,.85,.6),to=(4,2,2)); c=Cam(42); k=Char(**PJ,at=(2.8,0.6),face=-pi/2+.7); s=cue("left")-.7; n=text("46",7,(-1,30,9),"FFE03A",font="Anton-Regular.ttf",emit=1); q=cue("Forty")
    def up(t): k.b=-1; k.m="frown"; k.pose(t); x=ease((t-s)/(T-s)); n.scale=(max(.001,back((t-q)/.2)),)*3 if q<t<s else (.001,)*3; c.set((lerp(-3,20,x),lerp(-13,-66,x),lerp(4,44,x)),(lerp(2.4,0,x),lerp(4,20,x),lerp(4.2,-2,x)))
    return up
def again(T,cue):
    S=toyroom(False,gone=()); c=Cam(44); g=Char(**LILY,at=(0,66)); r=(6,0,7,1,8,2,9,3,10,4,11,5); H=Hand(k=.72); a=.1
    def up(t):
        for j,i in enumerate(r): x=(t-a-j*.17)/.22; z=0 if x>=1 else 26*(1-max(0,x))**2 if x>0 else 200; S.h[i].e.location[2]=z if j else 0
        j=min(11,max(1,int((t-a)/.17))); p=S.h[r[j]].pos; g.m="grin"; g.b=-.4; g.look=(.4*math.sin(t*4),-.6); g.pose(t,z=-1.15,head=(.12,.08*math.sin(t*5),0)); H.set((0,0,-300)); y=ease(t/T); c.set((0,-22-3*y,14),(0,24,7.5))
    return up
def notback(T,cue):
    toyroom(True,gone=GONE2,lit=(6,)); sun(1.4,(.9,-.3,0),.2,(.9,.88,1)); c=Cam(40); e=empty((-6,86,-36)); box((3,3,60),(0,0,30),"FFFFFF",e,.2); box((40,2,26),(0,-1.8,47),"E5484D",e,.6); text("SOLD",17,(0,-3.2,42.5),"FFFFFF",e,font="Anton-Regular.ttf"); [carton(x,y,-36,q,l,z) for x,y,q,l,z in ((-34,70,2.6,"KITCHEN",.2),(34,72,2.9,"BOOKS",-.2))]
    def up(t): y=ease(t/T); c.set((lerp(4,0,y),lerp(-34,-14,y),20),(-3,70,14))
    return up
def fiveatonce(T,cue):
    S=toyroom(True,gone=GONE2,lit=(2,3,4,5,11)); sun(1.0,(.8,-.4,.2),.2,(.75,.82,1)); area((0,-10,34),9000,10,(1,.88,.65),to=(0,22,2)); c=Cam(46); A=[Hand(k=.62),Hand(k=.62)]; o=(2,3,4,5,11); b=.05
    def up(t):
        for j,i in enumerate(o):
            q=t-b-.25-j*.33; h=S.h[i]; h.e.location[2]=0 if q<0 else 120*q*q
        for m,H in enumerate(A):
            J=[j for j in range(5) if j%2==m]; j=min(J,key=lambda j:abs(t-b-.25-j*.33)); q=t-b-.25-j*.33; p=S.h[o[j]].pos; z=8+(120*q*q if q>0 else 150*q*q); H.set((p[0],p[1],min(z,60)),.55,.5,(0,0,pi/2 if p[0]<0 else -pi/2))
        y=ease(t/T); c.set((2,-13-2*y,9+2*y),(-.5,18,5),shake=.06,t=t)
    return up
def ran(T,cue):
    openroom(); c=Cam(36); k=Char(**PJ,at=(3,0)); area((0,-6,4),160,2.5,(1,.85,.7),to=(0,0,1.5)); box((.7,.14,1.0),(-2.9,4.78,2.5),"FFFFFF",None,.05); sw=box((.2,.2,.4),(-2.9,4.66,2.5),"D5D2CA",None,.04); s=T*.78
    def up(t): x=min(1,t/s); k.b=-1; k.m="open"; k.pose(t,x=lerp(3.6,-2.5,x),y=lerp(-.6,3.2,x),walk=2.3 if x<1 else 0,face=-pi*.62 if x<1 else pi+.15,arms=None if x<1 else {-1:(1.95,0)}); y=ease(t/T); c.set((lerp(.8,-1.4,y),-8.4+1.8*y,2.8),(lerp(1.0,-1.7,y),2,2.1))
    return up
def click(T,cue):
    openroom(); c=Cam(26); box((1.5,.14,2.2),(-3,4.78,3.2),"FFFFFF",None,.08); sw=box((.42,.3,.9),(-3,4.62,3.2),"D5D2CA",None,.08); hd=box((.62,1.6,.62),(-2.85,3.6,2.7),"F2B78A",None,.16); area((-3,-2,4.5),130,1.5,(1,.9,.8),to=(-3,4.8,3.2)); s=[.08,cue("Nothing"),cue("Nothing")+.28]
    def up(t): n=sum(t>q for q in s); sw.rotation_euler=(.35*(-1)**n,0,0); d=min(abs(t-q) for q in s); hd.location=(-2.85,3.65+.15*max(0,1-d/.1),2.62+.16*(-1)**n); c.set((-3,-2.4+.4*ease(t/T),3.3),(-3,4.8,3.15))
    return up
def dark(T,cue):
    world("05070F","0A1020",.25); box((40,1,40),(0,8,0),"10182E",None,0); c=Cam(30); k=Char(**PJ,at=(-.7,1)); m=Char(**dict(MOM,shirt="F3A0B0",pants="F3A0B0"),at=(1.0,2)); a=area((-4,-3,7),110,3,(.6,.75,1),to=(0,1,2)); 
    def up(t):
        for q in (k,m): q.b=-1; q.m="flat"; q.look=(0,.9 if t>T*.55 else 0); q.pose(t,still=True)
        c.set((0,-8.6+.7*ease(t/T),2.6),(.1,1.4,2.2))
    return up
def tape(T,cue):
    world("0A1026","1A2A55",.4); S=Street(True,gone=[i for i in range(12) if i!=6],dark=range(12),sky=False); [S.lamp(i,False) for i in range(len(S.lamps))]; c=Cam(50); k=Char(**PJ,at=(.8,-4),face=pi); m=Char(**dict(MOM,shirt="F3A0B0",pants="F3A0B0"),at=(-1.0,-3.6),face=pi)
    g=Char(**LILY,at=(-4,66)); area((10,20,30),16000,10,(1,.87,.62),to=(-4,56,16)); area((-8,-14,12),900,5,(.7,.8,1),to=(0,-2,2)); bx=carton(-6,50,-15,2.6,"TOWN",0); f=[box((13,20.8,.5),(0,0,0),"D9AE78",None,.1) for _ in (0,1)]; tp=box((30,3.2,.3),(0,0,0),"F0D9A8",None,.05,emit=.15); box((400,2,200),(0,110,30),"5A4A7A",None,0); s=cue("closing")
    def up(t):
        x=ramp(t,.5,s-.4); y=ramp(t,s-.1,.8); g.m="flat"; g.b=-.8; g.look=(-.1,-.9); g.pose(t,z=-.75,head=(.2,0,0),arms={-1:(1.0,-.1),1:(1.0+.12*math.sin(t*6),-.1)})
        for q,o in zip((-1,1),f): a=lerp(1.9,0,x)*q; o.location=(-6+q*(13-6.5*math.cos(a)),50,5.9+6.5*abs(math.sin(a))); o.rotation_euler=(0,a,0)
        tp.location=(lerp(-46,-6,y),50,6.6); [p.pose(t,still=True,head=(-.35,0,0)) for p in (k,m)]; z=ease(t/T); c.set((0,-15.5+1.2*z,3.0),(-1.5,20,8.8))
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    x=cue("hook","called")-.1; put(rumble(1.6),0,.25); put(static(.7),x,.13); put(click(),x,.5); put(static(.3),st("packing")+.02,.05); put(rustle(.3),cue("packing","packing")-.1,.15); put(whoosh(.7,150,1400),cue("packing","packing")-.2,.4); put(voices(1.3,AH,300,7,4,.1),st("there")+.05,.05); put(whoosh(.9,120,1200),cue("there","giant")-.3,.5)
    put(whoosh(1.6,60,800),cue("toytown","toy")-.4,.75); put(boom(1.4,32),cue("toytown","toy"),.6); put(rumble(1.8),st("lily"),.4); put(boom(1,34),cue("lily","Lily")-.1,.5); put(ding(1560,.7),cue("lily","eight"),.08); put(voices(.4,AH,330,1,9,.3),cue("lily","eight")+.4,.05)
    put(boom(.5,55),st("moving")+.1,.35); put(whoosh(.6,150,1200),cue("moving","she"),.35); put(rustle(.35),cue("moving","take"),.14); D.night(st("shh"),en("find"),.012); put(click(),st("shh")+.05,.8); put(filt(R.normal(0,1,int(.55*SR)),2600,7500)*np.sin(np.pi*tt(.55)/.55),cue("shh","supposed")+.1,.10); put(whoosh(.8,200,1200),st("find")+.2,.2); put(pop(600),cue("find","light")-.1,.3); put(rumble(1.2),cue("find","houses"),.3)
    put(click(),cue("porchlight","turned"),1.0); put(buzz(.4),cue("porchlight","turned"),.05); put(boom(.8,40),cue("never","Forty"),.45); put(whoosh(1.4,60,700),cue("never","left")-.6,.6); D.night(st("never"),en("never"),.01); D.day(st("again"),en("again"),.03); [put(boom(.25,95),st("again")+.32+j*.17,.35,(-1)**j*.4) for j in range(11)]; [put(pop(400+25*j),st("again")+.32+j*.17,.12) for j in range(11)]
    put(boom(1.2,34),cue("notback","isn't"),.55); put(stab(1),cue("notback","isn't"),.10); a=st("fiveatonce"); [ (put(boom(.5,45),a+.28+j*.33,.6),put(whoosh(.3,150,2000),a+.3+j*.33,.4,(-1)**j*.5)) for j in range(5)]; put(rumble(en("fiveatonce")-a),a,.35)
    x=en("ran")-st("ran"); [put(step(),st("ran")+i*.11,.26) for i in range(int(x*.78/.11))]; put(click(),st("click")+.08,1.3); put(click(),cue("click","Nothing"),1.2); put(click(),cue("click","Nothing")+.28,1.2); put(boom(.9,38),st("dark"),.4); [put(heart(),st("dark")+.3+i*.6,.5) for i in range(2)]
    x=cue("tape","tape"); put(rumble(en("tape")-st("tape")),st("tape"),.35); put(boom(.6,50),st("tape")+.6,.4); put(static(.9)*np.linspace(.5,1.3,int(.9*SR)),cue("tape","closing")-.1,.35); put(boom(1.3,34),en("tape")-1.0,.7); put(stab(1.2),en("tape")-1.0,.10)
# ENDEFFECTS
