from town import *
from ep3 import openroom
from ep5 import MPJ
from ep6 import BLUE
from ep7 import closet,BIGMAX,TINYLILY,GONEL,CL
LINES=[
("hook","I've been stealing houses in my sleep.",.2),
("signal","It started when I found out my best friend's town was in my closet, and mine was in her bedroom.",.15),
("taps","So we made a signal. Two taps on the roof means hello.",.25),
("wrong","But houses kept disappearing, and I swear, I never touched them.",.2),
("note","Then I remembered the note in my notebook, the one I wrote while I was asleep.",.25),
("camera","So that night, I set up a camera.",.2),
("three","Three oh three. I sat straight up.",.2),
("walked","My eyes were closed, and I walked to the closet.",.2),
("picked","And I picked up Lily's house, with Lily still in it.",.2),
("tilt","And that's when my whole town started to tip over.",.15),
("coffee","My mom finally spilled her coffee.",.2),
("wake","And everybody screamed the same thing. Max! Wake up!",.25),
("opened","So I opened my eyes.",.3),
("hand","And I was holding a whole house in my hand.",.2),
("dropped","And I was so surprised, that I dropped it.",1.1),
]
# ENDLINES
NIGHT={n[0] for n in LINES}
def shut(g,q=.08): [setattr(e,'scale',(1,1,q)) for e in g.eyes]
def hook(T,cue):
    closet(); sun(1.1,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**BIGMAX,at=(0,64)); H=house(0,0,*PAL[8],face=0,w=5.2); s=cue("sleep")-.2; 
    def up(t): g.m="smile"; g.b=0; g.pose(t,z=-1.02+.01*math.sin(t*3),still=True,head=(.1,.14*math.sin(t*1.8),0),arms={-1:(1.45,-.12),1:(1.45,-.12)}); shut(g); H.location=(0,40,2.6+.4*math.sin(t*3)); H.scale=(1.05,)*3; H.rotation_euler=(0,.07*math.sin(t*2),.2); c.set((0,-17+2.5*ease(t/T),12),(0,40,14.5))
    return up
def signal(T,cue):
    s=cue("And")-.05; X=400; toyroom(True,lit=(6,),wall="4F8F86"); sun(1.1,(.9,-.3,0),.2,(1,.88,.8)); g=Char(**LILY,at=(0,60)); k=Char(**PJ,at=(0,-3.2)); g2=Char(**BIGMAX,at=(0,60)); k2=Char(**TINYLILY,at=(0,-3.2)); c=Cam(46); wall=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.data.materials and o.data.materials[0]==mat("4F8F86")]
    def up(t):
        a=t<s
        for w in wall: w.data.materials[0]=mat(CL if a else "4F8F86")
        for p,on,z in ((g,not a,-1.05),(g2,a,-1.05)): p.b=-.5; p.m="smile"; p.look=(0,-.7); p.pose(t,z=z if on else -30,head=(.15,.08*math.sin(t*3),0))
        for p,on in ((k,not a),(k2,a)): p.b=-.3; p.m="grin"; p.pose(t,z=0 if on else -40,arms={1:(0,2.5+.3*math.sin(t*11))})
        q=t if a else t-s; c.set((0,-12.2+.25*q,2.6),(0,26,11))
    return up
def taps(T,cue):
    S=toyroom(True,lit=(6,),wall="4F8F86"); sun(1.1,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**LILY,at=(2,64)); H=Hand(k=.72); s=(cue("Two"),cue("taps")+.02); area((-8,-14,16),3000,6,(1,.9,.8),to=(5,3,5)); k=Char(**PJ,at=(2.6,-1),face=-.2)
    def up(t):
        d=min(abs(t-q) for q in s); u=ease(min(1,t/(s[0]-.1))); z=lerp(24,10.5,u)+1.3*min(1,d/.13)*(t>s[0]-.13); H.set((7.6,2.2,z),.5,.4,(0,0,-pi/2+.5),point=True); g.m="grin"; g.b=-.4; g.look=(.4,-.8); g.pose(t,z=-1.02,head=(.15,.1*math.sin(t*3),0)); k.m="grin"; k.b=-.4; k.pose(t,arms={1:(0,2.5+.3*math.sin(t*11))}); c.set((2.0,-16.5,4.4),(4.6,6,7.8),shake=.05 if d<.08 else 0,t=t)
    return up
