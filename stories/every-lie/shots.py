from kit import *
pi = math.pi
KID = dict(kid=True, hair="spiky", hc="5A3420", shirt="FFC52E", pants="3A62C4", shoes="E5484D", scale=.62)
MOM = dict(hair="long", hc="A3472A", shirt="E85D75", pants="394066")
UNCLE = dict(hair="bald", beard="6B4226", shirt="35A86B", pants="4A3B2E", skin="E8A87C")
TEACH = dict(hair="bun", hc="7A7F8C", shirt="7B5BD6", pants="3A3550", glasses=True, dress="5B43A8")
DENT = dict(hair="side", hc="2B2420", shirt="E9F4FA", pants="BFD8E6", skin="C98A5E", glasses=False)
MAY = dict(hair="side", hc="3A3A44", shirt="FFFFFF", pants="2B2F45", skin="F5C6A5", tie="D93A3A", coat="4B2E83")
CROWD = [MOM, DENT, dict(hair="curly", hc="2A1A12", shirt="FF8A3D", pants="35507A", skin="8A5638"), TEACH, dict(hair="cap", hc="E5484D", shirt="3E9BFA", pants="33384A"),
         dict(hair="pony", hc="F0C24B", shirt="49C5B6", pants="5B4A8A", skin="F7CDA8"), dict(hair="short", hc="20160F", shirt="F25F8B", pants="2F3A4D", skin="A66A42"), dict(hair="side", hc="C9702F", shirt="8BC34A", pants="4A4038"),
         dict(hair="bald", beard="B9BCC4", shirt="5477C9", pants="6A5A4A"), dict(hair="long", hc="1E1A22", shirt="FFD84D", pants="7A3F5E", skin="D79A6E")]

def shrink(ch, t, at, to, P=None):
    """Quick cartoon shrink with an overshoot; returns the squash to use."""
    x = (t-at)/.38; ch.grow = 1 if x <= 0 else lerp(1, to, back(x)); 
    if P: P(t-at)
    return .22*math.sin(max(0,min(1,(t-at+.12)/.12))*pi) if t < at else -.18*math.sin(max(0,min(1,x))*pi)
def tophat(ch, c="2A2340"):
    H = ch.H; cyl(.85,.09,(0,.02,H*1.04),c,ch.head); cyl(.55,.85,(0,.02,H*1.04+.45),c,ch.head,r2=.6); cyl(.565,.17,(0,.02,H*1.04+.14),"D93A3A",ch.head)
def sash(ch): box((1.5,.64,.2),(0,0,.55),"F6C945",ch.body,.04,rot=(0,.75,0))
def moneybag(loc, k=1, parent=None):
    e = empty(loc,parent); e.scale=(k,k,k); ball((1,1,1),(0,0,.45),"C9A063",e); cyl(.2,.25,(0,0,.98),"C9A063",e,r2=.32); cyl(.23,.07,(0,0,.9),"8A5A2E",e); text("$",.62,(0,-.51,.45),"2F7A3F",e,font="ArchivoBlack-Regular.ttf"); return e

def lie(T, cue):
    street(); c = Cam(37); at = cue("shorter")
    m = Char(**MOM, at=(-1.05,-2.3), face=.55); b = Char(hair="short", hc="C98A3A", shirt="3E9BFA", pants="5A4636", scale=.95, at=(1.0,-2.5), face=-.35)
    jar = empty((0,.0,-1.15), b.arm[1]); cyl(.33,.6,(0,-.1,0),"BFE6FF",jar,rough=.1); cyl(.35,.12,(0,-.1,.34),"E5484D",jar)
    for i in range(5): ball((.12,.05,.12),(-.25+i*.12,-.045,-.33-(i%2)*.09),"8A5A2E",b.f)
    P = poof((1.0,-2.5,0),size=1.2)
    def up(t):
        q = shrink(b,t,at,.42,P); m.m = "frown" if t < at else "open"; m.b = .8 if t < at else -.8; b.m = "grin" if t < at else "flat"; b.b = -.5
        m.look = (.8,-.2 if t<at else -1); b.look = (-.8,.4 if t<at else 1)
        m.pose(t, arms={-1:(.15,.55),1:(1.2*ramp(t,.2)-.5*ramp(t,at),.15)}, head=(0,0,.15)); b.pose(t, squash=q, talk=False, arms={-1:(1.3,.5) if t<at else (0,.1),1:(-.45,.15)}, head=(0,.1*math.sin(t*3),0))
        k = ease(t/T); c.set((.1+.3*k,-13.2+1.2*k,2.7),(0,-2.2,1.75-.15*k), shake=.05*max(0,1-(t-at)/.25) if t>at else 0, t=t)
    return up

