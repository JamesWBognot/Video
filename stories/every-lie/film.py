"""Render every frame. Safe to stop and start again: finished frames are kept."""
import json,sys,os,time; sys.path.insert(0,'/home/user/story')
import kit,shots,bpy; from still import config
FPS=24; P=json.load(open("/home/user/out/plan.json")); O="/home/user/out/frames"; os.makedirs(O,exist_ok=True); only=sys.argv[1:]
for S in P["shots"]:
    if only and S["name"] not in only: continue
    a,b=round(S["start"]*FPS),round(S["end"]*FPS); todo=[f for f in range(a,b) if not os.path.exists(f"{O}/{f:05d}.jpg")]
    if not todo: continue
    def cue(w,S=S): return next(x[1] for x in S["words"] if x[0].strip('.,!?').lower()==w.lower())-S["start"]
    kit.reset(); up=getattr(shots,S["name"])((b-a)/FPS,cue); config(720,1280); t=time.time()
    for f in todo:
        up((f-a)/FPS); bpy.context.scene.render.filepath="/home/user/out/tmp.jpg"; bpy.ops.render.render(write_still=True); os.replace("/home/user/out/tmp.jpg",f"{O}/{f:05d}.jpg")
    print("DONE",S["name"],len(todo),round((time.time()-t)/len(todo),2),"s/frame",flush=True)
print("ALL",flush=True)
