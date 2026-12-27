"""Places and props that arrive in episode 6: Mom's kitchen by day, two old memories, and the bathroom cup."""
from props5 import *
MS='#EDB493'; CD='#A8455A'; MB='#823A5F'
KP=parts()
def kit(plates=0):
    """the kitchen in the morning. It runs past the frame on both sides"""
    return '<rect x="-500" y="-300" width="700" height="2700" fill="#9DB7BE"/><rect x="900" y="-300" width="700" height="2700" fill="#9DB7BE"/>'+kitchen(KP,1)
def ktable(y=1490): return f'<rect x="-500" y="{y}" width="2100" height="1000" fill="#B9703F"/><path d="M-500 {y+100} C0 {y+80} 700 {y+126} 1600 {y+94}M-500 {y+230} C200 {y+200} 700 {y+250} 1600 {y+216}" stroke="#9A5A30" stroke-width="7" fill="none"/><rect x="-500" y="{y}" width="2100" height="46" fill="#D08B55" stroke="{INK}" stroke-width="8"/>'
def spatula(x,y,rot=0,k=1.): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M0 60 V-170" stroke="{INK}" stroke-width="34"/><path d="M0 60 V-170" stroke="#3E4660" stroke-width="20"/><path d="M-62 -330 Q0 -350 62 -330 L54 -170 H-54Z" fill="#C4CCD8" stroke="{INK}" stroke-width="8"/><path d="M-28 -306 V-200M0 -310 V-200M28 -306 V-200" stroke="#7F899C" stroke-width="10"/></g>'
def flapjack(x,y,k=1.,happy=1):
    """a pancake with a syrup smile"""
    return f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="20" rx="230" ry="44" fill="#F7F3EA" stroke="{INK}" stroke-width="8"/>'+''.join(f'<path d="M-160 {-6-a*34} C-160 {24-a*34} 160 {24-a*34} 160 {-6-a*34} V{-24-a*34} H-160Z" fill="#C98439" stroke="{INK}" stroke-width="7"/><ellipse cx="0" cy="{-24-a*34}" rx="160" ry="30" fill="#E9B062" stroke="{INK}" stroke-width="7"/>' for a in range(3))+f'<path d="M-90 -96 C-40 -80 40 -80 90 -96 C104 -60 84 -30 70 -40 C60 -50 56 -72 40 -74 C20 -70 10 -40 -8 -46 C-20 -56 -30 -74 -50 -78Z" fill="#7A3E16"/></g>'
def plant(x,y,k=1.,sway=0,face=1):
    lf=''.join(f'<path d="M0 0 C{a-40} {b*.5:.0f} {a-30} {b} {a} {b-30} C{a+40} {b} {a*.5+34:.0f} {b*.4:.0f} 0 0Z" fill="{c}" stroke="{INK}" stroke-width="8"/>' for a,b,c in ((-150,-170,'#4F9356'),(150,-180,'#4F9356'),(-80,-300,'#5FA764'),(90,-310,'#5FA764'),(0,-370,'#6DB772')))
    f='<path d="M-34 74v.1M34 74v.1" stroke="%s" stroke-width="17"/><path d="M-22 100 Q0 120 22 100" stroke="%s" stroke-width="8" fill="none"/>'%(INK,INK) if face else ''
    return f'<g transform="translate({x} {y}) scale({k})"><g transform="rotate({sway} 0 40)">{lf}</g><path d="M-120 0 H120 L94 180 H-94Z" fill="#E2674E" stroke="{INK}" stroke-width="9"/><path d="M-138 -20 H138 V34 H-138Z" fill="#F08A6E" stroke="{INK}" stroke-width="9"/>{f}</g>'