def dentist(T, cue):
    room("BFE9E4","EAF2F2",stripe="8FD3C8"); window(-3.2,4.6,5.8); c = Cam(37); at = cue("bit")
    box((1.7,3,.4),(-.9,0,1.2),"4FA9C9",None,.15); box((1.7,.4,2.3),(-.9,1.4,2.2),"4FA9C9",None,.15,rot=(-.25,0,0)); cyl(.3,1.1,(-.9,.3,.55),"9AA4AD")
    k = Char(**KID, at=(-.9,.6)); d = Char(**DENT, at=(1.05,-.2), face=-.45); box((.72,.06,.34),(0,-.02,-.27),"BFEAF7",d.f,.06)
    dr = empty((0,-.1,-1.1),d.arm[-1]); dr.rotation_euler=(-1.2,0,0); cyl(.17,.9,(0,0,-.1),"D6DBE0",dr,metal=.6,rough=.25); cyl(.1,.8,(0,0,-.85),"8D969F",dr,r2=.09,metal=1,rough=.2); bit = cyl(.0,.5,(0,0,-1.4),"B9C2CA",dr,r2=.12,metal=1,rough=.2,seg=6)
    lamp = empty((-.9,-.6,5.6)); cyl(.7,.3,(0,0,0),"FFFFFF",lamp,r2=.4); cyl(.55,.05,(0,0,-.16),"FFF6D0",lamp,emit=3); cyl(.05,3,(0,0,1.6),"9AA4AD",lamp)
    P = poof((1.05,-.2,0),size=1.2)
    def up(t):
        q = shrink(d,t,at,.36,P); k.m = "open"; k.b = -1; k.look=(.9,.2 if t<at else -.9); d.b=-.4; d.look=(-.6,0)
        k.pose(t, z=1.15/.62, legs={-1:-1.35,1:-1.35}, arms={-1:(.6,.35),1:(.6,.35)}, head=(-.1,0,.25)); d.pose(t, squash=q, arms={-1:(1.5+.08*math.sin(t*40),.0),1:(.1,.5)})
        x = ease(t/T); c.set((.25-.2*x,-10.6+.7*x,3.6),(.15,0,2.35))
    return up

def teacher(T, cue):
    room("FBE7C2","B98352"); c = Cam(37); at = cue("easy")
    box((6.4,.12,3.5),(0,5.75,4.4),"8A5A3A",None,.05); box((6,.14,3.1),(0,5.7,4.4),"2F6B4F",None,.02); text("TEST TODAY",.78,(0,5.6,4.9),"FFFFFF",font="Anton-Regular.ttf"); text("1,000 questions",.42,(0,5.6,4.1),"FFF3A8",font="Poppins-SemiBold.ttf")
    box((3.4,1.3,.18),(0,-.4,1.75),"C98F5B",None,.05); box((3.2,.1,1.6),(0,-.9,.85),"A8713F",None,.03)
    for i in range(14): box((1.0,.8,.09),(1.0+.04*math.sin(i*2),-.4,1.9+i*.095),"FFFFFF" if i%2 else "F1F1EA",None,.01,rot=(0,0,.08*math.sin(i*1.7)))
    cyl(.02,.0001,(0,0,-5),"FFFFFF"); ball((.36,.36,.36),(-1.2,-.5,2.0),"E5484D",rough=.25); cyl(.02,.14,(-1.2,-.5,2.22),"5A3A22")
    e = Char(**TEACH, at=(-.35,.7)); s1 = Char(kid=True,hair="curly",hc="2A1A12",shirt="49C5B6",skin="8A5638",scale=.7,at=(-1.2,-4.2),face=pi); s2 = Char(kid=True,hair="pony",hc="F0C24B",shirt="F25F8B",scale=.7,at=(1.1,-4.2),face=pi)
    P = poof((-.35,.9,1),size=1.1)
    def up(t):
        q = shrink(e,t,at,.7,P); e.m = "grin" if t<at else "flat"; e.b=-.3
        e.pose(t,squash=q,arms={-1:(1.9,.5),1:(.6,.3)}); s1.pose(t,head=(.0,.08*math.sin(t*2),0)); s2.pose(t,arms={1:(0,.05)})
        x = ease(t/T); c.set((0,-13+.8*x,3.7),(0,0,2.55))
    return up

def uncle(T, cue):
    street(); c = Cam(37); at = cue("shark")+.28
    u = Char(**UNCLE, scale=1.12, at=(0,-2.6)); k = Char(**KID, at=(-1.75,-3.3), face=.7); k2 = Char(**MOM, scale=.95, at=(1.95,-1.6), face=-.5)
    sh = empty((0,-1.2,5.6)); 
    P = poof((0,-2.6,0),size=1.5,n=18)
    def up(t):
        q = shrink(u,t,at,.13,P); w = cue("wrestled"); x = ramp(t,w-.1,.3)
        u.m = "grin"; u.b=.4; u.look=(0,0); k.look=(.8,.6 if t<at else -.9); k.m = "flat" if t<at else "open"; k.b=-.2; k2.m="flat"; k2.look=(-.8,.2 if t<at else -1)
        f = .25*math.sin(t*14)*x; u.pose(t, squash=q, arms={-1:(.2+.4*x,.5+1.5*x+f*.3),1:(.2+.4*x,.5+1.5*x-f*.3)}, body=(0,.08*math.sin(t*7)*x,0)); k.pose(t); k2.pose(t,arms={-1:(1.1,-.3),1:(1.1,-.3)})
        y = ease(t/T); z = ramp(t,at,.35); c.set((0,-13.4+1.5*z,2.6-.4*z),(0,-2.5,2.0-.75*z), shake=.08*max(0,1-(t-at)/.3) if t>at else 0, t=t)
    return up

