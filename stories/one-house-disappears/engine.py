"""engine.py voice|sound|edit epN : everything except the 3D frames."""
import sys,json,importlib,os,subprocess,re; import numpy as np; sys.path.insert(0,"/home/user/series")
FPS=24
def lines(ep): 
    ns={}; src=open(f"/home/user/series/{ep}.py").read(); exec(src[src.index("LINES"):src.index("# ENDLINES")],ns); return ns["LINES"]
def out(ep): d=f"/home/user/out/{ep}"; os.makedirs(d+"/frames",exist_ok=True); return d
def voice(ep):
    from tts import say,SR; import soundfile as sf
    O=out(ep); pos=.10; A=[np.zeros(int(pos*SR))]; shots=[]
    for l in lines(ep):
        n,t,gap=l[:3]; V=l[3] if len(l)>3 else None; a,w=say(t,V or "am_liam",1.22 if V else 1.3,1.0 if V else 1.08)
        if V:
            from scipy.signal import butter,sosfilt; a=np.tanh(sosfilt(butter(3,(420,3300),"band",fs=SR,output="sos"),a)*6)*.25; a=a+np.random.default_rng(1).normal(0,.0012,len(a))
        e=np.convolve(np.abs(a),np.ones(240)/240,"same"); v=np.where(e>(.012 if V else .004))[0]; x0,x1=max(0,v[0]-400),min(len(a),v[-1]+900); a=a[x0:x1].copy()
        # tighten pauses inside a line to at most 0.26 s
        e=np.convolve(np.abs(a),np.ones(480)/480,"same")<(.01 if V else .004); cut=[]; i=0; keep=np.ones(len(a),bool); M=int(.26*SR)
        while i<len(a):
            if e[i]:
                j=i
                while j<len(a) and e[j]: j+=1
                if j-i>M: keep[i+M//2:j-M//2]=False
                i=j
            else: i+=1
        cum=np.concatenate(([0],np.cumsum(keep))); m=lambda s: cum[int(np.clip(s*SR-x0,0,len(a)))]/SR
        W=[(x,round(pos+m(s),3),round(pos+m(q),3)) for x,s,q in w]; a=a[keep]; f=120; a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f); a*=(.1/np.sqrt((a**2).mean()))**.8
        shots.append(dict(name=n,start=max(0,pos-.05) if shots else 0,words=W)); A+=[a,np.zeros(int(gap*SR))]; pos+=len(a)/SR+int(gap*SR)/SR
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
def edit(ep,only=()):
    from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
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
    n=round(P["total"]*FPS)
    def frame(i):
        im=Image.open(f"{O}/frames/{i:05d}.jpg").convert("RGB").resize((W,H),Image.LANCZOS); im=ImageEnhance.Color(im).enhance(1.28); im=ImageEnhance.Brightness(im).enhance(1.07); im=im.filter(ImageFilter.UnsharpMask(1.8,60,2)); t=i/FPS
        if t<2.6: im.paste(tag,((W-300)//2,int(lerp_(-100,190,min(1,t/.18)))),tag)
        for ci,c in enumerate(C):
            if c[0][1]-.02<=t<END[ci]:
                wi=max(j for j,w in enumerate(c) if w[1]-.03<=t or j==0); a=t-c[0][1]+.02; k=1+.16*max(0,1-a/.13) if a>.03 else .82; f=ImageFont.truetype(F+"Poppins-ExtraBold.ttf",104); tw=sum(f.getlength(cl(w[0])) for w in c)+f.getlength(" ")*(len(c)-1)
                g=cap(ci,wi,int(104*min(1,900/tw)*k)); im.paste(g,((W-g.width)//2,int(H*YS[ci])-g.height//2),g); break
        return im
    lerp_=lambda a,b,x:a+(b-a)*x
    if only: [frame(int(i)).save(f"/tmp/{ep}_{i}.jpg") for i in only]; return
    miss=[i for i in range(n) if not os.path.exists(f"{O}/frames/{i:05d}.jpg")]; assert not miss,(len(miss),miss[:5])
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",O+"/mix.wav","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k","-t",str(n/FPS),"-movflags","+faststart",O+f"/{ep}.mp4"],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    for s in range(0,n,48):
        with ThreadPoolExecutor(4) as x:
            for im in x.map(frame,range(s,min(n,s+48))): p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait()==0; print("edited",n/FPS,"s")
if __name__=="__main__": globals()[sys.argv[1]](*sys.argv[2:3],*( [sys.argv[3:]] if len(sys.argv)>3 else []))
