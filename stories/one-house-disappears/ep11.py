from town import *
from ep3 import openroom
from ep9 import nightstreet
from ep10 import house13,lamp0,empt,crowd,wave,plate
import ep1
CAPY={"forgot":.82,"wobbly":.86}
LINES=[
("hook","There's a boy on my street, and nobody can see him but me.",.2),
("asked","I asked Mia who he was. She said, who?",.25),
("photo","So I took a photo of everyone, and he wasn't in it.",.35),
("followed","That night, I followed him home.",.2),
("house","He walked straight into house thirteen.",.25),
("writes","He never talks, he just writes.",.2),
("forgot","He wrote, you forgot me first.",.4),
("wobbly","And I know that G. It wobbles, just like mine.",.25),
("books","Those forty six notebooks? I didn't write them, he did.",.3),
("name","So I asked him his name, and he wrote three letters.",.5),
("color","And when I said it out loud, his color came back.",.35),
("told","So I ran home, and I told my mom. Sam.",.35),
("dropped","She dropped her cup.",.4),
("plates","Because every morning, she sets three plates.",.3),
("two","And there's only two of us.",1.4),
]
# ENDLINES
NIGHT={"followed","house","writes","forgot","wobbly","books","name","color"}
SAM=dict(kid=True,hair="short",hc="5A3420",shirt="49B86A",pants="3A62C4",shoes="FFFFFF",scale=.62)
def boy(x,y,face=0): return Char(**STRANGER,at=(x,y),face=face)
def hook(T,cue):
    S=Street(False); g=boy(0,3.2); g.m="smile"; k=Char(**KID,at=(.72,-1.4),face=pi); L=Char(**LADY,at=(-4,1.4),face=pi/2); M_=Char(**MAN,at=(4,5.4),face=-pi/2); c=Cam(36); s=cue("nobody")
    def up(t): g.pose(0,still=True); k.pose(t); L.m="smile"; L.pose(t,walk=1.3,x=lerp(-3.4,2.6,t/T)); M_.m="smile"; M_.pose(t,walk=1.3,x=lerp(3.2,-2.6,t/T)); y=ease(t/T); c.set((lerp(-.5,-.2,y),lerp(-8.6,-6.4,y),2.7),(0,3,1.65))
    return up
def asked(T,cue):
    S=Street(False); g=boy(-.1,4.6); k=Char(**KID,at=(-.85,0),face=.45); m=Char(**MIA,at=(.85,0),face=-.45); c=Cam(32); s=cue("She")
    def up(t): g.m="smile"; g.pose(0,still=True); k.b=-.6; k.m="flat"; k.pose(t,talk=t<s,arms={-1:(-.9,.5)}); m.m="flat"; m.look=(-.3,0) if t<s else (0,.2); m.pose(t,talk=t>s+.35,arms={-1:(.5,.75*ramp(t,s,.2)),1:(.5,.75*ramp(t,s,.2))}); c.set((0,-7.4+.5*ease(t/T),2.3),(0,0,1.5))
    return up
def photo(T,cue):
    A,g=crowd(True); c=Cam(40); s=cue("photo")+.25; v=cue("He")-.05; F=empty((0,1.0,2.12)); [box(z,p,"FFFFFF",F,.02,emit=.25) for z,p in (((9,.06,3),(0,0,3.05)),((9,.06,3),(0,0,-2.75)),((3,.06,9),(-2.55,0,0)),((3,.06,9),(2.55,0,0)))]; r=curve([(.62*math.cos(i*.2),0,.78*math.sin(i*.2)) for i in range(33)],.05,"E5484D",None,(.02,2.0,1.45),emit=1.5)
    def up(t):
        for a in A: a.m="grin"; a.pose(min(t,s))
        F.scale=(1,)*3 if t>s else (.001,)*3; x=0 if t<s else 1; g.pose(0,still=True)
        if x: g.root.location=(0,0,-200)
        r.scale=(.85*max(.001,back((t-v)/.2)) if t>v else .001,)*3; c.set((0,-6.6+(1.4*ramp(t,v-.1,.5)),2.5),(0,3.9,2.2),roll=.05*x)
    return up
def followed(T,cue):
    S=nightstreet(gone=(7,)); g=boy(.2,6,pi); k=Char(**PJ,at=(-.7,-1),face=pi); c=Cam(40); area((0,0,9),300,4,(.65,.76,1),to=(0,6,0))
    def up(t): g.pose(t,walk=.9,y=lerp(5.6,9.5,t/T)); k.pose(t,walk=1.0,y=lerp(-2.6,.8,t/T),body=(-.18,0,0)); c.set((lerp(.5,.3,t/T),lerp(-9.6,-7.0,t/T),3.1),(-.1,6,1.7))
    return up
