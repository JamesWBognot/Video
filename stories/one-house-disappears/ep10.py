from town import *
from ep3 import openroom
from ep5 import MPJ
from ep9 import nightstreet
import ep1
CAPY={"half":.8,"rest":.8}
LINES=[
("hook","A new house appeared on our street, and nobody built it.",.2),
("number","Number thirteen. No mailbox, no name.",.15),
("askmom","I asked my mom who lives there. She said, nobody.",.2),
("knock","But every night, the light turns on, so I knocked. Two taps.",.45),
("back","And from inside, something tapped back.",.55),
("door","Then the door opened, all by itself.",.25),
("inside","There was no furniture, just one notebook on the floor.",.2),
("notmine","It wasn't mine, but it was my handwriting.",.2),
("remember","Remember the note I left myself? Stop counting?",.2),
("half","That was only half of it.",.2),
("rest","It said, stop counting the houses, count the people.",.35),
("morning","So the next morning, I did, I lined up the whole street.",.2),
("eleven","There should be eleven of us.",.25),
("counted","I counted twelve.",.35),
("since","So go back, and look behind us. He's been here since part four.",1.2),
]
# ENDLINES
NIGHT={"hook","number","knock","back","door","inside","notmine","remember","half","rest"}
NOCAP=set()
DARKW="10131C"
def house13(y=56,lit=False,door=False):
    h=house(0,y,"3A3F52","1B1E28",face=0,w=6.2,h=5.2); W=[o for o in h.children if o.data.materials and o.data.materials[0]==M.get(("9AD8FF",.1,0,0,0))]
    for o in W: o.data.materials[0]=mat(WARM,emit=2.4) if lit else mat(DARKW,.1)
    box((9,9,.12),(0,y-1,.02),"4A3A2C",None,.04); return h,W
def lamp0(x,y,z,e=0,c=(1,.75,.4)): d=bpy.data.lights.new("p",'POINT'); d.energy=e; d.color=c; d.shadow_soft_size=.4; L=link(bpy.data.objects.new("p",d)); L.location=(x,y,z); return d
def hook(T,cue):
    nightstreet(); h,W=house13(); area((-14,34,16),3200,6,(.62,.74,1),to=(0,54,3)); c=Cam(42); s=cue("appeared")-.1; P=poof((0,53,1.5),18,3.4)
    def up(t): x=(t-s)/.25; k=max(.001,back(x)) if x>0 else .001; h.scale=(k,)*3; P(t-s); y=ease(t/T); c.set((0,lerp(17,27,y),lerp(3.4,3.0,y)),(0,55,4.6),shake=.08 if 0<t-s<.25 else 0,t=t)
    return up
def number(T,cue):
    nightstreet(); h,W=house13(); area((-12,38,12),2600,5,(.7,.8,1),to=(0,54,3)); c=Cam(34); n=text("13",1.1,(0,56-2.75,4.3),"E8E2D0",font="Anton-Regular.ttf",emit=.25); s=cue("thirteen")-.05
    def up(t): x=(t-s)/.15; n.scale=(max(.001,back(x)),)*3 if x>0 else (.001,)*3; c.set((lerp(-2,1.5,t/T),lerp(39,42,t/T),2.4),(0,54,3.3))
    return up
def plate(x,y):
    e=empty((x,y,1.64)); cyl(.42,.05,(0,0,.03),"FFFFFF",e); [ball((.22,.22,.1),(.12*math.cos(i*1.3),.12*math.sin(i*1.3),.1),"E9B44C",e,12) for i in range(5)]; return e
def askmom(T,cue):
    ep1.kitchen(); ep1.table(); plate(.42,-1.1); plate(1.38,-1.1)  # three plates, two people: paid off in part 11
    c=Cam(36); k=Char(**KID,at=(-1.0,.9),face=.45); box((1.1,1.0,1.2),(-1.0,.9,.6),'8A5A3A',None,.1); m=Char(**MOM,at=(1.05,.9),face=-.4); ep1.mug(m.arm[-1],(0,-.15,-1.15)); s=cue("nobody")
    def up(t): k.m="flat"; k.b=-.6; k.look=(.8,.5); k.pose(t,z=1.25,talk=t<cue("She"),arms={-1:(.9,.4),1:(.9,.4)}); m.m="smile"; m.look=(-.5,-.4) if t<s else (0,0); m.pose(t,talk=t>s and t<s+.4,arms={-1:(1.45,-.1),1:(.8,0)},head=(0,.12*ramp(t,s,.3),0)); y=ease(t/T); c.set((-.1,-11.0+1.2*y,3.3),(.1,.5,2.65))
    return up
