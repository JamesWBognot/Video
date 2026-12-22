from town import *
from ep3 import openroom
from ep5 import MPJ,lilyroom
from ep6 import BLUE
from ep7 import closet,BIGMAX,TINYLILY,CL
from ep8 import shut,cam_prop
LINES=[
("hook","When you drop the house you live in, you have about three seconds.",.15),
("one","One. The whole street went sideways.",.15),
("two","Two. Mia grabbed my hand.",.2),
("three","Three. I closed my eyes.",.45),
("nothing","And nothing happened.",.25),
("midair","We were floating, in the middle of the air.",.2),
("under","Because under our town was a hand, with a purple sleeve.",.2),
("caught","Lily woke up, and she caught us.",.2),
("socatch","So I reached out, as far as I could, and caught her.",.3),
("back","Then we put them all back, every house, on both streets, all twelve.",.2),
("bell","And I tied a bell to my foot, so I'd never sleepwalk again.",.2),
("hello","Now every night, at three oh three, I hear two taps on my roof.",.12),
("tapback","And I tap back.",.3),
("count","Last night, I counted the houses one more time, just to be safe.",.2),
("twelve","Ten, eleven, twelve.",.35),
("thirteen","Thirteen.",.5),
("light","And somebody inside just turned on the light.",1.2),
]
# ENDLINES
NIGHT={n[0] for n in LINES}
def fallset(lit=range(12)):
    S=toyroom(True,lit=lit,wall="4F8F86"); sun(1.1,(.9,-.3,0),.2,(1,.88,.8)); area((0,-10,14),2600,6,(1,.9,.8),to=(0,4,2)); return S
def hook(T,cue):
    openroom(); c=Cam(40); k=Char(**PJ,at=(0,.4)); area((0,-5,4),190,2,(1,.85,.65),to=(0,0,1.6)); h=house(0,0,*PAL[6],face=0,w=5.2); h.scale=(.16,)*3; l=Char(**dict(LILY,scale=.1),at=(0,0)); s=.1
    def up(t):
        x=t/T; z=lerp(.62,.2,x*x); k.b=-1; k.m="open"; k.look=(.1,-.9); k.pose(t,arms={-1:(1.5,.8),1:(1.5,.8)},head=(.25,0,0),still=True); h.location=(0,-1.5,z); h.rotation_euler=(.5*x,.35*math.sin(t*2),.4*x); l.b=-1; l.m="open"; l.pose(t,x=.68,y=-1.75,z=(z+.2)/.1,arms={-1:(0,2.5+.5*math.sin(t*15)),1:(0,2.5-.5*math.sin(t*15))}); c.set((.4,-6.2+.9*x,lerp(1.9,.9,x)),(0,-.9,lerp(1.3,.8,x)))
    return up
def one(T,cue):
    S=fallset(); c=Cam(46); A=[Char(**KIDS[0]),Char(**MAN),Char(**GAL),Char(**GUY)]; P=[(1,1),(-1,4),(1.4,6),(-.6,9)]; s=cue("sideways")
    def up(t):
        x=ease(t/(T*.8))
        for i,(a,p) in enumerate(zip(A,P)): q=max(0,t-.25-.08*i); a.b=-1; a.m="open"; a.pose(t,x=p[0]-2.2*q*q,y=p[1],z=(.9*q)/a_s[i],face=.2,arms={-1:(0,2.3+.5*math.sin(t*14+i)),1:(0,2.3-.5*math.sin(t*14+i))})
        for j,h in enumerate(S.h): q=max(0,t-.5-.05*j); h.e.location[2]=1.5*q*q; h.e.rotation_euler=(.2*q*(-1)**j,.15*q,-pi/2 if j>5 else pi/2)
        c.set((0,-13,3.6),(0,8,3.8),roll=-1.35*x,shake=.05,t=t)
    a_s=(.62,1,1,1)
    return up
