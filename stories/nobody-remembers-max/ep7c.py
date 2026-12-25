"""Episode 7, third cut: the chase. "Morning, Max" comes first, and every answer is a bigger question. Uses only voice lines already recorded."""
from props7c import *; from show import *; import sys
R=Track('wa1z xb1z xb2z ca1z ca2z xb4z ca3z ca4z cb1z ca5z cb2z cb1y t7z wa2z xb5z'.split()); A=R.A; E=R.end; at=R.at
def after(n,p,k): R.put(n,E(p)+k)
R.put('wa1z',.22); after('xb1z','wa1z',.12); after('xb2z','xb1z',.45); after('ca1z','xb2z',.15); after('ca2z','ca1z',.12); after('xb4z','ca2z',.12); after('ca3z','xb4z',.2)
turn=E('ca3z')+.6; R.put('ca4z',turn+2.3); after('cb1z','ca4z',.12); after('ca5z','cb1z',.12); after('cb2z','ca5z',.25); after('cb1y','cb2z',.95)
chase=E('cb1y')+.55; R.put('t7z',chase+4.7); after('wa2z','t7z',1.35); after('xb5z','wa2z',.55); T=E('xb5z')+1.1
BLUE,GRN='#9CCBFF','#9BE8C0'; C=R.captions({k:BLUE if k[:2]=='cb' else GRN if k[0]=='w' else '#fff' for k in A})
mk={n:R.mouths(n,r) for n,r in (('xb1z','flat'),('xb2z','small'),('xb4z','open'),('cb1z','none'),('ca5z','open'),('cb2z','smile'),('cb1y','none'),('wa2z','smile'))}
def zoom(x,y,z,sx=540,sy=800): return (x-sx/z,y-sy/z,z)
wait=A['xb2z']-.1; night_=A['ca1z']-.08; three=at('ca1z','three')-.05; even=at('ca1z','even')-.06; nob=A['ca2z']-.06; hey=A['xb4z']-.08; run=A['ca3z']-.08; gone=at('ca3z','and')-.05; note=at('ca3z','all')-.05
look=turn; back=turn+.55; bus=back+.75; ask=A['ca4z']-.12; pt=A['ca5z']-.08; hi=A['cb2z']-.15; blank=A['cb1y']-.55; stare=E('cb1y')+.05
r2=chase+.75; por=chase+1.5; keyup=por+.75; home=chase+3.2; cups=A['t7z']-.12; mir=E('t7z')+.15; pops=mir+.5; talk=A['wa2z']-.12; who=A['xb5z']-.1; why=at('xb5z','and')-.08
def hook():
    L=lambda y,s,col:f'<text x="540" y="{y}" text-anchor="middle" font-family="PX" font-size="70" fill="{col}">{s}</text>'
    return f'<g><rect x="70" y="96" width="940" height="226" rx="40" fill="#14122A" stroke="#FF4A4A" stroke-width="8"/>{L(192,"EVERYONE FORGETS ME","#fff")}{L(282,"EVERY NIGHT AT 3:03","#FF6A5E")}</g>'
