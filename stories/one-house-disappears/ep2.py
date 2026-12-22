from town import *
NIGHT={"wests","ran","hole","board","pile","first","second","over","tries","stops","one","warning","words","behind","asked"}
NOCAP={"words"}
CAPY={"same":.505,"stops":.84}
LINES=[
("hook","Someone wrote in my notebook while I was asleep, and it was me.",.15),
("same","Same letters, same pencil, same wobbly G.",.15),
("neighbor","I asked my neighbor what happened to Mia's house.",.1),
("garden","He said, what house? It's always been a garden.",.25),
("mailbox","But the garden still had her mailbox.",.15),
("walk","And inside was a walkie-talkie, with nothing but static.",.2),
("wests","That night, the hand took the Wests, with seven houses left.",.15),
("ran","I ran to write it down, and dropped my pencil.",.1),
("hole","It rolled under my bed, and fell through the floor.",.2),
("board","So I pulled up the loose board.",.2),
("pile","And there were notebooks, dozens of them, and all mine.",.2),
("first","The first one said, twelve houses. The second one said, twelve houses.",.12),
("over","Every single one started over from twelve.",.2),
("tries","I had done this before, forty six times.",.25),
("stops","One stopped at six houses, one stopped at four, and one stopped at two.",.12),
("one","And every other one stopped at one, my house.",.25),
("warning","And on the last page of every notebook, I had left myself the same four words.",.2),
("words","Don't trust your mom.",.35),
("behind","Then the floor creaked behind me.",.2),
("asked","And she said, honey, what are you reading?",.9),
]
# ENDLINES
GONE=(7,8,9,1); GONE2=GONE+(10,)
def nightroom(face=True):
    bedroom(); windowframe(1.6,4.6,2.6,2.8); bed(-2.6,2.2)
    if face: area((1,-7,4.5),190,2.5,(1,.86,.68),to=(0,0,1.4))
def hook(T,cue):
    import ep1; ep1.page(); [text(a,.5,(1.2,-.12,z),"D3202B",None,rot=(pi/2,-.09,0),font="Poppins-ExtraBold.ttf") for a,z in (("STOP",2.62),("COUNTING",2.02))]; c=Cam(36); s=cue("and")-.05
    k=Char(**dict(PJ),at=(0,-40)); p=empty((0,-40,0)); box((30,1,30),(0,-37,0),"7FA6D9",None,0); area((-3,-52,5),520,5,to=(0,-40,1.5))
    def up(t):
        k.b=-1; k.m="open"; k.pose(t,arms={-1:(1.0,.2),1:(1.0,.2)},head=(.05,0,.05*math.sin(t*9)))
        if t<s: y=ease(t/s); c.set((.75,-8.3-2.2*y,1.9),(.7,0,1.6-.3*y),roll=.05,shake=.03 if t<.3 else 0,t=t)
        else: y=ease((t-s)/(T-s)); c.set((0,-46.6+.7*y,1.75),(0,-40,1.5))
    return up
def same(T,cue):
    import ep1; world("CFE8FF","FFFFFF",.8); area((-4,-7,6),420,5,to=(0,0,0)); box((20,1,20),(0,1.2,0),"B98352",None,0); c=Cam(36)
    for x,z,l,col in ((0,2.2,"MY WRITING","27324F"),(0,-1.4,"THE NOTE","D3202B")):
        box((5.0,.12,3.2),(x,0,z),"FFFDF2",None,.05); [box((4.8,.02,.03),(x,-.07,z-1.1+i*.55),"A9C9E8",None,0) for i in range(5)]; text(l,.36,(x,-.1,z+1.05),"8D96A8",font="Poppins-SemiBold.ttf"); 
    for z,col in ((2.0,"27324F"),(-1.6,"D3202B")):
        for i,ch in enumerate("COUNTING"): text(ch,.92,(-1.95+i*.56,-.1,z+.05*math.sin(i*2.1)),col,rot=(pi/2,.06*math.sin(i*1.7)-(.22 if i==7 else 0),0),font="Poppins-ExtraBold.ttf")
    R=[]
    for z in (2.0,-1.6): 
        bpy.ops.mesh.primitive_torus_add(location=(1.97,-.16,z),rotation=(pi/2,0,0),major_radius=.52,minor_radius=.05); o=bpy.context.object; o.data.materials.append(mat("FFC52E",emit=1)); R.append(o)
    s=cue("wobbly")-.05
    def up(t):
        for o in R: k=max(.001,back((t-s)/.2)) if t>s else .001; o.scale=(k,)*3
        y=ease(t/T); c.set((.1,-15.2+1.0*y,.6),(0,0,.45),roll=-.04)
    return up
