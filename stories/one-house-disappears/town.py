"""Maple Street: twelve houses, day and night, and the hand."""
from kit import *
pi=math.pi
KID=dict(kid=True,hair="spiky",hc="5A3420",shirt="FFC52E",pants="3A62C4",shoes="E5484D",scale=.62)
PJ=dict(KID,shirt="6FA8F5",pants="6FA8F5",shoes="F2B78A")
MIA=dict(kid=True,hair="pony",hc="D9532C",shirt="2FC4B2",pants="6B4FB3",shoes="FFFFFF",skin="F7CDA8",scale=.62)
MOM=dict(hair="long",hc="5A3420",shirt="E85D75",pants="394066")
MAN=dict(hair="bald",beard="B9BCC4",shirt="5477C9",pants="6A5A4A"); LADY=dict(hair="bun",hc="7A7F8C",shirt="7B5BD6",pants="3A3550",glasses=True,dress="5B43A8")
GUY=dict(hair="cap",hc="E5484D",shirt="3E9BFA",pants="33384A"); GAL=dict(hair="curly",hc="2A1A12",shirt="FF8A3D",pants="35507A",skin="8A5638")
KIDS=[dict(kid=True,hair="curly",hc="2A1A12",shirt="49C5B6",skin="8A5638",scale=.62),dict(kid=True,hair="long",hc="F0C24B",shirt="F25F8B",scale=.62),dict(kid=True,hair="short",hc="20160F",shirt="8BC34A",skin="A66A42",scale=.62),dict(kid=True,hair="cap",hc="8A4FD0",shirt="FF8A3D",scale=.62)]
PAL=[("FFB26B","C2503F"),("8FD3C8","3E6C8F"),("F7A6B8","7D4F9E"),("FFE08A","4E8C57"),("A9C4FF","B5523F"),("C9E29B","8A5A3A"),("FFC9A3","4A6FA5"),("D9B8F5","5B4A8A"),("9FE0F0","C2503F"),("FFD6DE","3E8C7F"),("F5EFD9","B5523F"),("B8D8B0","6B4F9E")]
NAMES=["LEE","MIA","OAK","REED","COLE","HART","MAX","PARKER","PINE","DIAZ","WEST","BELL"]
WARM="FFCB6B"
class House:
    def __init__(s,i,x,y,face,night):
        s.i=i; s.pos=(x,y); c,r=PAL[i]; s.e=house(x,y,c,r,face,w=5.2); s.win=[]; s.night=night
        s.pad=box((5.6,4.8,.1),(x,y,.0),"7A5A3C",None,.04); s.pad.rotation_euler[2]=face
        f=empty((x,y,0)); f.rotation_euler[2]=face; box((.12,.12,1.1),(3.1,-3.0,.55),"8A5A3A",f,.02); box((.5,.8,.45),(3.1,-3.05,1.25),"D9DEE5",f,.12); s.f=f
        text(str(i+1),.7,(0,-2.36,3.35),"3A3F52",s.e,font="Anton-Regular.ttf")
        for o in s.e.children:
            m=o.data.materials[0] if getattr(o.data,"materials",None) else None
            if m and m==M.get(("9AD8FF",.1,0,0,0)): s.win.append(o)
        s.lights(night)
        s.gone=False
    def lights(s,on):
        for w in s.win: w.data.materials[0]=mat(WARM,emit=2.2) if on else mat("9AD8FF" if not s.night else "26365C",.1)
    def hide(s,g=True): s.e.location[2]=-200 if g else 0; s.gone=g