def knock(T,cue):
    nightstreet(); h,W=house13(); area((-12,36,14),2600,6,(.65,.76,1),to=(0,52,3)); d=lamp0(0,51,2.8); s=cue("light")-.05; c=Cam(38); k=Char(**PJ,at=(0,47),face=pi); q=(cue("Two")-.02,cue("taps")+.02); v=cue("So")-.1
    def up(t):
        for w in W: w.data.materials[0]=mat(WARM,emit=2.4) if t>s else mat(DARKW,.1)
        d.energy=260 if t>s else 0; x=ramp(t,v,.7); a=min(abs(t-p) for p in q); k.pose(t,y=lerp(44.5,51.35,x),z=.15*x/.62,walk=1.8 if v<t<v+.7 else 0,arms={1:(1.75-.5*min(1,a/.12),0)} if t>v+.7 else None); c.set((lerp(-1.5,-3.0,x),lerp(37,44.6,x),lerp(3.0,2.5,x)),(0,lerp(54,52,x),lerp(3.4,1.9,x)))
    return up
def back_(T,cue):
    nightstreet(); h,W=house13(lit=True); d=lamp0(0,50.6,3.0,170); area((-5,44,6),380,3,(.7,.8,1),to=(0,51,1.5)); c=Cam(30); k=Char(**PJ,at=(0,51.0),face=.15); s=cue("tapped")
    def up(t): x=ramp(t,s-.1,.15); k.b=-1*x; k.m="flat" if t<s else "open"; k.look=(.8*x,0); k.pose(t,z=.15/.62,still=True,face=lerp(pi*.8,.1,x)); c.set((0,44.8+.5*t,2.2),(0,51,1.6),shake=.05 if any(0<t-s-i*.22<.07 for i in range(3)) else 0,t=t)
    return up
def door(T,cue):
    nightstreet(); h,W=house13(lit=True); H=bpy.context.scene.objects; D=[o for o in h.children if o.type=='MESH' and o.data.materials and o.dimensions.z>1.4 and o.dimensions.x<1.7 and o.dimensions.x>.8]; y0=56-2.35
    fr=box((1.25,.1,2.25),(0,y0-.12,1.2),"FFB84D",None,.0,emit=3.5); e=empty((-.62,y0-.2,0)); box((1.25,.12,2.25),(.62,0,1.2),"7A4A2C",e,.03); ball((.14,.14,.14),(1.05,-.12,1.2),"FFC52E",e,10); d=lamp0(0,y0-1.4,1.6); area((-5,44,8),500,3,(.7,.8,1),to=(0,52,1.5)); s=cue("opened")-.1; c=Cam(36); k=Char(**PJ,at=(.1,50.3),face=pi)
    def up(t): x=ease((t-s)/1.0) if t>s else 0; e.rotation_euler=(0,0,-1.9*x); fr.scale=(1,1,1); d.energy=330*x; k.pose(t,y=50.3-.5*ramp(t,s,.3),still=True); c.set((-.9,lerp(42.4,43.6,ease(t/T)),2.7),(0,53,1.95))
    return up
def empt():
    world("0B1024","1C2850",.45); box((16,20,.3),(0,0,-.15),"4A3A34",None,0); [box((.05,20,.02),(x*1.2,0,.01),"37291F",None,0) for x in range(-6,7)]; box((16,.3,9),(0,8,4.5),"3A4058",None,0); box((.3,20,9),(-7,0,4.5),"3A4058",None,0); box((.3,20,9),(7,0,4.5),"3A4058",None,0)
def inside(T,cue):
    empt(); n=notebook((0,1.4,.02),"8A8F9C",.25,None,1.0); area((0,1.4,8.5),320,1.2,(1,.86,.6),to=(0,1.4,0)); area((0,-8,4),60,3,(.6,.72,1)); c=Cam(44); k=Char(**PJ,at=(0,-3.6),face=pi); s=cue("Just")-.1
    def up(t): x=ease((t-s)/(T-s)) if t>s else 0; k.pose(t,y=lerp(-4.6,-3.4,min(1,t/s)),walk=1.2 if t<s else 0,head=(.15*x,0,0)); c.set((lerp(0,.2,x),lerp(-10.5,-6.0,x),lerp(3.6,4.6,x)),(0,1,lerp(2.4,.4,x)))
    return up
def notmine(T,cue):
    empt(); c=Cam(32); k=Char(**PJ,at=(0,0)); area((0,-4,5),260,2,(1,.86,.65),to=(0,0,1.4)); n=notebook((0,-.75,.95),"8A8F9C",0,None,.55); n.rotation_euler=(.9,0,0); s=cue("But")
    def up(t): x=ramp(t,s,.2); k.b=-1; k.m="flat" if t<s else "open"; k.look=(0,-.8*(1-x)); k.pose(t,arms={-1:(1.35,-.2),1:(1.35,-.2)},head=(.2*(1-x),0,0),still=True); n.location=(0,-.85,.72); c.set((0,-6.6+1.0*ease(t/T),2.3),(0,0,1.4))
    return up