def shoebox(T, cue):
    room("F7D7B0","A8713F"); window(1.9,4.6,5.8); c = Cam(33)
    box((9,4,.4),(0,0,1),"C98F5B",None,.08)
    e = empty((0,-.3,1.2)); 
    box((3.3,2.1,.08),(0,0,.04),"D96B4A",e,.01); box((3.3,.08,1.1),(0,1.05,.55),"E5805C",e,.01); box((.08,2.1,1.1),(-1.65,0,.55),"D96B4A",e,.01); box((.08,2.1,1.1),(1.65,0,.55),"D96B4A",e,.01); box((3.3,.08,.5),(0,-1.05,.25),"E5805C",e,.01); text("SIZE 9",.3,(0,-1.11,.25),"FFFFFF",e,font="ArchivoBlack-Regular.ttf")
    box((1.2,.75,.2),(-.85,.35,.2),"FFFFFF",e,.06); box((.85,.78,.14),(-.68,.35,.33),"4FA9F5",e,.06); box((.3,.5,.16),(-1.28,.35,.37),"FFF3C4",e,.06)
    cyl(.05,.7,(1.2,.6,.4),"F6C945",e); cyl(.26,.3,(1.2,.6,.85),"FFF1B8",e,r2=.14,emit=1.5); box((.6,.03,.45),(.3,1.0,.72),"FFFFFF",e,.01); text("home",.17,(.3,.97,.72),"E5484D",e,font="Poppins-ExtraBold.ttf")
    u = Char(**UNCLE, scale=.26, at=(.35,-.45)); k = Char(**KID, at=(0,2.9)); k.base=1.0
    def up(t):
        u.m = "smile"; u.b=-.3; u.pose(t, z=1.3/.26, arms={-1:(0,2.5+.35*math.sin(t*13)),1:(0,.1)}); k.look=(0,-1); k.m="flat"; k.b=-.4; k.pose(t,z=.1,head=(.32,0,.08*math.sin(t)))
        x = ease(t/T); c.set((.2-.3*x,-8.4+1.3*x,3.9),(0,.3,2.25-.05*x))
    return up

def me(T, cue):
    street(); c = Cam(37); s = cue("shortest")-.25
    A = [Char(**CROWD[i], at=(x,y), face=f) for i,x,y,f in ((2,-1.9,-1.9,.1),(8,1.95,-1.9,-.1),(5,-.65,-1.3,0),(6,.75,-1.3,0))]; k = Char(**KID, at=(0,-3.3)); k.base=.55
    def up(t):
        for a in A: a.look=(0,.2 if t<s else -.9); a.m="smile" if t<s else "flat"; a.pose(t,head=(.12*ramp(t,s),0,0))
        k.m="smile"; k.b=-.4; k.pose(t,arms={-1:(0,2.4+.35*math.sin(t*12)) if t>s+.2 else (0,.05)})
        x = ramp(t,s,.55); c.set((0,lerp(-10.8,-9.2,x),lerp(3.4,1.5,x)),(0,-1.6,lerp(3.1,1.15,x)))
    return up

def lunch(T, cue):
    room("F9C9A8","D9D4CB",w=20,d=16,stripe="F28C6A"); window(-3,5,7.8); window(3,5,7.8); c = Cam(37); s = cue("nobody")-.2
    def table(x,y,w=3.4): box((w,1.5,.16),(x,y,1.3),"5FB7E5",None,.05); box((.2,.9,1.25),(x-w*.36,y,.62),"8D969F",None,.02); box((.2,.9,1.25),(x+w*.36,y,.62),"8D969F",None,.02)
    table(0,-2.2); table(0,4.2,7)
    A = []
    for i,x in enumerate((-2.7,-1.35,0,1.35,2.7)):
        a = Char(kid=True, scale=.8, at=(x,5.6), **{**{k:v for k,v in CROWD[[2,5,6,7,9][i]].items()}}); A.append(a)
    k = Char(**KID, at=(0,-1.0)); box((.9,.6,.07),(0,-2.35,1.42),"FFB03B",None,.04); box((.32,.32,.16),(-.2,-2.35,1.52),"F4E3B8",None,.04); box((.36,.36,.05),(-.2,-2.35,1.61),"E5484D",None,.02); cyl(.1,.32,(.25,-2.35,1.6),"FFFFFF")
    def up(t):
        for i,a in enumerate(A): a.look=(0,-.3); a.m="frown"; a.b=.5; a.pose(t, z=.55, head=(0,0,.35*math.sin(t*2+i) if t<s else (-1)**i*.55), arms={(-1)**i:(1.2,0)}, talk=(t<s and i%2==0))
        k.m="frown"; k.b=-1; k.look=(0,-.6 if t>s+.7 else .2); k.pose(t,z=.62,head=(.1+.12*ramp(t,s+.6),0,0),arms={-1:(1.0,0),1:(1.0,0)})
        x = ramp(t,s-.1,.7); c.set((0,lerp(-6.2,-11.4,x),lerp(3.0,3.9,x)),(0,lerp(3,0,x),lerp(3.0,2.75,x)))
    return up