class Street:
    """Two facing rows along +Y. Index 0-5 on the left, 6-11 on the right."""
    def __init__(s,night=False,gone=(),dark=(),rows=6,sky=True):
        s.night=night
        if night: world("0B1530","22355F",.55); s.moon=sun(1.5,(.9,.1,-.5),.05,(.62,.74,1)); 
        else: world(); s.moon=sun(rot=(.85,.15,.6))
        s.ground=box((160,160,1) if sky else (30,54,1),(0,20 if sky else 21,-.5),"79C75C" if not night else "5FAE58",None,0); box((5.2,90 if sky else 53.8,.06),(0,26 if sky else 21,0),"5A6070",None,.01)
        for q in (-1,1): box((1.0,90 if sky else 53.8,.14),(q*3.1,26 if sky else 21,.02),"D5D2CA",None,.03)
        for j in range(-3,18): box((.2,1.5,.02),(0,j*3.6-2,.04) if sky or -1.4<=j<=13.4 else (0,0,-9),"FFF3C4",None,0)
        s.h=[]
        for i in range(12):
            q=-1 if i<6 else 1; s.h.append(House(i,q*6.7,(i%6)*8.2+2,-q*pi/2,night and i not in dark))
        for g in gone: s.h[g].hide()
        s.lamps=[]
        for j in range(6):
            for q in (-1,1):
                if (j+(q>0))%2: continue
                y=j*8.2-2; x=q*3.55; cyl(.08,3.8,(x,y,1.9),"2F3442"); b=ball((.5,.5,.5),(x,y,3.95),"FFE3A1",emit=5 if night else .6); L=None
                if night: d=bpy.data.lights.new("l",'POINT'); d.energy=170; d.color=(1,.78,.45); d.shadow_soft_size=.4; L=bpy.data.objects.new("l",d); L.location=(x-q*.5,y,3.7); link(L)
                s.lamps.append((y,b,L))
        for j in range(6): 
            for q in (-1,1): tree(q*12.5,j*8.2+6,1.1,"4DB35A"); 
            tree((-1)**j*4.4,j*8.2+6.1,.55,"6CC24A")
        if not sky: pass
        elif night:
            ball((5,5,5),(-13,75,34),"FFF6DA",emit=1.6); r=random.Random(2)
            for i in range(60): ball((.35,.35,.35),(r.uniform(-60,60),90,r.uniform(12,75)),"FFFFFF",emit=3,seg=8)
        else:
            for x,z in ((-14,24),(6,30),(18,22)): cloud(x,80,z,2.4)
    def lamp(s,k,on):
        y,b,L=s.lamps[k]; b.data.materials[0]=mat("FFE3A1",emit=5) if on else mat("6A6A62"); 
        if L: L.hide_render=not on
class Hand:
    """A gigantic blocky hand. Origin at the palm centre, fingers pointing down (-Z)."""
    def __init__(s,skin="F2B78A",sleeve="7B5BD6",k=1,trim=("FFD84D","FF8FB3")):
        s.r=empty(); s.r.scale=(k,)*3; s.k=k; box((6.2,2.0,5.4),(0,0,1.6),skin,s.r,.7,rough=.45); box((5.2,2.3,3),(0,0,5),skin,s.r,.7); 
        cyl(3.5,34,(0,0,23.5),sleeve,s.r,r2=5,seg=40)
        for i in range(8): cyl(3.62+i*.16,.9,(0,0,7.2+i*3.6),trim[i%2],s.r,seg=40)
        cyl(3.9,1.4,(0,0,6.3),"FFFFFF",s.r,seg=40); s.f=[]
        for i in range(4):
            a=empty((-2.3+i*1.53,0,-.9),s.r); L=3.0 if i in (1,2) else 2.5; box((1.36,1.7,L),(0,0,-L/2+.3),skin,a,.5,rough=.45); b=empty((0,0,-L+.45),a); box((1.32,1.6,L*.85),(0,0,-L*.4+.2),skin,b,.5,rough=.45); box((.9,.12,.9),(0,-.8,-L*.6+.2),"F9D7BE",b,.05,rough=.25); s.f.append((a,b))
        t=empty((-3.0,-.4,2.2),s.r); box((1.5,1.6,3.2),(0,0,-1.3),skin,t,.55,rough=.45); u=empty((0,0,-2.6),t); box((1.45,1.55,2.4),(0,0,-.9),skin,u,.55,rough=.45); s.t=(t,u)
    def set(s,loc,curl=.3,spread=0,rot=(0,0,0),point=False):
        s.r.location=loc; s.r.rotation_euler=rot
        for i,(a,b) in enumerate(s.f):
            c=curl if not(point and i==1) else 0
            if point and i!=1: c=1.35
            a.rotation_euler=(-c*.9,(i-1.5)*-.12*spread,0); b.rotation_euler=(-c*1.15,0,0)
        t,u=s.t; t.rotation_euler=(-.3-curl*.6,.75-curl*.5,0); u.rotation_euler=(-curl*.5,-.35,0)
def bedroom(night=True,win=True):
    world("0B1530","22355F",.5) if night else world("CFE8FF","FFFFFF",.6)
    if night: area((3,-5,7),110,3,(.6,.72,1)); area((-2.4,3.2,3.6),45,1,(.6,.75,1),to=(0,-2,1))
    else: area((-3,-6,8),650,5); 
    box((12,10,.3),(0,0,-.15),"B98352",None,0); box((12,.3,8),(0,5,4),"7FA6D9",None,0); box((.3,10,8),(-6,0,4),"7FA6D9",None,0); box((.3,10,8),(6,0,4),"7FA6D9",None,0)
    for i in range(9): r=random.Random(i); a=ball((.34,.05,.34),(-5+i*1.25,4.82,5.6+.7*r.random()),"FFE9A8",emit=.5 if night else 0,seg=12)
