"""The cast and the places of Nobody Remembers Max. Everything is drawn here once and reused by every episode."""
import math; from types import SimpleNamespace as N
import toon3 as t3; from toon3 import sh,eye2,brow,INK,SH,DK,MM,WM
from faces import mf,wf
DEF=dict(t=0,cap='',capc='#fff',cx=0,cy=0,fx=0,fy=0,z=1,sx=0,sy=0,sr=0,dk=0,phone=0,shf=0,pol=0,clock='',ck=0,cs=1,cc='#fff',mB='',wB='',mx=0,my=0,mr=2,mt=.4,mp=0,mh=0,ml=.4,mv=0,mo=.95,mb=0,mq=2,mm='flat',wx=0,wy=0,wr=2,wt=.5,wp=.1,wh=0,wl=.6,wv=.1,wo=.95,pr=1,wb=0,wq=2,wm='smile',pa=0,parts=1)
def parts(**k): return t3.scene(N(**{**DEF,**k}))
def g(x,tr): return f'<g transform="{tr}">{x}</g>'
def cloud(c,col,shade=''):
    d=''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in c)
    return f'<g fill="{INK}" stroke="{INK}" stroke-width="12">{d}</g><g fill="{col}">{d}</g>{shade}'
def head(x,y,rot=0,k=1.1,flip=0,face=wf,skin='#A9694A',iris='#4A2C1C',back='',front='',brc='#2A1A22',turn=.5,lx=.5,ly=0,o=.95,mouth='smile',by=0,bq=2,pitch=0,ear=True,blush='#C2504E',extra='',id='h',lash=1,pr=1):
    D=turn*14; F=-1 if flip else 1
    e=sh(id+'e','M-94 -18 C-120 -40 -142 -16 -134 14 C-128 40 -112 58 -94 48Z',skin,'') if ear else ''
    la=f'<path d="M-54 8l-12 -9M103 6l9 -8" stroke="{INK}" stroke-width="5.5"/>' if lash else ''
    return f'''<g transform="translate({x} {y}) scale({F*k} {k}) rotate({rot} 0 170)">{back}{e}
    {sh(id+'f',face,skin,f'<path d="M-140 -130 L140 -130 V-70 C80 -84 0 -66 -76 -30 C-80 20 -64 78 -8 112 C30 126 64 122 94 96 L110 200 H-140Z" fill="#5A2050" opacity=".2"/><ellipse cx="-44" cy="58" rx="26" ry="13" fill="{blush}" opacity=".28"/><ellipse cx="104" cy="54" rx="15" ry="11" fill="{blush}" opacity=".28"/>')}
    <g transform="translate({D} {pitch*7})">{eye2(-22,12,62,iris,lx,ly,o,id+'1',1,pr)}{eye2(78,10,49,iris,lx,ly,o,id+'2',2,pr)}{la}<path d="M44 40 C52 49 57 56 51 61 C47 64 41 63 38 61" fill="none" stroke="#6E3530" stroke-width="5.5"/><g transform="translate(0 -14)">{MM[mouth]}</g></g>
    {front}<g transform="translate({D} {by})">{brow(-22,-32,54,-bq,brc)}{brow(78,-34,40,bq*.8,brc)}</g><g transform="translate({D} 0)">{extra}</g></g>'''
def bust(c1,c2,skin,collar,id='b',x=0,y=0,neck=780):
    """shoulders for anybody but Max, facing us"""
    return g(f'''{sh(id+'n',f'M286 {neck} H424 L432 1090 L276 1090Z',skin,f'<path d="M260 {neck-20} H450 V{neck+160} L280 {neck+120}Z" {DK}/>')}
    {sh(id+'b','M44 1900 V1440 C48 1250 90 1120 214 1064 C262 1040 280 1030 288 1010 C310 1080 400 1080 422 1010 C440 1034 470 1046 510 1066 C600 1120 640 1250 646 1440 V1900Z',c1,f'<path d="M430 1000 C420 1200 470 1300 470 1900 H700 V1000Z" {SH}/>')}{collar}''',f'translate({x} {y})')