def neighbor(T,cue):
    S=Street(False,gone=GONE); garden(-6.7,10.2); c=Cam(36); m=Char(**MAN,at=(-4.0,9.6),face=pi*.36); k=Char(**KID,at=(-2.2,8.7),face=-pi*.35); w=empty((0,-.15,-1.15),m.arm[-1]); cyl(.3,.5,(0,-.2,-.1),"49C5B6",w); cyl(.06,.8,(0,-.6,0),"49C5B6",w,rot=(1.0,0,0))
    def up(t):
        k.b=-.6; k.m="open"; k.look=(.2,.6); k.pose(t,talk=True,arms={1:(1.5,.2)}); m.m="smile"; m.look=(-.4,-.4); m.pose(t,arms={-1:(.45+.1*math.sin(t*5),.35)}); y=ease(t/T); c.set((2.6-.5*y,2.6,3.2),(-3.7,10,2.0))
    return up
def garden_shot(T,cue):
    S=Street(False,gone=GONE); garden(-6.7,10.2); c=Cam(34); m=Char(**MAN,at=(-4.4,10.2),face=pi/2); w=empty((0,-.15,-1.15),m.arm[-1]); cyl(.3,.5,(0,-.2,-.1),"49C5B6",w); cyl(.06,.8,(0,-.6,0),"49C5B6",w,rot=(1.0,0,0)); area((3,6,7),500,4,to=(-4.4,10.2,2)); s=cue("what")
    def up(t):
        m.m="smile"; m.b=-.4; m.pose(t,talk=s<t<T-.3,arms={-1:(.5+.12*math.sin(t*6),.35),1:(.3,1.3*ramp(t,s,.3))},head=(0,.1*math.sin(t*4),0)); y=ease(t/T); c.set((4.6-.8*y,9.6,3.4),(-5,10.3,2.35))
    return up
def mailbox(T,cue):
    S=Street(False,gone=GONE); garden(-6.7,10.2); c=Cam(30); X,Y=-6.7+3.05,10.2+3.1; area((2,10,6),350,3,to=(X,Y,1)); text("MIA",.3,(X+.44,Y,1.24),"D3202B",rot=(pi/2,0,pi/2),font="Anton-Regular.ttf"); k=Char(**KID,at=(X+1.0,Y-2.1),face=-pi*.15+pi)
    def up(t):
        y=ease(t/T); k.b=-.4; k.pose(t,head=(0,0,.35)); c.set((X+7.2-1.4*y,Y-1.6,2.5),(X,Y-.35,1.25))
    return up
def walk(T,cue):
    S=Street(False,gone=GONE); c=Cam(30); k=Char(**KID,at=(-1.0,4),face=0); area((-3,-3,6),420,4,to=(-1,4,1.5)); w,L=walkie((0,0,0),.5); s=cue("static")-.3
    def up(t):
        k.b=-.5; k.m="flat" if t<s else "open"; k.look=(.1,-.5); k.pose(t,arms={-1:(1.65,-.3),1:(1.65,-.3)}); w.location=(-1.0,3.02,.42+.02*math.sin(t*50)*(t>s)); w.rotation_euler=(-.15,.1*math.sin(t*3),0); L.scale=(1,)*3 if int(t*10)%2 else (.3,)*3; y=ease(t/T); c.set((-1.0,-3.0+1.1*y,2.1),(-1,4,1.35))
    return up
