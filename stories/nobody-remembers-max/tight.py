"""tight.py: shorten the silences inside a voice take (or keep only part of it) and move its word and lip timings to match."""
import json,subprocess,numpy as np
V='/home/user/out/voice/'; SR=44100
def tight(src,out,t0=0,t1=99,gap=.18):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',V+src+'.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32); t1=min(t1,len(x)/SR)
    r=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same'))[::441]; q=r<r.max()*.03; keep=[]; s=None; cur=t0; end=int(t1*100)
    for i in range(int(t0*100),end+1):
        v=i<end and i<len(q) and q[i]
        if v and s is None: s=i/100
        if not v and s is not None:
            a,b=s,i/100; g=.03 if a<=t0+.02 else .06 if i>=end-1 else gap; 
            if b-a>g: 
                l=0 if a<=t0+.02 else g*.55; keep.append((cur,a+l)); cur=b-(g-l) if i<end-1 else t1
            s=None
    if t1>cur+.02: keep.append((cur,t1))
    keep=[k for k in keep if k[1]-k[0]>.005]
    f=lambda t:round(sum(max(0,min(t,b)-a) for a,b in keep),3)
    y=[]
    for a,b in keep:
        z=x[int(a*SR):int(b*SR)].copy(); n=min(len(z)//2,220); z[:n]*=np.linspace(0,1,n); z[-n:]*=np.linspace(1,0,n); y.append(z)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','192k',V+out+'.mp3'],input=np.concatenate(y).astype(np.float32).tobytes())
    ws=[(w,f(a),f(b)) for w,a,b in json.load(open(V+src+'.words.json')) if a>=t0-.1 and b<=t1+.1]; json.dump(ws,open(V+out+'.words.json','w'))
    al=json.load(open(V+src+'.json'))['alignment']; k=[(c,f(a),f(b)) for c,a,b in zip(al['characters'],al['character_start_times_seconds'],al['character_end_times_seconds']) if t0-.1<=a<=t1]; k=[c for c in k]
    if t0==0: pass
    json.dump(dict(alignment=dict(characters=[c[0] for c in k],character_start_times_seconds=[c[1] for c in k],character_end_times_seconds=[c[2] for c in k])),open(V+out+'.json','w'))
    print(out,round(len(x)/SR,2),'->',f(99),' '.join(w[0] for w in ws))
if __name__=='__main__':
    for n,g in dict(ma1=.1,xa1=.1,ma2=.1,ma3=.24,xa4=.2,xa6=.2,ia1=.14,xa7=.26,xa8=.24,ia2=.2,xa9=.3,wa1=.1,xb1=.1,xb2=.1,xb3=.24,xb4=.22,wa2=.1,xb5=.28).items(): tight(n,n+'z',gap=g)
    tight('xa2','xa2a',0,2.7,.16); tight('xa3','xa3a',0,2.15,.1); tight('xa2','xa2b',3.0,99,.1); tight('xa5','xa5b',4.0,99,.14)
    for n in 'ca1 ca2 ca3 ca4 cb1 ca5 cb2'.split(): tight(n,n+'z',gap=.14)
    ws=json.load(open(V+'t8.words.json')); a=[x[1] for x in ws if x[0].lower().startswith('so')][0]; tight('t8','t8so',a-.04,99,.16); tight('t7','t7z',gap=.12)