def sill():
    """the sunny window where the plants live"""
    return f'<rect x="-500" y="-300" width="2100" height="2700" fill="#F3D9A8"/><rect x="60" y="180" width="960" height="1010" fill="#BDE7F2" stroke="{INK}" stroke-width="9"/><g fill="#fff" opacity=".9"><ellipse cx="280" cy="380" rx="150" ry="44"/><ellipse cx="350" cy="340" rx="90" ry="50"/><ellipse cx="800" cy="520" rx="120" ry="36"/></g><path d="M540 180V1190M60 680H1020" stroke="#FFF6E6" stroke-width="26"/><rect x="60" y="180" width="960" height="1010" fill="none" stroke="#FFF6E6" stroke-width="30"/><rect x="42" y="162" width="996" height="1046" fill="none" stroke="{INK}" stroke-width="7"/>'
def sofa(tv=1):
    return f'<rect x="-500" y="-300" width="2100" height="2700" fill="#2E3560"/><rect x="-500" y="-300" width="2100" height="2700" fill="#6FA8E8" opacity="{.10+.12*tv:.2f}"/><rect x="130" y="260" width="300" height="230" fill="#E9DFCF" stroke="{INK}" stroke-width="8"/><path d="M150 470 L240 370 L310 430 L360 380 L410 470Z" fill="#7FA06A"/><circle cx="350" cy="320" r="24" fill="#FFD766"/>'
def couch(): return f'<rect x="-60" y="980" width="1200" height="1300" rx="90" fill="#5E7A86" stroke="{INK}" stroke-width="9"/><path d="M540 1010V2000" stroke="#46606C" stroke-width="9"/><path d="M0 1050H480M600 1050H1080" stroke="#7E9AA6" stroke-width="13"/>'
def tissue(x,y): return f'<g transform="translate({x} {y})"><path d="M-60 -40 C-70 -130 -10 -90 0 -150 C20 -100 70 -120 60 -40Z" fill="#fff" stroke="{INK}" stroke-width="7"/><rect x="-120" y="-44" width="240" height="140" rx="14" fill="#7FB8C4" stroke="{INK}" stroke-width="8"/></g>'
def tear(x,y,u,k=1.):
    """one tear, from the lower lid to the cheek. It swells, slides a short way and is gone"""
    if not 0<u<1: return ''
    z=k*min(1,u/.2,(1-u)/.2); return f'<path d="M0 0 c-16 22 -18 40 0 42 c18 -2 16 -20 0 -42Z" transform="translate({x} {y+40*u:.0f}) scale({z:.2f})" fill="#9FD8F2" stroke="{INK}" stroke-width="4"/>'
def limb(pts,col,w=100,join=0):
    """an arm or leg with a real joint: straight, bent once, straight"""
    d='M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in pts); a='fill="none" stroke-linejoin="round" stroke-linecap="round"'
    return f'<path d="{d}" {a} stroke="{INK}" stroke-width="{w+16}"/><path d="{d}" {a} stroke="{col}" stroke-width="{w}"/>'+(f'<circle cx="{pts[0][0]:.0f}" cy="{pts[0][1]:.0f}" r="{w/2+10}" fill="{col}"/>' if join else '')
SHO=dict(max=(-205,166,1275,1275),mom=(-160,186,1290,1262),sam=(-178,180,1290,1290),sheriff=(-190,186,1245,1245),mia=(-150,150,1420,1420))
def reach(who,x,shift,side,hx,hy,col,w=104,bend=0):
    """one arm, from that person's own shoulder to a hand at (hx,hy). It never gets longer than a real arm: past that the hand stops short.
    x and shift are the ones the person was drawn with; side -1 is the shoulder on our left. Returns the sleeve and where the hand ended up"""
    q=SHO[who]; sx,sy=x+q[side>0],q[2+(side>0)]+shift; return reach_(sx,sy,side,hx,hy,col,w,bend)