def windowframe(x,z,w=3,h=3,y=4.8,night=True):
    box((w+.35,.12,h+.35),(x,y,z),"FFFFFF",None,.04); box((w,.14,h),(x,y-.02,z),"2A4478" if night else "A9E1FF",None,.02,emit=.8); box((.1,.18,h),(x,y-.04,z),"FFFFFF",None,.02); box((w,.18,.1),(x,y-.04,z),"FFFFFF",None,.02); box((w+.7,.5,.14),(x,y-.2,z-h/2-.2),"FFFFFF",None,.04)
def bed(x,y,c="E5484D"):
    box((2.6,4.4,.7),(x,y,.55),"8A5A3A",None,.08); box((2.4,4.2,.45),(x,y,1.05),"FFFFFF",None,.14); box((2.6,.25,2.2),(x,y+2.2,1.1),"8A5A3A",None,.08); return box((2.55,2.7,.5),(x,y-.75,1.15),c,None,.16)
def kitchen():
    world("CFE8FF","FFFFFF",.6); area((-3,-6,8),620,5); area((5,-3,7),220,4,(.85,.92,1))
    box((14,12,.3),(0,0,-.15),"D9B48A",None,0); box((14,.3,8),(0,5,4),"FFE3B3",None,0); box((14,1.6,2),(0,4.1,1),"FFFFFF",None,.06); box((14,1.8,.15),(0,4,2.05),"8A6A4A",None,.04)
    windowframe(-1.6,4.7,3,2.4,4.8,False); box((2,1.6,5),(4,4,2.5),"BFD8E6",None,.12); box((.08,.1,1.2),(3.2,3.15,3),"8D969F",None,.02)
def noteprop(lines,struck=(),extra=None,k=1):
    """An open notebook facing the camera."""
    e=empty(); e.scale=(k,)*3; box((5.2,.22,7.4),(0,.15,0),"C2503F",e,.12); box((4.9,.12,7.1),(0,0,0),"FFFDF2",e,.03)
    for i in range(12): box((4.7,.02,.025),(0,-.07,2.75-i*.56),"A9C9E8",e,0)
    box((.03,.02,7),(-1.75,-.07,0),"F2A0A0",e,0); T=[]
    for i,l in enumerate(lines):
        t=text(l,.46,(.35,-.08,2.98-i*.56),"27324F",e,font="Poppins-SemiBold.ttf"); T.append(t)
        if i in struck: box((2.6,.03,.07),(.35,-.13,2.98-i*.56),"E5484D",e,.01,rot=(0,.04*(-1)**i,0))
    return e,T
def notebook(loc,c="C2503F",rot=0,num=None,k=1):
    e=empty(loc); e.scale=(k,)*3; e.rotation_euler=(0,0,rot); box((1.3,1.75,.2),(0,0,.1),c,e,.05); box((1.24,1.7,.13),(.05,0,.1),"FFFDF2",e,.01); box((.85,.45,.03),(0,.25,.205),"FFFDF2",e,.02)
    if num: text(num,.4,(0,.12,.235),"27324F",e,rot=(0,0,0),font="Anton-Regular.ttf")
    return e
def walkie(loc=(0,0,0),k=1,parent=None):
    e=empty(loc,parent); e.scale=(k,)*3; box((.9,.5,1.7),(0,0,.85),"FFC52E",e,.14); box((.62,.06,.5),(0,-.26,1.2),"2F3442",e,.05); [box((.55,.05,.05),(0,-.27,.35+i*.12),"8A5A1A",e,.01) for i in range(4)]
    cyl(.07,1.1,(.28,0,2.2),"2F3442",e); ball((.2,.2,.2),(.28,0,2.75),"2F3442",e,12); L=ball((.15,.1,.15),(-.25,-.25,1.58),"FF4A3D",e,12,emit=4); return e,L
