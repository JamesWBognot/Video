from town import *
NIGHT={"hook","caught","again","rule","parkers","grading","mia","off","clock","feel","roof","light","porch","grab","why","crackle","radio","last"}
CAPY={"again":.87}
LINES=[
("hook","My mom remembers every house that ever disappeared, she just never told me.",.2),
("caught","She picked up my notebook and said, you found them again.",.2),
("again","Again, like this happens every time.",.2),
("rule","Then she told me the rule. It only takes houses with a light on.",.2),
("parkers","The Parkers left their porch light on.",.12),
("grading","My teacher stayed up late, grading papers.",.12),
("mia","And Mia was awake, because she was waiting for me.",.3),
("off","So we turned off everything, the lamp, the oven clock, even the fish tank.",.25),
("clock","Three oh three.",.2),
("feel","The hand came down, feeling its way through the dark.",.2),
("roof","It stopped right outside my window. I held my breath.",.4),
("light","And then, somebody turned on a light.",.2),
("porch","It was our porch light, and my mom's hand was on the switch.",.2),
("grab","I ran and turned it off, and the hand took the Lees instead, with six houses left.",.15),
("why","I said, you tried to give us to it. She said, no, Max. I tried to save us.",.3),
("crackle","And right then, the walkie-talkie crackled.",.3),
("radio","Max? It's Mia. I'm okay.",.25,"af_heart"),
("last","Whatever you do, don't be the last house.",.9,"af_heart"),
]
# ENDLINES
GONE=(7,8,9,1,10); GONE2=GONE+(0,)
moon=lambda loc,to,e=5200: area(loc,e,9,(.62,.74,1),to=to)
def off(S): [S.lamp(i,False) for i in range(len(S.lamps))]
def darkstreet(gone=GONE,lit=()): S=Street(True,gone=gone,dark=[i for i in range(12) if i not in lit]); off(S); return S
def hook(T,cue):
    S=darkstreet(); c=Cam(34); m=Char(**MOM,at=(.4,6)); mug(m.arm[-1]); area((-4,-2,7),700,4,(1,.86,.7),to=(.4,6,2.5)); s=cue("She"); r=S.h
    def up(t): m.m="smile" if t<s else "flat"; m.b=0 if t<s else -.5; m.look=(.7*math.sin(t*1.5) if t<s else 0,0); m.pose(t,arms={-1:(1.3,.1)},still=True); y=ease(t/T); c.set((.4,lerp(-6.5,-1.6,y),3.0),(.4,6,lerp(3.0,2.9,y)))
    return up
def mug(a): e=empty((0,-.15,-1.15),a); cyl(.2,.4,(0,0,0),"E5484D",e); cyl(.17,.02,(0,0,.2),"4A2C1A",e)
def door():
    bedroom(); box((2.8,.2,6.2),(0,4.8,3.1),"FFFFFF",None,.05); box((2.3,.24,5.8),(0,4.78,2.9),"FFE3A1",None,.0,emit=1.2); area((0,3.6,4.5),160,2,(1,.82,.5),to=(0,-3,0)); area((1,-7,4.5),230,2.5,(1,.86,.68),to=(0,0,1.6))
def caught(T,cue):
    door(); c=Cam(34); m=Char(**MOM,at=(.7,1.4),face=-.35); k=Char(**PJ,at=(-1.1,.2),face=.6); n=notebook((0,0,0),"C2503F",0,"47",.62); s=cue("picked")
    def up(t):
        x=ramp(t,s,.5); n.location=(-.25+.05*x,-.05,lerp(.2,1.35,x)); n.rotation_euler=(1.25*x,0,.1); m.m="flat"; m.b=-.7; m.look=(-.6,-.5); m.pose(t,arms={-1:(1.15*x,-.05)},talk=t>cue("you")); k.b=-1; k.m="frown"; k.look=(.5,.7); k.pose(t,head=(-.2,0,0)); y=ease(t/T); c.set((-.1,-8.8+.8*y,2.7),(-.1,.8,2.2))
    return up
def again(T,cue):
    door(); c=Cam(28); k=Char(**PJ,at=(0,-1)); s=cue("Like")
    def up(t): k.b=-1; k.m="open"; k.look=(0,.2); k.pose(t,still=True); y=ease(t/T); c.set((0,lerp(-7,-4.7,y),1.9),(0,-1,1.7),roll=.08*y)
    return up
