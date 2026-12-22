"""engine.py voice|sound|edit epN : everything except the 3D frames."""
import sys,json,importlib,os,subprocess,re; import numpy as np; sys.path.insert(0,"/home/user/series")
FPS=24
def lines(ep): 
    ns={}; src=open(f"/home/user/series/{ep}.py").read(); exec(src[src.index("LINES"):src.index("# ENDLINES")],ns); return ns["LINES"]
def out(ep): d=f"/home/user/out/{ep}"; os.makedirs(d+"/frames",exist_ok=True); return d
def voice(ep):
    """Whole passages are read in one take so the sentences flow; only silence is ever added, nothing is trimmed out."""
    from tts import say,SR; import soundfile as sf
    O=out(ep); L=[(l[0],l[1],l[2],l[3] if len(l)>3 else None) for l in lines(ep)]; G=[]
    for l in L:
        if G and not l[3] and not G[-1][-1][3] and sum(len(x[1]) for x in G[-1])+len(l[1])<330: G[-1].append(l)
        else: G.append([l])
    pos=.12; A=[np.zeros(int(pos*SR))]; shots=[]
    for g in G:
        V=g[0][3]; a,w=say(" ".join(x[1] for x in g),V or "am_michael",1.12 if V else 1.08,1.0)
        if V:
            from scipy.signal import butter,sosfilt; a=np.tanh(sosfilt(butter(3,(420,3300),"band",fs=SR,output="sos"),a)*6)*.25; a=a+np.random.default_rng(1).normal(0,.0012,len(a))
        e=np.convolve(np.abs(a),np.ones(240)/240,"same"); v=np.where(e>(.012 if V else .004))[0]; x0,x1=max(0,v[0]-600),min(len(a),v[-1]+1800); a=a[x0:x1].copy(); e=e[x0:x1]; w=[(x,s-x0/SR,q-x0/SR) for x,s,q in w]
        f=240; a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f); a*=(.1/np.sqrt((a**2).mean()))**.8
        k=0; add=[]  # extra silence: (sample, length)
        for li,x in enumerate(g):
            n=len(x[1].split()); W=w[k:k+n]
            for u in range(n):
                last=u==n-1; q=k+u
                if q+1>=len(w): break
                want=.30+.9*x[2] if last else .30 if W[u][0][-1] in ".!?" else 0
                if not want: continue
                lo,hi=int(max(0,W[u][1]+.6*(W[u][2]-W[u][1]))*SR),int(min(len(a)/SR,w[q+1][1]+.06)*SR); z=np.arange(lo,hi)[e[lo:hi]<.008]; have=len(z)/SR
                p=int(z[len(z)//2]) if len(z) else lo+int(np.argmin(e[lo:hi])); 
                if want>have: add.append((p,int((want-have)*SR)))
            k+=n
        P=[]; c=0; sh=lambda s: s+sum(n for p,n in add if p<=s*SR+240)/SR
        for p,n in add: P+=[a[c:p],np.zeros(n)]; c=p
        P.append(a[c:]); a=np.concatenate(P); k=0
        for x in g:
            n=len(x[1].split()); W=[(t,round(pos+sh(s),3),round(pos+sh(q),3)) for t,s,q in w[k:k+n]]; k+=n; shots.append(dict(name=x[0],start=max(0,W[0][1]-.07) if shots else 0,words=W))
        gap=int((.12+.9*g[-1][2])*SR); A+=[a,np.zeros(gap)]; pos+=(len(a)+gap)/SR
    for a,b in zip(shots,shots[1:]): a["end"]=b["start"]
    shots[-1]["end"]=pos; sf.write(O+"/voice.wav",np.concatenate(A),SR); json.dump(dict(shots=shots,total=pos),open(O+"/plan.json","w"),indent=1)
    n=sum(len(s["words"]) for s in shots); print(ep,round(pos,1),"s",n,"words",round(n/pos*60),"wpm |"," ".join(f"{s['name']}:{s['end']-s['start']:.1f}" for s in shots))
def sound(ep):
    import soundfile as sf; from scipy.signal import resample_poly; from sfx import Desk,SR,filt
    O=out(ep); P=json.load(open(O+"/plan.json")); D=Desk(P); src=open(f"/home/user/series/{ep}.py").read(); ns={}; exec("import numpy as np\nfrom sfx import *\n"+src[src.index("def effects"):src.index("# ENDEFFECTS")],ns); ns["effects"](D)
    v,_=sf.read(O+"/voice.wav"); v=resample_poly(v,2,1); N=int((P["total"]+.15)*SR); v=np.pad(v,(0,max(0,N-len(v))))[:N]
    v=v+.25*filt(v,2500,5200)-.15*filt(v,220,420); e=np.sqrt(np.maximum(1e-9,filt(v**2,18))); v=v*np.minimum(1,(.11/np.maximum(e,1e-4))**.4); v=v/np.abs(v).max()*.86
    env=np.convolve(np.abs(v),np.ones(int(.12*SR))/int(.12*SR),"same"); d=(1-.35*np.clip(env/.08,0,1))[:,None]; m=v[:,None]+D.mix(N)*d; f=int(.08*SR); m[-f:]*=np.linspace(1,0,f)[:,None]
    sf.write(O+"/raw.wav",np.tanh(m*.95),SR); subprocess.run(["ffmpeg","-v","error","-y","-i",O+"/raw.wav","-af","loudnorm=I=-14:TP=-1.2:LRA=11","-ar","48000",O+"/mix.wav"],check=True); print("mix ok, effects",round(20*np.log10(np.sqrt((D.mix(N)**2).mean())),1),"dB, voice",round(20*np.log10(np.sqrt((v**2).mean())),1),"dB")
def between(O):
    """between(a,b,r): the picture a fraction r of the way from drawn frame a to drawn frame b, by motion."""
    import cv2; cv2.setNumThreads(1); gx,gy=np.meshgrid(np.arange(648,dtype=np.float32),np.arange(1152,dtype=np.float32)); rd=lambda f: cv2.imread(f"{O}/frames/{f:05d}.jpg")
    def mix(a,b,r):
        if r<.06: return rd(a)
        if r>.94: return rd(b)
        x,y=rd(a),rd(b); g=[cv2.cvtColor(cv2.resize(z,(324,576),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for z in (x,y)]; near=x if r<.5 else y
        d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST).calc(g[0],g[1],None)*2
        if np.percentile(np.abs(d).max(2),99)>12: return near  # too fast to guess
        d=cv2.resize(d,(648,1152)); B=cv2.BORDER_REPLICATE
        p=cv2.remap(x,gx-r*d[...,0],gy-r*d[...,1],cv2.INTER_LINEAR,borderMode=B); n=cv2.remap(y,gx+(1-r)*d[...,0],gy+(1-r)*d[...,1],cv2.INTER_LINEAR,borderMode=B)
        # where the two guesses disagree (something popped in, or was hidden) use the nearer real frame, not a ghost
        bad=cv2.GaussianBlur((cv2.absdiff(p,n).max(2)>32).astype(np.float32),(9,9),0)[...,None]; bad=np.minimum(1,bad*2.5); im=cv2.addWeighted(p,1-r,n,r,0)
        return (im*(1-bad)+near*bad).astype(np.uint8) if bad.max()>0 else im
    return mix
def retimer(ep):
    """Picture for each output frame. Fills the frames render.py skipped, and if an episode was drawn to an older narration (plan_drawn.json) matches its action to the new word times."""
    from PIL import Image; O=out(ep); P=json.load(open(O+"/plan.json")); old=O+"/plan_drawn.json"; mix=between(O); im=lambda x: Image.fromarray(x[...,::-1])
    if not os.path.exists(old): return lambda i: im(mix(i,i,0) if os.path.exists(f"{O}/frames/{i:05d}.jpg") else mix(i-1,i+1,.5))
    import difflib; Q={s["name"]:s for s in json.load(open(old))["shots"]}; nw=lambda w: re.sub(r"[^a-z0-9']","",w.lower()); used={nw(x) for x in re.findall(r'cue\("([^"]+)"',open(f"/home/user/series/{ep}.py").read())}; M=[]
    for s in P["shots"]:
        q=Q[s["name"]]; A=[nw(w[0]) for w in s["words"]]; B=[nw(w[0]) for w in q["words"]]; X=[(s["start"],q["start"])]
        for a,b,n in difflib.SequenceMatcher(None,A,B,False).get_matching_blocks():
            for j in range(n):
                x,y=s["words"][a+j][1],q["words"][b+j][1]
                if A[a+j] in used and x>X[-1][0]+.12 and y>X[-1][1]+.08 and x<s["end"]-.12 and y<q["end"]-.08: X.append((x,y))
        X.append((s["end"],q["end"])); M.append((s["start"],s["end"],round(q["start"]*FPS),round(q["end"]*FPS)-1,[x for x,_ in X],[y for _,y in X]))
    def get(i):
        t=i/FPS+1e-4; m=next((m for m in M if m[0]<=t<m[1]),M[-1]); f=min(max(float(np.interp(t,m[4],m[5]))*FPS,m[2]),m[3]); a=int(f); return im(mix(a,min(a+1,m[3]),f-a if a<m[3] else 0))
    return get
def edit(ep,only=()):
    from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter; import cv2
    O=out(ep); P=json.load(open(O+"/plan.json")); W,H=1080,1920; F="/home/user/video/backend/assets/fonts/"; C=[]; num=ep[2:]
    src=open(f"/home/user/series/{ep}.py").read(); m=re.search(r"^NOCAP=(\{.*?\})",src,re.M); NC=eval(m[1]) if m else set(); m=re.search(r"^CAPY=(\{.*?\})",src,re.M); CY=json.load(open(O+"/capy.json")) if os.path.exists(O+"/capy.json") else {}; CY.update(eval(m[1]) if m else {}); YS=[]
    for s in P["shots"]:
        if s["name"] in NC: continue
        cur=[]
        for w in s["words"]:
            cur.append(w)
            if len(cur)==3 or sum(len(x[0]) for x in cur)>=12 or w[0][-1] in ".,!?…": C.append(cur); YS.append(CY.get(s["name"],.70)); cur=[]
        if cur: C.append(cur); YS.append(CY.get(s["name"],.70))
    END=[min(c[-1][2]+.25,C[i+1][0][1] if i+1<len(C) else 1e9) for i,c in enumerate(C)]; cl=lambda w:w.strip('.,…').upper(); cache={}
    def cap(ci,wi,size):
        k=(ci,wi,size)
        if k in cache: return cache[k]
        f=ImageFont.truetype(F+"Poppins-ExtraBold.ttf",size); ws=[cl(w[0]) for w in C[ci]]; sp=f.getlength(" ")*1.05; wd=[f.getlength(w) for w in ws]; tw=sum(wd)+sp*(len(ws)-1)
        im=Image.new("RGBA",(int(tw)+90,int(size*1.7)),(0,0,0,0)); sh=im.copy(); d=ImageDraw.Draw(sh); x=45
        for w,l in zip(ws,wd): d.text((x,size*.2+9),w,font=f,fill=(0,0,0,190),stroke_width=int(size*.12),stroke_fill=(0,0,0,190)); x+=l+sp
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); d=ImageDraw.Draw(im); x=45
        for i,(w,l) in enumerate(zip(ws,wd)): d.text((x,size*.2),w,font=f,fill="#FFE03A" if i==wi else "white",stroke_width=int(size*.11),stroke_fill="#14141C"); x+=l+sp
        cache[k]=im; return im
    pf=ImageFont.truetype(F+"Poppins-ExtraBold.ttf",46); tag=Image.new("RGBA",(300,92),(0,0,0,0)); d=ImageDraw.Draw(tag); d.rounded_rectangle((0,0,299,91),46,fill="#FFE03A"); d.text((150,46),f"PART {num}",font=pf,fill="#14141C",anchor="mm")
    n=round(P["total"]*FPS); src_frame=retimer(ep)
    def frame(i):
        a=np.asarray(ImageEnhance.Brightness(ImageEnhance.Color(src_frame(i)).enhance(1.28)).enhance(1.07)); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4); im=Image.fromarray(cv2.addWeighted(a,1.6,cv2.GaussianBlur(a,(0,0),1.8),-.6,0)); t=i/FPS
        if t<2.6: im.paste(tag,((W-300)//2,int(lerp_(-100,190,min(1,t/.18)))),tag)
        for ci,c in enumerate(C):
            if c[0][1]-.02<=t<END[ci]:
                wi=max(j for j,w in enumerate(c) if w[1]-.03<=t or j==0); a=t-c[0][1]+.02; k=1+.16*max(0,1-a/.13) if a>.03 else .82; f=ImageFont.truetype(F+"Poppins-ExtraBold.ttf",104); tw=sum(f.getlength(cl(w[0])) for w in c)+f.getlength(" ")*(len(c)-1)
                g=cap(ci,wi,int(104*min(1,900/tw)*k)); im.paste(g,((W-g.width)//2,int(H*YS[ci])-g.height//2),g); break
        return im
    lerp_=lambda a,b,x:a+(b-a)*x
    if only: [frame(int(i)).save(f"/tmp/{ep}_{i}.jpg") for i in only]; return
    have=lambda i: os.path.exists(f"{O}/frames/{i:05d}.jpg"); miss=[] if os.path.exists(O+"/plan_drawn.json") else [i for i in range(n) if not have(i) and not (have(i-1) and have(i+1))]; assert not miss,(len(miss),miss[:5])
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",O+"/mix.wav","-c:v","libx264","-preset","faster","-crf","17","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","320k","-t",str(n/FPS),"-movflags","+faststart",O+f"/{ep}.mp4"],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    for s in range(0,n,48):
        with ThreadPoolExecutor(4) as x:
            for im in x.map(frame,range(s,min(n,s+48))): p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait()==0; print("edited",n/FPS,"s")
if __name__=="__main__": globals()[sys.argv[1]](*sys.argv[2:3],*( [sys.argv[3:]] if len(sys.argv)>3 else []))
