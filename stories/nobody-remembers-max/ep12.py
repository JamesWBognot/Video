"""Episode 12: whoever meets her first gets her for the day. Two boys, one bush, one song, and a verse Max doesn't know."""
from props12 import *; from show import *; import sys
R=Track('js1z jm1z js2z jm2z jm3z jm4z jm5z ji1z js3z jm6z js4z fi1z jm7z js5z ji3z jm8z ji4z jm9z js6z jm10z js7z js8z'.split()); A=R.A; E=R.end; at=R.at
SM=json.load(open(V+'song.meta.json')); ON=SM['on']; HALF=ON[7]
def after(n,p,k): R.put(n,E(p)+k)
R.put('js1z',.15)
for n,p,k in (('jm1z','js1z',.2),('js2z','jm1z',.3),('jm2z','js2z',.75),('jm3z','jm2z',.4),('jm4z','jm3z',.55),('jm5z','jm4z',.65),('ji1z','jm5z',1.0),('js3z','ji1z',.75),('jm6z','js3z',.2),('js4z','jm6z',1.75),('fi1z','js4z',.35),('jm7z','fi1z',.6)): after(n,p,k)
S1=E('jm7z')+.8; R.put('js5z',S1+HALF+.35); S2=E('js5z')+.45; R.put('ji3z',S2+HALF+.5)
for n,p,k in (('jm8z','ji3z',.4),('ji4z','jm8z',.55),('jm9z','ji4z',.6),('js6z','jm9z',.85),('jm10z','js6z',.6),('js7z','jm10z',.95),('js8z','js7z',1.1)): after(n,p,k)
T=E('js8z')+2.6
GRN,PNK='#9BE8C0','#FFB3C7'; R.captions({k:GRN if k[:2]=='js' else PNK if k[:2] in('ji','fi') else '#fff' for k in A})
R.C=sorted(R.C+[[S1,S1+ON[4]-.06,'Sandwich, sandwich,','#FFD766'],[S1+ON[4],S1+HALF,'don’t be sad.','#FFD766'],[S2,S2+HALF,'Mm mm mm mm','#FFB3C7']])
_a,_b=[i for i,x in enumerate(R.C) if x[2] in('There is no second','verse.') and x[0]>A['jm10z']-.1][:2]; R.C[_a][1:3]=[R.C[_b][1],'There is no second verse.']; del R.C[_b]
mk={n:R.mouths(n,r) for n,r in (('js1z','flat'),('js2z','smile'),('js3z','small'),('js4z','smile'),('js5z','small'),('js6z','flat'),('js7z','soft'),('js8z','flat'),('jm1z','flat'),('jm2z','flat'),('jm3z','flat'),('jm4z','flat'),('jm5z','flat'),('jm6z','small'),('jm7z','flat'),('jm8z','smile'),('jm9z','smile'),('jm10z','smile'),('ji1z','smile'),('fi1z','smile'),('ji3z','soft'),('ji4z','smile'))}
SN=[(S1+a,'ah' if i%2==0 else 'small') for i,a in enumerate(ON[:7])]
def zoom(x,y,z,sx=540,sy=860): return (x-sx/z,y-sy/z,z)
stand1=A['jm1z']-.12; tues=A['js2z']-.12; days=A['jm2z']-.35; who_=at('jm2z','whoever')-.1; lock=A['jm3z']-.15; doors=at('jm3z','sam')-.12; runb=A['jm4z']-.15; driver=at('jm4z','sam')-.12; live=A['jm5z']-.3
opens=A['ji1z']-.45; spy=E('ji1z')+.25; goose_=A['js3z']-.08; where=A['jm6z']-.12; gone=E('jm6z')+.35; first=A['js4z']-.35; hi_=A['fi1z']-.1; had=A['jm7z']-.2; jokes=at('jm7z','he',1)-.1; every=at('jm7z','he',2)-.1; thing=at('jm7z','except')-.1
sing=S1-.35; nono=S1+HALF+.1; hum=S2-.35; know=A['ji3z']-.2; made=A['jm8z']-.2; two=at('jm8z','just')-.1; bad=A['ji4z']-.2; pct=A['jm9z']-.25; verse=A['js6z']-.6; none=A['jm10z']-.3; sad=A['js7z']-.45; page=at('js7z','one')-.15; you=A['js8z']-.45; last=E('js8z')+.35
def bushy(t,m,s,cam,o=.3,c={}): return svg(house12(0,sign=0)+tint(o+.12)+leafy(1010,'#3E7049','#2F5A3B')+m+s+leafy(1260)+tint(o*.55),cam=cam,**c)
def note_(t,a,x,y,n=4): return notes([(x+90*i+20*math.sin(t*4+i),y-170*((t-a-i*.55)%2.2)/2.2-30*(i%2),.8,-8+16*(i%2),max(0,min(1,(t-a-i*.55)*5))*(1-((t-a-i*.55)%2.2)/2.2)) for i in range(n) if t>a+i*.55])
def yard2(t,a,b,cam,over='',c={}): return svg(house12(0)+a+b+leafy(1690)+over,cam=cam,**c)
def frame(t):
    c=R.cap(t)
    if t<days:                                                                       # two boys, one bush
        z=(1.02,1.12,1.22)[(t>=stand1)+(t>=tues)]; cx=(560,480,620)[(t>=stand1)+(t>=tues)]; sh_=26*math.exp(-t*7)*math.sin(t*45)
        m=max__(300,170,mt=-.7,ml=-.9,mm=say(t,mk['jm1z'],'flat','flat'),mo=blink(t,[tues+.2])*.78,mb=8,mq=-8,mr=-3)+twigs(300,860); s=sam_(800,-10,book=0,mouth=say(t,mk['js1z'] if t<tues else mk['js2z'],'flat','flat' if t<tues else 'smile'),turn=.6,lx=.85,ly=0,o=.72 if t<tues else .9,by=8 if t<tues else -6,bq=-8 if t<tues else 0,rot=3)+twigs(800,820)
        return bushy(t,m,s,zoom(cx+sh_,980,z+.02*t),c=c)
    if t<lock:                                                                       # the rule of the day
        k=pop(t,days+.05); 
        if t<who_: return bushy(t,max__(540,170,mt=0,ml=0,mm=say(t,mk['jm2z'],'flat','flat'),mo=.72,mb=2,mq=6,mr=-2)+twigs(540,860),'',zoom(540,930,1.3+.03*(t-days)),c={**c,'top':card(10,22,k=k)})
        mi=standing_(560,1318,.31,mouth='smile',turn=0,lx=0,o=.9); return svg(house12(1,mi)+leafy(1560),top=card(10,22,k=k),cam=zoom(545,1010,1.25+.10*(t-who_)),**c)
    if t<runb:
        if t<doors: return svg(hallnight('5:00')+max__(540,150,mt=key(t,-.5,(lock+.9,.5,.2)),ml=key(t,-.8,(lock+.85,.8,.1)),mm=say(t,mk['jm3z'],'flat','smile'),mo=.95,mb=-6,mq=0,mr=0),cam=zoom(540,890,1.04+.05*(t-lock)),**c)
        return svg(schooldoors(sam_(540,40,book=0,wave=s5((t-doors-.25)/.3),mouth='smile',turn=0,lx=0,ly=0,o=.86,by=-4))+tint(.42),cam=zoom(540,960,.92+.22*s5((t-doors)/1.2)),**c)
    if t<live:
        if t<driver: return svg(g(morning(),f'translate({700-(t-runb)*1000:.0f} 0)')+speed(t,9)+runner(540,t)+tint(.3),cam=zoom(540,1000,.85),**c)
        s=sam_(540,0,book=0,pen=1,mouth='flat',turn=0,lx=0,ly=0,o=blink(t,[driver+.8])*.7,by=2,bq=0)+hat(540,872-8,0,1.1); al,ax,ay=reach('sam',540,0,-1,370,1330,GRD); ar,bx,by_=reach('sam',540,0,1,710,1330,GRS)
        s=g(s+wheel(540,1380,230)+al+ar+fist(ax,ay,60,SKS,.95,-1)+fist(bx,by_,-60,SKS,.95),'translate(540 700) scale(.78) translate(-540 -880)'); return svg(busfront(s,8*math.sin(t*40)*math.exp(-(t-driver)*5)),cam=zoom(540,880,.96+.16*s5((t-driver)/1.4)),**c)
    if t<opens: 
        m=max__(300,170,mt=key(t,-.3,(E('jm5z')-.05,-.7,.2)),ml=key(t,0,(E('jm5z')-.08,-.9,.1)),mm=say(t,mk['jm5z'],'flat','flat'),mo=.72,mb=3,mq=6,mr=-2)+twigs(300,860); s=sam_(800,-10,book=0,mouth='flat',turn=key(t,.1,(E('jm5z')-.05,.6,.2)),lx=key(t,0,(E('jm5z')-.08,.85,.1)),ly=0,o=.7,by=3,rot=2)+twigs(800,820); return bushy(t,m,s,zoom(550,980,1.02+.02*(t-live)),.2,c)
    if t<spy:                                                                        # there she is
        d=s5((t-opens)/.3); mi=standing_(560,1318,.31,mouth=say(t,mk['ji1z'],'smile','smile'),turn=key(t,-.7,(E('ji1z')+.02,.0,.2)),lx=key(t,-.8,(E('ji1z'),0,.1)),o=.95) if d>.3 else ''
        return svg(house12(max(.06,d),mi)+leafy(1560),cam=zoom(560,1000,1.55+.12*(t-opens)),**c)
    if t<first:                                                                      # the oldest trick there is
        out=s5((t-where-.12)/.35); up=s5((t-spy)/.2); r_=gone
        m=max__(300,170-60*up,mt=key(t,-.2,(where-.05,.75,.12),(r_+.35,-.6,.3)),ml=key(t,0,(where-.08,.95,.08),(r_+.3,-.9,.1)),mm=say(t,mk['jm6z'],'open' if t<goose_ else 'small','small') if t<r_+.5 else 'flat',mo=key(t,1.05,(where,1.25,.1),(r_+.55,.62,.15)),mb=key(t,-10,(where,-14,.1),(r_+.55,7,.15)),mq=5,mr=0)+twigs(300,800)
        s=''; pt=''
        if out<1:
            s=sam_(800+760*out,-70-60*math.sin(math.pi*out),book=0,mouth=say(t,mk['js3z'],'open','smile'),turn=key(t,.1,(goose_,.5,.1),(where+.05,-.6,.1)),lx=key(t,0,(goose_,.8,.1),(where,-.8,.1)),o=1.12,by=-12)+twigs(800+760*out,760)
            if t>=goose_ and t<where+.12: a_,hx,hy=reach('sam',800,-70,1,1010,1010,GRS); pt=a_+f'<path d="M{hx} {hy}L{hx+58} {hy-104}" stroke="{INK}" stroke-width="54"/><path d="M{hx} {hy}L{hx+58} {hy-104}" stroke="{SKS}" stroke-width="38"/>'+fist(hx,hy+6,20,SKS,.95)
        lv=''.join(bit(800+60*i*math.cos(i*2.1)+30*math.sin(t*5+i),760+520*max(0,t-where-.3)*(.6+.1*i)-60*i,40*i+t*90,1.) for i in range(6)) if t>where+.3 and t<first else ''
        return svg(house12(0,sign=0)+tint(.10)+leafy(1010,'#3E7049','#2F5A3B')+m+s+pt+leafy(1260)+lv,cam=zoom(560 if t<gone else 480,940,1.0 if t<gone else 1.0+.12*s5((t-gone)/.5)),**c)
    def sm(t,mo='smile',**k): return sam_(330,-20,book=0,mouth=mo,**{**dict(turn=-.5,lx=-.85,ly=0,o=.9,by=-6,rot=-2),**k})
    CK=lambda u=1:samcookie(330,-20,1,590,1300+160*(1-u))
    if t<had: 
        mi=mia_(860,60,mouth=say(t,mk['fi1z'],'soft','smile'),turn=key(t,-.2,(A['js4z']-.02,.6,.2)),lx=key(t,-.3,(A['js4z']-.05,.8,.1)),o=blink(t,[hi_+1.2])*1.0,by=-6,rot=2)
        return yard2(t,mi,sm(t,say(t,mk['js4z'],'smile','smile'))+CK(s5((t-at('js4z','want')+.1)/.25)),zoom(560,980,1.0+.02*(t-first)),memory(t,99,A['fi1z']+.15,x=840),c)
    if t<thing:                                                                      # everything I ever told him
        if t<jokes: return yard2(t,'',sam_(540,-20,book=0,mouth='smile',turn=-.45,lx=-.8,o=.86,by=-7,rot=-3)+samcookie(540,-20,1,650,1330),zoom(560,930,1.28+.05*(t-had)),'',c)
        if t<every: b=10*abs(math.sin((t-jokes)*9)); return yard2(t,mia_(860,60-b,mouth='open',turn=.4,lx=.5,o=.12,by=-12,rot=-5),sm(t)+CK(),zoom(560,960,1.06),memory(t,99,x=840),c)
        m=max__(540,170,mt=-.4,ml=key(t,-.8,(every+1.1,0,.12)),mv=key(t,0,(every+1.1,.8,.12)),mm=say(t,mk['jm7z'],'flat','flat'),mo=blink(t,[every+1.1])*.85,mb=-9,mq=13,mr=-2)+twigs(540,860); return svg(house12(0,sign=0)+leafy(1010,'#3E7049','#2F5A3B')+m+leafy(1330),cam=zoom(540,930,1.2+.05*(t-every)),**c)
    if t<sing: m=max__(540,170,mt=key(t,-.1,(thing,-.35,.2)),ml=key(t,0,(thing,-.7,.1)),mv=key(t,.8,(thing-.02,0,.1)),mm=say(t,mk['jm7z'],'flat','smile'),mo=1.05,mb=-9,mq=0,mr=0)+twigs(540,860); return svg(house12(0,sign=0)+leafy(1010,'#3E7049','#2F5A3B')+m+leafy(1330),cam=zoom(540,900,1.48+.06*(t-thing)),**c)
    if t<nono:                                                                       # their song
        if t<S1+ON[4]-.06: b=14*abs(math.sin((t-S1)*math.pi/.66)); return yard2(t,'',max__(540,130-b,mt=.35,ml=.7,mm=say(t,SN,'small'),mo=.9,mb=-10,mq=6,mr=4*math.sin((t-S1)*math.pi/.66))+twigs(540,820-b),zoom(540,930,1.12+.03*(t-sing)),note_(t,S1,640,700),c)
        tn=S1+ON[5]; pp=tn+.18; cl=key(t,1.,(pp+.15,0,.5)); mi=mia_(860,60,mouth='soft',turn=key(t,.6,(tn,-.75,.18)),lx=key(t,.8,(tn-.03,-.95,.08)),o=1.12,by=-10,rot=0)       # and she turns
        return yard2(t,mi,sm(t,'smile' if t<tn+.2 else 'small',col=cl,o=1.15 if t>tn else .9,by=-13 if t>tn else -6)+CK().replace(GRS,mix('#6E8A86',GRS,cl)).replace(SKS,mix('#C2A596',SKS,cl)),zoom(560,960,1.04),memory(t,pp,x=840)+note_(t,pp+.1,960,560,2),c)
    if t<hum: return yard2(t,'',sam_(540,-20,col=0,book=0,mouth=say(t,mk['js5z'],'small','flat'),turn=-.4,lx=-.8,ly=0,o=1.15,by=-12,bq=10,rot=0),zoom(540,900,1.4+.06*(t-nono)),'',c)
    if t<know:                                                                       # she knows it
        b=8*abs(math.sin((t-S2)*math.pi/.66)); return yard2(t,'',mia_(540,60-b,mouth='smile',turn=key(t,-.4,(S2+HALF+.05,-.1,.2)),lx=key(t,-.4,(S2+HALF+.05,0,.1)),ly=0,o=.12 if S2+.1<t<S2+HALF else 1.15,by=-9,rot=3*math.sin((t-S2)*math.pi/.66) if t>S2 else 0),zoom(540,1010,1.42+.03*(t-hum)),note_(t,S2,690,760),c)
    def duo(t,mia_k,max_k,cam,over=''): return yard2(t,mia_(270,60,**{**dict(turn=-.55,lx=-.75,o=1.0,by=-7,rot=-2),**mia_k}),max__(770,170,**{**dict(mt=.5,ml=.8,mm='smile',mo=.92,mb=-7,mq=4,mr=2),**max_k})+twigs(770,860),cam,over,c)
    if t<made: return yard2(t,'',mia_(540,60,mouth=say(t,mk['ji3z'],'small','soft'),turn=-.4,lx=-.7,ly=0,o=1.18,by=-14,bq=8,rot=0),zoom(540,1010,1.6+.06*(t-know)),'',c)
    if t<two: return duo(t,dict(mouth='soft'),dict(mm=say(t,mk['jm8z'],'soft','smile')),zoom(530,980,1.02+.03*(t-made)))
    if t<bad: return yard2(t,'',sam_(540,-20,col=.25,book=0,mouth='flat',turn=key(t,-.4,(two+.75,-.1,.3)),lx=key(t,-.8,(two+.7,0,.1)),ly=key(t,0,(two+.7,.8,.1)),o=blink(t,[two+.7])*.95,by=-10,bq=14),zoom(540,880,1.36+.10*(t-two)),'',c)
    if t<pct: return duo(t,dict(mouth='open' if t<A['ji4z']+.55 else say(t,mk['ji4z'],'open','smile'),o=.12 if t<A['ji4z']+.6 else .95,by=-11,rot=-4 if t<A['ji4z']+.6 else 0),dict(mo=.8),zoom(530,980,1.06))
    if t<verse:
        k=pop(t,pct+.05); n=22+int(4*s5((t-pct-.4)/.7)+.01); return yard2(t,'',max__(540,150,mt=0,ml=0,mm=say(t,mk['jm9z'],'smile','smile'),mo=.85,mb=-5,mq=-6,mr=key(t,0,(at('jm9z','i'),-4,.2)))+twigs(540,840),zoom(540,930,1.24+.03*(t-pct)),'',{**c,'top':card(10,n,k=k)})
    if t<none:                                                                       # behind him
        s=sam_(810,-20,col=1,book=0,mouth=say(t,mk['js6z'],'flat','flat'),turn=.45,lx=.7,ly=0,o=.86,by=-8,bq=13); m=max__(270,170,mt=.1,ml=key(t,.2,(A['js6z']+.35,-.95,.1)),mm='smile' if t<A['js6z']+.45 else 'flat',mo=key(t,.85,(A['js6z']+.35,1.05,.1)),mb=-6,mq=2,mr=0)+twigs(270,860)
        return yard2(t,s,m,zoom(540,970,1.0+.03*(t-verse)),'',c)
    if t<sad: return yard2(t,'',max__(540,150,mt=-.45,ml=-.75,mm=say(t,mk['jm10z'],'flat','smile') if t<E('jm10z')+.5 else 'flat',mo=.92,mb=key(t,-4,(E('jm10z')+.5,-9,.2)),mq=key(t,-4,(E('jm10z')+.5,9,.2)),mr=0)+twigs(540,840),zoom(540,900,1.4+.04*(t-none)),'',c)
    if t<page: return yard2(t,'',sam_(540,-20,book=0,mouth=say(t,mk['js7z'],'flat','soft'),turn=key(t,.35,(at('js7z','cut')-.1,.1,.4)),lx=key(t,.6,(at('js7z','cut')-.1,0,.12)),ly=key(t,0,(at('js7z','cut')-.1,.8,.12)),o=blink(t,[at('js7z','cut')-.1])*.86,by=-9,bq=13,rot=-2),zoom(540,880,1.36+.05*(t-sad)),'',c)
    if t<you:                                                                        # and three kids on it
        me=at('js7z','and',1)-.05; w=5+sum(t>=x[1]-.05 for x in R.words('js7z')[5:]); u=s5((t-me)/1.1)
        return svg(wood('#8A6A50','#6E5240')+verse2(w,1),cam=zoom(540+190*u,900+260*u,1.0+.55*u,540,860),**(c if u<.02 else dict(cap='')))
    if t<last: return yard2(t,'',sam_(540,-20,book=0,mouth=say(t,mk['js8z'],'flat','flat'),turn=.3,lx=.5,ly=0,o=blink(t,[you+.3])*.95,by=-9,bq=15,rot=0),zoom(540,870,1.5+.07*(t-you)),'',c)
    return yard2(t,'',max__(540,150,mt=-.35,ml=key(t,-.75,(last+1.0,0,.12)),mv=0,mm='small',mo=blink(t,[last+1.0])*1.15,mb=-11,mq=13,mr=0)+twigs(540,840),zoom(540,880,1.4+.32*s5((t-last)/2.6)),'',c)