def secret(T, cue):
    street(); c = Cam(30); s = cue("never")-.1
    k = Char(**KID, at=(0,-2.6))
    def up(t):
        k.m = "flat"; k.b=.35*ramp(t,s); k.look=(math.sin(t*3)*.9 if t<s-.3 else 0,0); k.pose(t,head=(.0,0,.3*math.sin(t*3) if t<s-.3 else 0),arms={-1:(1.9*ramp(t,.1)*(1-ramp(t,s)),-.25)},talk=False)
        x = ramp(t,s-.1,.45); c.set((0,lerp(-8.2,-6.0,x)-.0*t+.12*(t/T),1.75),(0,-2.6,lerp(1.25,1.45,x)))
    return up

MS = .42
def tallmayor(at, face=0):
    m = Char(**MAY, at=at, face=face, scale=MS); tophat(m); sash(m); return m
def taper(o, h, k):
    """Widen a panel towards its hem."""
    for v in o.data.vertices: f = lerp(1, k, .5-v.co.z/h); v.co.x *= f; v.co.y *= f
    return o
def longcoat(m, hw):
    """A coat hanging hw world units from the tiny mayor's waist to the ground."""
    h = hw/MS; K = 1.9; L = empty((0,0,.25), m.body); parts = []
    for q in (-1,1):
        hz = empty((q*.7,-.36,0), L); b = box((.7,.12,h),(0,0,0),"5A36A0",None,.04)
        for v in b.data.vertices: f = lerp(1, K, .5-v.co.z/h); v.co.x = (v.co.x-q*.35)*f + (f-1)*q*.7*1.0; v.co.y += -(f-1)*.36
        b.parent = hz; b.location = (0,0,-h/2)
        parts.append((q,hz))
        for i in range(int(hw/.8)):
            z = -(.35+i*.8)/MS; f = lerp(1,K,-z/h); ball((.3,.12,.3),(-q*.7+q*.3*f,-.12-(f-1)*.36,z),"F6C945",hz,12)
    taper(box((1.4,.12,h),(0,.36,-h/2),"40276F",L,.04),h,K)
    for q in (-1,1): 
        b=box((.12,.74,h),(0,0,-h/2),"4B2E83",L,.04)
        for v in b.data.vertices: f=lerp(1,K,.5-v.co.z/h); v.co.x+=q*.7*f; v.co.y*=f
    return parts
def nolegs(m):
    for q in (-1,1): m.leg[q].scale=(.01,.01,.01)

def mayor(T, cue):
    hall(False); c = Cam(40); m = tallmayor((0,-2.6)); longcoat(m,5.7); nolegs(m)
    k = Char(**KID, at=(-1.7,-4.0), face=.5); a = Char(**CROWD[4], at=(1.9,-3.4), face=-.5)
    s = cue("mayor")-.35
    def up(t):
        m.m="grin"; m.b=-.4; m.look=(0,-.5); m.pose(t,z=5.2/MS,arms={-1:(0,2.3+.3*math.sin(t*9)) if t>s+.2 else (0,.08)},head=(.12,0,0)); k.look=(.4,1); k.m="open"; k.b=-.6; k.pose(t,head=(-.35,0,0)); a.look=(-.3,1); a.m="open"; a.b=-.6; a.pose(t,head=(-.35,0,0))
        x = ramp(t,s-.5,1.0); c.set((lerp(1.2,.3,x),lerp(-9,-14.2,x),lerp(1.4,1.6,x)),(0,-2.6,lerp(1.3,4.1,x)))
    return up

def believe(T, cue):
    hall(False); c = Cam(37); A=[]
    for i,(x,y) in enumerate(((-1.35,-3.6),(0,-3.9),(1.35,-3.6),(-2.2,-1.8),(-.75,-1.8),(.75,-1.8),(2.2,-1.8))): A.append(Char(**CROWD[i], scale=.9, at=(x,y)))
    def up(t):
        for i,a in enumerate(A):
            j = abs(math.sin(t*8+i*1.3)); a.m="grin"; a.b=-.6; a.look=(0,1); a.pose(t,z=j*.35,arms={-1:(0,2.75+.25*math.sin(t*14+i)),1:(0,2.75-.25*math.sin(t*14+i))},head=(-.2,0,.1*math.sin(t*6+i)))
        x=ease(t/T); c.set((-.4+.8*x,-14.3,4.6),(0,-2.6,2.35))
    return up