def rule(T,cue):
    S=darkstreet(gone=(),lit=(3,)); moon((10,0,28),(0,16,2),7500); c=Cam(44); H=Hand(k=.62); s=cue("only")-.3
    def up(t):
        x=ramp(t,s,1.0); H.set((lerp(4,-6.0,x),lerp(8,26.6,x),lerp(17,10.8,x)),.3+.12*math.sin(t*4),.9,(0,0,pi/2)); y=ease(t/T); c.set((lerp(2,4.5,y),lerp(-8,5,y),lerp(10,8.5,y)),(lerp(0,-5.4,y),22,lerp(6,6.4,y)))
    return up
def parkers(T,cue):
    S=darkstreet(gone=(8,9),lit=(7,)); moon((-10,-6,22),(6,10,3),4200); c=Cam(44); H=Hand(k=.72); h=S.h[7]; b=ball((.4,.4,.4),(3.95,10.2,3.1),"FFE3A1",emit=9); d=bpy.data.lights.new("p",'POINT'); d.energy=260; d.color=(1,.75,.4); L=link(bpy.data.objects.new("p",d)); L.location=(3.4,10.2,3.0); s=cue("light")
    def up(t):
        x=max(0,t-s); z=11*ease(x/1.1); H.set((6.7,10.2,(8.5+z) if x else lerp(17,8.5,ease(t/s))),.6 if x else .25,.5,(0,0,-pi/2)); h.e.location[2]=z; b.location[2]=3.1+z; L.location[2]=3+z; y=ease(t/T); c.set((-3.6,1.2,2.6),(5.4,10,lerp(4.2,7,y)),shake=.07 if 0<x<.3 else 0,t=t)
    return up
def grading(T,cue):
    room("3A4A6B","5A4028"); world("0B1530","22355F",.5); box((4.6,2.0,.18),(0,0,1.75),"C98F5B",None,.05); box((4.4,.1,1.6),(0,-.9,.85),"A8713F",None,.03); c=Cam(34); m=Char(**dict(LADY,shirt="4CB8A6",dress=None),at=(0,1.5)) if False else Char(**LADY,at=(0,1.5)); lamp=empty((1.6,-.2,1.84)); cyl(.3,.08,(0,0,.04),"E5484D",lamp); cyl(.05,1.0,(0,0,.5),"E5484D",lamp); cyl(.5,.5,(0,0,1.2),"FFE9A8",lamp,r2=.25,emit=3)
    d=bpy.data.lights.new("p",'POINT'); d.energy=230; d.color=(1,.8,.5); L=link(bpy.data.objects.new("p",d)); L.location=(1.1,-1.0,3.0); r=random.Random(1)
    for i in range(16): box((1.0,1.3,.05),(-1.3+r.uniform(-.06,.06),-.1,1.88+i*.06),"FFFDF2",None,.01,rot=(0,0,r.uniform(-.15,.15)))
    pg=box((1.0,1.3,.04),(.1,-.2,1.87),"FFFDF2",None,.01); text("A+",.6,(.1,-.35,1.91),"E5484D",rot=(0,0,0),font="Poppins-ExtraBold.ttf")
    def up(t): m.m="smile"; m.b=-.3; m.look=(0,-.8); m.pose(t,arms={1:(1.25,-.1+.12*math.sin(t*15))},head=(.18,0,0)); y=ease(t/T); q=1 if t<T-.35 or int(t*22)%2 else .08; d.energy=230*q; c.set((.2,-8.8+.9*y,4.0),(.1,.6,2.6))
    return up
def openroom(hand=True):
    """Bedroom with a real window hole at x 0..3, z 3..6."""
    world("0B1530","22355F",.55); w="7FA6D9"; box((12,14,.3),(0,-2,-.15),"B98352",None,0); box((6,.3,8),(-3.2,5,4),w,None,0); box((4,.3,8),(5.2,5,4),w,None,0); box((3.4,.3,2.4),(1.5,5,1.2),w,None,0); box((3.4,.3,2.0),(1.5,5,7.4),w,None,0); box((.3,14,8),(-6,-2,4),w,None,0); box((.3,14,8),(6,-2,4),w,None,0)
    for a in ((.14,4.2,-.2,4.4),(.14,4.2,3.2,4.4),(3.5,.14,1.5,2.35),(3.5,.14,1.5,6.45)): box((a[0],.24,a[1]),(a[2],4.8,a[3]),"FFFFFF",None,.03)
    box((.08,.14,4.1),(1.5,4.85,4.4),"FFFFFF",None,.02); box((4.0,.6,.14),(1.5,4.6,2.25),"FFFFFF",None,.04); area((1.5,7,6.5),500,3,(.6,.74,1),to=(0,-1,0)); area((-3,-7,5),170,3,(.75,.82,1),to=(0,0,1.4))