def remember(T,cue):
    ep1.page(); c=Cam(36); w=[text(a,.52,(1.2,-.12,z),"D3202B",None,rot=(pi/2,-.09,0),font="Poppins-ExtraBold.ttf") for a,z in (("STOP",2.62),("COUNTING",2.02))]; s=cue("Stop")-.02; q=cue("counting")-.02
    def up(t):
        for x,a in zip(w,(s,q)): x.hide_render=t<a; k=1+.35*max(0,1-(t-a)/.12); x.scale=(k,)*3
        c.set((.5,-10.9+1.2*ease(t/T),1.6),(.45,0,1.25),roll=.05)
    return up
def tornpage(k=1):
    world('0B1024','1C2850',.6); area((-2,-6,5),520,3,(1,.88,.7),to=(0,0,0)); box((20,1,20),(0,1.2,0),"2E2622",None,0); box((4.9,.1,6.6),(0,0,0),"F4EEDC",None,.03); [box((4.7,.02,.025),(0,-.06,2.6-i*.6),"A9B4C8",None,0) for i in range(10)]
    return [(text(a,z,(0,-.1,y),col,None,rot=(pi/2,r,0),font="Poppins-ExtraBold.ttf"),w) for a,z,y,r,col,w in (("STOP COUNTING",.56,2.2,-.03,"D3202B",None),("THE HOUSES",.56,1.45,.02,"D3202B","houses"),("COUNT",1.0,.0,-.03,"27324F","Count"),("THE PEOPLE",.72,-1.1,.02,"27324F","people"))]
def half(T,cue):
    W=tornpage(); f=box((5.0,.14,5.0),(0,-.3,-.95),"C9BFA6",None,.03); c=Cam(36); 
    for o,w in W: o.hide_render=w is not None
    s=cue("half")-.1
    def up(t): x=ease((t-s)/(T-s)) if t>s else 0; f.location=(lerp(0,1.6,x),-.3,lerp(-.95,-4.2,x)); f.rotation_euler=(0,.5*x,0); c.set((0,-12.4+.9*ease(t/T),.3),(0,0,.1),roll=.04)
    return up
def rest(T,cue):
    W=tornpage(); c=Cam(36); Q=[(o,cue(w)-.03 if w else -1) for o,w in W]
    def up(t):
        for o,q in Q: o.hide_render=t<q; k=1+.35*max(0,1-(t-q)/.12); o.scale=(k,)*3
        c.set((0,-11.6+1.0*ease(t/T),.3),(0,0,.1),roll=.04,shake=.05 if any(0<t-q<.1 for _,q in Q[1:]) else 0,t=t)
    return up
ROW=[(LADY,-2.7,6.0),(MAN,-1.35,6.2),(MOM,.0,6.4),(GAL,1.35,6.2),(GUY,2.7,6.0),(KIDS[0],-2.0,3.6),(MIA,-1.0,3.3),(KIDS[1],1.0,3.3),(KIDS[2],2.0,3.6),(KIDS[3],3.0,3.9),(LILY,-3.0,3.9)]
PEOPLE=[(LADY,-2.6,6.2),(MAN,-1.3,6.4),(MOM,.0,6.6),(GAL,1.3,6.4),(GUY,2.6,6.2),(KIDS[0],-2.3,3.9),(MIA,-1.25,3.5),(KIDS[1],1.25,3.5),(KIDS[2],2.3,3.9),(KIDS[3],-.6,2.2)]
def crowd(strange):
    S=Street(False); A=[Char(**d,at=(x,y)) for d,x,y in PEOPLE]; g=stranger(.02,3.9) if strange else None; return A,g
def wave(A,t,m="smile"):
    for i,a in enumerate(A): a.m=m; a.b=-.2; a.pose(t+i*.37)
def morning(T,cue):
    A,g=crowd(True); k=Char(**KID,at=(0,-3.5),face=pi); c=Cam(44); s=cue("lined")
    def up(t): wave(A,t,"grin"); k.pose(t,x=1.0,y=-3.2,arms={1:(1.5,.3+.5*math.sin(t*3))}); y=ease(t/T); c.set((lerp(-2,0,y),lerp(-11.5,-9.6,y),3.6),(0,4,2.3))
    return up