def vault(T, cue):
    room("8E97A8","5F6878",w=12); c = Cam(37); g = cue("gone")
    box((5.4,.5,5.4),(0,2.6,2.9),"B8C1CC",None,.15,metal=.5,rough=.35); cyl(2.15,.3,(0,2.35,2.9),"8D969F",rot=(pi/2,0,0),metal=.7,rough=.3); cyl(1.9,.32,(0,2.32,2.9),"20242E",rot=(pi/2,0,0))
    d = empty((-2.0,2.0,2.9)); d.rotation_euler=(0,0,-1.75); cyl(2.0,.4,(2.0,-.1,0),"C6CED6",d,rot=(pi/2,0,0),metal=.7,rough=.3); 
    for i in range(3): box((1.7,.14,.16),(2.0,-.36,0),"F6C945",d,.05,rot=(0,i*pi/3,0),metal=.6,rough=.3)
    text("TOWN MONEY",.6,(0,2.0,5.3),"3A3F52",font="Anton-Regular.ttf")
    coin = cyl(.32,.08,(0,-1.4,.3),"F6C945",metal=.7,rough=.25,rot=(pi/2,0,0)); a=Char(**CROWD[8],at=(1.35,-.9),face=2.5); b=Char(**MOM,at=(-1.4,-.8),face=-2.4+0)
    w=[box((.32,.02,.26),(0,0,0),"E8D9B8",None,.01) for _ in (0,1)]
    def up(t):
        x=max(0,t-.2); coin.rotation_euler=(pi/2,0,0); coin.location=(-2+min(x*1.5,2.2),-2.0,.33); coin.rotation_euler=(pi/2,x*5 if x*1.5<2.2 else 7.3,0)
        a.b=b.b=-1; a.m=b.m="open"; f=ramp(t,g-.2,.25); a.pose(t,face=lerp(2.7,.45,f),arms={-1:(2.2*f,-.15*f),1:(2.2*f,-.15*f)}); b.pose(t,face=lerp(-2.7,-.45,f),arms={-1:(2.2*f,-.15*f),1:(2.2*f,-.15*f)})
        p=(.5*math.sin(t*2.2),1.2-t*.5,3.0+.5*math.sin(t*3.1)); fl=.9*math.sin(t*30)
        for q,o in zip((-1,1),w): o.location=(p[0]+q*.15*math.cos(fl),p[1],p[2]+.15*math.sin(abs(fl))); o.rotation_euler=(0,-q*fl,0)
        y=ease(t/T); c.set((0,-12.4+1.2*y,3.6),(0,1,2.9))
    return up

def point(T, cue):
    hall(True); c = Cam(37); m = tallmayor((0,.2)); longcoat(m,4.7); nolegs(m); s=cue("pointed")-.12
    box((1.6,.9,1.9),(1.75,-.9,1.9),"7A4B32",None,.05); box((1.8,1.1,.15),(1.75,-.9,2.9),"5E3826",None,.04)
    B=[Char(**CROWD[i],at=(x,-6),face=pi) for i,x in ((2,-1.55),(4,1.5))]
    def up(t):
        x=back((t-s)/.22) if t>s else 0; m.m="frown" if t<s else "open"; m.b=.9; m.look=(0,-.8); m.pose(t,z=5.2/MS,arms={-1:(1.25*x,-.0),1:(0,.1)},head=(.2,0,0),body=(.12*x,0,0))
        for b in B: b.pose(t)
        z=ramp(t,s,.18); c.set((-.4,lerp(-15.5,-9.2,z),lerp(3.6,4.6,z)),(-.1,0,lerp(4.3,5.9,z)),shake=.07*max(0,1-(t-s)/.25) if t>s else 0,t=t)
    return up

def tookit(T, cue):
    hall(False); c=Cam(30); m=tallmayor((0,0)); longcoat(m,4.4); nolegs(m)
    def up(t):
        m.b=1; m.m="frown"; m.look=(0,-.2); m.pose(t,z=4/MS,arms={-1:(1.45+.06*math.sin(t*22),.05),1:(0,.1)},talk=t<T-.25,head=(.05,.05*math.sin(t*16),0),body=(.1,0,0))
        x=ease(t/T); c.set((.3,-4.6+.45*x,5.0),(0,0,5.2),roll=.07)
    return up

