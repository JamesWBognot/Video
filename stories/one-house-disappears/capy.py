"""capy.py ep...: choose a caption height for each scene that keeps clear of faces. No drawing."""
import json,sys; sys.path.insert(0,'/home/user/series')
import kit,bpy,importlib,math; from mathutils import Vector; from bpy_extras.object_utils import world_to_camera_view as w2c
C=[]; o=kit.Char.__init__
def init(s,*a,**k): o(s,*a,**k); C.append(s)
kit.Char.__init__=init
for ep in sys.argv[1:]:
    E=importlib.import_module(ep); P=json.load(open(f"/home/user/out/{ep}/plan.json")); out={}
    for S in P["shots"]:
        T=S["end"]-S["start"]
        def cue(w,k=0,S=S): return [x[1] for x in S["words"] if x[0].strip('.,!?…').lower()==w.lower()][k]-S["start"]
        kit.reset(); C.clear(); up=getattr(E,{"list":"lst","garden":"garden_shot","off":"off_","back":"back_","house":"house_"}.get(S["name"],S["name"]))(T,cue); sc=bpy.context.scene; sc.render.resolution_x,sc.render.resolution_y=648,1152; B=[]
        for i in range(8):
            up(T*(i+.5)/8); bpy.context.view_layer.update(); cam=sc.camera
            for c in C:
                M=c.f.matrix_world; ctr=M.translation; n=(c.f.matrix_world.translation-c.head.matrix_world@Vector((0,0,c.f.location[2]))).normalized()
                if n.dot((cam.matrix_world.translation-ctr).normalized())<.25: continue
                r=abs(c.f.location[1])*c.head.matrix_world.to_scale()[0]; q=w2c(sc,cam,ctr); u=w2c(sc,cam,ctr+Vector((0,0,r)))
                if q.z<=0 or not(-.05<q.x<1.05) or not(0<q.y<1): continue
                h=abs(u.y-q.y); w=h*1152/648; B.append((q.x-w*.8,q.x+w*.8,1-q.y-h*.55,1-q.y+h*.85,min(1,h/.05)))
        def cost(y): return sum(wt*max(0,min(y+.036,b)-max(y-.036,a))/.072*max(0,min(.9,x1)-max(.1,x0)) for x0,x1,a,b,wt in B)
        ys=(.70,.73,.76,.67,.785,.64,.61,.58,.55,.52); L=[(cost(y)+i*.004*max(1,len(B)/8),y) for i,y in enumerate(ys)]; out[S["name"]]=min(L)[1]
    json.dump(out,open(f"/home/user/out/{ep}/capy.json","w")); print(ep,{k:v for k,v in out.items() if v!=.70},flush=True)