def reach_(sx,sy,side,hx,hy,col,w=104,bend=0):
    U=295.; dx,dy=hx-sx,hy-sy; d=max(1.,math.hypot(dx,dy))
    if d>1.96*U: k=1.96*U/d; hx,hy=sx+dx*k,sy+dy*k; dx,dy,d=dx*k,dy*k,d*k
    h=min(190.,math.sqrt(max(0,U*U-d*d/4))); mx,my=(sx+hx)/2,(sy+hy)/2; nx,ny=-dy/d,dx/d      # a deeply bent arm points at us, so it is drawn shorter
    if (bend*nx if bend else side*nx+ny)<0: nx,ny=-nx,-ny
    return limb([(sx,sy),(mx+nx*h,my+ny*h),(hx,hy)],col,w,1),hx,hy
def cereal(k=1.):
    """the commercial"""
    return f'<rect x="-500" y="-400" width="2100" height="2800" fill="#1B1C33"/><rect x="70" y="420" width="940" height="860" rx="60" fill="#2B2D48" stroke="{INK}" stroke-width="10"/><rect x="120" y="470" width="840" height="700" rx="40" fill="#FFE9A8"/><path d="M120 1010 H960 V1130 Q960 1170 920 1170 H160 Q120 1170 120 1130Z" fill="#F2B964"/><g transform="translate(400 860)"><path d="M-130 -270 H130 V170 H-130Z" fill="#D9473F" stroke="{INK}" stroke-width="9"/><text y="-170" text-anchor="middle" font-family="PX" font-size="64" fill="#fff">LONELY</text><text y="-108" text-anchor="middle" font-family="PX" font-size="64" fill="#FFD766">LOOPS</text><circle cy="24" r="70" fill="#F2B93B" stroke="{INK}" stroke-width="8"/><circle cy="24" r="26" fill="#D9473F" stroke="{INK}" stroke-width="7"/></g><g transform="translate(740 960) scale({k*1.5:.2f})"><circle r="70" cy="-20" fill="#F2B93B" stroke="{INK}" stroke-width="9"/><circle r="20" cy="-34" fill="#FFE9A8" stroke="{INK}" stroke-width="7"/><path d="M-34 -40v.1M34 -40v.1" stroke="{INK}" stroke-width="15"/><path d="M-22 22 Q0 4 22 22" stroke="{INK}" stroke-width="8" fill="none"/><path d="M-34 -20 q-10 18 0 24 q10 -6 0 -24Z" fill="#7FC7EC"/></g>'
def rainy(t,front=0,wet=1):
    """walking home, eleven years ago"""
    if front: return ''.join(f'<path d="M{(i*173+t*300)%1500-250:.0f} {(i*317+t*2300)%2300-250:.0f} l-26 104" stroke="#CFE4F7" stroke-width="7" opacity=".6"/>' for i in range(46))
    q=(t*170)%620; hs=''.join(f'<path d="M{x-q:.0f} 900 L{x+170-q:.0f} 760 L{x+340-q:.0f} 900 V1500 H{x-q:.0f}Z" fill="#2B335F" stroke="{INK}" stroke-width="7"/><rect x="{x+70-q:.0f}" y="980" width="76" height="110" fill="#FFD27A"/><rect x="{x+200-q:.0f}" y="980" width="76" height="110" fill="#FFD27A"/>' for x in range(-620,1900,620))+''.join(f'<path d="M{x-q:.0f} 1500V620 q0 -60 70 -60" stroke="{INK}" stroke-width="24" fill="none"/><path d="M{x-q:.0f} 1500V620 q0 -60 70 -60" stroke="#59628C" stroke-width="12" fill="none"/><circle cx="{x+84-q:.0f}" cy="580" r="34" fill="#FFE6A6" stroke="{INK}" stroke-width="6"/><circle cx="{x+84-q:.0f}" cy="580" r="190" fill="#FFE6A6" opacity=".13"/>' for x in range(-150,2000,620))
    return f'<rect x="-500" y="-400" width="2100" height="2800" fill="#39426F"/>{hs}<rect x="-500" y="1500" width="2100" height="1000" fill="#4D5680"/><path d="M-500 1500H1600" stroke="{INK}" stroke-width="8"/>'+''.join(f'<ellipse cx="{(x-t*170)%1700-300:.0f}" cy="{y}" rx="{w}" ry="{w*.16:.0f}" fill="#7E8BBE" opacity=".6"/>' for x,y,w in ((100,1640,150),(700,1760,210),(1300,1660,170)) if wet)