CURL=[(-150,-40,46),(-168,-110,52),(-140,-180,56),(-80,-232,56),(-8,-250,58),(64,-236,54),(122,-190,50),(150,-126,44),(150,-60,34),(-158,28,40),(-140,82,34)]
FRONT=[(-108,-96,40),(-76,-140,42),(-24,-162,40),(28,-164,38),(74,-144,34),(108,-108,28),(-118,-46,28)]
def mia(x,y,flip=1,id='mia',**k):
    hi=''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="none" stroke="#6B4256" stroke-width="7" stroke-dasharray="{r*1.1} 400" transform="rotate(200 {a} {b})"/>' for a,b,r in [(-140,-180,34),(-80,-232,34),(-8,-250,36),(64,-236,32),(-76,-140,24),(28,-164,22)])
    p=f'<g transform="rotate(-24 -100 -120)"><rect x="-128" y="-134" width="56" height="20" rx="8" fill="#FFC94A" stroke="{INK}" stroke-width="5"/></g>'
    return head(x,y,flip=flip,id=id,back=cloud(CURL,'#33212F'),front=cloud(FRONT,'#3E2838',hi)+p,extra='<g fill="#7A4332"><circle cx="8" cy="50" r="3.4"/><circle cx="20" cy="58" r="3.4"/><circle cx="70" cy="50" r="3.4"/><circle cx="82" cy="56" r="3"/></g>',**{**dict(skin='#B8764F',iris='#4A2A18'),**k})
def mia_body(x=0,y=0,id='mib',flip=1):
    c=f'''{sh(id+'t','M262 1050 C300 1100 410 1100 448 1050 L470 1900 H240Z','#F6E3C5',f'<path d="M240 1150h230v34h-230zM240 1226h230v34h-230zM240 1302h230v34h-230zM240 1378h230v34h-230zM240 1454h230v34h-230z" fill="#E2674E"/><path d="M400 1000 V1900 H520 V1000Z" {SH}/>')}
    <path d="M288 1010 C262 1040 240 1056 214 1064 C236 1130 250 1200 254 1260 L300 1090Z M422 1010 C446 1040 470 1052 510 1066 C486 1130 470 1200 464 1260 L410 1090Z" fill="#3E9C97" stroke="{INK}" stroke-width="6"/>'''
    b=bust('#2F827F','',"#B8764F",c,id)
    return g(b,f'translate({x} {y})') if not flip else g(b,f'translate({x+710} {y}) scale(-1 1)')
def teacher(x,y,**k):
    gl=f'<g fill="#CFE6F5" fill-opacity=".25" stroke="{INK}" stroke-width="7"><circle cx="-22" cy="12" r="41"/><circle cx="80" cy="10" r="34"/><path d="M19 8 Q32 0 46 8M-63 6 L-100 -4" fill="none"/></g>'
    bk=sh('tb1','M-116 66 C-150 20 -158 -70 -124 -112 L-60 40Z','#8C8794','')
    fr=sh('tf1','M-116 30 C-142 -20 -142 -80 -120 -116 C-112 -90 -104 -70 -94 -52 C-98 -20 -100 6 -104 30Z','#A5A0AC','')+f'<path d="M-40 -168 C0 -196 50 -190 78 -160" fill="none" stroke="#8C8794" stroke-width="9"/>'
    return head(x,y,face=mf,skin='#D9A07C',iris='#4F6B52',back=bk,front=fr,brc='#77727F',lash=0,extra=gl,id='tch',**k)
