"""render.py epN [still outdir frac | shots...]: frames for one episode; finished frames are kept."""
import json,sys,os,time; sys.path.insert(0,'/home/user/series')
import kit,bpy,importlib; from look import config
ep=sys.argv[1]; E=importlib.import_module(ep); O=f"/home/user/out/{ep}"; P=json.load(open(O+"/plan.json")); FPS=24
NIGHT=getattr(E,"NIGHT",None) or {"hook","awake","clock","lights","down","bigger","miahouse","lift","scream","stopped","points"}
still=len(sys.argv)>2 and sys.argv[2]=="still"; only=sys.argv[3:] if still else sys.argv[2:]
fn=lambda n:getattr(E,{"list":"lst","garden":"garden_shot","off":"off_","back":"back_"}.get(n,n))
for S in P["shots"]:
    if only and S["name"] not in only: continue
    a,b=round(S["start"]*FPS),round(S["end"]*FPS)
    def cue(w,k=0,S=S): return [x[1] for x in S["words"] if x[0].strip('.,!?…').lower()==w.lower()][k]-S["start"]
    todo=[f for f in range(a,b) if not os.path.exists(f"{O}/frames/{f:05d}.jpg")]
    if still: todo=[a+int((b-a)*x) for x in (.2,.85)]
    if not todo: continue
    kit.reset(); up=fn(S["name"])((b-a)/FPS,cue); ex=1.25 if S["name"] in NIGHT else .75; config(*((324,576) if still else (648,1152)),ex=ex); t=time.time()
    for f in todo:
        up((f-a)/FPS); p=f"/tmp/st_{ep}/{S['name']}_{f-a:03d}.jpg" if still else f"{O}/tmp{os.getpid()}.jpg"; bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True)
        if not still: os.replace(p,f"{O}/frames/{f:05d}.jpg")
    print("DONE",S["name"],len(todo),round((time.time()-t)/len(todo),2),"s/frame",flush=True)
print("ALL",flush=True)
