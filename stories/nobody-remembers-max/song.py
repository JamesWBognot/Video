"""The sandwich song: one tune, three ways. Max sings it, a ukulele plays it, Mia hums it.
Run with the python that has pyworld. Writes 48 kHz mono float files next to the voices."""
import json,subprocess,numpy as np, pyworld as pw
V='/home/user/out/voice/'; SR=48000; B=.33
N=lambda m:440*2**((m-69)/12)
# syllable, note, beats
TUNE=[('San',60,1),('wich',64,1),('san',67,1),('wich',64,1),('dont',69,1),('be',69,1),('sad',67,2),('yourethe',65,1),('best',69,1),('lunch',67,1),('I',64,1),('e',62,1),('ver',59,1),('had',60,2)]
ON=np.cumsum([0]+[b for *_,b in TUNE])*B; LEN=ON[-1]
CH=[(0,'C'),(2,'C'),(4,'F'),(6,'C'),(8,'F'),(10,'C'),(12,'G'),(14,'C'),(15,'C')]; CHORD=dict(C=(67,60,64,72),F=(69,60,65,69),G=(67,62,65,71))
def load(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+n+'.mp3','-ac','1','-ar',str(SR),'-f','f64le','-'],capture_output=True).stdout,np.float64).copy()
def save(n,x): (x/np.abs(x).max()*.6).astype(np.float32).tofile(V+n+'.f32'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i',V+n+'.f32','-b:a','192k',V+n+'.mp3'],check=True)
def pitch(T,shift,glide=.045,vib=.18):
    """the tune as a pitch line, sliding a little between notes"""
    m=np.zeros(len(T)); 
    for (_,n,b),a in zip(TUNE,ON): m[T>=a]=n
    k=max(1,int(glide/.005)); m=np.convolve(np.pad(m,(k,k),'edge'),np.ones(k)/k,'same')[k:-k]
    since=np.zeros(len(T)); 
    for a in ON[:-1]: since[T>=a]=(T-a)[T>=a]
    return N(m+shift+vib*np.sin(2*np.pi*5.4*T)*np.clip((since-.22)/.2,0,1))
def sung():
    x=load('sg'); al=json.load(open(V+'sg.json'))['alignment']; ch=al['characters']; st=al['character_start_times_seconds']; en=al['character_end_times_seconds']
    i=ch.index(']')+1; txt=''.join(ch[i:]).lower(); st,en=st[i:],en[i:]; pos=0; S=[]
    for w in ('sand','wich','sand','wich',"don't",'be','sad',"you're",'best','lunch','i ','e','ver','had'):
        p=txt.index(w,pos); S.append(st[p]); pos=p+len(w.strip())
    S.append(en[-1]); f0,t=pw.harvest(x,SR,frame_period=5); sp=pw.cheaptrick(x,f0,t,SR); ap=pw.d4c(x,f0,t,SR)
    T=np.arange(0,LEN+.1,.005); src=np.interp(T,np.append(ON,LEN+.1),S+[S[-1]+.05]); idx=np.clip((src/.005).astype(int),0,len(f0)-1)
    p=pitch(T,-12); v=f0[idx]>0; return pw.synthesize(np.where(v,p,0),sp[idx],ap[idx],SR,5)
def hummed(name,shift,x,a,b):
    f0,t=pw.harvest(x,SR,frame_period=5); sp=pw.cheaptrick(x,f0,t,SR); ap=pw.d4c(x,f0,t,SR); i=np.arange(int(a/.005),int(b/.005)); i=i[f0[i]>0]; i=np.concatenate([i,i[::-1]])
    T=np.arange(0,LEN+.15,.005); idx=i[np.arange(len(T))%len(i)]; env=np.ones(len(T))
    for o in ON[1:-1]: env*=1-.55*np.exp(-((T-o)/.028)**2)
    env*=np.clip(T/.06,0,1)*np.clip((LEN+.1-T)/.3,0,1); e=sp[idx]; m=np.sqrt(e.sum(1)); e=e/(m**2)[:,None]*np.median(m)**2
    env=np.maximum(env,.004); return np.nan_to_num(pw.synthesize(pitch(T,shift,.07,.22),e*(env**2)[:,None],np.clip(ap[idx],1e-3,1-1e-3),SR,5))
def level(x):
    """even out the notes so no hummed note drops away"""
    r=[np.sqrt((x[int((a+.05)*SR):int((b-.05)*SR)]**2).mean()) for a,b in zip(ON[:-1],ON[1:])]; m=np.median(r); c=(ON[:-1]+ON[1:])/2*SR
    return x*np.interp(np.arange(len(x)),c,np.clip(m/np.array(r),.4,3.5)**.85)
def pluck(f,d=1.1,seed=0):
    r=np.random.default_rng(seed); n=int(SR/f); b=r.uniform(-1,1,n); b=np.convolve(b,np.ones(5)/5,'same'); o=np.zeros(int(d*SR)); o[:n]=b; from_=np.arange
    y=o; L=len(y); k=n
    while k<L:
        m=min(n,L-k); seg=y[k-n:k-n+m]; prev=np.roll(y[k-n:k],1)[:m]; y[k:k+m]=.4965*(seg+prev); k+=m
    u=np.arange(L)/SR; return y*np.exp(-u*2.2)*np.minimum(1,(L-np.arange(L))/900)
def uke():
    o=np.zeros(int((LEN+1.2)*SR))
    def put(y,a,g): i=int(a*SR); y=y[:len(o)-i]; o[i:i+len(y)]+=y*g
    for k,((_,n,b),a) in enumerate(zip(TUNE,ON)): put(pluck(N(n+12),1.0,k),a,.9)
    for q,(b,c) in enumerate(CH):
        for j,n in enumerate(CHORD[c]): put(pluck(N(n),.9,50+q*4+j),b*B+.012*j,.42)
    u=np.arange(2000)/SR; body=np.sin(2*np.pi*420*u)*np.exp(-u*180)+.6*np.sin(2*np.pi*780*u)*np.exp(-u*240); w=np.convolve(o,body)[:len(o)]; return .7*o+w/np.abs(w).max()*np.abs(o).max()*.7
if __name__=='__main__':
    save('song',sung()); save('uke',uke()); x=load('hm'); save('hum',level(hummed('hum',0,x,1.7,2.7)))
    json.dump(dict(on=list(ON),beat=B,len=LEN),open(V+'song.meta.json','w')); print(LEN,ON)
    # Max humming: his own "m", held
    x=load('c3'); ws=json.load(open(V+'c3.words.json')); s=[w for w in ws if w[0].startswith('hummed')][0]; save('hum_max',level(hummed('hum_max',-12,x,s[1]+.10,s[2]-.02)))
