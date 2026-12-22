"""Grade, enlarge, caption and join the frames with the sound."""
import json,subprocess,sys,os; from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
P=json.load(open("/home/user/out/plan.json")); FPS=24; W,H=1080,1920; F="/home/user/video/backend/assets/fonts/Poppins-ExtraBold.ttf"
out=sys.argv[1]; only=[int(x) for x in sys.argv[2:]]
# group words into chunks of one to three, never across a shot or a sentence end
C=[]
for s in P["shots"]:
    cur=[]
    for w in s["words"]:
        cur.append(w)
        if len(cur)==3 or sum(len(x[0]) for x in cur)>=12 or w[0][-1] in ".,!?": C.append(cur); cur=[]
    if cur: C.append(cur)
END=[min(c[-1][2]+.28, C[i+1][0][1] if i+1<len(C) else 1e9) for i,c in enumerate(C)]
cache={}
def cap(ci,wi,size):
    k=(ci,wi,size)
    if k in cache: return cache[k]
    f=ImageFont.truetype(F,size); ws=[w[0].strip('.,').upper() for w in C[ci]]; sp=f.getlength(" ")*1.05; wd=[f.getlength(w) for w in ws]; tw=sum(wd)+sp*(len(ws)-1)
    im=Image.new("RGBA",(int(tw)+90,int(size*1.7)),(0,0,0,0)); d=ImageDraw.Draw(im); sh=Image.new("RGBA",im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh); x=45
    for w,l in zip(ws,wd): ds.text((x,size*.2+9),w,font=f,fill=(0,0,0,190),stroke_width=int(size*.12),stroke_fill=(0,0,0,190)); x+=l+sp
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); x=45
    for i,(w,l) in enumerate(zip(ws,wd)): d.text((x,size*.2),w,font=f,fill="#FFE03A" if i==wi else "white",stroke_width=int(size*.11),stroke_fill="#14141C"); x+=l+sp
    cache[k]=im; return im
def frame(i):
    im=Image.open(f"/home/user/out/frames/{i:05d}.jpg").convert("RGB").resize((W,H),Image.LANCZOS)
    im=ImageEnhance.Color(im).enhance(1.32); im=ImageEnhance.Brightness(im).enhance(1.07); im=im.filter(ImageFilter.UnsharpMask(1.6,55,2)); t=i/FPS
    for ci,c in enumerate(C):
        if c[0][1]-.02<=t<END[ci]:
            wi=max(j for j,w in enumerate(c) if w[1]-.03<=t or j==0); a=t-c[0][1]+.02; base=104; k=1+.16*max(0,1-a/.13) if a>.03 else .82
            f=ImageFont.truetype(F,base); tw=sum(f.getlength(w[0].strip('.,').upper()) for w in c)+f.getlength(" ")*(len(c)-1)
            g=cap(ci,wi,int(base*min(1,900/tw)*k)); im.paste(g,((W-g.width)//2,int(H*.715)-g.height//2),g); break
    return im
if only:
    for i in only: frame(i).save(f"{out}_{i}.jpg",quality=90)
else:
    n=round(P["total"]*FPS); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/home/user/out/mix.wav","-c:v","libx264","-preset","medium","-crf","17","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    for s in range(0,n,48):
        with ThreadPoolExecutor(4) as x:
            for im in x.map(frame,range(s,min(n,s+48))): p.stdin.write(im.tobytes())
    p.stdin.close(); sys.exit(p.wait())