def mia(T,cue):
    openroom(); bed(-3.0,2.6,"8A4FD0"); c=Cam(34); m=Char(**MIA,at=(.4,1.2)); w,L=walkie((0,0,0),.38); lm=ball((.5,.5,.5),(3.6,3.6,2.4),"FFE3A1",emit=6); box((1,1,2.1),(3.6,3.6,1.05),"C98F5B",None,.06); d=bpy.data.lights.new("p",'POINT'); d.energy=260; d.color=(1,.75,.45); q=link(bpy.data.objects.new("p",d)); q.location=(3.0,2.2,3.4); s=cue("waiting")
    def up(t): m.m="smile" if t<s else "flat"; m.b=-.4; m.look=(.5*math.sin(t*2),.2); m.pose(t,arms={-1:(1.5,-.3),1:(1.5,-.3)},talk=t<s); w.location=(.4,.3,.42); y=ease(t/T); c.set((.6,-7.4+1.0*y,2.7),(.7,1.6,2.15))
    return up
def off_(T,cue):
    world("0B1530","22355F",.35); S=[cue("lamp"),cue("oven"),cue("Even")+.02]; area((-3,-8,6),60,4,(.6,.72,1)); c=Cam(34); X=(0,30,60)
    for x in X: box((14,.3,10),(x,5,5),"7F8FC4",None,0); box((14,14,.3),(x,0,-.15),"9A6A42",None,0); box((14,2.4,1.9),(x,3.4,.95),"E9E4DA",None,.06); moonl=area((x-3,-7,6),110,3,(.6,.72,1),to=(x,3,2))
    e=empty((0,3,1.9)); cyl(.6,.14,(0,0,.07),"49C5B6",e); ball((1.1,1.1,1.1),(0,0,.65),"49C5B6",e); cyl(1.2,1.3,(0,0,2.0),"FFE9A8",e,r2=.7); sh=[o for o in e.children][-1]
    box((3.6,2.4,3.9),(30,2.6,1.95),"D9DEE5",None,.12); box((2.8,.1,1.9),(30,1.36,1.5),"2F3442",None,.1); ck=text("3:02",.62,(30,1.3,3.1),"FF5A4F",font="BebasNeue-Regular.ttf",emit=5); [cyl(.16,.12,(30+q,1.34,3.25),"2F3442",rot=(pi/2,0,0)) for q in (-1.4,-1.0,1.0,1.4)]
    box((4.2,1.6,2.6),(60,2.9,3.2),"3E9BFA",None,.06,emit=1.6); tk=bpy.context.scene.objects[-1] if False else None; box((4.4,1.7,.3),(60,2.9,1.9),"2F3442",None,.05); box((4.4,1.7,.3),(60,2.9,4.6),"2F3442",None,.05); F=[]
    for i in range(4): f=empty((60,2.0,3)); ball((.6,.2,.4),(0,0,0),("FF8A3D","FFD84D","F25F8B","FF8A3D")[i],f,emit=.8); prism(.35,.12,.4,(-.38,0,0),("FF8A3D","FFD84D","F25F8B","FF8A3D")[i],f) if False else ball((.25,.1,.4),(-.36,0,0),("FF8A3D","FFD84D","F25F8B","FF8A3D")[i],f); F.append(f)
    P=[]
    for x,z,col,en in ((0,4.6,(1,.78,.45),420),(30,3.2,(1,.3,.25),60),(60,3.4,(.3,.65,1),330)): d=bpy.data.lights.new("p",'POINT'); d.energy=en; d.color=col; d.shadow_soft_size=.5; L=link(bpy.data.objects.new("p",d)); L.location=(x+.3,-.6 if x else .6,z); P.append(d)
    H=[Char(**PJ,at=(-1.5,.6),face=pi-.5),Char(**MOM,at=(28.4,-.4),face=pi-.4),Char(**PJ,at=(58.6,.6),face=pi-.4)]; tankm=mat("3E9BFA",emit=1.6); dark=mat("1B3358"); E0=[420,60,330]; tank=[o for o in bpy.context.scene.objects if o.type=='MESH' and o.data.materials and o.data.materials[0]==tankm]
    def up(t):
        i=0 if t<S[1]-.12 else 1 if t<S[2]-.05 else 2; o=[t>S[0]+.12,t>S[1]+.45,t>S[2]+.55]
        for j,d in enumerate(P): d.energy=0 if o[j] else E0[j]
        sh.data.materials[0]=mat("FFE9A8",emit=3) if not o[0] else mat("8A8570"); ck.hide_render=o[1]
        for q in tank: q.data.materials[0]=dark if o[2] else tankm
        for j,f in enumerate(F): f.location=(60+1.4*math.sin(t*1.5+j*1.7),1.98,2.6+.42*j); f.rotation_euler=(0,0,0 if math.cos(t*1.5+j*1.7)>0 else pi)
        for h in H: h.b=.2; h.pose(t,arms={1:(1.7,.1)},face=pi-.4)
        x=X[i]; c.set((x-.2,-8.6+.4*t,3.4),(x,2,2.7))
    return up