def garden(x,y):
    for i in range(16): 
        a=(i%4-1.5)*1.15; b=(i//4-1.5)*1.0; c=("FF6FA5","FFD84D","FF8A3D","FFFFFF")[i*7%4]; cyl(.05,.7,(x+a,y+b,.4),"3E9B4B"); [ball((.26,.26,.16),(x+a+.2*math.cos(q*1.257),y+b+.2*math.sin(q*1.257),.8),c,None,10) for q in range(5)]; ball((.22,.22,.2),(x+a,y+b,.85),"FFE9A8",None,10)

LILY=dict(kid=True,hair="pigtails",hc="3A2418",shirt="7B5BD6",pants="7B5BD6",shoes="FFFFFF",skin="F2B78A",scale=11)
def toyroom(night=True,gone=(),lit=(),lamps=False,wall=None):
    wall=wall or ("8A79C2" if night else "F3A8C4")
    """The whole street as a play set on a table in a giant child's room."""
    S=Street(night,gone=gone,dark=[i for i in range(12) if i not in lit],sky=False); [S.lamp(i,lamps) for i in range(len(S.lamps))]
    box((36,60,2.4),(0,21,-2.2),"C98F5B",None,.5); [box((3,3,34),(x,y,-19),"A8713F",None,.3) for x in (-15,15) for y in (-6,48)]
    box((300,2,160),(0,104,40),wall,None,0); box((2,300,160),(-95,0,40),wall,None,0); box((2,300,160),(95,0,40),wall,None,0); box((300,300,2),(0,0,-37),"B98352",None,0)
    box((34,1.5,44),(-38,102.6,48),"FFFFFF",None,.5); box((30,1.8,40),(-38,102.4,48),"223A6B" if night else "A9E1FF",None,.1,emit=.9); box((1.4,2.2,40),(-38,102,48),"FFFFFF",None,.1); box((30,2.2,1.4),(-38,102,48),"FFFFFF",None,.1)
    for i in range(9): a=i*.7; text("*",15,(-80+i*20,102.6,78+6*math.sin(i*2)),"FFE9A8",font="Anton-Regular.ttf")
    return S
def carton(x,y,z,k=1,label="TOYS",rot=0):
    e=empty((x,y,z)); e.scale=(k,)*3; e.rotation_euler[2]=rot; box((10,8,8),(0,0,4),"C99A62",e,.2); box((2,8.1,8.06),(0,0,4),"E3C08E",e,.1); text(label,2.2,(0,-4.1,3.2),"5A3A1E",e,font="Anton-Regular.ttf"); return e
def torch(parent=None,loc=(0,0,0),k=1):
    e=empty(loc,parent); e.scale=(k,)*3; cyl(.14,.8,(0,0,0),"E5484D",e,rot=(pi/2,0,0)); cyl(.2,.26,(0,-.5,0),"E5484D",e,rot=(pi/2,0,0),r2=.26); o=cyl(.2,.05,(0,-.66,0),"FFF3C4",e,rot=(pi/2,0,0),emit=8); return e,o
def inbox(n=6,open_=True):
    """Inside the moving box: cardboard walls, houses in packing paper."""
    world("2A3A66","6A7AB0",.55); C="C99A62"; box((44,44,1),(0,12,-.5),"B98A54",None,0); box((44,1,30),(0,30,15),C,None,0); box((1,60,30),(-17,8,15),C,None,0); box((1,60,30),(17,8,15),C,None,0)
    for x,a in ((-17,.9),(17,-.9)): f=box((9,44,.6),(x+(4 if x<0 else -4)*-1,8,32),"D9AE78",None,.1); f.rotation_euler=(0,a,0)
    r=random.Random(7); H=[]
    for i,(hx,hy,j) in enumerate(((-9.5,17,7),(0,20,8),(9.5,17,1),(-10.5,6,9),(10.5,6,10),(0,28,0))[:n]): c,q=PAL[j]; H.append(house(hx,hy,c,q,r.uniform(-.35,.35)+(.5 if hx<0 else -.5 if hx>0 else 0),w=5.2))
    for i in range(70): x,y=r.uniform(-15,15),r.uniform(-4,24); ball((r.uniform(.5,1.0),r.uniform(.5,.9),r.uniform(.4,.7)),(x,y,.2),"FFFFFF",None,10)
    area((4,2,30),5200,10,(1,.9,.72),to=(0,12,2)); return H
STRANGER=dict(kid=True,hair="short",hc="E6E6EE",shirt="8A8F9C",pants="4A4F5C",shoes="2F3442",skin="DCD3D6",scale=.62)
def stranger(x,y,face=0,z=0):
    """The boy nobody mentions. Hidden in parts 4 to 9, revealed in part 10."""
    a=Char(**STRANGER,at=(x,y),face=face); a.m="smile"; a.pose(0,z=z/.62,still=True); return a