def wests(T,cue):
    S=Street(True,gone=GONE,dark=[i for i in range(12) if i!=10]); [S.lamp(i,False) for i in range(len(S.lamps))]; area((-10,14,26),6500,9,(.62,.74,1),to=(6,34,8)); c=Cam(44); H=Hand(k=.72); h=S.h[10]; s=cue("took")-.05
    def up(t):
        x=max(0,t-s); z=11*ease(x/1.5) if t>s else 8*(1-ease(t/s)); H.set((6.7,34.8,8.5+z),.6 if t>s else .2,.5,(0,0,-pi/2)); h.e.location[2]=11*ease(x/1.5) if t>s else 0; h.e.rotation_euler=(0,.1*math.sin(t*5)*(t>s),-pi/2); y=ease(t/T); c.set((-1.5,18+1.5*y,3.2),(5.4,34.8,lerp(6,9.5,y)),shake=.07 if 0<x<.35 else 0,t=t)
    return up
def ran(T,cue):
    nightroom(); c=Cam(34); k=Char(**PJ,at=(3,0),face=-pi/2+.4); p=empty((0,-30,0)); cyl(.09,1.1,(0,0,0),"FFC52E",p,rot=(0,pi/2,0)); s=cue("dropped")-.05
    def up(t):
        x=lerp(4.2,.4,ease(t/s)) if t<s else .4; k.b=-.7; k.m="open"; k.pose(t,x=x,walk=2.2 if t<s else 0,face=-pi/2+.4 if t<s else .1,arms=None if t<s else {-1:(1.3,.2),1:(1.3,.2)}); q=t-s
        p.location=(x-.7,-.9,1.5) if q<0 else (x-.7-q*.8,-.9,max(.1,1.5-6*q*q)); p.rotation_euler=(0,0 if q<0 else q*9*(q<.5),.4); y=ease(t/T); c.set((.4,-9.2+.6*y,2.5),(0,0,1.5))
    return up
def underbed(): 
    bedroom(); area((0,-6,2.2),120,2,(1,.86,.68),to=(0,1,.2)); box((5.4,6,.25),(0,2.6,1.7),"8A5A3A",None,.05); box((5.4,.3,.5),(0,-.4,1.75),"E5484D",None,.12); [cyl(.16,1.7,(x,-.2,.8),"6A4228") for x in (-2.5,2.5)]
    for i in range(-6,7): box((.05,9,.02),(i*.75,1,.01),"7A5230",None,0)
    box((.72,1.3,.03),(.37,1.6,.0),"1A120C",None,.0)
def hole(T,cue):
    underbed(); c=Cam(30); p=empty((0,0,0)); cyl(.1,1.2,(0,0,0),"FFC52E",p); cyl(.0,.2,(0,0,-.68),"F4E3B8",p,r2=.1); s=cue("fell")-.05
    def up(t):
        x=lerp(-1.5,.35,ease(t/s)) if t<s else .35; q=max(0,t-s); p.location=(x,1.6-.2,.13-5*q*q); p.rotation_euler=(pi/2,x*9,0) if q==0 else (pi/2-q*3,0,0); y=ease(t/T); c.set((lerp(-.8,.2,y),-6.6+1.2*y,1.5),(lerp(-.9,.3,y),1.4,.35))
    return up
def board(T,cue):
    nightroom(); c=Cam(34); k=Char(**PJ,at=(0,.9)); s=cue("pulled"); box((1.5,1.5,.04),(0,-.6,.0),"120C08",None,0); b=box((1.5,1.5,.12),(0,-.6,.08),"D9A066",None,.02); g=area((0,-.6,-.0),60,1,(1,.8,.4),to=(0,.4,3))
    def up(t):
        x=ramp(t,s,.45); k.b=.5 if t<s+.3 else -.9; k.m="flat" if t<s+.3 else "open"; k.look=(0,-.8); k.pose(t,z=-.25,arms={-1:(1.2+.9*x,0),1:(1.2+.9*x,0)},head=(.25,0,0)); b.location=(1.3*x,-.6,.08+.62*x); b.rotation_euler=(0,1.15*x,0); y=ease(t/T); c.set((0,-7.6+.7*y,3.6),(0,.2,1.3))
    return up
def piles(n=46,seed=4,c=None):
    r=random.Random(seed); O=[]
    for i in range(n): 
        l=i//9; O.append(notebook((r.uniform(-1.9,1.9),r.uniform(-2.0,2.2),.05+l*.22),("C2503F","3E6C8F","4E8C57","7D4F9E","D98A2B")[i%5],r.uniform(-.8,.8),str(i+1)))
    return O