def turn(T, cue):
    hall(True); c=Cam(37); s=cue("turned")-.1; A=[]
    for i,(x,y) in enumerate(((-1.3,-5.2),(0,-5.5),(1.3,-5.2),(-2.1,-3.6),(-.7,-3.5),(.7,-3.5),(2.1,-3.6))): A.append(Char(**CROWD[i+2 if i+2<10 else 0],scale=.9,at=(x,y),face=pi))
    def up(t):
        for i,a in enumerate(A):
            x=back((t-s-.035*i)/.28) if t>s+.035*i else 0; a.m="frown"; a.b=.9; a.pose(t,face=pi*(1-x)*(1 if i%2 else -1),arms={-1:(.1,.5*x),1:(.1,.5*x)},z=.18*math.sin(max(0,min(1,(t-s-.035*i)/.28))*pi))
        y=ramp(t,s+.1,.4); c.set((0,lerp(-15.2,-13.6,y),3.6),(0,-4,2.3))
    return up

def didnt(T, cue):
    hall(True); c=Cam(34); k=Char(**KID,at=(0,-7)); A=[Char(**CROWD[i],at=(x,y),face=f) for i,x,y,f in ((8,-1.7,-5.6,.4),(4,1.7,-5.6,-.4),(2,-.6,-4.6,.1),(6,.75,-4.6,-.1))]; s=cue("didn't")
    def up(t):
        for a in A: a.m="frown"; a.b=.9; a.look=(0,-.8); a.pose(t,head=(.2,0,0),arms={-1:(1,-.35),1:(1,-.35)})
        k.b=-1; k.m="flat"; k.look=(0,.2); k.pose(t,talk=s-.1<t<T-.3,arms={-1:(.5,.75),1:(.5,.75)})
        x=ease(t/T); c.set((0,-13.4+.8*x,1.7),(0,-6.6,1.55))
    return up

def wait(T, cue):
    hall(True); c=Cam(34); k=Char(**KID,at=(0,-6)); A=[]
    for i,(x,y,f) in enumerate(((-1.75,-6.6,1.2),(1.75,-6.6,-1.2),(-1.45,-5.0,.7),(1.45,-5.0,-.7),(0,-4.3,0))): A.append(Char(**CROWD[[5,7,9,8,6][i]],at=(x,y),face=f))
    def up(t):
        x=ease(t/T)
        for i,a in enumerate(A): a.m="flat"; a.b=-.2 if i%2 else .6; a.look=(0,-1); a.pose(t,body=(.16+.2*x,0,0),head=(.25,0,0),arms={-1:(-.4,.1),1:(-.4,.1)})
        k.b=-1; k.m="flat"; k.look=(math.copysign(1,math.sin(t*3.6))*.9,.3); k.pose(t)
        c.set((0,-12.8+1.9*x,3.7-1.0*x),(0,-5.8,1.75-.15*x))
    return up

def same(T, cue):
    hall(True); c=Cam(34); k=Char(**KID,at=(0,-6)); s=cue("exactly")
    r=empty((1.05,-6,0)); box((.42,.1,3.2),(0,0,1.6),"FFD84D",r,.02)
    for i in range(13): box((.22 if i%2 else .32,.12,.035),(-.05 if not i%2 else -.1,-.01,.2+i*.24),"3A3F52",r,.0)
    a=Char(**CROWD[3],at=(1.95,-5.6),face=-.7); b=Char(**CROWD[4],at=(-1.6,-5.2),face=.5); bar=box((1.7,.5,.07),(.35,-6,2.0),"E5484D",None,.02)
    def up(t):
        a.b=b.b=-1; a.m="open" if t>s else "flat"; b.m="open" if t>s else "flat"; a.look=(-.9,-.6); b.look=(.8,-.8); a.pose(t,arms={-1:(1.35,-.2)},head=(.15,0,0)); b.pose(t,head=(.2,0,0),arms={-1:(2.2*ramp(t,s,.2),-.2),1:(2.2*ramp(t,s,.2),-.2)})
        k.m="flat" if t<s else "smile"; k.b=-.3; k.look=(0,0); k.pose(t); h=2.07; bar.location=(.35,-6,h+1.2*(1-ramp(t,.1,.5))+.05*math.sin(max(0,t-.6)*18)*math.exp(-max(0,t-.6)*7))
        x=ease(t/T); c.set((.15,-12.4+.7*x,2.2),(.15,-6,1.75))
    return up

stiltman = tallmayor