def two(T,cue):
    S=fallset(); c=Cam(40); k=Char(**PJ,at=(-1.3,2)); m=Char(**MIA,at=(1.3,2)); s=cue("grabbed")-.05
    def up(t): x=ramp(t,s,.18); w=.15*math.sin(t*7); [ (setattr(p,'b',-1),setattr(p,'m',"open")) for p in (k,m)]; k.pose(t,x=lerp(-1.6,-1.05,x),z=(1.6+w)/.62,arms={1:(lerp(.3,0,x),lerp(2.3,1.55,x)),-1:(0,2.2+.4*math.sin(t*13))},legs={-1:.4,1:-.4}); m.pose(t,x=lerp(1.7,1.05,x),z=(1.6-w)/.62,arms={-1:(lerp(.3,0,x),lerp(2.3,1.55,x)),1:(0,2.2-.4*math.sin(t*13))},legs={-1:-.4,1:.4}); c.set((0,-6.4,3.0),(0,2,2.9),roll=-1.0+.5*math.sin(t*1.2),shake=.05,t=t)
    return up
def three(T,cue):
    S=fallset(); c=Cam(26); k=Char(**PJ,at=(0,2)); s=cue("closed")
    def up(t): x=ramp(t,s,.15); k.b=-1; k.m="open" if t<s else "flat"; k.pose(t,z=1.6/.62,arms={-1:(0,2.2),1:(0,2.2)}); 
    def up2(t): up(t); x=ramp(t,s,.15); shut(k,lerp(1,.08,x)); c.set((0,-5.2+.5*t,3.2),(0,2,3.15),roll=-.6-.4*t,shake=.06*(1-x),t=t)
    return up2
def nothing(T,cue):
    S=fallset(); c=Cam(30); k=Char(**PJ,at=(0,2)); s=.35
    def up(t): k.b=-.8; k.m="flat"; k.look=(.8*math.sin(t*4),0); k.pose(t,z=(1.6+.05*math.sin(t*2))/.62,still=True); 
    def up2(t): up(t); x=ramp(t,s,.15); (shut(k,.08) if x<1 else None); k.eyes[0].scale=(1,1,lerp(.08,1,x)); c.set((0,-5.6,3.2),(0,2,3.05))
    return up2
def midair(T,cue):
    S=fallset(); stranger(-.95,11.5); c=Cam(46); D=[PJ,MIA,MOM,MAN,GAL,KIDS[1]]; P=[(0,1,2.2),(-1.8,2.5,3.4),(1.8,3.5,1.8),(-1.4,7,4.4),(1.6,8,5.2),(.2,5,6.2)]; A=[Char(**d) for d in D]
    def up(t):
        for i,(a,p) in enumerate(zip(A,P)): a.b=-.7; a.m="open" if i%2 else "flat"; a.pose(t+i,x=p[0],y=p[1],z=(p[2]+.18*math.sin(t*2+i))/D[i].get("scale",1),face=.3*math.sin(t+i),arms={-1:(0,1.6+.3*math.sin(t*3+i)),1:(0,1.6-.3*math.sin(t*3+i))},legs={-1:.3,1:-.3})
        for j,h in enumerate(S.h): h.e.location[2]=.9+.3*math.sin(t*1.8+j); h.e.rotation_euler=(.06*math.sin(t+j),.06*math.cos(t+j),-pi/2 if j>5 else pi/2)
        c.set((0,-11.5+.6*t,3.2),(0,8,4.6),roll=.05*math.sin(t*2))
    return up
def openpalm(X,k,skin="F2B78A",sleeve="7B5BD6",trim=("FFD84D","FF8FB3")):
    """A cupped hand under something, sleeve going away to one side."""
    e=empty((0,0,0)); e.scale=(k,)*3; box((8,6.4,1.8),(0,0,0),skin,e,.7,rough=.45); 
    for i in range(4): f=empty((-3.6,-2.4+i*1.6,.2),e); f.rotation_euler=(0,.55,0); box((3.4,1.4,1.4),(-1.4,0,0),skin,f,.5,rough=.45)
    t=empty((1.2,-3.2,.2),e); t.rotation_euler=(.5,0,.3); box((1.6,3.2,1.4),(0,-1.1,.2),skin,t,.55,rough=.45); cyl(2.6,34,(21.5,0,-.4),sleeve,e,rot=(0,pi/2,0),r2=3.6,seg=40); cyl(3.0,1.2,(5.0,0,-.3),"FFFFFF",e,rot=(0,pi/2,0),seg=40)
    for i in range(6): cyl(2.75+i*.13,.9,(7.6+i*3.6,0,-.4),trim[i%2],e,rot=(0,pi/2,0),seg=40)
    return e