def eleven(T,cue):
    A,g=crowd(True); c=Cam(28); k=Char(**KID,at=(0,-1.5)); s=cue("eleven")
    def up(t): wave(A,t); k.m="smile"; k.b=.3; k.pose(t,talk=True,arms={1:(1.4,.1)}); c.set((0,-8.2+.4*ease(t/T),2.0),(0,-1.5,1.55))
    return up
def counted(T,cue):
    A,g=crowd(True); c=Cam(40); O=[(-2.3,3.9),(-1.25,3.5),(-.6,2.2),(1.25,3.5),(2.3,3.9),(-2.6,6.2),(-1.3,6.4),(0,6.6),(1.3,6.4),(2.6,6.2)]; k=Char(**KID,at=(.75,2.0)); s=cue("twelve")-.05; Z=[2.35]*5+[3.75]*5; P=[(x,y,z) for (x,y),z in zip(O,Z)]+[(.75,2.0,2.35),(.02,3.9,2.35)]; N=[text(str(i+1),.62,(x,y-.6,z+.15),"FFE03A" if i<11 else "E5484D",font="Anton-Regular.ttf",emit=1.2) for i,(x,y,z) in enumerate(P)]
    def up(t):
        wave(A,t); k.b=0 if t<s else -1; k.m="smile" if t<s else "flat"; k.pose(t)
        for i,n in enumerate(N): a=.03+i*(s-.05)/11 if i<11 else s; x=(t-a)/.12; r=max(.001,back(x)) if x>0 else .001; n.scale=(r*(1.5 if i==11 else .001 if t>s+.12 else 1),)*3
        x=ramp(t,s,.25); c.set((0,lerp(-7.8,-4.4,x),lerp(3.4,2.4,x)),(0,4,lerp(2.4,1.9,x)),shake=.05 if 0<t-s<.15 else 0,t=t)
    return up
def since(T,cue):
    A,g=crowd(True); c=Cam(30); area((0,-3,4),160,2,(.8,.88,1),to=(0,4,1.6)); s=cue("He's")-.1; v=cue("four")+.25
    def up(t):
        x=ease((t-s)/(v-s)) if t>s else 0; wave(A,t); g.look=(0,0); g.pose(t if t>v+.35 else 0,still=True,head=(0,.18*ramp(t,v+.3,.6),0)); g.m="smile"
        c.set((0,lerp(-6.4,.55,x),lerp(2.5,1.75,x)),(0,3.9,lerp(2.0,1.55,x)))
        if t>s+.3:
            for a in A: a.root.location[2]=a.root.location[2]
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    D.night(0,en("number"),.014); x=cue("hook","appeared"); put(boom(1.4,32),x-.1,.9); put(puff(.6),x-.05,.45); put(stab(.9),cue("hook","nobody"),.08); put(boom(.7,44),cue("number","thirteen"),.5); put(creak(.6,90),cue("number","No"),.08); put(ding(2400,.25),st("askmom")+.1,.05)
    D.night(st("knock"),en("door"),.014); x=cue("knock","light"); put(click(),x-.05,1.0); put(buzz(.4),x,.05); [put(step(),cue("knock","So")-.1+i*.13,.25) for i in range(5)]; [put(tock(),cue("knock",w)+.01,1.1) for w in ("Two","taps")]; x=cue("back","tapped"); [put(tock(),x+i*.22,1.1) for i in range(3)]; [put(boom(.3,75),x+i*.22,.4) for i in range(3)]; [put(heart(),x+.75+i*.55,.5) for i in range(1)]
    put(creak(1.3,70),cue("door","opened")-.1,.5); put(rumble(en("inside")-st("door")),st("door"),.3); [put(step(),st("inside")+.1+i*.3,.3) for i in range(4)]; put(whoosh(.9,60,600),cue("inside","one")-.2,.35); put(rustle(.3),st("notmine")+.05,.2); put(boom(.6,48),cue("notmine","But"),.35); put(whoosh(.35,100,900),st("remember")-.1,.25); [put(boom(.4,55),cue("remember",w),.35) for w in ("Stop","counting")]
    put(rustle(.7),cue("half","half")-.1,.4); [put(boom(.6,50-4*i),cue("rest",w),.55) for i,w in enumerate(("houses","Count","people"))]; put(stab(1),cue("rest","people"),.12); D.day(st("morning"),st("counted")); x=cue("counted","twelve"); [put(pop(360+30*i),st("counted")+.05+i*(x-st("counted")-.05)/11,.22) for i in range(11)]; put(boom(1.4,32),x-.03,.9); put(stab(1.2),x,.13)
    put(rumble(en("since")-st("since")),st("since"),.4); [put(heart(),cue("since","He's")+i*.62,.5) for i in range(5)]; put(creak(.6,60),cue("since","four")+.55,.25); put(boom(1.3,30),cue("since","four")+.5,.6)
# ENDEFFECTS