def pit():
    world("0B1530","22355F",.6); area((-3,-4,8),330,3,(1,.86,.68),to=(0,0,0)); box((14,14,.3),(0,0,-.2),"4A3220",None,0); [box((.4,14,1.0),(x,0,.5),"6A4228",None,.03) for x in (-3.2,3.2)]
def pile(T,cue):
    pit(); O=piles(); c=Cam(34); s=cue("Dozens")-.05
    def up(t):
        for i,o in enumerate(O): x=(t-.02-i*.012)/.25; o.scale=(max(.001,back(x)),)*3 if x>0 else (.001,)*3
        y=ease(t/T); c.set((0,lerp(-3.0,-5.2,y),lerp(6.5,13.5,y)),(0,.0,.4),roll=.1*(1-y))
    return up
def first(T,cue):
    pit(); c=Cam(34); s=cue("second")-.25; O=[]
    for j,n in enumerate(("1","2")):
        e=empty((0,0,.3)); box((4.6,3.4,.14),(0,0,0),"FFFDF2",e,.04); box((4.8,3.6,.12),(0,0,-.06),"C2503F" if j==0 else "3E6C8F",e,.06); text("NOTEBOOK "+n,.42,(0,1.0,.1),"8D96A8",e,rot=(0,0,0),font="Poppins-SemiBold.ttf"); text("12 HOUSES",.95,(0,-.35,.1),"27324F",e,rot=(0,0,0),font="Anton-Regular.ttf"); O.append(e)
    def up(t):
        x=ramp(t,s,.25); O[0].rotation_euler=(0,0,.06); O[1].location=(0,lerp(-14,-.0,x),lerp(3,.65,x)); O[1].rotation_euler=(0,0,-.08); y=ease(t/T); c.set((0,-3.4,lerp(12.6,11.6,y)),(0,-.25,0))
    return up