def wind(T, cue):
    hall(False); c=Cam(40); m=tallmayor((0,-1)); P=longcoat(m,5.45); s=cue("coat")-.1
    r=random.Random(4); L=[(box((.34,.05,.24),(0,0,0),("FF8A3D","FFD23F","6CC24A")[i%3],None,.02),r.uniform(-9,3),r.uniform(-4,2),r.uniform(.6,8),r.uniform(5,9),r.uniform(0,6)) for i in range(34)]
    S=[]
    for q in (-1,1): S.append(cyl(.1,4.97,(q*.2,-1,2.48),"E0A366")); [cyl(.12,.12,(q*.2,-1,h),"E5484D") for h in (1,2.2,3.4)]
    def up(t):
        w=ramp(t,.15,.6); o=back((t-s)/.35) if t>s else .06*w*abs(math.sin(t*9)); m.b=-1 if t>s else .5; m.m="open" if t>s else "frown"; m.look=(0,-.9 if t>s else 0)
        for q,h in P: h.rotation_euler=(0,0,q*(1.7*o+.12*math.sin(t*17+q)*w))
        m.pose(t,z=4.97/MS,arms={-1:(1.2*ramp(t,s,.2),-.2) if t>s else (2.3*w,-.25),1:(1.2*ramp(t,s,.2),-.2)},body=(0,.06*w*math.sin(t*8),0))
        for o_,x,y,z,v,p in L: 
            X=x+v*max(0,t-.1); o_.location=(X-10 if X>9 else X,y-2,z+.5*math.sin(t*4+p)); o_.rotation_euler=(t*7+p,t*5,p)
        y=ramp(t,s,.3); c.set((.3,lerp(-13,-14.6,y),lerp(5,3.2,y)),(0,-1,lerp(5.0,3.7,y)))
    return up

def stilts(T, cue):
    hall(False); c=Cam(37); m=stiltman((0,-1)); r=empty((0,-1,0))
    for q in (-1,1): cyl(.12,5.2,(q*.42,0,2.6),"C98F5B",r); box((.7,.62,.14),(q*.36,-.05,4.9),"8A5A3A",r,.04); [cyl(.14,.12,(q*.42,0,h),"E5484D",r) for h in (1,2.2,3.4)]
    A=[Char(**CROWD[i],at=(x,-3.6),face=f,scale=.9) for i,x,f in ((2,-1.9,2.6),(9,1.9,-2.6))]; s=cue("stilts")-.1
    def up(t):
        w=.05*math.sin(t*6); r.rotation_euler=(0,w,0); m.b=-1; m.m="flat"; m.look=(math.sin(t*8),-.4); m.pose(t,x=5*math.sin(w),z=4.97/MS,arms={-1:(0,1.3+.5*math.sin(t*13)),1:(0,1.3-.5*math.sin(t*13))},body=(0,-w*2,0))
        for a in A: a.pose(t,head=(-.3,0,0))
        x=ease(t/(T*.85)); c.set((lerp(1.2,.4,x),-12.8,lerp(1.2,3.6,x)),(0,-1,lerp(1.0,4.9,x)))
    return up

def chickenbird(at, face=0):
    e=empty((*at,0)); e.rotation_euler[2]=face; box((.75,1.0,.75),(0,0,.75),"FFFFFF",e,.2); h=empty((0,-.42,1.05),e); box((.42,.42,.62),(0,0,.25),"FFFFFF",h,.14); cyl(.12,.26,(0,-.3,.28),"FF9F2E",h,r2=.01,rot=(pi/2,0,0),seg=12); box((.1,.3,.2),(0,0,.62),"E5484D",h,.05); box((.12,.08,.18),(0,-.24,.1),"E5484D",h,.04)
    for q in (-1,1): ball((.05,.09,.1),(q*.21,-.12,.33),"17181F",h); cyl(.04,.45,(q*.2,0,.22),"FF9F2E",e); box((.24,.32,.05),(q*.2,-.08,.03),"FF9F2E",e,.02); box((.1,.6,.42),(q*.4,.05,.8),"EFEFEF",e,.05)
    box((.3,.3,.55),(0,.55,1.05),"FFFFFF",e,.1,rot=(-.5,0,0)); return e,h

def chicken(T, cue):
    hall(False); c=Cam(33); s=cue("money")-.9
    bags=[moneybag(l,k) for l,k in (((-.85,-5.5,.1),.95),((.8,-5.4,.1),1.0),((-.1,-5.2,.1),1.15),((0,-6.1,.1),.75))]
    m=stiltman((-.2,-5.3)); e,h=chickenbird((.82,-5.5),-.5); e.location[2]=1.1; e.scale=(.85,)*3; k=Char(**KID,at=(-1.35,-4.0),face=.5)
    def up(t):
        j=max(0,1-(t)/.3); m.b=-.9; m.m="flat" if t<s else "grin"; m.look=(.9 if t<s else 0,-.1); m.pose(t,z=(1.0+j*2)/MS,legs={-1:-1.3,1:-1.3},arms={-1:(.3,.5),1:(.3,.5)},head=(0,0,.35 if t<s else 0))
        h.rotation_euler=(.35*max(0,math.sin(t*7)),0,-.7 if t<s else .2); k.m="open"; k.b=.5; k.look=(.8,-.1); k.pose(t,arms={1:(1.4,.1)})
        x=ramp(t,s,.6); c.set((.3,lerp(-11.6,-13.6,x),lerp(2.6,2.5,x)),(lerp(.3,0,x),-5.6,lerp(1.95,1.45,x)))
    return up

