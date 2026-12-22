"""Places and props that arrive in episode 3."""
from rig import *; import toon3
for q in ("flat","frown","soft","side"): toon3.WM.setdefault(q,toon3.MM[q])
def P(x,s,tx,ty): return g(x,f'translate({tx} {ty}) scale({s})')          # a whole group of people, one size
MC='#98693F'
# ---- people
SIZE=dict(A=.90,B=.95,C=.92,D=.94)
def pal(look,x,shift=0,id=None,front='',**k):
    """a classmate"""
    i=id or 'p'+look; bk,bd,h=mias.pieces(look,355,872,id=i,**k); bd=bd.replace('1900','2600'); return stand(x,shift,SIZE[look],355,bk+bd+h+front)
def teacher_(x,shift=0,front='',**k): return stand(x,shift,.99,355,teacher_body(0,0).replace('1900','2600')+teacher(355,872,**k)+front)
def sheriff_(x,shift=0,front='',**k):
    sk='#C98B63'
    hat=sh('sfh','M-124 -110 C-150 -250 -90 -290 -30 -262 C0 -250 20 -250 50 -262 C110 -286 150 -240 134 -108Z','#8A6238','<path d="M-150 -150H160V-104H-150Z" fill="#4A3020"/>')+sh('sfr','M-226 -124 C-120 -80 130 -80 234 -124 C214 -60 90 -50 4 -50 C-90 -50 -206 -60 -226 -124Z','#9C7244','')
    mo=f'<path d="M-52 92 C-24 62 8 66 24 80 C40 64 74 62 100 88 C70 106 44 102 24 92 C4 104 -24 108 -52 92Z" fill="#5B4030" stroke="{INK}" stroke-width="6"/>'
    sides=sh('sfs','M-116 60 C-150 20 -150 -60 -126 -100 L-84 -90 L-96 30Z','#5B4030','')
    star=f'<path d="M214 1236l20 42 46 6-34 32 9 46-41-23-41 23 9-46-34-32 46-6z" fill="#F2C94C" stroke="{INK}" stroke-width="6"/>'
    c=sh('sfc','M280 1040 L356 1130 L432 1040 L420 1180 L356 1210 L292 1180Z','#E9DCC0','')+f'<path d="M338 1130h36l-6 40 22 180-34 40-34-40 22-180z" fill="#4A3020" stroke="{INK}" stroke-width="5"/>'+star
    return stand(x,shift,1.02,355,bust('#A68A58','',sk,c,'sfb').replace('1900','2600')+head(355,872,face=mf,skin=sk,iris='#3A2A20',back=sides,front=hat,brc='#5B4030',lash=0,extra=mo,id='sff',**k)+front)
def palm(x,y,rot,skin,k=1.,flip=1):
    """an open hand, waving"""
    f=''.join(f'<path d="M{a} -30 L{b} {c}" stroke="{INK}" stroke-width="42"/>' for a,b,c in FN); f+='<path d="M-40 26 L-86 -20" stroke="%s" stroke-width="44"/>'%INK
    i=''.join(f'<path d="M{a} -30 L{b} {c}" stroke="{skin}" stroke-width="31"/>' for a,b,c in FN)+f'<path d="M-40 26 L-86 -20" stroke="{skin}" stroke-width="33"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k*flip} {k})">{f}<path d="M-54 -34 H54 C62 20 50 66 30 78 H-26 C-50 60 -62 20 -54 -34Z" fill="{skin}" stroke="{INK}" stroke-width="6"/>{i}<path d="M-46 -24 H46 V30 H-46Z" fill="{skin}"/></g>'