def house_(T,cue):
    nightstreet(); h,W=house13(lit=True); y0=56-2.35; box((1.25,.1,2.25),(0,y0-.12,1.2),"FFB84D",None,.0,emit=3.0); e=empty((-.62,y0-.2,0)); box((1.25,.12,2.25),(.62,0,1.2),"7A4A2C",e,.03); d=lamp0(0,y0-1.4,1.6,300); area((-6,42,9),700,4,(.7,.8,1),to=(0,52,1)); g=boy(0,49,pi); c=Cam(36); s=cue("thirteen"); text("13",.8,(0,56-2.75,4.3),"E8E2D0",font="Anton-Regular.ttf",emit=.25)
    def up(t): w=min(1,t/(s+.1)); g.pose(t,walk=1.4 if w<1 else 0,y=lerp(48.2,53.3,w),z=.15/.62*ramp(t,s-.5,.2)); x=ease((t-s-.2)/.45) if t>s+.2 else 0; e.rotation_euler=(0,0,-1.9*(1-x)); d.energy=300*(1-x)+20; g.root.scale=(g.base*(1-.999*(x>.75)),)*3; c.set((-.7,lerp(41.0,42.6,ease(t/T)),2.8),(0,53,2.2))
    return up
def lightroom():
    empt(); area((0,-4,6.5),330,2.5,(1,.86,.62),to=(0,1,1)); area((0,3,8),160,2,(1,.86,.62),to=(0,1,0))
def writes(T,cue):
    lightroom(); g=boy(0,1.0); n=notebook((0,.2,.9),"8A8F9C",0,None,.55); p=cyl(.045,.6,(0,0,0),"FFC52E"); c=Cam(34); s=cue("He",1)
    def up(t): x=ramp(t,s,.25); n.rotation_euler=(.55,0,0); n.location=(-.1,.32,.78); w=t*17; p.location=(.28+.1*math.sin(w)*x,.12,1.2+.03*math.cos(w*1.3)*x); p.rotation_euler=(.35,.45,0); g.m="flat"; g.look=(0,-1*x); g.pose(t,arms={-1:(1.2,-.25),1:(1.25+.06*math.sin(w)*x,-.2)},head=(.22*x,0,0)); c.set((-.4,-6.0+.9*ease(t/T),2.5),(0,.9,1.4))
    return up
def paper(words):
    world('0B1024','1C2850',.6); area((-2,-6,5),520,3,(1,.88,.7),to=(0,0,0)); box((20,1,20),(0,1.2,0),"2E2622",None,0); box((4.9,.1,6.6),(0,0,0),"F4EEDC",None,.03); [box((4.7,.02,.025),(0,-.06,2.6-i*.6),"A9B4C8",None,0) for i in range(10)]
    return [text(a,z,(x,-.1,y),"27324F",None,rot=(pi/2,r,0),font="Poppins-ExtraBold.ttf") for a,z,x,y,r in words]
FM=[("YOU",.72,0,2.2,-.03),("FORGOT",.86,0,1.15,.02),("ME",.72,0,.1,-.02),("FIRST",1.0,0,-1.15,.03)]
def forgot(T,cue):
    W=paper(FM); Q=[cue(w)-.03 for w in ("you","forgot","me","first")]; c=Cam(36)
    def up(t):
        for o,q in zip(W,Q): o.hide_render=t<q; k=1+.35*max(0,1-(t-q)/.12); o.scale=(k,)*3
        c.set((0,-12.2+1.2*ease(t/T),.5),(0,0,.35),roll=.04,shake=.05 if any(0<t-q<.1 for q in Q) else 0,t=t)
    return up
def wobbly(T,cue):
    W=paper(FM); s=cue("G")-.1; ring=curve([(.5*math.cos(i*.2),0,.52*math.sin(i*.2)) for i in range(33)],.045,"E5484D",None,(.32,-.2,1.15),emit=.8); c=Cam(36)
    def up(t): x=ease((t-.1)/.8) if t>.1 else 0; ring.scale=(max(.001,back((t-s)/.2)) if t>s else .001,)*3; c.set((lerp(0,.25,x),lerp(-11,-5.2,x),lerp(.5,.95,x)),(lerp(0,.3,x),0,lerp(.35,1.0,x)),roll=.04+.03*x)
    return up
