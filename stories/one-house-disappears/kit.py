"""Original blocky characters and town pieces, built from code in Blender."""
import math, random
import bpy
from mathutils import Vector

M, BOX = {}, {}
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); BOX.clear()

def mat(c, rough=.55, emit=0, metal=0, coat=0):
    k = (c, rough, emit, metal, coat)
    if k in M: return M[k]
    m = bpy.data.materials.new("m"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    r, g, bl = [int(c[i:i+2], 16)/255 for i in (0, 2, 4)]
    lin = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in (r, g, bl)] + [1]
    b.inputs["Base Color"].default_value = lin; b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal; b.inputs["Coat Weight"].default_value = coat
    if emit: b.inputs["Emission Color"].default_value = lin; b.inputs["Emission Strength"].default_value = emit
    M[k] = m; return m

def link(o, parent=None, m=None):
    if o.name not in bpy.context.scene.collection.objects: bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    if m: o.data.materials.append(m)
    return o

def empty(loc=(0,0,0), parent=None):
    o = bpy.data.objects.new("e", None); o.location = loc; return link(o, parent)

def box(size, loc, c, parent=None, r=.06, rot=(0,0,0), **mk):
    key = (tuple(round(s, 3) for s in size), r)
    if key not in BOX:
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
        rr = min(r, min(size)*.49)
        if rr > 0.004: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=rr, segments=4, profile=.5, affect='EDGES')
        me = bpy.data.meshes.new("b"); bm.to_mesh(me); bm.free()
        for p in me.polygons: p.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(50)); BOX[key] = me
    me = BOX[key].copy(); o = bpy.data.objects.new("b", me); o.location = loc; o.rotation_euler = rot
    return link(o, parent, mat(c, **mk))

def ball(size, loc, c, parent=None, seg=24, **mk):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=.5); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    me = bpy.data.meshes.new("s"); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new("s", me); o.location = loc; return link(o, parent, mat(c, **mk))

def cyl(r, h, loc, c, parent=None, r2=None, rot=(0,0,0), seg=32, **mk):
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    me = bpy.data.meshes.new("c"); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=math.radians(40))
    o = bpy.data.objects.new("c", me); o.location = loc; o.rotation_euler = rot; return link(o, parent, mat(c, **mk))

def prism(w, d, h, loc, c, parent=None, over=.3):
    W, D = w/2+over, d/2+over
    v = [(-W,-D,0),(W,-D,0),(W,D,0),(-W,D,0),(0,-D,h),(0,D,h)]
    me = bpy.data.meshes.new("p"); me.from_pydata(v, [], [(0,3,2,1),(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)])
    o = bpy.data.objects.new("p", me); o.location = loc; return link(o, parent, mat(c))