def over(T,cue):
    pit(); c=Cam(36); O=[]
    for i in range(18):
        e=empty((0,0,0)); box((2.2,1.7,.1),(0,0,0),"FFFDF2",e,.03); box((2.3,1.8,.08),(0,0,-.05),("C2503F","3E6C8F","4E8C57","7D4F9E","D98A2B")[i%5],e,.05); text("12",1.0,(0,-.35,.07),"27324F",e,rot=(0,0,0),font="Anton-Regular.ttf"); O.append((e,(i%3-1)*2.45,(2.5-i//3)*2.0))
    def up(t):
        for i,(e,x,y) in enumerate(O): k=(t-.05-i*.06)/.2; e.scale=(max(.001,back(k)),)*3 if k>0 else (.001,)*3; e.location=(x,y,.3); e.rotation_euler=(0,0,.09*math.sin(i*2.3))
        c.set((0,-2,17.5-1.0*ease(t/T)),(0,-.6,0))
    return up
def tries(T,cue):
    nightroom(); O=[notebook((-2.6+.0+(i%8)*.75,-.4+.9*(i//8%3)-.6,.05+.22*(i//24)+.1*(i%3)),("C2503F","3E6C8F","4E8C57","7D4F9E","D98A2B")[i%5],math.sin(i*3)*.6,str(i+1),.85) for i in range(46)]; k=Char(**PJ,at=(0,1.4)); c=Cam(34); s=cue("Forty")
    n=text("46",2.6,(0,3.6,4.6),"FFE03A",font="Anton-Regular.ttf",emit=1.2)
    def up(t):
        k.b=-1; k.m="flat" if t<s else "open"; k.look=(0,-.6 if t<s else .1); k.pose(t,z=-.0,arms={-1:(.9,.6),1:(.9,.6)},head=(.1 if t<s else 0,0,0)); x=(t-s)/.22; n.scale=(max(.001,back(x)),)*3 if x>0 else (.001,)*3; y=ease(t/T); c.set((0,-10.4+.9*y,3.8),(0,1.2,2.3))
    return up
def stops(T,cue):
    pit(); c=Cam(34); S=[0,cue("One",1)-.2,cue("One",2)-.2]; O=[]
    for j,n in enumerate((6,4,2)):
        e=empty((0,-20,0)); box((4.6,5.6,.14),(0,0,0),"FFFDF2",e,.04); box((4.8,5.8,.12),(0,0,-.06),("7D4F9E","4E8C57","D98A2B")[j],e,.06); text(str(n),2.6,(0,-.7,.1),"27324F",e,rot=(0,0,0),font="Anton-Regular.ttf"); text("LEFT",.6,(0,-1.9,.1),"8D96A8",e,rot=(0,0,0),font="Poppins-SemiBold.ttf"); O.append(e)
    def up(t):
        for j,e in enumerate(O): x=ramp(t,S[j],.22) if j else 1; e.location=(lerp(9*(-1)**j,.12*j,x),.1*j,.3+.35*j); e.rotation_euler=(0,0,lerp(.8,(.05,-.07,.04)[j],x))
        y=ease(t/T); c.set((0,-3.2,lerp(13.4,12.4,y)),(0,-.4,0))
    return up
def one(T,cue):
    S=Street(True,gone=[i for i in range(12) if i!=6],dark=range(12)); [S.lamp(i,False) for i in range(len(S.lamps))]; area((-14,-12,20),3800,8,(.62,.74,1),to=(4,4,2)); c=Cam(38); k=Char(**PJ,at=(3.0,1.2),face=-pi/2+.7)
    def up(t): k.b=-1; k.m="frown"; k.pose(t); y=ease(t/T); c.set((lerp(-3,-9,y),lerp(-6,-13,y),lerp(3.2,8,y)),(4.6,3,2.4))
    return up
def warning(T,cue):
    pit(); c=Cam(34); s=cue("last"); e=empty((0,0,.3)); box((5.4,7.4,.12),(0,0,-.08),"C2503F",e,.06); box((5.1,7.1,.12),(0,0,0),"FFFDF2",e,.03); P=[]
    for i in range(5): q=empty((-2.55,0,.1+.02*(5-i)),e); box((5.1,7.1,.03),(2.55,0,0),"FFFDF2" if i%2 else "F5F0DC",q,0); [box((4.2,.03,.01),(2.55,2.6-j*.6,.02),"A9C9E8",q,0) for j in range(9)]; text(str(12-2*i),2.2,(2.55,-.6,.03),"27324F",q,rot=(0,0,0),font="Anton-Regular.ttf"); P.append(q)
    def up(t):
        for i,q in enumerate(P): x=ramp(t,.15+i*(T-1.0)/5,.45); q.rotation_euler=(0,-pi*.98*x,0)
        y=ease(t/T); c.set((0,-3.6+.6*y,lerp(14.5,11.5,y)),(0,-.4,0),roll=.03)
    return up
def words(T,cue):
    pit(); c=Cam(34); e=empty((0,0,.3)); box((5.4,7.4,.12),(0,0,-.08),"C2503F",e,.06); box((5.1,7.1,.12),(0,0,0),"FFFDF2",e,.03); W=[(text(w,z,(0,y,.09),"D3202B",e,rot=(0,0,r),font="Poppins-ExtraBold.ttf"),cue(q)-.02) for w,z,y,r,q in (("DON'T",1.25,2.0,.04,"Don't"),("TRUST",1.25,.75,-.03,"trust"),("YOUR",1.25,-.5,.03,"your"),("MOM",1.7,-2.05,-.04,"mom"))]
    def up(t):
        for o,q in W: o.hide_render=t<q; k=1+.4*max(0,1-(t-q)/.12); o.scale=(k,)*3
        c.set((0,-3.4,lerp(12.2,10.8,ease(t/T))),(0,-.4,0),roll=.03,shake=.06 if any(0<t-q<.1 for _,q in W) else 0,t=t)
    return up
def doorway(): 
    bedroom(); box((2.8,.2,6.2),(0,4.8,3.1),"FFFFFF",None,.05); box((2.3,.24,5.8),(0,4.78,2.9),"FFE3A1",None,.0,emit=1.6); area((0,3.6,4.5),160,2,(1,.82,.5),to=(0,-3,0)); area((2,-8,4.5),130,2.5,(.7,.8,1),to=(0,-1,1.2))
def behind(T,cue):
    doorway(); c=Cam(32); k=Char(**PJ,at=(0,-1.2)); m=Char(**MOM,at=(0,3.9)); s=cue("creaked")
    def up(t):
        x=ramp(t,s,.3); k.b=-1; k.m="flat" if t<s else "open"; k.look=(.9*x,0); k.pose(t,arms={-1:(1.2,-.2),1:(1.2,-.2)},head=(.1*(1-x),0,.4*x),still=True); m.m="smile"; m.pose(t,still=True); y=ease(t/T); c.set((0,-8.4+.9*y,2.2),(0,-1.0,1.95))
    return up
def asked(T,cue):
    doorway(); c=Cam(30); m=Char(**MOM,at=(0,3.4)); s=cue("honey"); area((0,-4,1.2),150,1.4,(1,.8,.6),to=(0,3.4,2.8)); k=Char(**PJ,at=(0,-1.9),face=pi)
    def up(t):
        m.m="grin" if t>T-.9 else "smile"; m.b=0; m.pose(t,talk=s<t<T-.95,head=(0,.28*ramp(t,s,1.2),0),still=True); k.pose(t,still=True); y=ease(t/T); c.set((0,lerp(-7.5,-4.6,y),2.6),(0,3,lerp(2.7,2.9,y)))
        m.root.rotation_euler[2]=0
    return up
def effects(D):
    st,en,cue,put=D.st,D.en,D.cue,D.put
    put(scratch(.4),.02,.2); put(boom(1,38),0,.45); put(stab(.7),cue("hook","and"),.10); put(rustle(.25),st("same"),.12); put(pop(520),cue("same","wobbly"),.35); put(pop(620),cue("same","wobbly")+.05,.3)
    D.day(st("neighbor"),en("walk")); put(filt(R.normal(0,1,int(2.6*SR)),2500,7000)*.5,st("neighbor"),.05); put(ding(2200,.3),cue("garden","garden")+.1,.05); put(whoosh(.4,200,1400),st("mailbox"),.2)
    put(creak(.35,220),st("walk")+.02,.12); put(click(),st("walk")+.3,.5); x=cue("walk","static")-.35; put(static(en("walk")-x-.05),x,.10)
    a=st("wests"); b=en("wests"); D.night(a,b); put(rumble(b-a),a,.4); put(boom(1.1,38),cue("wests","took"),.7); put(creak(1.1,70),cue("wests","took"),.2)
    D.night(st("ran"),en("board"),.008); s=cue("ran","dropped"); [put(step(),st("ran")+i*.12,.24) for i in range(int((s-st("ran"))/.12))]; [put(tick(1900),s+.42+q,.3/(1+j)) for j,q in enumerate((0,.13,.22))]
    x=cue("hole","fell"); put(filt(R.normal(0,1,int((x-st("hole"))*SR)),500,1800),st("hole"),.05); put(tock(),x+.05,.4); put(tock(),x+.4,.15); put(creak(.6,110),cue("board","pulled"),.3); put(boom(.5,60),cue("board","pulled")+.4,.3)
    [put(puff(.15),st("pile")+.05+i*.05,.12,(-1)**i*.4) for i in range(14)]; put(rustle(.2),st("first"),.2); put(whoosh(.25),cue("first","second")-.25,.25); put(pop(180),cue("first","second"),.4)
    [put(pop(380+14*i),st("over")+.05+i*.06,.13,(i%3-1)*.4) for i in range(18)]; put(boom(1.1,36),cue("tries","Forty"),.6); put(stab(1),cue("tries","Forty"),.08)
    for j in (1,2): put(whoosh(.22),cue("stops","One",j)-.22,.25); put(pop(180),cue("stops","One",j),.35)
    D.night(st("one"),en("one"),.02); put(whoosh(1.2,80,500),st("one")+.1,.5); d=en("warning")-st("warning"); [put(rustle(.3),st("warning")+.15+i*(d-1)/5,.22) for i in range(5)]
    [put(boom(.6,46-3*i),cue("words",w)-.02,.55) for i,w in enumerate(("Don't","trust","your","mom"))]; put(stab(1.1),cue("words","mom"),.13)
    x=cue("behind","creaked"); put(creak(.75,75),x-.05,.45,.4); [put(heart(),x+.5+i*.6,.45) for i in range(6)]; put(rumble(en("asked")-st("asked")),st("asked"),.22); put(stab(1.1),en("asked")-1.0,.12)
# ENDEFFECTS