def run(T, cue):
    street(); c=Cam(34); s=cue("hour")-.5
    m=stiltman((0,-6.4)); b=moneybag((0,0,0),.62)
    sn=empty((0,-5.9,.03)); box((.95,.36,.2),(0,0,.1),"E9C46A",sn,.09); cyl(.36,.3,(.12,0,.42),"B5523F",sn,rot=(pi/2,0,0)); cyl(.2,.33,(.12,0,.42),"8A3B2A",sn,rot=(pi/2,0,0)); 
    for q in (-1,1): cyl(.025,.3,(-.4,q*.08,.32),"E9C46A",sn); ball((.1,.1,.1),(-.4,q*.08,.5),"17181F",sn,12)
    k=Char(**KID,at=(-.9,-3.0)); a=Char(**MOM,at=(.9,-2.9)); a2=Char(**CROWD[4],at=(2.4,-2.6))
    def up(t):
        x=.75-.17*t; m.b=-.6; m.m="open"; m.look=(-.8,0); m.pose(t,x=x,face=-.85,walk=3.2,z=.05/MS,body=(.2,0,0),arms={-1:(1.2,.2),1:(1.2,.2)})
        b.location=(x+.72,-6.3,.45+.05*abs(math.sin(t*20))); sn.location=(2.9-.72*t,-8.3,.05); sn.scale=(1+.06*math.sin(t*5),1,1)
        for q in (k,a,a2): q.m="flat" if t<s else "grin"; q.look=(.4,-.8); q.pose(t,head=(.15,0,0)); 
        y=ease(t/T); c.set((.1-.3*y,-14.6+.8*y,2.5),(-.0-.2*y,-5.5,1.35))
    return up

def hero(T, cue):
    hall(True); c=Cam(37); A=[]
    for i,(x,y) in enumerate(((-1.5,-5.6),(1.5,-5.6),(-2.1,-3.8),(2.1,-3.8),(0,-3.2))): A.append(Char(**CROWD[[5,6,9,7,4][i]],scale=.9,at=(x,y)))
    u=Char(**CROWD[2],at=(0,-4.9)); k=Char(**KID,at=(0,-4.75)); r=random.Random(2)
    C=[(box((.16,.02,.24),(0,0,0),("E5484D","FFD23F","4FA9F5","6CC24A","F25F8B")[i%5],None,0),r.uniform(-3.4,3.4),r.uniform(-8,-2),r.uniform(3,10),r.uniform(1.4,2.6),r.uniform(0,6)) for i in range(70)]
    def up(t):
        j=.12*abs(math.sin(t*8)); u.m="grin"; u.b=-.5; u.pose(t,z=j,arms={-1:(.9,.15),1:(.9,.15)}); k.m="grin"; k.b=-.5; k.pose(t,z=(3.0+j)/.62,legs={-1:-1.4,1:-1.4},arms={-1:(0,2.6+.2*math.sin(t*12)),1:(0,2.6-.2*math.sin(t*12))})
        for i,a in enumerate(A): a.m="grin"; a.b=-.5; a.look=(0,.8); a.pose(t,z=.3*abs(math.sin(t*8+i)),arms={-1:(0,2.75+.2*math.sin(t*13+i)),1:(0,2.75-.2*math.sin(t*13+i))})
        for o,x,y,z,v,p in C: o.location=(x+.3*math.sin(t*3+p),y,(z-v*t)%8+.1); o.rotation_euler=(t*6+p,t*4,p)
        x=ease(t/T); c.set((-.5+x,-15.4,3.8),(0,-4,3.2))
    return up

def why(T, cue):
    street(); c=Cam(34); s=cue("why")-.1
    d=Char(**DENT,at=(1.0,-2.5),face=-.75); k=Char(**KID,at=(-.95,-2.9),face=.55)
    def up(t):
        x=ramp(t,.1,.6); d.m="flat"; d.b=-.3; d.look=(-.7,-.8); d.pose(t,body=(.32*x,0,0),head=(.12,0,0),arms={-1:(1.25*ramp(t,s,.25),.0),1:(-.3,.1)},talk=t>s and t<T-.2); k.look=(.9,.8); k.m="smile"; k.pose(t,head=(-.18,0,0))
        y=ease(t/T); c.set((0,-12.2+.6*y,2.2),(0,-2.6,1.85))
    return up

def six(T, cue):
    street(); c=Cam(28); k=Char(**KID,at=(0,-2.6)); s=cue("I'm")
    def up(t):
        on = s-.05<t<cue("six")+.35; k.m="flat"; k.b=0; k.look=(0,0); k.pose(t,talk=on,still=True,arms={-1:(0,.05),1:(0,.05)},head=(0,.0,0))
        z=1 if t>s-.08 else 0; c.set((0,-7.6 if not z else -6.5,1.6),(0,-2.6,1.32 if z else 1.25))
    return up