def teacher_body(x=0,y=0):
    c=f'''{sh('tcs','M262 1034 L356 1120 L448 1034 L470 1900 H240Z','#EFE9DD','')}{sh('tie','M334 1110 H378 L372 1150 L396 1420 L356 1470 L318 1420 L342 1150Z','#B5473C','<path d="M300 1200l110 -40v26l-110 40zM300 1290l110 -40v26l-110 40zM300 1380l110 -40v26l-110 40z" fill="#E9B44C"/>',5)}<path d="M288 1010 L356 1120 L300 1170 L262 1040Z M422 1010 L356 1120 L412 1170 L450 1040Z" fill="#FBF6EC" stroke="{INK}" stroke-width="6"/>'''
    return bust('#5B7A56','',"#D9A07C",c,'tcb',x,y)
def max_(x=0,y=0,arm='',**k):
    """Max from the chest up, anywhere"""
    p=parts(**k); return g(g(p.max_body.replace('1540','2300').replace('1550','2300'),k.get('mB',''))+p.max_head,f'translate({x} {y})')
DAY=[('#3E5F78','#86B0B4'),('#232A50','#54648C'),('#141A40','#8CC4E8'),('#474C8C','#FFF0CC'),('#2B2E5C','#8FA88A'),('#1D1F45','#6D8F72')]
def kitchen(p,day=0):
    b=p.bg
    if day:
        for a,c in DAY: b=b.replace(a,c)
        i=b.index('<circle cx="150" cy="250"'); j=b.index('</g>',i)+4; b=b[:i]+'<circle cx="190" cy="300" r="46" fill="#FFF8DC"/>'+b[j:]
        # window light falling across the wall
        b+='<path d="M476 174 L1080 760 V1500 H620 L476 596Z" fill="#FFF0C0" opacity=".16"/>'
    return b
def cake(lit=1,lean=0,x=540,y=1590,k=1.):
    c=''.join(f'<rect x="{a-8}" y="-262" width="16" height="66" rx="4" fill="{q}" stroke="{INK}" stroke-width="5"/>'+(f'<path d="M{a} -330 C{a+18} -300 {a+16} -274 {a} -270 C{a-16} -274 {a-18} -300 {a} -330Z" transform="rotate({lean} {a} -266)" fill="#FFC94A" stroke="#F08A2A" stroke-width="5"/>' if lit else '') for a,q in [(-120,'#7EC4CF'),(-60,'#F6D860'),(0,'#F28FA0'),(60,'#7EC4CF'),(120,'#F6D860')])
    return f'''<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="6" rx="262" ry="30" fill="#251C4A" opacity=".45"/><ellipse cx="0" cy="-6" rx="240" ry="28" fill="#E9E4EE" stroke="{INK}" stroke-width="6"/>{c}
    {sh('ck1','M-190 -180 V-30 C-190 0 190 0 190 -30 V-180Z','#F7E3C4',f'<path d="M-200 -108 C-100 -92 100 -92 200 -108 V-84 C100 -68 -100 -68 -200 -84Z" fill="#E88A9A"/><path d="M60 -200 H210 V20 H90Z" {SH}/>')}
    {sh('ck2','M-198 -186 C-198 -222 198 -222 198 -186 V-150 C186 -118 166 -120 156 -148 C146 -126 122 -124 112 -146 C96 -106 72 -110 62 -142 C46 -122 22 -124 12 -144 C-6 -108 -34 -108 -46 -142 C-60 -124 -84 -124 -94 -146 C-110 -112 -136 -114 -146 -148 C-160 -124 -188 -124 -198 -150Z','#FFFFFF',f'<path d="M80 -230 H210 V-90 H100Z" {SH}/>')}
    <text x="0" y="-36" text-anchor="middle" font-family="PX" font-size="50" fill="#2F6FB5" stroke="#fff" stroke-width="7" paint-order="stroke">HAPPY B-DAY MAX</text></g>'''.replace('font-size="50"','font-size="35"')
