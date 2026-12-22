"""pathcheck.py ep...: flags moments when the camera is inside something or right against it. No drawing."""
import json,sys; sys.path.insert(0,'/home/user/series')
import kit,bpy,importlib; from mathutils import Vector
for ep in sys.argv[1:]:
    E=importlib.import_module(ep); P=json.load(open(f"/home/user/out/{ep}/plan.json")); bad={}
    for S in P["shots"]:
        T=S["end"]-S["start"]
        def cue(w,k=0,S=S): return [x[1] for x in S["words"] if x[0].strip('.,!?…').lower()==w.lower()][k]-S["start"]
        kit.reset(); up=getattr(E,{"list":"lst","garden":"garden_shot","off":"off_","back":"back_","house":"house_"}.get(S["name"],S["name"]))(T,cue); sc=bpy.context.scene
        for x in (0,.12,.3,.5,.7,.88,.99):
            up(T*x); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); C=sc.camera.matrix_world; n=0
            for dx,dy in ((0,0),(-.15,.25),(.15,.25),(-.15,-.25),(.15,-.25)):
                d=(C.to_3x3()@Vector((dx,dy,-1))).normalized(); hit,loc,nor,_,ob,_=sc.ray_cast(dg,C.translation,d)
                if hit and ((loc-C.translation).length<.9 or nor.dot(d)>.05): n+=1
            if n>=2: bad.setdefault(S["name"],[]).append((x,n))
    print(ep,bad or "clear",flush=True)