FN=[(-36,-46,-104),(-12,-15,-126),(13,18,-120),(37,48,-92)]
# ---- the ukulele
def uke(x,y,rot=-28,k=1.):
    """neck points right"""
    st=''.join(f'<path d="M-96 {a} L470 {a*.62:.1f}" stroke="#F6F0E2" stroke-width="3"/>' for a in (-13,-4.5,4.5,13)); fr=''.join(f'<path d="M{a} -21V21" stroke="#D9C7A0" stroke-width="4"/>' for a in range(170,390,36))
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M120 -24 H420 V24 H120Z" fill="#5A3A2A" stroke="{INK}" stroke-width="7"/>{fr}<path d="M410 -30 L520 -40 L532 0 L520 40 L410 30Z" fill="#8A5A3C" stroke="{INK}" stroke-width="7"/><g fill="#F4EFE4" stroke="{INK}" stroke-width="5"><circle cx="440" cy="-46" r="12"/><circle cx="492" cy="-50" r="12"/><circle cx="440" cy="46" r="12"/><circle cx="492" cy="50" r="12"/></g>
    {sh('uk','M-190 0 C-196 -110 -120 -142 -50 -124 C-10 -112 10 -92 44 -98 C110 -112 158 -70 158 0 C158 70 110 112 44 98 C10 92 -10 112 -50 124 C-120 142 -196 110 -190 0Z','#D98A3F','<path d="M-200 40 C-100 90 60 60 170 20 V150 H-200Z" fill="#8A4A24" opacity=".45"/>',8)}<circle cx="42" cy="0" r="40" fill="#3A2418" stroke="{INK}" stroke-width="6"/><path d="M-104 -34 V34" stroke="#5A3A2A" stroke-width="18"/>{st}
    <g transform="translate(-60 74) rotate(8)"><circle r="24" fill="#FFD766" stroke="{INK}" stroke-width="4"/><path d="M-9 -4v.1M9 -4v.1" stroke="{INK}" stroke-width="7"/><path d="M-10 6 Q0 16 10 6" stroke="{INK}" stroke-width="4" fill="none"/></g></g>'''
def playing(strum=0,uk=1,fret=0):
    """Max's own units: ukulele across his chest and both arms on it. strum -1..1, uk=0 leaves the hands holding nothing"""
    u=uke(262,1440,-20,.86) if uk else ''
    r=arm(f'M530 1236 C690 1360 720 1500 {622+fret} {1372}',MC,104,1)+fist(596+fret,1318,-14,MSK,HAND['max'],-1)
    l=arm(f'M166 1262 C20 1400 70 1560 {222} {1476+strum*26:.0f}','#C98A2B',104,1)+fist(276+strum*4,1448+strum*34,60+strum*8,MSK,HAND['max'])
    return u+r+l
# ---- a sandwich with feelings
def sandwich(x,y,k=1.,happy=0,plate=1):
    m='M-60 26 Q0 -14 60 26' if not happy else 'M-64 0 Q0 58 64 0'
    p=f'<ellipse cx="0" cy="128" rx="330" ry="44" fill="#F4F6FA" stroke="{INK}" stroke-width="8"/><ellipse cx="0" cy="120" rx="250" ry="26" fill="#D9E2EC"/>' if plate else ''
    ey=''.join(f'<path d="M{a} -210 V-150" stroke="#E9D9B0" stroke-width="9"/><ellipse cx="{a}" cy="-196" rx="38" ry="34" fill="#7E9A3C" stroke="{INK}" stroke-width="7"/><circle cx="{a}" cy="-196" r="15" fill="#C8433C"/>' for a in (-84,84))
    return f'''<g transform="translate({x} {y}) scale({k})">{p}<path d="M-250 40 H250 C262 100 240 116 210 116 H-210 C-240 116 -262 100 -250 40Z" fill="#E3B06A" stroke="{INK}" stroke-width="9"/><path d="M-268 34 C-230 74 -200 30 -160 60 C-120 84 -90 34 -50 62 C-10 84 30 34 70 62 C110 84 140 34 180 60 C220 80 240 40 268 30 L250 4 H-250Z" fill="#7DB84F" stroke="{INK}" stroke-width="7"/><path d="M-254 -6 H254 V26 H-254Z" fill="#E88A8A" stroke="{INK}" stroke-width="7"/><path d="M-262 -26 H262 L200 10 L150 -10 L60 22 L-40 -8 L-140 18 L-210 -6Z" fill="#FFC94A" stroke="{INK}" stroke-width="7"/>{sh('swt','M-250 -24 C-290 -150 -190 -176 0 -176 C190 -176 290 -150 250 -24Z','#EDC07C','<path d="M-300 -60 C-100 -20 100 -20 300 -60 V0 H-300Z" fill="#A8652E" opacity=".4"/>',9)}{ey}<path d="{m}" transform="translate(0 -86)" fill="none" stroke="#C8302C" stroke-width="17"/></g>'''
def notes(L,col='#FFD766'):
    """music notes that pop off each beat. L = (x, y, size, tilt, opacity)"""
    return ''.join(f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f}) scale({k:.2f})" opacity="{o:.2f}"><path d="M20 -8 V-116 L70 -96 V-66 L30 -82 V-4" fill="{col}" stroke="{INK}" stroke-width="9"/><ellipse cx="4" cy="0" rx="30" ry="22" fill="{col}" stroke="{INK}" stroke-width="9" transform="rotate(-18)"/></g>' for x,y,k,r,o in L)
def placard(x,y,rot,lines,k=1.,col='#FFF6DF',ink='#D93B36',stick=900):
    n=len(lines); h=96*n+50; w=max(len(l) for l in lines)*52+80
    return f'<g transform="translate({x} {y}) rotate({rot} 0 {stick}) scale({k})"><path d="M0 0V{stick}" stroke="{INK}" stroke-width="38"/><path d="M0 0V{stick}" stroke="#C99A62" stroke-width="24"/><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="10" fill="{col}" stroke="{INK}" stroke-width="9"/>'+''.join(f'<text x="0" y="{-h/2+100+96*i}" text-anchor="middle" font-family="PX" font-size="80" fill="{ink}">{l}</text>' for i,l in enumerate(lines))+'</g>'
# ---- places (screen units)
def yard(mia='',shut=0,lit=0):
    """under Mia's window at night. shut 0 open .. 1 slammed; lit = neighbours awake"""
    side=''.join(f'<path d="M430 {y}H1200" stroke="#46507E" stroke-width="5"/>' for y in range(-40,1400,46)); room='#FFD98A' 
    nb=''.join(f'<path d="M{x} {y} L{x+w/2} {y-90} L{x+w} {y} V1300 H{x}Z" fill="#1D2250" stroke="{INK}" stroke-width="6"/>'+''.join(f'<rect x="{x+w*a:.0f}" y="{y+b}" width="{w*.24:.0f}" height="56" fill="{"#FFD27A" if (n+i*2+j)<lit else "#2C3266"}"/>' for j,(a,b) in enumerate(((.18,50),(.58,50)))) for i,(n,x,y,w) in enumerate(((0,-60,880,220),(0,170,940,230))))
    sash=f'<rect x="590" y="{150+260*shut:.0f}" width="370" height="246" fill="#BFD0EA" fill-opacity=".30" stroke="#EFE8DA" stroke-width="20"/>'
    return f'''<defs><linearGradient id="nt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#11163C"/><stop offset="1" stop-color="#3A3F7C"/></linearGradient><clipPath id="yw"><rect x="580" y="140" width="390" height="520"/></clipPath></defs><rect x="-300" y="-300" width="1700" height="2600" fill="url(#nt)"/><circle cx="190" cy="250" r="74" fill="#F6F0D4"/><circle cx="222" cy="232" r="66" fill="#171C48"/><g fill="#DDE3FF"><circle cx="330" cy="170" r="5"/><circle cx="80" cy="460" r="4"/><circle cx="360" cy="420" r="4"/><circle cx="250" cy="600" r="5"/></g>{nb}
    <rect x="430" y="-200" width="1000" height="1700" fill="#59659A" stroke="{INK}" stroke-width="8"/>{side}<rect x="580" y="140" width="390" height="520" fill="{room}"/><g clip-path="url(#yw)">{mia}</g>{sash}<rect x="566" y="126" width="418" height="548" fill="none" stroke="#EFE8DA" stroke-width="28"/><rect x="552" y="112" width="446" height="576" fill="none" stroke="{INK}" stroke-width="7"/><rect x="530" y="668" width="490" height="40" fill="#EFE8DA" stroke="{INK}" stroke-width="7"/>
    <rect x="-300" y="1290" width="1700" height="1100" fill="#2E4A4E"/><path d="M-300 1290H1400" stroke="{INK}" stroke-width="7"/>'''
def bushes(c='#24504A'): return cloud([(-190,1690,200),(1280,1690,200),(-20,1560,150),(150,1620,150),(330,1650,140),(520,1640,140),(700,1620,150),(880,1600,150),(1060,1560,160),(200,1800,220),(560,1820,240),(900,1800,240)],c)+f'<rect x="-100" y="1760" width="1300" height="400" fill="{c}"/>'
def shoe(x,y,rot,k=1.): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-90 -60 H-10 C0 -20 40 -10 90 0 C116 10 116 50 106 56 H-90Z" fill="#E2674E" stroke="{INK}" stroke-width="8"/><path d="M-94 44H108V68H-94Z" fill="#F4F0E8" stroke="{INK}" stroke-width="7"/><path d="M-14 -34 l26 -12M6 -14 l24 -14" stroke="#fff" stroke-width="8"/></g>'
def bus(t):
    sc=(t*900)%700; out=''.join(f'<path d="M{x-sc} 720 V430 L{x+130-sc} 330 L{x+260-sc} 430 V720Z" fill="#C9826A" stroke="{INK}" stroke-width="6"/><circle cx="{x+430-sc}" cy="520" r="110" fill="#5FA764" stroke="{INK}" stroke-width="6"/><rect x="{x+416-sc}" y="600" width="28" height="140" fill="#7A5140"/>' for x in (0,700,1400))
    fr=''.join(f'<rect x="{x}" y="230" width="330" height="470" rx="26" fill="none" stroke="#F4EFE4" stroke-width="26"/><rect x="{x-13}" y="217" width="356" height="496" rx="36" fill="none" stroke="{INK}" stroke-width="6"/>' for x in (-120,260,640,1020))
    return f'''<rect x="-200" width="1500" height="2300" fill="#E9B44C"/><clipPath id="bsw">{''.join(f'<rect x="{x}" y="230" width="330" height="470" rx="26"/>' for x in (-120,260,640,1020))}</clipPath><g clip-path="url(#bsw)"><rect x="-200" y="200" width="1500" height="560" fill="#A9DCEB"/>{out}<rect x="-200" y="700" width="1500" height="60" fill="#8CC07A"/></g>{fr}<rect x="-200" y="60" width="1500" height="96" fill="#C9912F" stroke="{INK}" stroke-width="6"/><path d="M-200 190H1300" stroke="{INK}" stroke-width="22"/><path d="M-200 190H1300" stroke="#C4CCD8" stroke-width="12"/><text x="540" y="130" text-anchor="middle" font-family="PX" font-size="56" fill="#3A2A10">NO SINGING</text><rect x="-200" y="780" width="1500" height="1600" fill="#C9912F"/><path d="M-200 780H1300" stroke="{INK}" stroke-width="7"/>'''
def seats(y,L=((60,'#3F6B5C'),(540,'#3F6B5C'),(1020,'#3F6B5C')),w=420): return ''.join(f'<rect x="{x-w/2}" y="{y}" width="{w}" height="1300" rx="60" fill="{c}" stroke="{INK}" stroke-width="8"/><path d="M{x-w/2+44} {y+70}H{x+w/2-44}" stroke="#2C4F44" stroke-width="12"/>' for x,c in L)
def gym():
    return f'''<rect x="-300" width="1700" height="2300" fill="#D9C2A0"/>{''.join(f'<path d="M-300 {y}H1400" stroke="#C4AA84" stroke-width="5"/>' for y in range(60,1300,80))}<rect x="-300" y="1000" width="1700" height="330" fill="#E2674E"/><path d="M-300 1000H1400" stroke="{INK}" stroke-width="7"/>
    <g transform="translate(230 330)"><rect x="-190" y="-170" width="380" height="270" rx="12" fill="#fff" stroke="{INK}" stroke-width="9"/><rect x="-74" y="-60" width="148" height="110" fill="none" stroke="#D93B36" stroke-width="12"/><path d="M-84 80H84" stroke="{INK}" stroke-width="26"/><path d="M-84 80H84" stroke="#F08A2A" stroke-width="15"/><path d="M-76 92 L-44 210 M-38 92 L-18 210 M0 92V210M38 92 L18 210M76 92 L44 210M-64 140H64M-54 176H54" stroke="#fff" stroke-width="7"/></g>
    <rect x="620" y="150" width="520" height="150" fill="#33406A" stroke="{INK}" stroke-width="8"/><text x="870" y="218" text-anchor="middle" font-family="PX" font-size="50" fill="#FFD766">GO GEESE</text><text x="870" y="276" text-anchor="middle" font-family="PM" font-size="50" fill="#FF6A5A">00 : 47</text>
    <rect x="-300" y="1330" width="1700" height="1000" fill="#D79A56"/><path d="M-300 1330H1400" stroke="{INK}" stroke-width="7"/><ellipse cx="540" cy="1760" rx="620" ry="210" fill="none" stroke="#fff" stroke-width="14"/>'''
def fig(x,y,c,hair,o=1.,uke_=0,k=1.):
    """a crayon person"""
    u=f'<ellipse cx="6" cy="76" rx="26" ry="18" fill="#D98A3F"/><path d="M26 66 L74 40" stroke="#5A3A2A" stroke-width="10"/>' if uke_ else ''
    return f'<g transform="translate({x} {y}) scale({k})" opacity="{o}" fill="none" stroke="{c}" stroke-width="11"><circle cx="0" cy="0" r="38"/><path d="M0 38 V120 L-30 180 M0 120 L30 180 M-52 84 L0 62 L52 84"/><path d="M-12 -6v.1M14 -6v.1" stroke-width="13"/><path d="M-16 12 Q0 26 18 12" stroke-width="7"/>{hair}{u}</g>'
def den():
    """the living-room concert, eleven years ago. Count the band."""
    ban=f'''<g transform="translate(540 268) rotate(-1.5) scale(.94)"><path d="M-430 -190 L430 -176 L424 196 L-424 186Z" fill="#FFFDF4" stroke="{INK}" stroke-width="8"/><text x="0" y="-100" text-anchor="middle" font-family="MH" font-size="92"><tspan fill="#D9473F">THE </tspan><tspan fill="#3C8F8A">SANDWICH </tspan><tspan fill="#7F6BB0">BAND</tspan></text>
    {fig(-230,-10,'#C98A2B','<path d="M-38 -10 L-30 -44 L-12 -30 L0 -52 L14 -30 L32 -44 L38 -8" stroke="#2E2036"/>',1,1,.95)}{fig(0,4,'#4C6E9E','<path d="M-36 -10 C-60 30 -50 60 -58 70M36 -10 C60 30 50 60 58 70M-30 -26 Q0 -54 32 -24" stroke="#E0B13E"/>',1,0,.86)}{fig(226,-6,'#9A9AA6','<path d="M-34 -18 Q0 -58 34 -18"/>',.42,0,.93)}</g>'''
    bun=''.join(f'<path d="M{x} {58+16*(i%2)} h90 l-45 86z" fill="{["#E2674E","#FFD766","#4FAAA3","#8E7CC3"][i%4]}" stroke="{INK}" stroke-width="6"/>' for i,x in enumerate(range(-20,1100,112)))
    return f'''<rect x="-300" y="-300" width="1700" height="2600" fill="#F3C98B"/><g stroke="#E7B874" stroke-width="30">{''.join(f'<path d="M{a} -300V2300"/>' for a in range(-250,1400,130))}</g><path d="M-20 50 C300 90 760 90 1100 50" fill="none" stroke="{INK}" stroke-width="6"/>{bun}{ban}<rect x="-300" y="1240" width="1700" height="1100" fill="#B9705A"/><path d="M-300 1240H1400" stroke="{INK}" stroke-width="7"/><ellipse cx="540" cy="1560" rx="640" ry="220" fill="#4FAAA3" stroke="{INK}" stroke-width="7"/><ellipse cx="540" cy="1560" rx="560" ry="176" fill="none" stroke="#F3E4C4" stroke-width="16"/>'''
def stagebox(): return f'<path d="M90 1010 L990 1010 L1010 1330 H70Z" fill="#C99A62" stroke="{INK}" stroke-width="9"/><path d="M90 1010 L990 1010 L994 1060 H86Z" fill="#DDB27C" stroke="{INK}" stroke-width="6"/><path d="M470 1010h140v320h-140z" fill="#E6D2A8" opacity=".7"/><text x="270" y="1220" text-anchor="middle" font-family="PX" font-size="50" fill="#8A6238" transform="rotate(-4 270 1220)">THIS WAY UP</text><path d="M800 1240 V1120 M770 1150 L800 1116 L830 1150" stroke="#8A6238" stroke-width="13" fill="none"/>'
def stool(x,y,k=1.): return f'<g transform="translate({x} {y}) scale({k})"><path d="M-180 20 L-220 460M180 20 L220 460M-196 240H196" stroke="{INK}" stroke-width="44"/><path d="M-180 20 L-220 460M180 20 L220 460M-196 240H196" stroke="#E9A24C" stroke-width="28"/><ellipse cx="0" cy="10" rx="270" ry="50" fill="#F2B964" stroke="{INK}" stroke-width="9"/></g>'
def crown(x,y,rot,c): return f'<g transform="translate({x} {y}) rotate({rot})"><path d="M-104 0 L-112 -92 L-60 -44 L0 -112 L60 -44 L112 -92 L104 0Z" fill="{c}" stroke="{INK}" stroke-width="8"/></g>'
def kids(u,sing,rot1=0,rot2=0,**k):
    """both at six: full-size heads on small bodies, same size as each other in every shot"""
    q=parts(**{**dict(mm=sing,mt=.35,ml=.2,mr=5+rot1,mq=0,mb=-3),**k}); fix=lambda b:b.replace('1540','2300').replace('1550','2300')
    km=g(fix(q.max_body),'translate(350 1010) scale(.62) translate(-350 -1040)')+q.max_head+uke(330,1285,-16,.62)+fist(300,1285,60,MSK,.6)+fist(520,1227,-14,MSK,.6,-1)
    bk,bd,hd=mias.pieces('E',352,828,id='kmi',mouth=sing,turn=.25,lx=.2,rot=rot2,by=-4,bq=2)
    ke=bk+g(bd,'translate(352 1000) scale(.6) translate(-352 -1030)')+hd
    return P(km,.68,40,110+u)+P(ke,.66,535,146+u)
def locker(x=846):
    """hers, open"""
    return f'''<rect x="{x}" y="380" width="214" height="1240" fill="#1F3F48" stroke="{INK}" stroke-width="8"/><path d="M{x} 640H{x+214}" stroke="{INK}" stroke-width="12"/><rect x="{x+24}" y="500" width="30" height="134" fill="#E2674E" stroke="{INK}" stroke-width="5"/><rect x="{x+58}" y="480" width="38" height="154" fill="#F2B93B" stroke="{INK}" stroke-width="5"/><rect x="{x+100}" y="516" width="30" height="118" fill="#8E7CC3" stroke="{INK}" stroke-width="5"/><path d="M{x+110} 660 v40" stroke="#8C97A8" stroke-width="10"/><path d="M{x+60} 700 C{x+60} 690 {x+170} 690 {x+176} 720 L{x+196} 1100 H{x+40}Z" fill="#B5473C" stroke="{INK}" stroke-width="7"/>
    <path d="M{x+214} 380 L{x+330} 330 V1680 L{x+214} 1620Z" fill="#4E9AA0" stroke="{INK}" stroke-width="8"/>'''
hall=wide(hall)
def seized(lift,grab=1):
    """the teacher takes it and holds it where nobody can reach"""
    hx,hy=800,1306-960*lift; bx=800+260*(1-grab)
    u=g(uke(330,1460,-20,.86),f'translate(0 {-960*lift:.0f}) rotate({20*lift:.0f} 800 1306)')
    return u+(arm(f'M812 1290 C{830+90*(1-lift):.0f} {1290+170*(1-lift)-300*lift:.0f} {bx+60*(1-lift):.0f} {hy+90+160*lift:.0f} {bx} {hy+40:.0f}','#5B7A56',108,1)+fist(bx,hy,-20,'#D9A07C',1.0,-1) if grab>.02 else '')