def chip(s,k,w=860): return f'<g transform="translate(540 210) scale({k})"><rect x="{-w/2}" y="-76" width="{w}" height="146" rx="34" fill="#14122A" stroke="#FFD766" stroke-width="7"/><text y="30" text-anchor="middle" font-family="PX" font-size="72" fill="#FFD766">{s}</text></g>' if k>0 else ''
B=bird(540,718,.95)
def street(dx=0,dy=-60): return g(morning(),f'translate({dx} {dy})')
def frame(t):
    c=R.cap(t)
    if t<wait:                                                                       # somebody knows his name
        x=90+(t*760); e=E('xb1z'); m=seated(mt=-.35,ml=.1,mv=.9,mm=say(t,mk['xb1z'],'flat','flat'),mo=.7 if t<e+.15 else 1.12,mb=key(t,2,(e+.15,-8,.12)),mq=6,mr=-3)
        return svg(morning()+(passing(x,t) if x<1500 else '')+curb()+m+bird(352,572,.95),top=hook(),cam=zoom(352,1000,.98+.04*t,540,985),**c)
    if t<night_:
        m=seated(mt=-.3,ml=0,mv=0,mm=say(t,mk['xb2z'],'flat','small'),mo=1.14,pr=.6,mb=-14,mq=4,mr=1); return svg(morning()+curb()+m+bird(352,572,.95),top=hook(),cam=zoom(352,800,1.4+.35*s5((t-wait)/.2),540,985),**c)
    if t<nob:                                                                        # 3:03
        g_=t>=three; of=t-three; u=1-s5((of-.35)/.4) if g_ else 1; dk=.9 if 0<=of<.14 else .25*(1-s5((of-.14)/.5)) if g_ else 0; cl=t>=even
        mo=mom_(800-130*u,200,wm='flat' if g_ else 'soft',wt=.7,wl=.9,wv=0,wr=2+9*u,wo=1.05 if g_ else -1,wb=-5,wq=-2 if g_ else 9)
        m=max__(300+90*u,130,mt=.6,ml=.8,mv=.1,mm='flat' if of>.4 else 'soft',mo=.95 if of>.2 else -1,mb=-4,mq=9,mr=5+8*u)
        ar=limb([(930-50*u,1390),(900-60*u,1530),(860-400*u,1500-50*u+260*(1-u))],MB,104,1)+fist(850-440*u,1494-58*u+260*(1-u),-78,MS,HAND['mom']) if u>.02 else ''
        return svg(nightkit()+mo+m+ar+ktable(1560)+night(dk),top=clk7('3:03' if g_ else '3:02','#FF4A4A' if g_ else '#FFB65C',1),cam=zoom(760,900,1.6,540,840) if cl else zoom(505,960,1.2+.04*(t-night_),540,840),**c)
    if t<hey:                                                                        # so nobody should
        m=seated(mt=key(t,-.3,(at('ca2z','should')-.05,.75,.2)),ml=key(t,0,(at('ca2z','should')-.08,.95,.1)),mv=0,mm='small',mo=1.08,mb=-10,mq=6,mr=2)
        return svg(morning()+curb()+m+bird(352,572,.95),cam=zoom(352,800,1.7+.12*(t-nob),540,860),**c)
    if t<run:                                                                        # hey!
        q=s5((t-hey)/.18); m=max__(300,40+500*(1-q),mt=.7,ml=.9,mv=0,mm='ah' if t<at('xb4z','hey')+.42 else say(t,mk['xb4z'],'open','small'),mo=1.1,mb=-10,mq=-2,mr=6)
        return svg(street(0,-80)+m+(bird(300,609,.95,1,40*max(0,math.sin((t-hey)*9))*(t<hey+.7),1,wing=.8*(t<hey+.7)) if q>.9 else '')+ghost(860+90*(t-hey),1010-12*abs(math.sin(t*9)),k=1.25-.12*(t-hey)),cam=zoom(560,960,1.0+.05*(t-hey),540,860),**c)
    if t<gone: return svg(street(-900*(t-run),0)+speed(t)+runner(500,t),cam=zoom(500,1000,.9,540,900),**c)
    if t<note:                                                                       # he was gone
        a=gone+.45; m=max__(540,150,mt=key(t,-.6,(a,.6,.2)),ml=key(t,-.9,(a-.03,.9,.1)),mv=0,mm='small',mo=1.05,mb=-9,mq=6,mr=key(t,-3,(a,3,.2))); return svg(street(-300)+m+B,cam=zoom(540,960,1.12,540,840),**c)
    if t<look: return svg(morning()+pole()+pencilnote(540,760,-3,1.1),cam=zoom(540,780,.95+.35*s5((t-note)/1.4),540,840),**c)
    if t<back:                                                                       # turn around
        m=max__(540,150,mt=key(t,-.5,(look+.12,.7,.25)),ml=key(t,-.6,(look+.08,.95,.12)),mv=0,mm='flat',mo=key(t,.8,(look+.2,1.15,.1)),mb=-11,mq=4,mr=key(t,-4,(look+.12,4,.25))); return svg(street(-100)+m+B,cam=zoom(540,960,1.3,540,840),**c)
    if t<ask:                                                                        # across the street, then a bus
        bx=1500-(t-bus)*6600; sm=samback(480,1770) if t<bus+.36 else ''
        return svg(morning()+sm+curb()+(g(bus7(0),f'translate({bx:.0f} -720) scale(1.35)') if -4000<bx<1500 else ''),cam=zoom(480,900,.72+.03*(t-back),540,900),**c)
    if t<pt:                                                                         # everybody can see him but her
        mi=mia_(400,60,mouth=say(t,mk['cb1z'],'none','none'),turn=.1,lx=-.2,ly=0,o=blink(t,[ask+.9]),by=-5,bq=6,rot=key(t,2,(A['cb1z'],-5,.25)))
        return svg(street(-200)+hiding(790+30*s5((t-ask)/.5),-60)+mi,cam=zoom(560,1080,1.12+.03*(t-ask),540,860),**c)
    if t<hi:
        q=s5((t-pt)/.14); m=max__(480,150,mt=.5,ml=.8,mv=0,mm=say(t,mk['ca5z'],'open','ah'),mo=1.15,mb=-13,mq=-3,mr=4)
        return svg(street(-100)+m+bird(480,718,.95)+limb([(760,2100),(860,1700),(880,1420-60*q)],MC,108)+palm(884,1330-60*q,10,MSK,1.05),cam=zoom(540,960,1.25+.12*q,540,840),**c)
    if t<blank:                                                                      # oh! hi
        mi=mia_(400,60,mouth=say(t,mk['cb2z'],'smile','smile'),turn=.9,lx=.95,ly=-.2,o=1.05,by=-8,bq=0,rot=5)
        return svg(street(-200)+hiding(850,-60,60)+mi,cam=zoom(560,1080,1.15,540,860),**c)
    if t<stare:                                                                      # what guy?
        mi=mia_(400,60,mouth=say(t,mk['cb1y'],'none','none'),turn=key(t,.9,(blank+.05,.0,.2)),lx=key(t,.95,(blank,-.2,.1)),ly=0,o=blink(t,[blank+.12]),by=-5,bq=7,rot=key(t,5,(A['cb1y'],-6,.25)))
        return svg(street(-200)+mi,top=chip('ONE SECOND LATER',pop(t,blank),900),cam=zoom(500,1080,1.2,540,860),**c)
    if t<chase:
        m=max__(540,150,mt=0,ml=0,mv=0,mm='flat',mo=blink(t,[stare+.22])*1.05,mb=-10,mq=7,mr=0); return svg(street(-100)+m+B,cam=zoom(540,880,1.6,540,860),**c)
    if t<r2: return svg(street(400-1000*(t-chase),0)+speed(t)+runner(560,t,'sam'),cam=zoom(560,1000,.9,540,900),**c)
    if t<por: return svg(street(200-1000*(t-r2),0)+speed(t)+runner(480,t),cam=zoom(480,1000,.9,540,900),**c)
    if t<home:                                                                       # he knows where the key is
        l=s5((t-por-.25)/.35); k=t>=keyup; u=s5((t-keyup)/.4)
        return svg(porch(l,0 if k else 1,(700-60*u,1390-60*l-200*u)),cam=zoom(540,1100,1.0+.12*s5((t-por)/1.7),540,960),**c)
    if t<cups:                                                                       # it is his own
        m=max__(540,150,mt=.1,ml=0,mv=0,mm='small',mo=1.16,pr=.7,mb=-14,mq=6,mr=0); return svg(street(-100)+m+B,top=chip("THAT'S MY HOUSE",pop(t,home+.1),860),cam=zoom(540,900,1.3+.3*s5((t-home)/.25),540,960),**c)
    if t<mir: return svg(bathroom()+counter()+cupset(3),cam=zoom(540,1150,1.15+.14*(t-cups)/2.6,540,900),**c)
    mx=lambda **k:max__(330,260,**k)+bird(330,830,.95)
    if t<talk:                                                                       # in the mirror
        if t<pops: return svg(mirror(max__(330,260,mt=-.2,ml=0,mv=.3,mm='flat')+bird(330,830,.95)),cam=zoom(540,850,1.1,540,860),**c)
        r=520*(1-s5((t-pops)/.2)); fr=pops+.45
        return svg(mirror(brushing(700,t,20+r,mouth='flat',turn=.2,lx=-.5)+mx(mt=key(t,-.2,(fr,.7,.12)),ml=key(t,0,(fr-.04,.95,.08)),mm='flat' if t<fr else 'ah',mo=key(t,.9,(fr,1.18,.1)),mb=key(t,0,(fr,-13,.1)))),cam=zoom(540,850,1.1,540,860),**c)
    if t<who:                                                                        # you've got a bird on your head
        return svg(mirror(sam_(700,20,book=0,mouth=say(t,mk['wa2z'],'soft','smile'),turn=-.4,lx=-.8,ly=-.3,o=blink(t,[talk+1.1]),by=-5,rot=-4)+mx(mt=.6,ml=.9,mm='flat',mo=1.1,mb=-10)),cam=zoom(620,850,1.28,540,860),**c)
    if t<why: return svg(mirror(brushing(700,t,20,mouth='flat',turn=.1,lx=0)+mx(mt=0,ml=0,mv=0,mm='flat',mo=1.05,mb=-8,mq=8)),cam=zoom(470,870,1.3+.15*(t-who),540,860),**c)
    u=s5((t-why)/2.4); return svg(formica().replace('#E9DEC4','#C5E3DD').replace('#D3C5A4','#AFD3CC')+samsbook(560,880,1.0),cam=zoom(540+46*u,900-110*u,1.0+.7*u,540,860),**c)   # his notebook, the same S