def under(T,cue):
    world("1B2A55","3A4F8A",.7); box((400,2,300),(0,130,0),"4F8F86",None,0); S=Street(True,lit_(),dark=range(0),sky=False) if False else None
    b=box((30,54,1.6),(0,21,-.8),"5FAE58",None,.5); 
    T_=[house((-6.7 if i<6 else 6.7),(i%6)*8.2+2,*PAL[i],face=(pi/2 if i<6 else -pi/2),w=5.2) for i in range(12)]; box((5.2,53.8,.06),(0,21,.03),"5A6070",None,.01); e=openpalm(0,4.6); e.location=(4,18,-6.4); sun(2.0,(.75,.25,.3),.2,(1,.9,.8)); area((0,-60,-30),60000,30,(.8,.85,1),to=(0,18,-6)); c=Cam(44); s=cue("hand")-.45
    def up(t): x=ease((t-s)/1.0) if t>s else 0; c.set((lerp(-8,-22,x),lerp(-28,-108,x),lerp(12,-8,x)),(lerp(0,22,x),16,lerp(3,-3,x)),roll=.03*math.sin(t*2))
    return up
def caught(T,cue):
    S=fallset(); g=Char(**LILY,at=(0,60)); c=Cam(46); k=Char(**PJ,at=(-.8,-3),face=pi); m=Char(**MIA,at=(.8,-3),face=pi); s=cue("caught")
    def up(t): g.b=-1 if t<s else -.5; g.m="open" if t<s else "grin"; g.look=(0,-.7); g.pose(t,z=-1.05,head=(.16,.08*math.sin(t*3),0)); [p.pose(t,head=(-.3,0,0),arms={1:(0,2.4+.3*math.sin(t*12)),-1:(0,2.4-.3*math.sin(t*12))} if t>s else None) for p in (k,m)]; c.set((0,-13,2.6),(0,30,lerp(12.5,13.5,ease(t/T))))
    return up
def socatch(T,cue):
    openroom(); c=Cam(36); k=Char(**PJ,at=(0,.6)); area((0,-5,4),190,2,(1,.85,.65),to=(0,0,1.4)); h=house(0,0,*PAL[6],face=0,w=5.2); h.scale=(.13,)*3; l=Char(**dict(LILY,scale=.1),at=(0,0)); s=cue("caught")-.05
    def up(t):
        q=max(0,t-s); z=lerp(.55,.25,min(1,t/s)) if not q else .25+.17*back(min(1,q/.35)); x=ramp(t,s-.35,.33); k.b=-1 if not q else -.5; k.m="open" if not q else "grin"; k.look=(0,-.8); k.pose(t,z=lerp(0,-.35,x)*(1-ramp(t,s+.1,.4)),arms={-1:(lerp(1.5,.95,x)+.5*ramp(t,s,.35),lerp(.6,-.05,x)),1:(lerp(1.5,.95,x)+.5*ramp(t,s,.35),lerp(.6,-.05,x))},head=(.25,0,0),still=True); h.location=(0,-.85,z); h.rotation_euler=(.35*(1-ramp(t,s,.2)),0,.2); l.b=-1 if not q else -.4; l.m="open" if not q else "grin"; l.pose(t,x=.62,y=-1.25,z=(z+.02)/.1,arms={-1:(0,2.5+.5*math.sin(t*15)),1:(0,2.5-.5*math.sin(t*15))}); c.set((0,-6.6+.7*ease(t/T),1.8),(0,-.4,1.25),shake=.05 if 0<q<.15 else 0,t=t)
    return up
def back_(T,cue):
    S=toyroom(True,lit=range(12),wall=CL); sun(1.3,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**BIGMAX,at=(0,64)); J=(7,8,10,3,4,9); f=.35; k=Char(**TINYLILY,at=(.6,-3),face=pi)
    def up(t):
        for i,j in enumerate(J): x=(t-f-i*.42)/.28; z=0 if x>=1 else 30*(1-max(0,x))**2 if x>0 else 300; S.h[j].e.location[2]=z
        g.b=-.5; g.m="grin"; g.look=(.5*math.sin(t*3),-.7); g.pose(t,z=-1.05,head=(.15,.1*math.sin(t*4),0)); k.pose(t,arms={-1:(0,2.5+.4*math.sin(t*12)),1:(0,2.5-.4*math.sin(t*12))}); c.set((0,-16-1.5*ease(t/T),6),(0,28,10))
    return up