def carried(t,wet=1,**k):
    """Mom with Max at six on her back: his arms round her neck, her hands under his knees, one shoe"""
    b=9*abs(math.sin(t*4.6)); q=parts(**{**dict(mm='frown',mt=.5,ml=.6,mv=.3,mr=-7,mq=8,mb=0,mo=.72),**k}); J='#4A5570'; J2='#3C465F'
    kid=P(q.max_body.replace('1540','2300').replace('1550','2300'),.46,612,533); kid='<clipPath id="kcb"><rect x="0" y="0" width="1600" height="1335"/></clipPath><g clip-path="url(#kcb)">'+kid+'</g>'
    head_=P(q.max_head,.72,525,272)
    mo=mom_(500,0,wm='soft',wt=.75,wl=.9,wv=-.1,wr=3,wo=.9,wq=4,wb=-3)
    sock=f'<path d="M172 1500 L262 1500 L256 1590 C250 1640 120 1650 112 1606 C112 1576 168 1570 172 1500Z" fill="#fff" stroke="{INK}" stroke-width="8"/><path d="M174 1520H258M172 1546H256" stroke="#D9473F" stroke-width="10"/>'
    far=limb([(330,1300),(218,1318),(216,1480)],J2,88)+sock
    near=limb([(880,1318),(640,1300),(646,1500)],J,96)+g(shoe(0,0,0,.92),'translate(622 1560) scale(-1 1)')
    farA='<clipPath id="mfr"><path d="M560 1000 L470 1036 L396 1068 L322 1140 L256 1300 V1500 H900 V1000Z"/></clipPath><g clip-path="url(#mfr)">'+arm('M270 1020 C340 1120 420 1170 480 1196','#8A6038',68)+'</g>'+fist(498,1204,-60,MSK,.66)
    nearA=arm('M832 1106 C780 1034 660 1080 560 1180',MC,72,1)+fist(544,1200,60,MSK,.68,-1)
    hold=limb([(706,1222),(800,1420),(690,1420)],MB,98,1)+fist(646,1412,-80,MS,HAND['mom'])
    return g(g(far+kid,'')+mo+near+farA+nearA+hold+fist(226,1410,80,MS,HAND['mom']*.92,-1)+head_,f'translate(20 {-110-b:.0f})')
def plateset(x,y,k=1.,food=0):
    f='<path d="M-110 -10 C-120 -70 -40 -96 0 -80 C60 -100 120 -60 104 0Z" fill="#C98439" stroke="%s" stroke-width="8"/><circle cx="60" cy="40" r="26" fill="#7DB84F" stroke="%s" stroke-width="6"/><circle cx="20" cy="66" r="26" fill="#7DB84F" stroke="%s" stroke-width="6"/>'%(INK,INK,INK) if food else ''
    return f'<g transform="translate({x} {y}) scale({k})"><circle r="210" fill="#F7F3EA" stroke="{INK}" stroke-width="9"/><circle r="150" fill="none" stroke="#C9D6E0" stroke-width="9"/>{f}<path d="M-270 -150 V-60 M-300 -150V-90Q-270 -50 -240 -90V-150 M-270 -60 V160" stroke="{INK}" stroke-width="26" fill="none"/><path d="M-270 -150 V-60 M-300 -150V-90Q-270 -50 -240 -90V-150 M-270 -60 V160" stroke="#C4CCD8" stroke-width="13" fill="none"/><path d="M270 160 V-150 C310 -100 306 -20 276 10" stroke="{INK}" stroke-width="26" fill="none"/><path d="M270 160 V-150 C310 -100 306 -20 276 10" stroke="#C4CCD8" stroke-width="13" fill="none"/></g>'