def slice_(k=1.,x=540,y=1000):
    fr=''.join(f'<circle cx="{-150+(i*53)%310}" cy="{-150+(i*37)%190}" r="{3+i%4}" fill="#fff" opacity=".8"/>' for i in range(26))
    return f'''<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="96" rx="290" ry="52" fill="#DCE8F4" stroke="{INK}" stroke-width="7"/><ellipse cx="0" cy="88" rx="210" ry="32" fill="#C4D6E8"/>
    {sh('sl1','M-210 -60 L190 -40 V90 C100 120 -120 112 -210 84Z','#F2DDC0','<path d="M-220 0 L200 18 V44 L-220 26Z" fill="#DD8597"/><path d="M-220 60 L200 70 V120 H-220Z" fill="#5A2050" opacity=".12"/>',7)}
    {sh('sl2','M-216 -62 C-120 -150 40 -170 196 -40 V-8 C176 14 160 6 150 -12 C128 12 104 8 92 -14 C66 14 44 8 30 -18 C6 8 -20 4 -34 -22 C-60 6 -84 0 -96 -24 C-124 2 -150 -6 -160 -28 C-180 -8 -210 -12 -216 -30Z','#FFFFFF','<path d="M-220 -40 C-100 -60 60 -50 200 -20 V20 H-220Z" fill="#8FB4DA" opacity=".35"/>',7)}
    <text x="-6" y="-58" text-anchor="middle" font-family="PX" font-size="78" fill="#2F6FB5" transform="rotate(3) skewX(-12)">Max</text>{fr}</g>'''
def hall(shift=0,sam=0,tone=('#4E9AA0','#F0DFC0')):
    L=''.join(f'<g transform="translate({x} 0)"><rect x="0" y="380" width="172" height="1240" fill="{tone[0]}" stroke="{INK}" stroke-width="6"/><path d="M46 460h80M46 490h80M46 520h80" stroke="#2C6167" stroke-width="10"/><rect x="132" y="900" width="18" height="70" rx="8" fill="#E8D9A8" stroke="{INK}" stroke-width="4"/><rect x="56" y="580" width="60" height="38" rx="5" fill="#F3EAD2"/></g>' for x in range(int(-172+shift%172),1100,172) if not (sam and 330<x<600))
    dr=f'<g transform="translate(-62 0)"><rect x="548" y="350" width="196" height="1270" fill="#D9C7A0" stroke="{INK}" stroke-width="7"/><rect x="580" y="400" width="132" height="1220" fill="#F7EFD9"/><g fill="#7D8499" opacity="{sam}"><circle cx="646" cy="1010" r="44"/><path d="M590 1620 V1130 C594 1080 620 1064 646 1064 C672 1064 698 1080 702 1130 V1620Z"/></g></g>' if sam else ''
    return f'''<rect width="1080" height="2300" fill="{tone[1]}"/><rect y="0" width="1080" height="210" fill="#D9C7A0"/><g fill="#FFF9E2"><rect x="120" y="60" width="300" height="56" rx="8"/><rect x="660" y="60" width="300" height="56" rx="8"/></g><rect y="250" width="1080" height="100" fill="#E2674E"/><text x="540" y="324" text-anchor="middle" font-family="PX" font-size="66" fill="#FFF3D8">HOME OF THE GEESE</text>{L}{dr}<rect y="1620" width="1080" height="700" fill="#C9B287"/><path d="M0 1620H1080" stroke="{INK}" stroke-width="7"/><path d="M0 1700H1080M0 1830H1080M200 1620L60 2300M880 1620L1020 2300M540 1620V2300" stroke="#A8916A" stroke-width="5"/>'''