def books(T,cue):
    lightroom(); R=random.Random(4); g=boy(0,1.6); C=("C2503F","3E6C8F","4E8C57","7D4F9E","E08A2E"); N=[]
    for i in range(46):
        a=R.uniform(0,6.28); r=R.uniform(1.0,4.2); N.append((notebook((r*math.cos(a),1.4+.8*r*math.sin(a)*.9,.02+.2*(i%3)),C[i%5],R.uniform(-1,1),str(i+1),.8),i))
    c=Cam(40); s=cue("He",0) if False else cue("did")-.25
    def up(t):
        for n,i in N: q=(t-.1-i*.018)/.15; n.scale=((.8*max(.001,back(q)) if q>0 else .001),)*3
        g.m="flat" if t<s else "smile"; g.look=(0,0); g.pose(t,arms={1:(.0,.1),-1:(0,.1)} if t<s else {1:(1.3*ramp(t,s,.2),-.9*ramp(t,s,.2))}); x=ramp(t,s,.3); y=ease(t/T); c.set((0,lerp(-7.2,-5.6,y)+1.6*x,lerp(5.0,4.2,y)-1.2*x),(0,1.5,lerp(1.0,1.4,x)))
    return up
def name(T,cue):
    W=paper([("S",1.8,-1.25,.5,-.05),("A",1.8,-.05,.4,.04),("M",1.8,1.25,.5,-.03)]); s=cue("letters")-.45; c=Cam(36); Q=[s+i*.3 for i in range(3)]
    def up(t):
        for o,q in zip(W,Q): o.hide_render=t<q; k=1+.35*max(0,1-(t-q)/.12); o.scale=(k,)*3
        c.set((0,-13.6+1.2*ease(t/T),.4),(0,0,.3),roll=.04,shake=.05 if any(0<t-q<.1 for q in Q) else 0,t=t)
    return up
def color(T,cue):
    lightroom(); g=boy(0,1.0); b=Char(**SAM,at=(0,1.0)); s=cue("color")-.1; P=poof((0,.9,1.2),16,1.3,3,"FFE9A8"); d=lamp0(0,-1.2,2.6,0,(1,.8,.5)); c=Cam(30)
    def up(t):
        on=t>s; g.b=-1; g.m="flat"; g.pose(t,still=True); b.m="grin"; b.b=-.4; b.pose(t,z=.5*abs(math.sin((t-s)*7))*max(0,1-(t-s)/1.1) if on else 0,arms={-1:(.3,.9),1:(.3,.9)})
        (g if on else b).root.location=(0,0,-200); P(t-s); d.energy=260*ramp(t,s,.25); c.set((0,-6.3+1.0*ease(t/T),2.2),(0,1,1.5))
    return up
def table3():
    ep1.kitchen(); ep1.table(); plate(.42,-1.1); plate(1.38,-1.1)
def told(T,cue):
    table3(); c=Cam(34); k=Char(**PJ,at=(-1.0,.9),face=.45); box((1.1,1.0,1.2),(-1.0,.9,.6),'8A5A3A',None,.1); m=Char(**MOM,at=(1.05,.9),face=-.4); ep1.mug(m.arm[-1],(0,-.15,-1.15)); s=cue("Sam")
    def up(t): k.b=-.8; k.m="open" if t>s else "flat"; k.look=(.8,.5); k.pose(t,z=1.25,talk=t<s+.35,arms={-1:(.9,.4),1:(.9,.4)}); m.b=-1*(t>s); m.m="smile" if t<s else "flat"; m.look=(-.5,-.4); m.pose(t,arms={-1:(1.45,-.1),1:(.8,0)},still=t>s); y=ease(t/T); c.set((-.1,-11.0+1.4*y,3.3),(.1,.5,2.65))
    return up
def dropped(T,cue):
    table3(); m=Char(**MOM,at=(.2,.9)); s=cue("dropped")-.05; g=empty(); ep1.mug(g,(0,0,0)); c=Cam(30); B=[(ball((.13,.13,.13),(0,0,-50),"4A2C1A",None,10),random.Random(i).uniform(-1,1),random.Random(i+50).uniform(1,2.6)) for i in range(12)]; h=s+.32
    def up(t):
        q=max(0,t-s); z=max(1.86,2.75-9*q*q); g.location=(-.42,-.75,z); g.rotation_euler=(0,min(1.5,q*4.5),0); m.b=-1; m.m="open"; m.look=(0,0); m.pose(t,still=True,arms={-1:(1.45,-.1),1:(.8+.5*ramp(t,s,.2),0)})
        for o,v,w in B: a=t-h; o.location=(-.42+v*a*1.4,-.8-.3*a,max(1.68,1.8+w*a-6*a*a)) if a>0 else (0,0,-50)
        c.set((0,-9.2+.8*ease(t/T),3.0),(0,.4,2.75),shake=.06 if 0<t-h<.12 else 0,t=t)
    return up