def bell(T,cue):
    openroom(); bed(0,1.6); c=Cam(36); k=Char(**PJ,at=(0,.2)); area((0,-5,5),200,2,(1,.85,.7),to=(0,.4,1.6)); e=empty((0,0,0)); ball((.42,.42,.42),(0,0,0),"FFC52E",e); cyl(.26,.36,(0,0,-.08),"FFC52E",e,r2=.14); ball((.12,.12,.12),(0,0,-.26),"8A5A1A",e,10); s=cue("bell")
    def up(t): x=.55*abs(math.sin(t*7)) if t>s else 0; k.b=-.3; k.m="grin"; k.look=(.2,-.7); k.pose(t,z=1.0,legs={-1:1.45,1:1.45+x},head=(.15,0,0),y=.0); e.location=(.32,-1.35,.95+.8*x); e.rotation_euler=(0,.6*math.sin(t*22)*(t>s),0); c.set((.2,-8.0+.7*ease(t/T),2.4),(0,0,1.45))
    return up
def hello(T,cue):
    import ep8; a=cue("two"); return ep8.taps(T,lambda w,k=0:a if w=="Two" else a+.26)
def tapback(T,cue):
    S=closet(gone=(),lit=range(12)); sun(1.1,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**BIGMAX,at=(2,64)); H=Hand(k=.72,**BLUE); s=(cue("tap"),cue("tap")+.24); area((-8,-14,16),3000,6,(1,.9,.8),to=(5,3,5)); k=Char(**TINYLILY,at=(2.6,-1),face=-.2)
    def up(t): d=min(abs(t-q) for q in s); u=ease(min(1,t/(s[0]-.05))); z=lerp(20,10.5,u)+1.3*min(1,d/.12)*(t>s[0]-.1); H.set((7.6,2.2,z),.5,.4,(0,0,-pi/2+.5),point=True); g.m="grin"; g.b=-.4; g.look=(.4,-.8); g.pose(t,z=-1.02,head=(.15,.1*math.sin(t*3),0)); k.m="grin"; k.b=-.4; k.pose(t,arms={1:(0,2.5+.3*math.sin(t*11))}); c.set((2.0,-16.5,4.4),(4.6,6,7.8),shake=.05 if d<.08 else 0,t=t)
    return up
def nightstreet(**k): S=Street(True,**k); return S
def count(T,cue):
    S=nightstreet(); stranger(-2.9,16); c=Cam(44); k=Char(**PJ,at=(.2,-5),face=pi)
    def up(t): k.pose(t,walk=.9,y=lerp(-6,-1,t/T),arms={1:(1.5+.1*math.sin(t*9),.3+.5*math.sin(t*2.4))}); y=t/T; c.set((0,lerp(-13.5,-8.5,y),3.4),(0,lerp(8,13,y),3.4))
    return up
def twelve(T,cue):
    S=nightstreet(); c=Cam(44); W=(("Ten",3),("Eleven",4),("Twelve",5)); q=[cue(w) for w,_ in W]; N=[text(str(10+i),2.6,(6.0,10.2+8.2*(i+1),9.0),"FFE03A",font="Anton-Regular.ttf",emit=1.5) for i in range(3)]
    def up(t):
        n=max(0,sum(t>=a-.02 for a in q)-1); y=n+0.0
        for i,(o,a) in enumerate(zip(N,q)): x=(t-a+.02)/.15; o.scale=(max(.001,back(x)),)*3 if x>0 else (.001,)*3
        yy=lerp(6,22,ease(t/T)); c.set((-1.5,yy-6,3.8),(5.0,yy+13,5.4))
    return up
def thirteenset():
    S=nightstreet(); h=house(0,56,"3A3F52","1B1E28",face=0,w=6.2,h=5.2); W=[o for o in h.children if o.data.materials and o.data.materials[0] in (M.get(("9AD8FF",.1,0,0,0)),)]
    for o in W: o.data.materials[0]=mat("10131C",.1)
    box((9,9,.12),(0,55,.02),"4A3A2C",None,.04); area((-14,36,14),2600,6,(.62,.74,1),to=(0,54,3)); return S,h,W
def thirteen(T,cue):
    S,h,W=thirteenset(); c=Cam(40); n=text("13",3.0,(0,55,10.2),"E5484D",font="Anton-Regular.ttf",emit=1.6); k=Char(**PJ,at=(.3,36),face=pi); a=cue("Thirteen")-.05
    def up(t): x=(t-a)/.15; n.scale=(max(.001,back(x)),)*3 if x>0 else (.001,)*3; k.pose(t,still=True); c.set((0,lerp(24,29,ease(t/T)),3.0),(0,55,4.8),shake=.08 if 0<t-a<.2 else 0,t=t)
    return up