def street():
    side=''.join(f'<path d="M470 {y}H1080" stroke="#A9B9C9" stroke-width="5"/>' for y in range(640,1500,44))
    win=lambda x,y:f'<rect x="{x}" y="{y}" width="170" height="210" fill="#FFE1A0" stroke="#F7F2E6" stroke-width="18"/><path d="M{x+85} {y}v210M{x} {y+105}h170" stroke="#F7F2E6" stroke-width="10"/>'
    return f'''<defs><linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5B5F9E"/><stop offset=".6" stop-color="#E58F86"/><stop offset="1" stop-color="#FFD69A"/></linearGradient></defs><rect width="1080" height="2300" fill="url(#dusk)"/><path d="M0 1240 C120 1120 240 1180 330 1120 C420 1060 520 1160 560 1240 V1500 H0Z" fill="#6A5A8C"/>
    <rect x="470" y="600" width="640" height="920" fill="#C6D3DE" stroke="{INK}" stroke-width="7"/>{side}<path d="M420 620 L800 330 L1180 620Z" fill="#7C4B5E" stroke="{INK}" stroke-width="8"/>{win(540,720)}{win(860,720)}<rect x="700" y="1080" width="190" height="440" fill="#E2674E" stroke="{INK}" stroke-width="8"/><circle cx="858" cy="1310" r="12" fill="#F6D860"/>
    <rect y="1510" width="1080" height="800" fill="#6F9A62"/><path d="M700 1510 L560 2300 H1080 V2300 L890 1510Z" fill="#D8C9B2"/><path d="M0 1510H1080" stroke="{INK}" stroke-width="7"/>'''
def sold(x=770,y=1180,rot=0):
    return f'''<g transform="translate({x} {y}) rotate({rot} 0 500)"><path d="M0 -150 V560" stroke="{INK}" stroke-width="40"/><path d="M0 -150 V560" stroke="#F4EFE4" stroke-width="28"/><rect x="-200" y="-110" width="400" height="260" rx="14" fill="#F8F3E8" stroke="{INK}" stroke-width="8"/><text x="0" y="-36" text-anchor="middle" font-family="PX" font-size="50" fill="#33406A">FOR SALE</text><g transform="rotate(-9 0 60)"><rect x="-190" y="6" width="380" height="124" fill="#D93B36" stroke="{INK}" stroke-width="8"/><text x="0" y="102" text-anchor="middle" font-family="PX" font-size="104" fill="#fff">SOLD</text></g></g>'''
def card(days,pct,a=1,k=1,b=1,y=190):
    """the two numbers the whole season is about"""
    return f'''<g opacity="{a}" transform="translate(540 {y}) scale({k})"><g><rect x="-430" y="-80" width="400" height="170" rx="30" fill="#14122A" stroke="#FFD766" stroke-width="7"/><text x="-230" y="22" text-anchor="middle" font-family="PX" font-size="96" fill="#FFD766">{days}</text><text x="-230" y="68" text-anchor="middle" font-family="PX" font-size="36" fill="#fff">DAYS LEFT</text></g><g opacity="{b}"><rect x="10" y="-80" width="420" height="170" rx="30" fill="#14122A" stroke="#7FD6D0" stroke-width="7"/><text x="220" y="22" text-anchor="middle" font-family="PX" font-size="96" fill="#7FD6D0">{pct}%</text><text x="220" y="68" text-anchor="middle" font-family="PX" font-size="36" fill="#fff">MIA REMEMBERS</text></g></g>'''
def svg(body,cap='',capc='#fff',top='',cam=(0,0,1),capy=1570):
    x,y,z=cam   # world point at the top-left corner, zoom
    c=f'<text x="540" y="{capy}" text-anchor="middle" font-family="PX" font-size="72" fill="{capc}" stroke="#15102A" stroke-width="16" paint-order="stroke">{cap}</text>' if cap else ''
    return f'<svg width="1080" height="1920" viewBox="0 0 1080 1920" stroke-linecap="round" stroke-linejoin="round"><g transform="scale({z}) translate({-x} {-y})">{body}</g>{top}{c}</svg>'