def plates(T,cue):
    ep1.kitchen(); box((4.6,2.2,.16),(0,-.6,1.55),"C98F5B",None,.06); P=[plate(x,-.7) for x in (-1.35,0,1.35)]; s=cue("three")-.15; Q=(s-.5,s-.15,s+.2); area((0,-1,7),160,2,to=(0,-.6,1.5)); c=Cam(36)
    def up(t):
        for p,q in zip(P,Q): a=(t-q)/.14; p.location[2]=1.64+(1.6*(1-min(1,a)) if a>0 else 50)
        c.set((0,-8.6+.6*ease(t/T),8.6),(0,-.6,1.7),shake=.03 if any(0<t-q-.14<.07 for q in Q) else 0,t=t)
    return up
def two(T,cue):
    ep1.kitchen(); box((4.6,1.7,.16),(0,-.6,1.55),"C98F5B",None,.06); [box((.2,.2,1.5),(x,-1.2,.75),"A8713F",None,.03) for x in (-2,2)]; P=[plate(x,-.7) for x in (-1.3,0,1.3)]
    k=Char(**KID,at=(-1.3,1.0),face=.2); m=Char(**MOM,at=(1.35,1.1),face=-.2); box((1.0,.9,1.2),(-1.3,1.0,.6),'8A5A3A',None,.1); box((1.0,.9,1.2),(0,1.0,.6),'5E8F6A',None,.1); box((1.0,.16,1.7),(0,1.5,1.9),'5E8F6A',None,.08); s=cue("us")+.35; g=Char(**SAM,at=(0,1.0)); g.m="smile"; c=Cam(38)
    def up(t):
        k.b=m.b=-.8; k.m=m.m="flat"; x=ramp(t,.5,.4); k.look=(.8*x,0); m.look=(-.8*x,-.3*x); k.pose(t,z=1.25,head=(0,0,.45*x)); m.pose(t,head=(0,0,-.45*x)); b=Q(t)
        g.pose(0,z=1.25,still=True) if b else setattr(g.root,"location",(0,0,-200)); y=ease(t/T); c.set((0,lerp(-10.8,-8.0,y),lerp(3.5,3.1,y)),(0,.6,lerp(2.4,2.45,y)))
    def Q(t): return t>s+.45
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    D.day(0,en("photo")); put(boom(1.2,34),cue("hook","nobody"),.6); [put(step(),.1+i*.38,.18) for i in range(8)]; put(pop(520),cue("asked","who",1),.3); x=cue("photo","photo")+.25; put(click(),x,1.0); put(whoosh(.25,800,5000),x,.35); put(boom(1.2,34),cue("photo","He"),.7); put(stab(.9),cue("photo","He"),.09)
    D.night(st("followed"),en("house"),.014); [put(step(),st("followed")+.08+i*.28,.26) for i in range(12)]; x=cue("house","thirteen"); put(creak(.5,80),x+.15,.3); put(boom(.5,60),x+.6,.7)
    put(scratch(1.0),cue("writes","He",1),.35); [put(scratch(.28),cue("forgot",w)-.05,.4) for w in ("you","forgot","me")]; put(boom(1.2,36),cue("forgot","first")-.02,.8); put(stab(1),cue("forgot","first"),.1); put(whoosh(.7,80,700),st("wobbly")+.1,.3); put(ding(1500,.8),cue("wobbly","G"),.1)
    [put(pop(260+(i*37)%200),st("books")+.1+i*.018,.16) for i in range(0,46,2)]; put(boom(1,38),cue("books","did"),.55); x=cue("name","letters")-.45; [put(scratch(.25),x+i*.3-.05,.45) for i in range(3)]; [put(boom(.5,56),x+i*.3,.4) for i in range(3)]
    x=cue("color","color")-.1; put(whoosh(.5,300,3000),x-.35,.35); put(puff(.5),x,.45); [put(ding(f,1.2),x+i*.07,.09) for i,f in enumerate((1046,1318,1568,2093))]
    D.day(st("told"),en("two")); put(boom(.8,44),cue("told","Sam"),.4); x=cue("dropped","dropped")+.27; [put(ding(f,.35),x+i*.025,.2) for i,f in enumerate((2900,3700,3300,4200))]; put(boom(.3,90),x,.6); x=cue("plates","three")-.15; [put(ding(1900+i*160,.4),x+(i-1)*.35+.1,.2) for i in range(3)]; [put(tock(),x+(i-1)*.35+.1,.6) for i in range(3)]
    x=cue("two","us")+.8; put(rumble(en("two")-st("two")),st("two"),.35); put(boom(1.4,30),x,.8); put(stab(1.2),x,.12)
# ENDEFFECTS