def sound():
    m=Mix(T); raw={}
    for n,a in A.items(): m.voice(n,a,.095 if n[:3] not in('js1','jm1','js2') else .08)
    def clip(n,a,s=0,e=None,rms=.08,fade=.05):
        x=np.fromfile(V+n+'.f32',np.float32).astype(float); q=rms/np.sqrt((x[np.abs(x)>.02]**2).mean()); x=x[int(s*SR):int(e*SR) if e else None]*q; k=int(fade*SR); x=x.copy(); x[-k:]*=np.linspace(1,0,k); m.put(x,a)
    clip('song',S1,0,HALF,.095,.06); clip('hum',S2,0,HALF,.08,.12)
    rustle=lambda a,g=.09:[m.scratch(a,a+.16,g),m.whoosh(a,.22,.05,3000)]
    rustle(.0); rustle(stand1); rustle(tues,.06); m.boom(days,.24); m.blip(days+.08,.06)
    for k in (who_,lock,live,spy,had,every,thing,know,made,bad,verse,none,sad): m.whoosh(k-.05,.18,.03,2600)
    m.boom(doors,.34); m.ding(doors+.4,.03)
    a=runb
    while a<driver: m.thud(a,.09); a+=math.pi/13
    m.boom(driver,.36); m.honk(driver+.25,.07,330,.16); m.honk(driver+.45,.07,330,.2)
    m.thud(opens+.02,.22); m.tick(opens,0,.10); u=m.U(.3); m.put(np.sin(2*np.pi*(500*u+500*u*u))*np.sin(np.pi*u/.3),opens+.05,.012)
    rustle(spy,.08); rustle(where+.12,.12); m.whoosh(where+.1,.3,.09,2200)
    for i in range(4): m.thud(where+.35+.17*i,.12*(1-.18*i))
    m.thud(gone+.35,.14); m.blip(A['fi1z']+.15,.04); m.tick(jokes,1,.05); m.boom(thing,.22)
    tn=S1+ON[5]; m.whoosh(tn,.18,.06,2800); m.thud(tn+.2,.2); m.tick(tn+.2,1,.12); u=m.U(.8); m.put(np.sin(2*np.pi*(820*u-380*u*u))*np.sin(np.pi*u/.8),nono+.05,.03)
    m.boom(two,.16); m.blip(pct+.1,.06)
    for i in range(4): m.ding(pct+.55+.13*i,.03+.006*i)
    d=T-sad; u=m.U(d)
    for f,g_ in ((174.6,.012),(261.6,.008),(207.7,.008)): m.put(np.sin(2*np.pi*f*u)*np.minimum(1,u/1.)*np.minimum(1,(d-u)/.6),sad,g_)
    m.scratch(page,page+.2,.05); m.boom(at('js7z','me')-.02,.26); m.boom(last,.36); return m.out
K='stand1 tues days who_ lock doors runb driver live opens spy goose_ where gone first hi_ had jokes every thing sing nono hum know made two bad pct verse none sad page you last'.split()
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills': json.dump([frame(float(x)) for x in sys.argv[2].split(',')],open('/tmp/q.json','w'))
    else:
        N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': w=int(sys.argv[2]); n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            print({k:round(globals()[k],2) for k in K}); z=[0]+[globals()[k] for k in K]+[T]
            print(','.join(f'{(a+(b-a)*.6):.2f}' for a,b in zip(z,z[1:])))