def clock(T,cue):
    bedroom(); c=Cam(24); e=empty((0,3.5,3.2)); box((4.4,.6,2.1),(0,0,0),"2F3442",e,.25); box((4.0,.1,1.7),(0,-.3,0),"11131C",e,.1); A=text("3:02",1.4,(0,-.4,0),"FF5A4F",e,font="BebasNeue-Regular.ttf",emit=4); B=text("3:03",1.4,(0,-.4,0),"FF5A4F",e,font="BebasNeue-Regular.ttf",emit=4); box((9,2.4,.3),(0,3.5,2.0),"8A5A3A",None,.05)
    def up(t): A.hide_render=t>.18; B.hide_render=t<=.18; c.set((0,-8.0+1.4*ease(t/T),3.3),(0,3,3.1))
    return up
def feel(T,cue):
    S=darkstreet(); moon((-8,-14,24),(2,12,8),6500); c=Cam(46); H=Hand(k=.7); k=.5
    def up(t):
        y=ease(t/T); H.set((lerp(-5,3.5,y),lerp(26,10,y),lerp(16,9.4,ease(t/(T*.45)))+.5*math.sin(t*5)),.25+.3*math.sin(t*6),1.3,(-.25,.15*math.sin(t*3),.2)); c.set((lerp(-1.5,0,y),-9.5,2.6),(1,8,6.6))
        for i,(a,b) in enumerate(H.f): a.rotation_euler[0]+=.28*math.sin(t*8+i*1.3)
    return up
def roof(T,cue):
    openroom(); bed(-2.6,2.4); c=Cam(36); k=Char(**PJ,at=(-.5,.6),face=0); H=Hand(k=.8); s=cue("held")-.1
    def up(t):
        y=ease(t/(T*.5)); H.set((lerp(4.6,1.9,y),8.2,lerp(9.5,7.0,y)),.12+.05*math.sin(t*4),.5,(0,0,0)); x=ramp(t,s,.2); k.b=-1; k.m="flat"; k.look=(.6,.6) if t<s else (0,0); k.pose(t,still=True,arms={-1:(1.5*x,-.5),1:(1.5*x,-.5)}); z=ease(t/T); c.set((.4,-7.4+.8*z,2.4),(.5,2,2.75))
    return up
def light(T,cue):
    openroom(); bed(-2.6,2.4); c=Cam(34); k=Char(**PJ,at=(-.3,.4)); H=Hand(k=.8); s=cue("turned"); W=area((1.6,5.6,2.4),0,2.2,(1,.72,.35),to=(-.6,-1.5,2.2)); d=[o for o in bpy.data.lights if o.type=='AREA'][-1]; g=box((3.2,.05,.9),(1.5,5.4,2.7),"FFC766",None,.0,emit=5)
    def up(t):
        o=t>s; d.energy=1500 if o else 0; g.hide_render=not o; H.set((lerp(3.2,1.6,ramp(t,s,.6)),8.2,7.0),.12+.4*ramp(t,s+.2,.5),.5,(0,0,0)); k.b=-1; k.m="flat" if not o else "open"; k.look=(.9,.5); k.pose(t,head=(0,0,-.35*ramp(t,s+.05,.2)),still=True); c.set((.2,-7.0+.6*ease(t/T),2.3),(.4,2,2.6))
    return up