def sticker(): return f'<g transform="translate(420 1200) rotate(-5)"><rect x="-92" y="-60" width="184" height="124" rx="14" fill="#fff" stroke="{INK}" stroke-width="5"/><path d="M-92 -20 V-46 Q-92 -60 -78 -60 H78 Q92 -60 92 -46 V-20Z" fill="#E2674E"/><text x="0" y="-30" text-anchor="middle" font-family="PX" font-size="24" fill="#fff">HELLO, I AM</text><text x="0" y="36" text-anchor="middle" font-family="PX" font-size="54" fill="#23203A">NEW</text></g>'
def photo(k,rot=-5,x=540,y=640,girl=None):
    """the memory only Max still has: the two of them at four"""
    q=parts(mm='open',mt=.3,ml=.3,mr=6,mq=0); kid=g(g(q.max_body.replace('1540','2300').replace('1550','2300'),'translate(350 1010) scale(.62) translate(-350 -1040)')+q.max_head,'translate(-372 -470) scale(.7)'); mm=g(girl or g(mia_body(0,0,'mk'),'translate(352 1000) scale(.62) translate(-352 -1030)')+mia(352,828,mouth='open',turn=.3,lx=.3,id='mk2',rot=6),'translate(-86 -455) scale(.68)')
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-330" y="-350" width="660" height="740" rx="10" fill="#FBF7EC" stroke="{INK}" stroke-width="7"/><clipPath id="phc"><rect x="-292" y="-312" width="584" height="560"/></clipPath><g clip-path="url(#phc)"><rect x="-292" y="-312" width="584" height="560" fill="#9FD3E6"/><rect x="-292" y="120" width="584" height="140" fill="#86B870"/><circle cx="220" cy="-240" r="44" fill="#FFF2B8"/>{kid}{mm}</g><text x="0" y="338" text-anchor="middle" font-family="PX" font-size="58" fill="#33406A">Max + Mia, age 4</text></g>'''
def freezer(p,open_=1):
    fr=''.join(f'<circle cx="{(i*197)%1080}" cy="{(i*331)%1920}" r="{3+i%6}" fill="#fff" opacity="{.35+.1*(i%4)}"/>' for i in range(60) if not(170<(i*197)%1080<910 and 260<(i*331)%1920<1500))
    f=f'''<path fill-rule="evenodd" d="M-20 -20H1100V1940H-20Z M150 330 Q150 230 250 230 H830 Q930 230 930 330 V1390 H150Z" fill="#CFE4F4"/><path d="M150 330 Q150 230 250 230 H830 Q930 230 930 330 V1390 H150Z" fill="none" stroke="#7FA6C8" stroke-width="16"/><path d="M0 1390H1080" stroke="#7FA6C8" stroke-width="10"/><path d="M150 330 L0 160M930 330 L1080 160" stroke="#A9C8E0" stroke-width="8"/><path d="M150 236 C210 330 250 262 300 300 C340 326 380 250 450 262 C540 280 560 330 640 270 C700 240 760 320 830 280 C880 262 900 300 930 240Z" fill="#F4FBFF"/>
    <g transform="translate(150 1180) rotate(-5)"><rect x="-110" y="-10" width="250" height="250" rx="26" fill="#6FB36A" stroke="{INK}" stroke-width="7"/><text x="14" y="100" text-anchor="middle" font-family="PX" font-size="62" fill="#fff">PEAS</text><circle cx="-30" cy="164" r="20" fill="#A8DC92"/><circle cx="16" cy="176" r="20" fill="#A8DC92"/><circle cx="62" cy="162" r="20" fill="#A8DC92"/></g><g transform="translate(800 1300)"><path d="M-20 0H270L240 110H10Z" fill="#8FB7D8" stroke="{INK}" stroke-width="7"/><path d="M20 -6h50v24H20zM90 -6h50v24H90zM160 -6h50v24h-50z" fill="#EAF6FF" stroke="{INK}" stroke-width="5"/></g>{fr}'''
    w=540*(1-open_); d='' if open_>=1 else f'<rect x="0" width="{w}" height="1920" fill="#0B0A16"/><rect x="{1080-w}" width="{w}" height="1920" fill="#0B0A16"/>'
    return f+d