def light(T,cue):
    S,h,W=thirteenset(); c=Cam(34); s=cue("light")-.05; k=Char(**PJ,at=(.5,42.5),face=pi); d=bpy.data.lights.new("p",'POINT'); d.energy=0; d.color=(1,.75,.4); L=link(bpy.data.objects.new("p",d)); L.location=(0,51,2.6); f=text("",.1,(0,0,-9),"000000")
    # a small dark shape with two eyes, behind the lit window
    e=empty((0,0,0)); V=sorted((o.matrix_world.translation.copy() for o in W),key=lambda v:v[0]) if W else [Vector((1.5,52.6,2.2))]; bpy.context.view_layer.update(); V=sorted([o.matrix_world.translation.copy() for o in W],key=lambda v:-v[0]); v=V[0]; e.location=(v[0],v[1]-.12,v[2]-.18); box((.62,.05,.62),(0,0,0),"0B0D14",e,.02); P=[ball((.13,.05,.16),(q*.14,-.05,.06),"FFFFFF",e,12,emit=2.5) for q in (-1,1)]
    def up(t):
        o=t>s; 
        for w in W: w.data.materials[0]=mat(WARM,emit=2.4) if o else mat("10131C",.1)
        d.energy=240 if o else 0; e.scale=(1,)*3 if o else (.001,)*3; b=.1 if s+.95<t<s+1.07 else 1; [setattr(p,'scale',(1,1,b)) for p in P]; k.pose(t,still=True); x=ease((t-s)/(T-s)) if o else 0; c.set((lerp(0,v[0]*.75,x),lerp(33,43.6,x),lerp(3.0,2.7,x)),(lerp(0,v[0],x),53,lerp(3.6,v[2]+.15,x)))
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    x=en("three"); put(rumble(x),0,.45); put(whoosh(2.4,90,1100),.05,.5); put(voices(1.4,AH,380,6,4,-.2),.9,.08); [put(boom(.9,40),cue(n,w),.7) for n,w in (("one","One"),("two","Two"),("three","Three"))]; put(creak(1.4,45),st("one")+.3,.35); put(voices(1.2,AH,330,8,3,.1),st("one")+.6,.10); put(whoosh(1.4,90,1400),st("two"),.5); put(rustle(.15),cue("two","grabbed"),.3); put(whoosh(1.2,90,1600),st("three"),.5)
    put(ding(1318,1.4),st("midair")+.1,.06); put(ding(1760,1.4),st("midair")+.6,.05); put(whoosh(1.2,60,700),cue("under","hand")-.4,.5); put(boom(1,34),cue("under","Purple"),.45); put(ding(1568,1),cue("caught","caught"),.10); put(voices(.9,AH,320,9,7,.2),cue("caught","caught")+.2,.10); x=cue("socatch","caught"); put(whoosh(.9,90,1200),x-.9,.4); put(boom(.5,70),x,.6); put(ding(1568,1),x+.1,.10)
    [ (put(boom(.25,95),st("back")+.62+i*.42,.45,(-1)**i*.4),put(pop(400+40*i),st("back")+.62+i*.42,.2)) for i in range(6)]; [put(ding(2637,.35),cue("bell","bell")+.02+i*.22,.13) for i in range(7)]; a=cue("hello","two"); [put(tock(),a+i*.26,1.0) for i in range(2)]; [put(boom(.3,80),a+i*.26,.4) for i in range(2)]; a=cue("tapback","tap"); [put(tock(),a+i*.24,1.0) for i in range(2)]
    D.night(st("hello"),en("light"),.015); [put(step(),st("count")+.1+i*.3,.2) for i in range(int((en("count")-st("count"))/.3))]; [put(pop(380+60*i),cue("twelve",w),.3) for i,w in enumerate(("Ten","Eleven","Twelve"))]; x=cue("thirteen","Thirteen"); put(boom(1.6,30),x-.04,.95); put(stab(1.3),x,.13); x=cue("light","light"); put(rumble(en("light")-st("light")),st("light"),.35); put(click(),x-.05,1.4); put(buzz(.6),x,.06); put(creak(1.0,75),x+.45,.16)
# ENDEFFECTS