def sound():
    m=Mix(T)
    for n,a in A.items(): m.voice(n,a,.105 if n in('xb4z','ca5z') else .095)
    def chirp(a,g_=.03,n=2):
        for i in range(n): u=m.U(.09); m.put(np.sin(2*np.pi*(3000*u+9000*u*u*(1 if i%2 else -1)))*np.sin(np.pi*u/.09),a+.13*i,g_)
    def feet(a,b,r=13.,g_=.09):
        while a<b: m.thud(a,g_); a+=math.pi/r
    feet(.05,1.5,7.4,.08); m.boom(wait,.28); chirp(wait+.1); m.boom(three,.32); m.whoosh(even-.05,.2,.05,2600); m.whoosh(hey-.05,.22,.06,2400); chirp(hey+.15,.03,3)
    feet(run,gone); m.whoosh(run,.4,.05,2200); m.whoosh(gone-.05,.2,.05,2600); m.thud(note,.2); m.scratch(note+.05,note+.3,.02); m.whoosh(look+.05,.25,.05,2800); m.boom(back,.26)
    m.whoosh(bus-.25,1.2,.12,700); m.honk(bus-.1,.05,230,.45); m.whoosh(pt-.05,.2,.05,2600); m.ding(hi,.03); m.tick(blank,1,.08); m.ding(blank+.02,.03); m.boom(stare,.2)
    feet(chase,por,13.,.1); m.whoosh(chase,.35,.05,2200); m.whoosh(r2-.05,.3,.05,2400); m.scratch(por+.25,por+.6,.03); m.ding(keyup+.05,.04); m.boom(home,.34)
    for w_,k in (('three',0),("one's",0),("one's",1)): m.tick(at('t7z',w_,k),1,.06)
    m.scratch(pops+.1,talk-.1,.03); m.boom(pops+.42,.26); chirp(talk+1.0); m.scratch(who,why-.1,.016); m.boom(why,.3); m.boom(E('xb5z')+.2,.3); return m.out
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='stills': json.dump([frame(float(x)) for x in sys.argv[2].split(',')],open('/tmp/q.json','w'))
    else:
        N_=int(T*F)
        if len(sys.argv)>1 and sys.argv[1]=='part': w=int(sys.argv[2]); n=int(sys.argv[3]); json.dump([frame(k/F) for k in range(N_*w//n,N_*(w+1)//n)],open(f'/tmp/e2_{w}.json','w'))
        else:
            sound().astype(np.float32).tofile('/tmp/e2.f32'); print('T',round(T,2),N_,{k:round(v,2) for k,v in A.items()})
            K='wait night_ three even nob hey run gone note look back bus ask pt hi blank stare chase r2 por keyup home cups mir pops talk who why'.split(); print({k:round(globals()[k],2) for k in K}); z=[0]+[globals()[k] for k in K]+[T]
            print(','.join(f'{(a+(b-a)*.55):.2f}' for a,b in zip(z,z[1:])))