def wrong(T,cue):
    S=closet(); sun(1.0,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(44); s=cue("disappearing")-.1; P=[(3,s),(4,s+.22),(9,s+.44)]; k=Char(**TINYLILY,at=(.9,-1)); v=cue("And")
    def up(t):
        for j,a in P: x=t-a; q=1 if x<0 else max(.001,1-x/.15); S.h[j].e.scale=(q,)*3
        k.b=-1; k.m="frown"; k.pose(t,arms={-1:(.3,1.2),1:(.3,1.2)} if t>v else None,head=(0,0,.25*math.sin(t*5) if t>v else 0)); x=ramp(t,v-.1,.5); c.set((lerp(-1,.6,x),lerp(-12,-7.4,x),lerp(8,2.4,x)),(lerp(0,.9,x),lerp(20,0,x),lerp(3,1.7,x)))
    return up
def note(T,cue):
    import ep2; return ep2.hook(T,lambda w,k=0:cue("asleep")-.35)
def cam_prop(x,y,z=0):
    e=empty((x,y,z)); [cyl(.06,2.4,(.5*math.cos(a),.5*math.sin(a),1.1),"2F3442",e,rot=(-.35*math.sin(a),.35*math.cos(a),0)) for a in (0,2.09,4.19)]; box((1.2,1.0,.85),(0,0,2.6),"3A3F52",e,.12); cyl(.32,.5,(0,-.7,2.6),"1B1E28",e,rot=(pi/2,0,0)); cyl(.24,.05,(0,-.97,2.6),"6FA8F5",e,rot=(pi/2,0,0)); return ball((.16,.1,.16),(.42,-.52,2.85),"FF4A3D",e,12,emit=5)
def camera(T,cue):
    openroom(); bed(-3.0,3.0); c=Cam(36); L=cam_prop(1.0,.2); k=Char(**PJ,at=(-.9,.4),face=.7); area((0,-5,5),190,2,(1,.85,.7),to=(0,.4,1.8)); s=cue("camera")
    def up(t): L.scale=(1,)*3 if t>s and int(t*6)%2==0 else (.4,)*3; k.b=.3; k.m="smile" if t>s else "flat"; k.pose(t,arms={1:(1.7,-.1)}); c.set((.1,-8.6+.9*ease(t/T),2.7),(.05,.4,1.95))
    return up
def recroom():
    """The room as the camera sees it."""
    openroom(); area((0,-6,6),110,3,(.65,.95,.8),to=(0,2,1.5)); e=empty((0,0,0)); return e
def three(T,cue):
    recroom(); bed(0,1.6); c=Cam(38); k=Char(**PJ,at=(0,2.7)); b=box((2.7,2.6,.9),(0,.75,1.3),"E5484D",None,.3); s=cue("sat")-.05; n=text("3:03 AM",.42,(-.75,-2,5.35),"FFFFFF",font="BebasNeue-Regular.ttf",emit=2); r=ball((.24,.05,.24),(-2.35,-2,5.5),"FF4A3D",None,12,emit=6); w=text("REC",.42,(-.95,-2,5.9),"FF4A3D",font="BebasNeue-Regular.ttf",emit=2); r.location=(-1.5,-2,6.05)
    def up(t): x=back(min(1,max(0,(t-s)/.22))) if t>s else 0; k.m="flat"; k.b=0; k.pose(t,z=lerp(.1,1.35,x)/.62,still=True); shut(k); r.hide_render=int(t*2.5)%2==1; c.set((0,-10.4,3.9),(0,1.5,3.2))
    return up
def closetdoor(g=.7):
    box((4.6,.3,7.2),(0,3.2,3.6),"6A4A30",None,.05); D=[]
    for q in (-1,1): e=empty((q*2.1,2.95,0)); box((2.05,.18,6.6),(-q*1.02,0,3.4),"FFFFFF",e,.06); ball((.22,.22,.22),(-q*1.8,-.2,3.2),"FFC52E",e,12); D.append((q,e))
    box((4.0,.06,6.4),(0,3.06,3.4),"FFD98A",None,0,emit=g); return D
def walked(T,cue):
    openroom(); D=closetdoor(); area((0,-6,6),150,3,(.65,.9,.9),to=(0,2,1.5)); c=Cam(40); k=Char(**PJ,at=(0,-3)); s=cue("walked")-.1
    def up(t):
        if t<s: k.m="flat"; k.b=0; k.pose(t,x=0,y=-1.5,face=.0,still=True,arms={-1:(1.5,.05),1:(1.5,.05)}); shut(k); c.set((0,-7.6,2.2),(0,-1.5,1.6))
        else:
            x=(t-s)/(T-s); k.pose(t,x=0,y=lerp(-2.6,1.4,x),walk=1.0,face=pi,arms={-1:(1.5,.05),1:(1.5,.05)})
            for q,e in D: e.rotation_euler=(0,0,q*1.7*ramp(t,T-.6,.55))
            c.set((0,-9.6+.8*x,3.2),(0,1,2.7))
    return up
def picked(T,cue):
    S=closet(gone=GONEL+(3,4,9),lit=(0,2,5,11,6)); sun(1.0,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); g=Char(**BIGMAX,at=(-3,64)); H=Hand(k=.72,**BLUE); s=cue("picked")-.05; h=S.h[6]; area((-8,-14,16),3000,6,(1,.9,.8),to=(5,3,5)); l=Char(**TINYLILY,at=(3.5,2),face=-pi/2+.7)
    def up(t): x=max(0,t-s); z=9*ease(x/1.6); g.m="smile"; g.b=0; g.pose(t,z=-1.02,head=(.12,.1*math.sin(t*2),0),still=True); shut(g); H.set((6.7,2,(8.5+z) if x else lerp(22,8.5,ease(t/s))),.6 if x else .25,.5,(0,.06*math.sin(t*4)*(x>0),-pi/2)); h.e.location[2]=z; h.e.rotation_euler=(0,.06*math.sin(t*4)*(x>0),-pi/2); l.b=-1; l.m="open"; l.pose(t,z=(z+.2)/.62 if x else .2,arms={-1:(0,2.4+.4*math.sin(t*15)),1:(0,2.4-.4*math.sin(t*15))}); c.set((lerp(1.0,1.8,ease(t/T)),-16.5,4.0),(4.8,5,lerp(6.4,11.5,ease(t/T))),shake=.06 if 0<x<.35 else 0,t=t)
    return up
def tilt(T,cue):
    S=toyroom(True,lit=range(12),wall="4F8F86"); stranger(3.1,9.6,-.15); sun(1.1,(.9,-.3,0),.2,(1,.88,.8)); c=Cam(46); A=[Char(**PJ,at=(1,0)),Char(**MIA,at=(-1.4,2.5)),Char(**MAN,at=(1.2,6)),Char(**GAL,at=(-.8,9))]; area((0,-10,14),2600,6,(1,.9,.8),to=(0,4,2)); s=.5; b=[ball((1,1,1),(0,0,-9),c_,None,16) for c_ in ("E5484D","FFD84D","49C5B6")]
    def up(t):
        x=ease((t-.25)/(T-.25))*.42
        for i,a in enumerate(A): q=max(0,t-.6-.1*i); a.b=-1; a.m="open"; a.pose(t,x=a_x[i]-1.6*q*q,face=.2,arms={-1:(0,2.3+.5*math.sin(t*14+i)),1:(0,2.3-.5*math.sin(t*14+i))})
        for i,o in enumerate(b): q=max(0,t-.4-.15*i); o.location=(3-2.6*q*q,-2+4*i,.5); o.rotation_euler=(0,-3*q*q,0)
        c.set((0,-13,3.4),(0,8,3.4),roll=-x)
    a_x=(1,-1.0,1.4,-.4)
    return up
def coffee(T,cue):
    import ep1; ep1.kitchen(); ep1.table(); c=Cam(32); m=Char(**MOM,at=(.2,.9)); mg=empty((0,-.15,-1.15),m.arm[-1]); cyl(.2,.4,(0,0,0),"E5484D",mg); s=cue("spilled")-.05; D=[ball((.16,.16,.2),(0,0,-9),"5A3520",None,10) for _ in range(14)]; r=random.Random(3); V=[(r.uniform(-1.6,.2),r.uniform(-.9,.1),r.uniform(1.2,3.2)) for _ in D]
    def up(t):
        x=ramp(t,s,.15); m.m="flat" if t<s else "open"; m.b=-1; m.look=(-.4*x,-.3*x); m.pose(t,arms={-1:(1.3+.5*x,.1+.5*x),1:(.6,.1+.9*x)},head=(0,.1*x,0)); q=t-s
        for o,(a,b,v) in zip(D,V): z=2.4+v*q-5*q*q; o.location=(-1.3+a*q,-1.0+b*q,z) if q>0 and z>1.6 else ((-1.3+a*.7,-1.0+b*.7,1.66) if q>0 else (0,0,-9))
        c.set((0,-9.4+.6*ease(t/T),3.2),(-.1,.8,2.75),roll=-.10-.14*ease(t/T))
    return up
def wake(T,cue):
    toyroom(True,lit=range(12),wall="4F8F86"); sun(1.1,(.9,-.3,0),.2,(1,.88,.8)); area((0,-8,10),1500,5,(1,.9,.8),to=(0,3,2)); D=[KIDS[0],MIA,KIDS[1],KIDS[2],MAN,MOM,GAL,GUY,LADY]; P=[(-1.7,1),(0,.4),(1.7,1),(-.9,2.4),(-2.6,4.6),(-.8,5),(1.0,5),(2.7,4.6),(0,7.6)]; A=[Char(**d,at=p) for d,p in zip(D,P)]; s=cue("Max"); w=cue("Wake"); c=Cam(44)
    def up(t):
        o=s<t<s+.38 or w<t<w+.6
        for i,a in enumerate(A): a.b=-1; a.m="open" if o else "flat"; a.look=(0,.8); a.pose(t+i*.2,head=(-.25,0,0),arms={-1:(0,2.5+.4*math.sin(t*12+i)),1:(0,2.5-.4*math.sin(t*12+i))} if o else None,squash=0 if False else 0)
        z=ramp(t,s-.1,.15); c.set((0,lerp(-10.5,-8.8,z),4.4),(0,3,2.6),roll=-.28,shake=.09 if o else 0,t=t)
    return up
def opened(T,cue):
    openroom(); c=Cam(24); k=Char(**PJ,at=(0,0)); area((0,-5,3),150,2,(1,.85,.6),to=(0,0,1.6)); s=cue("eyes")-.1
    def up(t): x=ramp(t,s,.12); k.b=-1*x; k.m="flat"; k.pose(t,still=True); shut(k,lerp(.08,1.15,x)); c.set((0,lerp(-6.4,-4.9,ease(t/T)),1.6),(0,0,1.55))
    return up
def hand(T,cue):
    openroom(); c=Cam(34); k=Char(**PJ,at=(0,0)); area((0,-5,4),190,2,(1,.85,.65),to=(0,0,1.6)); h=house(0,0,*PAL[6],face=0,w=5.2); h.scale=(.135,)*3; l=Char(**dict(LILY,scale=.09),at=(0,-1.9))
    def up(t): k.b=-1; k.m="open"; k.look=(0,-.6); k.pose(t,arms={-1:(1.5,-.12),1:(1.5,-.12)},head=(.15,0,0),still=True); h.location=(0,-1.15,.62+.01*math.sin(t*30)); l.b=-1; l.m="open"; l.pose(t,x=.55,y=-1.5,z=.64/.09,arms={-1:(0,2.5+.4*math.sin(t*15)),1:(0,2.5-.4*math.sin(t*15))}); c.set((0,-7.4+1.7*ease(t/T),2.2),(0,-.4,1.5))
    return up
def dropped(T,cue):
    openroom(); c=Cam(36); k=Char(**PJ,at=(0,0)); area((0,-5,4),190,2,(1,.85,.65),to=(0,0,1.6)); h=house(0,0,*PAL[6],face=0,w=5.2); h.scale=(.135,)*3; s=cue("dropped")-.05
    def up(t):
        q=max(0,t-s); w=q if q<.18 else .18+(q-.18)*.16; z=.64-4.2*w*w*2; k.b=-1; k.m="open"; k.look=(0,-.8 if q else -.5); x=ramp(t,s-.05,.12); k.pose(t,arms={-1:(1.5,lerp(-.12,.75,x)),1:(1.5,lerp(-.12,.75,x))},head=(.2,0,0),still=True); h.location=(0,-1.25,max(.1,z)); h.rotation_euler=(.9*w*3,.5*w*3,0); y=ramp(t,s,.8); c.set((0,lerp(-7.4,-5.4,y),lerp(2.2,1.2,y)),(0,-.6,lerp(1.5,.85,y)),shake=.04 if 0<q<.3 else 0,t=t)
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    snore=lambda d=.9:filt(R.normal(0,1,int(d*SR)),120,700)*np.sin(np.pi*tt(d)/d)*(.6+.4*np.sin(TAU*28*tt(d)))
    D.night(0,en("signal"),.013); put(snore(),.15,.35); put(snore(),1.3,.3); put(whoosh(.35,100,900),st("signal")-.1,.3); put(whoosh(.35,100,900),cue("signal","And")-.15,.35); [put(tock(),cue("taps",w)+.01,1.0) for w in ("Two","taps")]; [put(boom(.3,80),cue("taps",w)+.01,.45) for w in ("Two","taps")]
    x=cue("wrong","disappearing")-.1; [put(puff(.3),x+i*.22,.4) for i in range(3)]; [put(pop(200),x+i*.22,.35) for i in range(3)]; put(scratch(.4),st("note")+.05,.18); put(stab(.8),cue("note","asleep")-.35,.09); put(click(),cue("camera","camera"),.9); put(ding(2093,.25),cue("camera","camera")+.05,.07)
    D.night(st("three"),en("walked"),.012); put(boom(.7,46),cue("three","sat"),.6); put(creak(.35,160),cue("three","sat"),.2); [put(step(),cue("walked","walked")+i*.24,.25) for i in range(5)]; put(snore(.8),st("walked")+.1,.3); put(creak(.6,130),en("walked")-.55,.3)
    a=st("picked"); put(rumble(en("wake")-a),a,.42); put(boom(1.1,36),cue("picked","picked"),.7); put(creak(1.1,65),cue("picked","picked"),.2); [put(voices(.25,AH,520,1,6,.1),cue("picked","With")+i*.35,.05) for i in range(3)]; put(creak(1.6,45),st("tilt")+.2,.4); [put(filt(R.normal(0,1,int(.6*SR)),200,900)*tt(.6),st("tilt")+.5+i*.3,.4,(-1)**i*.4) for i in range(4)]; put(voices(1.2,AH,330,8,3,.1),st("tilt")+.9,.10)
    x=cue("coffee","spilled"); put(filt(R.normal(0,1,int(.5*SR)),700,4000)*np.exp(-tt(.5)*8),x,.45); put(ding(1900,.4),x+.35,.12); put(voices(.42,AH,300,12,2,.05),cue("wake","Max")-.02,.30); put(voices(.7,AH,320,12,5,.1),cue("wake","Wake")-.02,.30)
    put(boom(.8,44),cue("opened","eyes")-.1,.55); [put(heart(),st("hand")+.05+i*.6,.5) for i in range(3)]; x=cue("dropped","dropped"); put(whoosh(1.7,90,1100),x-.05,.7); put(voices(1.3,AH,380,6,4,-.3),x+.1,.14); put(stab(1.3),x,.12)
# ENDEFFECTS