def porch(T,cue):
    S=darkstreet(); c=Cam(42); X=6.7-2.75; m=Char(**dict(MOM,shirt="F3A0B0",pants="F3A0B0"),at=(X-1.0,4.3),face=-pi/2+.5); b=ball((.42,.42,.42),(X-.1,2.0,3.9),"FFE3A1",emit=9); d=bpy.data.lights.new("p",'POINT'); d.energy=420; d.color=(1,.75,.42); d.shadow_soft_size=.4; L=link(bpy.data.objects.new("p",d)); L.location=(X-1.2,1.6,3.9); box((.1,.4,.6),(X-.05,2.75,2.5),"FFFFFF",None,.03); moon((-10,-8,14),(4,2,2),1500); s=cue("mom's")
    def up(t):
        x=ramp(t,s-.3,.6); m.m="flat"; m.b=-.8; m.look=(0,.1); m.pose(t,arms={1:(.25,1.7)},still=True,face=-pi/2+.35-.3*x); c.set((lerp(-3.7,-3.2,x),lerp(-.7,2.3,x),lerp(3.2,3.0,x)),(X-.6,lerp(2.9,4.1,x),lerp(3.0,2.8,x)))
    return up
def grab(T,cue):
    S=darkstreet(lit=(0,)); moon((14,-10,24),(-5,3,6),6500); c=Cam(48); H=Hand(k=.72); h=S.h[0]; k=Char(**PJ,at=(1.6,-4),face=pi*.72); s=cue("took")-.05
    def up(t):
        x=max(0,t-s); z=11*ease(x/1.6); H.set((-6.7,2,(8.5+z) if x else lerp(18,8.5,ease(t/s))),.6 if x else .25,.5,(0,.1*math.sin(t*5)*(x>0),pi/2)); h.e.location[2]=z; h.e.rotation_euler=(0,.1*math.sin(t*5)*(x>0),pi/2); q=min(t,s*.8); k.pose(t,x=lerp(4.2,1.8,q/(s*.8)),y=-4,walk=2.3 if t<s*.8 else 0,face=-pi/2 if t<s*.8 else pi*.8,head=(-.35*ramp(t,s,.3),0,0)); y=ease(t/T); c.set((4.2,-14,3.0),(-2.8,2,lerp(5.4,8.2,y)),shake=.07 if 0<x<.35 else 0,t=t)
    return up
def why(T,cue):
    openroom(); bed(-3.2,3.0); c=Cam(34); m=Char(**dict(MOM,shirt="F3A0B0",pants="F3A0B0"),at=(.95,.6),face=-.75); k=Char(**PJ,at=(-1.2,.2),face=.85); s=cue("no"); a=area((0,-5,5),150,2,(1,.85,.7),to=(0,.4,1.8)); v=cue("said",1)
    def up(t):
        k.b=.9 if t<v else -.6; k.look=(.4,.7); k.m="open" if t<v else "flat"; k.pose(t,talk=t<v-.2,arms={1:(1.45,.1) if t<v else (0,.05)}); m.m="frown"; m.b=-1; m.look=(-.5,-.6); x=ramp(t,s,.4); m.pose(t,talk=t>s,arms={-1:(1.1*x,.0),1:(1.1*x,.2)},head=(.12,0,0)); y=ramp(t,v,.6); c.set((lerp(-.4,.4,y),lerp(-9.4,-7.4,y),2.7),(lerp(0,.35,y),.4,lerp(2.1,2.45,y)))
    return up
def crackle(T,cue):
    openroom(); c=Cam(30); box((3,1.8,1.4),(0,.4,.7),"C98F5B",None,.08); w,L=walkie((0,0,1.4),1.15); s=cue("crackled"); a=area((-2,-5,4),120,2,(1,.85,.7),to=(0,0,2)); d=bpy.data.lights.new("p",'POINT'); d.energy=30; d.color=(1,.2,.15); q=link(bpy.data.objects.new("p",d)); q.location=(-.5,-1.2,3.4)
    def up(t): o=t>s and int(t*12)%2; L.scale=(1.3 if o else .8,)*3; d.energy=60 if o else 0; j=.05*(t>s); w.location=(j*math.sin(t*70),0,1.4+j*abs(math.sin(t*50))); w.rotation_euler=(0,j*math.sin(t*60),.15); c.set((0,-7.6+1.2*ease(t/T),3.3),(0,0,2.75))
    return up