def bathroom():
    t=''.join(f'<path d="M-500 {y}H1600" stroke="#A9CFC9" stroke-width="7"/>' for y in range(-300,2400,150))+''.join(f'<path d="M{x} -400V2400" stroke="#A9CFC9" stroke-width="7"/>' for x in range(-450,1600,150))
    return f'<rect x="-500" y="-400" width="2100" height="2800" fill="#C5E3DD"/>{t}'
def counter(y=1430): return f'<rect x="-500" y="{y}" width="2100" height="1000" fill="#F4EFE4"/><path d="M-500 {y}H1600" stroke="{INK}" stroke-width="9"/><path d="M-500 {y+60}H1600" stroke="#D5CBB6" stroke-width="16"/>'
def brush(x,y,rot,c,c2,k=1.,L=620,old=0,name='',dino=0):
    """a toothbrush, bristles up. L is the length of its handle"""
    if old: br=''.join(f'<path d="M{-42+14*i} 4 L{-42+14*i+a-9} {-h} L{-42+14*i+a+13} {-h-4} L{-22+14*i} 4Z" fill="{'#EFEAD8' if i%2 else '#D9D2BA'}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' for i,(a,h) in enumerate(((-34,52),(-20,68),(-10,60),(4,74),(16,62),(34,54))))
    else: br=''.join(f'<rect x="{-46+18.4*i:.1f}" y="-64" width="18.4" height="68" fill="{'#fff' if i%2==0 else '#CFE0EE'}" stroke="{INK}" stroke-width="5"/>' for i in range(5))
    d=f'<path d="M-30 {L-250} m-18 -14 C-32 {L-284} -22 {L-298} -4 {L-298} C10 {L-298} 14 {L-314} 14 {L-334} C14 {L-356} 44 {L-356} 46 {L-338} C46 {L-326} 32 {L-324} 30 {L-322} C32 {L-300} 34 {L-284} 28 {L-266} V{L-242} H14 V{L-260} H-10 V{L-242} H-24 V{L-262}Z" fill="{c2}" stroke="{INK}" stroke-width="5"/><path d="M30 {L-341}v.1" stroke="{INK}" stroke-width="9"/>' if dino else ''
    n=f'<g transform="translate(0 {L-120}) rotate(-4)"><rect x="-62" y="-52" width="124" height="104" rx="6" fill="#FFF3C8" stroke="{INK}" stroke-width="6"/><text y="34" text-anchor="middle" font-family="MH" font-size="96" fill="#55555F">{name}</text></g>' if name else ''
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><g transform="translate(-44 {60}) rotate(-90)">{br}</g><path d="M-44 0 Q-44 -26 -14 -26 H8 Q36 -26 36 4 V124 C36 170 30 180 30 230 V{L-20} Q30 {L+16} 0 {L+16} Q-32 {L+16} -32 {L-20} V230 C-32 180 -44 170 -44 124Z" fill="{c}" stroke="{INK}" stroke-width="8"/><path d="M12 240V{L-40}" stroke="{c2}" stroke-width="12"/>{d}{n}</g>'
def cupset(n=3,lift=0,x=540,y=1430,glow=0):
    """the cup by the sink. lift pulls the smallest one out"""
    a=brush(x-150,y-750,-13,'#C76A86','#F0A9BC',.98,690) if n>0 else ''; b=g(brush(0,0,-13,'#4C6E9E','#8FB2DC',.98,700),f'translate({x+150} {y-770}) scale(-1 1)') if n>1 else ''
    c=brush(x+6,y-610-560*lift,-2-4*lift,'#8FA78C','#C4D3B8',.80,560,1,'S',1) if n>2 else ''
    gl=f'<defs><radialGradient id="cgl"><stop offset="0" stop-color="#FFF3C8"/><stop offset="1" stop-color="#FFF3C8" stop-opacity="0"/></radialGradient></defs><circle cx="{x}" cy="{y-480}" r="620" fill="url(#cgl)" opacity="{glow:.2f}"/>' if glow else ''
    return gl+a+b+c+f'<path d="M{x-190} {y-330} H{x+190} L{x+160} {y+4} H{x-160}Z" fill="#F7F3EA" stroke="{INK}" stroke-width="10"/><path d="M{x-182} {y-230} H{x+182} L{x+172} {y-130} H{x-172}Z" fill="#E9A24C"/><path d="M{x-150} {y-300} L{x-132} {y-30}" stroke="#fff" stroke-width="16"/>'
def mia_arm(k,x,y,rot):
    """Mia's own forearm from the elbow, with his name on it"""
    return g(armtop(330,0,0,1.).replace('M-700 -96 H-230 V96 H-700Z','M-330 -96 H-230 V96 H-330 A96 96 0 0 1 -330 -96Z'),f'translate({x} {y}) rotate({rot:.1f}) scale({k})')
def sinkarm(t,x=540,y=980):
    """Mia's arm under the tap, and a name that will not come off"""
    s=30*math.sin(t*9); tap='M880 1190 V640 Q880 500 750 500 Q620 500 620 610 V660'
    bub=''.join(f'<circle cx="{a+s*.5:.0f}" cy="{b}" r="{r}" fill="#fff" fill-opacity=".9" stroke="#A9CBE0" stroke-width="5"/>' for a,b,r in ((640,880,26),(690,862,38),(752,872,24),(800,1040,30),(660,1054,22),(850,1064,20),(910,850,18)))
    drip=''.join(f'<circle cx="{a}" cy="{1090+(t*420+c)%190:.0f}" r="{r}" fill="#fff" fill-opacity=".9" stroke="#A9CBE0" stroke-width="5"/>' for a,c,r in ((560,0,16),(650,90,20)))
    return bathroom()+f'<rect x="-500" y="1180" width="2100" height="1300" fill="#F4F6FA" stroke="{INK}" stroke-width="9"/><path d="{tap}" fill="none" stroke="{INK}" stroke-width="96"/><path d="{tap}" fill="none" stroke="#C4CCD8" stroke-width="76"/><rect x="800" y="1160" width="160" height="50" rx="20" fill="#AEB8C8" stroke="{INK}" stroke-width="9"/><ellipse cx="520" cy="1330" rx="600" ry="96" fill="#D9E6EE" stroke="{INK}" stroke-width="8"/><path d="M620 668 V1330" stroke="#9FD8F2" stroke-width="54" opacity=".8"/>'+drip+armtop(470,960,-5,1.24)+bub+limb([(1010,2300),(930,1420),(800+s,1150)],JK,118)+f'<g transform="translate({760+s:.0f} 960)"><rect x="-100" y="-62" width="200" height="124" rx="36" fill="#F7A9BC" stroke="{INK}" stroke-width="9"/><path d="M-60 -28H30" stroke="#fff" stroke-width="13"/></g>'+limb([(800+s,1130),(790+s,1070)],SKM,92)+fist(784+s,1020,0,SKM,1.3,-1)
def fallen(**k):
    """Max at six, sitting on the pavement with a scraped knee"""
    q=parts(**k); J='#4A5570'
    body='<clipPath id="fcb"><rect x="0" y="0" width="1600" height="1690"/></clipPath><g clip-path="url(#fcb)">'+P(q.max_body.replace('1540','2300').replace('1550','2300'),.56,360,560)+'</g>'
    far=limb([(600,1640),(850,1450),(900,1700)],'#3C465F',112)+g(shoe(0,0,0,.95),'translate(925 1752)')
    near=limb([(470,1690),(740,1450),(778,1730)],J,122)+f'<ellipse cx="738" cy="1448" rx="50" ry="46" fill="{MSK}" stroke="{INK}" stroke-width="7"/><path d="M712 1434l50 16M716 1462l40 10M734 1418l24 12" stroke="#C8433C" stroke-width="10"/>'+g(shoe(0,0,0,1.0),'translate(806 1790)')
    return far+body+near+limb([(604,1270),(566,1420),(672,1432)],MC,74,1)+fist(690,1430,80,MSK,.72)+P(q.max_head,.90,240,228)
