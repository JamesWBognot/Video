"""render.py epN [still shots...]: draws one episode.
Several copies can run at once: each claims a short run of frames at a time. Finished frames are kept."""
import json,sys,os,time; sys.path.insert(0,'/home/user/series')
import kit,bpy,importlib; from look import config
ep=sys.argv[1]; E=importlib.import_module(ep); O=f"/home/user/out/{ep}"; P=json.load(open(O+"/plan.json")); FPS=24; STEP=16; FULL={f"ep{i}" for i in range(1,9)}
NIGHT=getattr(E,"NIGHT",None) or {"hook","awake","clock","lights","down","bigger","miahouse","lift","scream","stopped","points"}
still=len(sys.argv)>2 and sys.argv[2]=="still"; only=sys.argv[3:] if still else sys.argv[2:]; os.makedirs(O+"/claims",exist_ok=True)
fn=lambda n:getattr(E,{"list":"lst","garden":"garden_shot","off":"off_","back":"back_","house":"house_"}.get(n,n))
def claim(k):
    try: os.close(os.open(f"{O}/claims/{k}",os.O_CREAT|os.O_EXCL)); return True
    except FileExistsError: return False
for S in P["shots"]:
    if only and S["name"] not in only: continue
    a,b=round(S["start"]*FPS),round(S["end"]*FPS); up=None; done=0; t=time.time()
    def cue(w,k=0,S=S): return [x[1] for x in S["words"] if x[0].strip('.,!?…').lower()==w.lower()][k]-S["start"]
    runs=[[a+int((b-a)*x) for x in eval(os.environ.get("FR","(.2,.85)"))]] if still else [range(f,min(b,f+STEP)) for f in range(a,b,STEP)]
    for r in runs:
        todo=[f for f in r if still or not ((ep not in FULL and (f-a)%3==2 and f<b-1) or os.path.exists(f"{O}/frames/{f:05d}.jpg"))]  # engine.py fills every third frame
        if not todo or not(still or claim(f"{S['name']}_{r[0]}")): continue
        if not up:
            kit.reset(); up=fn(S["name"])((b-a)/FPS,cue); config(*((324,576) if still else (648,1152)),ex=1.25 if S["name"] in NIGHT else .75)
            if not still: q=bpy.context.scene.render; q.threads_mode='FIXED'; q.threads=1
        for f in todo:
            up((f-a)/FPS); p=f"/tmp/st_{ep}/{S['name']}_{f-a:03d}.jpg" if still else f"{O}/tmp{os.getpid()}.jpg"; bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True); done+=1
            if not still: os.replace(p,f"{O}/frames/{f:05d}.jpg")
    if done: print("DONE",S["name"],done,round((time.time()-t)/done,2),"s/frame",flush=True)
print("ALL",flush=True)