def radio(T,cue):
    openroom(); bed(-3.0,3.0); c=Cam(28); k=Char(**PJ,at=(-.2,.6)); w,L=walkie((0,0,0),.52); a=area((0,-5,3),130,2,(1,.85,.7),to=(0,.6,1.6)); s=cue("Mia")
    def up(t): x=ramp(t,s,.15); k.b=-1; k.m="flat" if t<s else "open"; k.look=(.3*(1-x),-.4*(1-x)); k.pose(t,arms={-1:(1.6,-.3),1:(1.6,-.3)},still=True); w.location=(-.2,-.38,.4); w.rotation_euler=(-.1,0,0); L.scale=(1,)*3 if int(t*12)%2 else (.5,)*3; c.set((-.2,-5.9+.8*ease(t/T),2.0),(-.2,.6,1.45))
    return up
def last(T,cue):
    S=darkstreet(gone=GONE2,lit=(2,3,4,5,11)); moon((-12,-16,26),(4,8,2),8500); c=Cam(46); s=cue("don't"); o=(4,11,3,5,2); k=Char(**PJ,at=(2.6,1.2),face=-pi/2+.8); P=[poof((S.h[i].pos[0],S.h[i].pos[1],1.5),10,2.2) for i in o]
    def up(t):
        for j,i in enumerate(o): q=t-s-.05-j*.16; g=1 if q<0 else max(.001,1-q/.16); S.h[i].e.scale=(g,)*3; P[j](q)
        k.b=-1; k.m="flat"; k.pose(t,still=True,z=0); y=ease(t/T); c.set((lerp(-1,-5,y),lerp(-9,-16,y),lerp(5,15,y)),(lerp(1.5,2.4,y),lerp(8,5,y),1.5))
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    D.night(0,en("rule"),.014); put(boom(1,36),.02,.35); put(stab(.8),cue("hook","never"),.09); put(rustle(.35),cue("caught","picked"),.25); put(heart(),st("again")+.05,.5); put(heart(),st("again")+.7,.5); put(rumble(en("rule")-st("rule")),st("rule"),.25); put(whoosh(.9,100,900),cue("rule","only")-.3,.4)
    put(buzz(.3),st("parkers")+.05,.07); put(whoosh(.7,80,800),st("parkers"),.4); put(boom(.8,40),cue("parkers","light"),.6); put(scratch(1.3),st("grading")+.1,.14); [put(buzz(.1),en("grading")-.32+i*.1,.12) for i in range(3)]; put(static(.25),st("mia")+.1,.06); put(static(.25),cue("mia","waiting"),.05)
    [put(click(),x,.9) for x in (cue("off","lamp")+.12,cue("off","oven")+.45,cue("off","Even")+.55)]; put(filt(R.normal(0,1,int(1.0*SR)),300,900)*(.5+.5*np.sin(TAU*9*tt(1.0))),cue("off","Even")-.05,.06); put(tick(1200),st("clock")+.18,.5); put(boom(1,36),st("clock")+.2,.4)
    a=st("feel"); b=en("roof"); put(rumble(b-a),a,.42); [put(creak(.35,60+7*i),a+.3+i*.42,.10,(-1)**i*.4) for i in range(4)]; [put(step(),st("roof")+.4+i*.33,.25) for i in range(2)]; [put(heart(),st("roof")+.9+i*.62,.55) for i in range(3)]
    x=cue("light","turned"); put(click(),x-.02,1.1); put(stab(.9),x,.13); put(buzz(.5),x+.02,.05); put(boom(.8,40),cue("porch","mom's"),.4); put(rumble(en("grab")-st("light")),st("light"),.3)
    x=cue("grab","took"); [put(step(),st("grab")+i*.11,.24) for i in range(int((x-st("grab"))*.8/.11))]; put(click(),cue("grab","off"),.9); put(boom(1.1,38),x,.75); put(creak(1.1,70),x,.2); D.night(st("why"),en("last"),.012)
    x=cue("crackle","crackled"); put(static(en("crackle")-x+.1),x,.13); put(static(.12),en("radio")-.2,.08); put(static(.15),st("radio")-.02,.08); x=cue("last","don't"); [put(puff(.3),x+.05+j*.16,.35,(-1)**j*.4) for j in range(5)]; put(boom(1.4,34),x+.95,.6); put(static(.2),cue("last","house")+.45,.10); put(whoosh(.8,80,600),en("last")-.9,.3)
# ENDEFFECTS