def curve(pts, w, c, parent, loc=(0,0,0), **mk):
    cu = bpy.data.curves.new("k", 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = w; cu.bevel_resolution = 4; cu.use_fill_caps = True
    s = cu.splines.new('POLY'); s.points.add(len(pts)-1)
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    o = bpy.data.objects.new("k", cu); o.location = loc; return link(o, parent, mat(c, **mk))

FONT = "/home/user/video/backend/assets/fonts/"
def text(s, size, loc, c, parent=None, rot=(math.pi/2,0,0), font=None, **mk):
    t = bpy.data.curves.new("t", 'FONT'); t.body = s; t.size = size; t.align_x = 'CENTER'; t.align_y = 'CENTER'; t.extrude = size*.04
    if font: t.font = bpy.data.fonts.load(FONT+font, check_existing=True)
    o = bpy.data.objects.new("t", t); o.location = loc; o.rotation_euler = rot; return link(o, parent, mat(c, **mk))

ease = lambda x: (lambda x: x*x*(3-2*x))(max(0, min(1, x)))
def back(x):  # overshooting ease
    x = max(0, min(1, x)); return 1 + 2.2*(x-1)**3 + 1.2*(x-1)**2
def lerp(a, b, x): return a+(b-a)*x
def ramp(t, a, d=.3): return ease((t-a)/d)

class Char:
    """Origin at the feet, facing -Y. About 3.3 units tall at scale 1."""
    def __init__(s, skin="F2B78A", shirt="3E7BFA", pants="2B3350", hair="short", hc="4A2C1A", at=(0,0), scale=1, face=0, kid=False, shoes="22252E", tie=None, glasses=False, beard=None, dress=None, seed=0, coat=None):
        s.seed = seed + sum(map(ord, shirt+hair)); s.base = scale; s.at = at; s.dir = face
        s.root = empty((at[0], at[1], 0)); s.root.scale = (scale,)*3; s.root.rotation_euler[2] = face
        L = .8 if kid else 1.05; T = .85 if kid else 1.1; W = .95 if kid else 1.05; H = 1.3 if kid else 1.18
        s.L, s.T, s.H = L, T, H
        s.body = empty((0,0,L), s.root)
        s.torso = box((W, .56, T), (0,0,T/2), coat or shirt, s.body, .09)
        if coat: box((.34,.02,T*.9), (0,-.285,T*.52), "FFFFFF", s.body, .01)
        if tie: box((.13,.03,T*.6), (0,-.30,T*.6), tie, s.body, .02); box((.2,.05,.12),(0,-.3,T*.92),tie,s.body,.03)
        if dress: cyl(.78, .75, (0,0,-.22), dress, s.body, r2=.5, seg=40)
        s.arm, s.leg = {}, {}
        aw, lw = .36, W/2-.03
        for k in (-1, 1):
            a = empty((k*(W/2+aw/2+.02), 0, T-.12), s.body); s.arm[k] = a
            box((aw,.42,.52), (0,0,-.14), coat or shirt, a, .09); box((aw-.04,.38,.62), (0,0,-.62), coat or skin, a, .09); ball((.36,.36,.34),(0,0,-.95),skin,a)
            l = empty((k*(lw/2+.015), 0, L), s.root); s.leg[k] = l
            box((lw,.5,L), (0,0,-L/2), pants, l, .07); box((lw+.03,.66,.2), (0,-.07,-L+.1), shoes, l, .07)
        s.head = empty((0,0,T), s.body)
        box((H, H*.92, H*.94), (0,0,H*.49), skin, s.head, .24, rough=.45)
        y = -H*.46; s.f = f = empty((0,y,H*.46), s.head)
        for k in (-1,1): ball((.2,.06,.13),(k*H*.33,-.005,-.13),"F08A7C",f)
        s.eyes, s.pup, s.brow = [], [], []
        for k in (-1,1):
            e = empty((k*H*.2,0,.07), f); s.eyes.append(e)
            ball((.27,.08,.33),(0,0,0),"FFFFFF",e,rough=.25)
            p = empty((0,-.035,0), e); s.pup.append(p); ball((.16,.05,.21),(0,0,0),"17181F",p,rough=.12); ball((.06,.03,.07),(.035,-.022,.055),"FFFFFF",p,emit=.6)
            s.brow.append(box((.29,.07,.075),(k*H*.2,-.02,.31),hc if hair!="bald" else "5A4030",f,.03))
        if glasses:
            for k in (-1,1): 
                pts=[(.19*math.cos(a*math.pi/12),0,.2*math.sin(a*math.pi/12)) for a in range(25)]
                curve(pts,.022,"20222B",f,(k*H*.2,-.08,.07))
            curve([(-.06,0,0),(.06,0,0)],.02,"20222B",f,(0,-.08,.1))
        if beard: box((H*.98,.3,.36),(0,.1,-.4),beard,f,.14); 
        z = -.27; s.mouth = {}
        arc = lambda up: [(.17*math.cos(a), 0, up*.12*math.sin(a)) for a in [math.pi*(i/14) for i in range(15)]]
        s.mouth["smile"] = curve(arc(-1), .024, "5B2320", f, (0,-.02,z+.06))
        s.mouth["frown"] = curve(arc(1), .024, "5B2320", f, (0,-.02,z-.06))
        s.mouth["flat"] = curve([(-.13,0,0),(.13,0,0)], .024, "5B2320", f, (0,-.02,z))
        o = empty((0,-.0,z), f); ball((.3,.06,.26),(0,0,0),"5B1A1E",o); ball((.18,.05,.1),(0,-.012,-.07),"EE6A72",o); s.mouth["open"] = o
        g = empty((0,0,z), f); ball((.4,.06,.24),(0,0,0),"5B1A1E",g); box((.3,.05,.07),(0,-.015,.065),"FFFFFF",g,.02); s.mouth["grin"] = g
        s.hair(hair, hc, H)
        s.m = "smile"; s.look = (0,0); s.b = 0; s.grow = 1; s.pose()
    def hair(s, k, c, H):
        h = s.head; b = lambda sz, lo, r=.12, ro=(0,0,0): box(sz, lo, c, h, r, ro)
        if k == "bald": return
        if k in ("short","spiky","side","curly","bun","long","pony","cap","pigtails"):
            if k != "cap": b((H*1.07,H*1.0,.34),(0,.02,H*.94)); b((H*1.07,.28,H*.62),(0,H*.42,H*.68))
        if k == "short": b((H*.75,.2,.2),(-.08,-H*.44,H*.89),.08,(0,.12,0))
        if k == "side": b((H*.7,.24,.26),(.14,-H*.43,H*.9),.09,(0,-.22,0)); b((.14,H*.5,.4),(-H*.52,.1,H*.7),.05)
        if k == "spiky":
            for i in range(9):
                a = (i%3-1)*.36; d = (i//3-1)*.34
                cyl(.2,.5,(a,d,H*1.14),c,h,r2=.01,rot=(d*-.8-.15,a*1.0,0),seg=8)
        if k == "curly":
            r = random.Random(3)
            for i in range(26):
                a = r.uniform(0,6.28); q = r.uniform(.1,H*.56); ball((.42,.42,.42),(q*math.cos(a),q*math.sin(a)*.9+.05,H*(1.02 if q<.4 else .9)),c,h,16)
        if k == "bun": ball((.55,.55,.5),(0,.15,H*1.22),c,h); b((H*.95,.16,.16),(0,-H*.46,H*.92),.07)
        if k == "long":
            b((H*1.1,.3,H*1.15),(0,H*.42,H*.4)); b((H*.95,.16,.17),(0,-H*.46,H*.91),.07)
            for q in (-1,1): b((.17,H*.7,H*.85),(q*H*.52,.12,H*.5),.08)
        if k == "pigtails":
            b((H*.95,.16,.17),(0,-H*.46,H*.91),.07)
            for q in (-1,1): ball((.42,.42,.42),(q*H*.62,.05,H*.86),"FF6FA5",h); ball((.62,.6,1.25),(q*H*.74,.08,H*.40),c,h)
        if k == "pony": b((H*.95,.16,.17),(0,-H*.46,H*.91),.07); ball((.36,.5,.8),(0,H*.68,H*.6),c,h)
        if k == "cap":
            b((H*1.08,H*1.02,.4),(0,.02,H*.92),.16); b((H*.85,.5,.09),(0,-H*.68,H*.8),.04)
    def pose(s, t=0, walk=0, arms=None, legs=None, head=(0,0,0), body=(0,0,0), z=0, talk=False, x=None, y=None, face=None, squash=0, still=False):
        """arms: {-1:(swing,out), 1:(swing,out)}; swing>0 raises the arm forward. -1 is screen-left when facing the camera."""
        p = s.seed; idle = 0 if still else 1
        br = math.sin(t*2.4+p)*.012*idle
        s.root.location = (s.at[0] if x is None else x, s.at[1] if y is None else y, z*s.base*s.grow)
        k = s.base*s.grow; s.root.scale = (k*(1+squash*.5), k*(1+squash*.5), k*(1-squash))
        s.root.rotation_euler = (0,0,s.dir if face is None else face)
        sw = math.sin(t*walk*6.28)*.75 if walk else 0
        for q in (-1,1):
            a = (arms or {}).get(q)
            sg, out = a if a else (-q*sw*.9 + math.sin(t*1.7+p)*.03*idle, .04)
            s.arm[q].rotation_euler = (-sg if False else sg*-1, -q*out*-1*-1, 0)
            s.leg[q].rotation_euler = ((legs or {}).get(q, q*sw), 0, 0)
        s.body.location[2] = s.L + (abs(math.cos(t*walk*6.28))*.07 if walk else 0); s.body.scale = (1,1,1+br)
        s.body.rotation_euler = body
        s.head.rotation_euler = (head[0]+math.sin(t*1.9+p)*.015*idle, head[1], head[2]+math.sin(t*.9+p*2)*.03*idle)
        c = (t*.37+p*.317) % 1; bl = .08 if (c < .045 and not still) else 1
        for e in s.eyes: e.scale = (1,1,bl)
        for u in s.pup: u.location = (s.look[0]*.05,-.035,s.look[1]*.06)
        for q, w in zip((-1,1), s.brow): w.rotation_euler = (0, q*s.b*.45*-1, 0); w.location[2] = .31 + (.06 if s.b < 0 else -.03*s.b)
        m = s.m
        if talk: m = "open"
        for n, o in s.mouth.items():
            on = n == m; o.hide_render = not on
            for ch in o.children: ch.hide_render = not on
            o.scale = (1,1,.35+.75*abs(math.sin(t*15+p))) if (on and talk) else (1,1,1)
        return s

def poof(at, n=14, size=1, seed=1, c="FFFFFF"):
    r = random.Random(seed); ps = []
    for i in range(n):
        a = i/n*6.28+r.uniform(-.2,.2); o = ball((.5,.5,.5),(0,0,-50),c,seg=16,emit=.25); ps.append((o,a,r.uniform(.7,1.3),r.uniform(.1,1.1)))
    def up(t):
        for o,a,v,h in ps:
            if 0 <= t < .55:
                q = 1-(1-t/.55)**3; d = size*(.5+1.1*v*q)
                o.location = (at[0]+d*math.cos(a), at[1]+d*math.sin(a)*.7, at[2]+size*(h*.9+q*.5)); k = size*max(.001,(1-t/.55))*v; o.scale=(k,k,k)
            else: o.location = (0,0,-50)
    return up

def world(top="4FA9F5", low="CDEBFF", s=1.0):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links
    bg = n["Background"]; tc = n.new("ShaderNodeTexCoord"); sp = n.new("ShaderNodeSeparateXYZ"); cr = n.new("ShaderNodeValToRGB")
    lin = lambda c: mat(c).node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value[:]
    cr.color_ramp.elements[0].color = lin(low); cr.color_ramp.elements[0].position = .0; cr.color_ramp.elements[1].color = lin(top); cr.color_ramp.elements[1].position = .55
    l.new(tc.outputs["Generated"], sp.inputs[0]); l.new(sp.outputs[2], cr.inputs[0]); l.new(cr.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = s

def sun(e=4.6, rot=(.75,.25,.55), angle=.12, c=(1,.93,.82)):
    d = bpy.data.lights.new("sun",'SUN'); d.energy = e; d.angle = angle; d.color = c; o = bpy.data.objects.new("sun", d); o.rotation_euler = rot; return link(o)
def area(loc, e, size=4, c=(1,.95,.88), to=(0,0,1)):
    d = bpy.data.lights.new("a",'AREA'); d.energy = e; d.size = size; d.color = c; o = bpy.data.objects.new("a", d); o.location = loc
    o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return link(o)

class Cam:
    def __init__(s, fov=38):
        d = bpy.data.cameras.new("c"); s.o = link(bpy.data.objects.new("c", d)); bpy.context.scene.camera = s.o; d.sensor_fit = 'VERTICAL'; d.angle = math.radians(fov); s.d = d
    def set(s, loc, to, fov=None, shake=0, t=0, roll=0):
        L = Vector(loc)
        if shake: L += Vector((math.sin(t*47)*shake, 0, math.sin(t*61+1)*shake))
        s.o.location = L; q = (Vector(to)-L).to_track_quat('-Z','Y'); e = q.to_euler(); s.o.rotation_euler = e
        if roll: s.o.rotation_euler.rotate_axis('Z', roll)
        if fov: s.d.angle = math.radians(fov)

# ---- places ----
def tree(x, y, k=1, c="4DB35A"):
    e = empty((x,y,0)); e.scale = (k,k,k)
    box((.5,.5,1.8),(0,0,.9),"8A5A3A",e,.08); box((2.2,2.2,1.5),(0,0,2.4),c,e,.35); box((1.5,1.5,1.1),(.1,0,3.5),c,e,.32); return e
def cloud(x, y, z, k=1):
    e = empty((x,y,z)); e.scale = (k,)*3
    for a,b,s in ((0,0,2.2),(1.5,-.2,1.6),(-1.5,-.15,1.7),(.5,.7,1.7)): box((s*1.3,1.4,s*.7),(a,0,b*.6),"FFFFFF",e,.4,emit=.35)
    return e
def house(x, y, c, roof, face=0, w=5, h=4.2, d=4.5, door="7A4B32"):
    e = empty((x,y,0)); e.rotation_euler[2] = face
    box((w,d,h),(0,0,h/2),c,e,.08); prism(w,d,2.2,(0,0,h),roof,e,.4); box((.7,.7,1.6),(w*.28,.6,h+1.5),"B5523F",e,.05)
    yy = -d/2; box((1.25,.12,2.3),(0,yy-.03,1.2),door,e,.04); ball((.13,.13,.13),(.42,yy-.13,1.15),"F6C945",e,12)
    box((1.8,.7,.22),(0,yy-.35,.1),"D9D4CB",e,.05)
    for k in (-1,1):
        box((1.15,.1,1.15),(k*w*.31,yy-.01,2.2),"FFFFFF",e,.03); box((.95,.12,.95),(k*w*.31,yy-.02,2.2),"9AD8FF",e,.02,rough=.1); box((.07,.14,.95),(k*w*.31,yy-.03,2.2),"FFFFFF",e,.01); box((1.3,.35,.25),(k*w*.31,yy-.2,1.5),"B5523F",e,.05)
        for i in range(4): ball((.26,.26,.26),(k*w*.31-.42+i*.28,yy-.22,1.7),("FF6B81","FFD23F")[i%2],e,12)
    return e
def ground(road=True):
    box((120,120,1),(0,0,-.5),"79C75C",None,.0)
    if road:
        box((120,5,.06),(0,-6.5,.0),"5A6070",None,.01); box((120,.5,.14),(0,-3.8,.02),"D5D2CA",None,.03); box((120,.5,.14),(0,-9.2,.02),"D5D2CA",None,.03)
        for i in range(-10,11): box((1.5,.2,.02),(i*3.4,-6.5,.04),"FFF3C4",None,.0)
def street():
    world(); sun(); ground()
    P = [("FFB26B","C2503F"),("8FD3C8","3E6C8F"),("F7A6B8","7D4F9E"),("FFE08A","4E8C57"),("A9C4FF","B5523F")]
    for i in range(-3,4): house(i*7.2, 4+abs(i)*.0, *P[i%5], w=5.4)
    for i in range(-4,5): tree(i*7.2+3.6, .6, .8, ("4DB35A","6CC24A")[i%2])
    for x in (-10.8,0+3.6,18): cyl(.09,3.6,(x-1.6,-3.2,1.8),"2F3442"); ball((.5,.5,.5),(x-1.6,-3.2,3.75),"FFF1B8",emit=1.2)
    for i,(x,z) in enumerate(((-14,16),(3,19),(17,15),(-3,14))): cloud(x,34,z,1.6)
def hall(stage=True):
    world(); sun(rot=(.8,.2,-.5)); ground(False)
    box((60,24,.12),(0,-6,.02),"D9CDB8",None,.02)
    for i in range(-12,13): box((.06,24,.02),(i*2.2,-6,.09),"C4B69D",None,0)
    for j in range(9): box((60,.06,.02),(0,-17+j*2.6,.09),"C4B69D",None,0)
    e = empty((0,9,0)); box((20,6,8),(0,0,4),"F4EBDD",e,.1); prism(20,6.5,3.2,(0,-.2,8),"C2503F",e,.8)
    for i in range(6): cyl(.5,6.6,(-7.5+i*3,-4,3.7),"FFFFFF",e); box((1.3,1.3,.3),(-7.5+i*3,-4,7),"FFFFFF",e,.05)
    box((19,3.4,.5),(0,-3.6,7.4),"FFFFFF",e,.06); box((20,4,.5),(0,-3.8,.25),"E4DACA",e,.05); text("TOWN HALL",1.15,(0,-5.36,7.42),"3A3F52",e,font="Anton-Regular.ttf")
    box((2,.2,4),(0,-3.05,2.3),"7A4B32",e,.05)
    for x in (-15,15): house(x,8,"8FD3C8" if x<0 else "F7A6B8","3E6C8F"); tree(x*.75,3,1)
    tree(-20,2,1.2); tree(20,2,1.2)
    for x,z in ((-12,19),(4,22),(16,18)): cloud(x,34,z,1.6)
    if stage:
        box((9,4,1),(0,0,.5),"B0793F",None,.06); box((9.1,.08,1),(0,-2.02,.5),"C2503F",None,.02)
def room(wall="FFE3B3", floor="C98F5B", w=16, d=12, h=8, stripe=None):
    world("CFE8FF","FFFFFF",.55); area((-4,-6,9),700,5,to=(0,1,1)); area((6,-3,8),260,4,(.8,.9,1),to=(0,1,1))
    box((w,d,.3),(0,0,-.15),floor,None,.0); box((w,.3,h),(0,d/2,h/2),wall,None,0); box((.3,d,h),(-w/2,0,h/2),wall,None,0); box((.3,d,h),(w/2,0,h/2),wall,None,0)
    box((w,.12,.4),(0,d/2-.2,.2),"FFFFFF",None,.02)
    if stripe: box((w,.05,1.6),(0,d/2-.17,1.1),stripe,None,0)
def window(x, z, y, w=2.6, h=2.4):
    box((w+.3,.1,h+.3),(x,y,z),"FFFFFF",None,.04); box((w,.12,h),(x,y-.02,z),"A9E1FF",None,.02,emit=.7); box((.1,.16,h),(x,y-.03,z),"FFFFFF",None,.02); box((w,.16,.1),(x,y-.03,z),"FFFFFF",None,.02)
