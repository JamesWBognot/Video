"""Places, props and one new face that arrive in episode 7: the morning street, the curb, and Sam from the front."""
from props6 import *
from mias import mix
SKS='#D9AE96'
# ---- the street in the morning. Max's own units: he sits at x=352, the sidewalk is y 1600-1800, the road starts at 1960
def morning(shift=0):
    def house(x,c,r,w=620):
        win=lambda a,b:f'<rect x="{a}" y="{b}" width="120" height="150" fill="#DDF1F4" stroke="#FFF8EA" stroke-width="16"/><path d="M{a+60} {b}v150M{a} {b+75}h120" stroke="#FFF8EA" stroke-width="8"/>'
        return f'<path d="M{x} 640 H{x+w} V1500 H{x}Z" fill="{c}" stroke="{INK}" stroke-width="8"/><path d="M{x-60} 650 L{x+w/2} 360 L{x+w+60} 650Z" fill="{r}" stroke="{INK}" stroke-width="8"/>{win(x+70,760)}{win(x+w-190,760)}<rect x="{x+w/2-70}" y="1060" width="140" height="440" fill="{r}" stroke="{INK}" stroke-width="7"/>'
    sky='<rect x="-1200" y="-1400" width="3800" height="4600" fill="#BFE3EE"/><rect x="-1200" y="200" width="3800" height="1400" fill="#FBE9C9" opacity=".55"/><circle cx="1010" cy="-60" r="120" fill="#FFF3C2"/>'
    cl='<g fill="#fff" opacity=".85"><ellipse cx="40" cy="-40" rx="190" ry="46"/><ellipse cx="110" cy="-90" rx="110" ry="60"/><ellipse cx="780" cy="190" rx="170" ry="38"/><ellipse cx="-560" cy="120" rx="170" ry="44"/><ellipse cx="1500" cy="60" rx="180" ry="44"/></g>'
    hs=house(-820,'#E8C9A6','#B5674E')+house(-60,'#C6D3DE','#7C4B5E')+house(700,'#D9DDB4','#5E7F66')+house(1460,'#E8C9A6','#B5674E')
    fence=''.join(f'<path d="M{x} 1610 V1290 L{x+34} 1250 L{x+68} 1290 V1610Z" fill="#FFFDF4" stroke="{INK}" stroke-width="6"/>' for x in range(-1160,2560,92))
    return sky+cl+hs+f'<rect x="-1200" y="1440" width="3800" height="200" fill="#8DBB74"/><path d="M-1200 1360H2600M-1200 1510H2600" stroke="{INK}" stroke-width="40"/><path d="M-1200 1360H2600M-1200 1510H2600" stroke="#FFFDF4" stroke-width="28"/>'+fence+\
      f'<rect x="-1200" y="1600" width="3800" height="210" fill="#D9D3C6"/><path d="M-1200 1600H2600" stroke="{INK}" stroke-width="8"/>'+''.join(f'<path d="M{x} 1604 L{x-50} 1800" stroke="#B7AF9F" stroke-width="7"/>' for x in range(-1000,2600,420))+curb()
def curb(): return f'<rect x="-1200" y="1800" width="3800" height="150" fill="#BDB5A6"/><path d="M-1200 1800H2600" stroke="{INK}" stroke-width="8"/>'+''.join(f'<path d="M{x} 1804V1946" stroke="#9A9283" stroke-width="7"/>' for x in range(-790,2600,420))+f'<rect x="-1200" y="1950" width="3800" height="1500" fill="#6E7488"/><path d="M-1200 1950H2600" stroke="{INK}" stroke-width="8"/>'
def seated(front='',hands=1,dy=0,**k):
    """Max on the curb, facing us, knees up, forearms on his knees"""
    q=parts(**k); J,J2='#4A5570','#3C465F'
    body='<clipPath id="stb"><path d="M-200 900 H1000 V1500 H540 V1790 H164 V1500 H-200Z"/></clipPath><g clip-path="url(#stb)">'+q.max_body.replace('1540','2300').replace('1550','2300')+'</g>'
    leg=lambda a:limb([(352+a*92,1740),(352+a*188,1470)],J2,156)+limb([(352+a*188,1480),(352+a*170,1990)],J,150)+foot(352+a*178,2030,a)
    arms=''.join(limb([(352+a*178,1290),(352+a*246,1440),(352+a*74,1500)],MC,100,1) for a in (-1,1))+fist(352+52,1508,-80,MSK,.94)+fist(352-46,1500,80,MSK,.94,-1) if hands else ''
    return g(body+leg(-1)+leg(1)+arms+q.max_head+front,f'translate(0 {dy})')
def foot(x,y,a): return f'<path d="M{x-74} {y-46} C{x-60} {y-84} {x+60} {y-84} {x+74} {y-46} L{x+86} {y+34} H{x-86}Z" fill="#E2674E" stroke="{INK}" stroke-width="8"/><path d="M{x-92} {y+22} H{x+92} V{y+56} H{x-92}Z" fill="#F4F0E8" stroke="{INK}" stroke-width="7"/><path d="M{x-30} {y-50}h60M{x-34} {y-24}h68" stroke="#fff" stroke-width="9"/>'
def bird(x,y,k=1.,flip=1,hop=0,look=0,wing=0,c='#5C9BD1',c2='#F2A65E'):
    """a small round bird that has made up its mind"""
    w=f'<path d="M-10 -60 C-50 {-70-90*wing:.0f} -120 {-60-110*wing:.0f} -128 {-24-70*wing:.0f} C-90 -10 -40 -16 -6 -30Z" fill="{mix(c,"#26345E",.35)}" stroke="{INK}" stroke-width="7"/>'
    return f'<g transform="translate({x} {y-hop:.0f}) scale({k*flip} {k})"><path d="M-14 -8 V26 M18 -8 V26 M-26 26h24M6 26h24" stroke="#C9762E" stroke-width="8"/><path d="M-92 -50 L-170 -74 L-160 -34Z" fill="{mix(c,"#26345E",.35)}" stroke="{INK}" stroke-width="7"/><path d="M-100 -52 C-96 -8 -40 6 6 4 C70 0 96 -50 88 -98 C84 -146 20 -156 -4 -116 C-20 -90 -60 -84 -100 -52Z" fill="{c}" stroke="{INK}" stroke-width="8"/><path d="M78 -60 C74 -20 40 -4 4 -4 C-20 -10 0 -60 30 -70Z" fill="{c2}"/><path d="M84 -104 L124 -90 L84 -78Z" fill="#F2B93B" stroke="{INK}" stroke-width="6"/><circle cx="{50+look*5}" cy="-106" r="8" fill="{INK}"/>{w}</g>'
def bill(x,y,rot=0,k=1.): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-110" y="-50" width="220" height="100" rx="6" fill="#A9CF9B" stroke="{INK}" stroke-width="7"/><rect x="-94" y="-35" width="188" height="70" fill="none" stroke="#6C9A66" stroke-width="5"/><circle r="28" fill="#D5E8C8" stroke="#6C9A66" stroke-width="5"/><text y="17" text-anchor="middle" font-family="PX" font-size="46" fill="#4F7A4C">$</text></g>'
def sonnote(x,y,rot=0,k=1.,w=1.):
    """what Mom wrote before she forgot. The drawing is doing its best"""
    doodle='<g fill="none" stroke="#2B4C8C" stroke-width="10"><path d="M-92 30 C-116 -80 -50 -130 16 -126 C100 -120 116 -30 94 50 C76 130 -72 134 -92 30Z"/><path d="M-98 -40 L-150 -96 L-84 -100 L-80 -176 L-24 -128 L10 -190 L46 -126 L112 -160 L104 -70"/><circle cx="-34" cy="0" r="25"/><circle cx="48" cy="-10" r="13"/><path d="M-46 66 C-10 104 30 100 62 58"/><path d="M2 14 L22 40 L0 44"/><path d="M-60 126 C-96 156 -140 190 -146 250M60 126 C100 150 140 190 148 250"/></g><circle cx="-30" cy="4" r="9" fill="#2B4C8C"/><circle cx="50" cy="-8" r="7" fill="#2B4C8C"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-330" y="-440" width="660" height="880" rx="8" fill="#FFFBEA" stroke="{INK}" stroke-width="9"/><path d="M-330 -330H330" stroke="#F0B9B0" stroke-width="5"/>'+''.join(f'<path d="M-318 {v}H318" stroke="#CFE0EA" stroke-width="4"/>' for v in range(-250,430,90))+f'<text y="-216" text-anchor="middle" font-family="MH" font-size="104" fill="#2B4C8C">YOU HAVE</text><text y="-112" text-anchor="middle" font-family="MH" font-size="118" fill="#D93B36">A SON!!</text><g transform="translate(-10 130) scale(1.02)">{doodle}</g><path d="M190 60 C140 10 120 -40 158 -52 C180 -58 190 -40 192 -28 C198 -42 212 -56 232 -48 C262 -30 236 20 190 60Z" fill="#E2675E"/><text x="-300" y="418" font-family="MH" font-size="62" fill="#2B4C8C">{"love, YOU"[:int(9*w+.01)]}</text><rect x="-80" y="-476" width="160" height="70" fill="#F4E3A0" opacity=".9" transform="rotate(-3)"/></g>'
# ---- Sam
def sam_(x,shift=0,front='',col=1.,wave=0,book=1,pen=1,kid=0,**k):
    """the boy who remembers. col 0 = washed out, the way everyone else sees him; 1 = the way Max does"""
    m=lambda a,b:mix(a,b,col); sk=m('#C2A596',SKS); HA,HD,HL=m('#6A5450','#8A5A3C'),m('#4A3A40','#6A4230'),m('#937A6E','#B98458'); HO,HS=m('#6E8A86','#5FA08C'),m('#526B6C','#467A70')
    d='M-126 46 C-160 0 -168 -98 -142 -146 C-156 -152 -164 -164 -164 -178 C-146 -170 -130 -174 -120 -182 C-96 -218 -68 -230 -46 -234 C-52 -250 -48 -264 -38 -274 C-26 -254 -6 -244 16 -244 C26 -260 42 -268 58 -270 C50 -254 52 -242 60 -234 C104 -222 138 -184 146 -140 C158 -138 170 -142 180 -152 C180 -130 168 -114 154 -106 C160 -60 154 -20 138 26 C130 10 126 -14 124 -46 C116 -34 106 -28 94 -28 C98 -44 98 -60 92 -76 C78 -50 58 -38 36 -36 C44 -52 46 -70 40 -88 C20 -56 -10 -42 -42 -42 C-32 -54 -28 -68 -32 -84 C-50 -56 -72 -42 -98 -38 C-104 -6 -112 24 -126 46Z'
    fr=sh('smf',d,HA,f'<path d="M40 -260 C130 -200 150 -80 130 40 H200 V-260Z" fill="{HD}" opacity=".7"/><path d="M-122 -110 C-110 -164 -66 -196 -10 -200 C-52 -172 -84 -140 -92 -92Z" fill="{HL}"/>',7)+f'<path d="M-6 -200 C-14 -160 -22 -120 -32 -86M60 -196 C66 -160 54 -120 40 -90M112 -160 C118 -130 108 -100 92 -78" fill="none" stroke="{HD}" stroke-width="6"/>'
    pencil_=f'<g transform="translate(-192 -72) rotate(24)"><path d="M-74 -11 H70 L96 0 L70 11 H-74Z" fill="#F2B93B" stroke="{INK}" stroke-width="6"/><path d="M-96 -11 H-74 V11 H-96Z" fill="#E88A8A" stroke="{INK}" stroke-width="6"/></g>'
    hd=head(355,872,face=mf,skin=sk,iris='#5E7F4E',front=fr+(pencil_ if pen else ''),brc=HD,lash=0,id='sm',blush='#D98A78',**{**dict(flip=1),**k})
    bd=mias.hoodie('smo',HO,HS,sk,430,90).replace('1900','2600'); bd=g(bd,'translate(-430 -90)')
    if kid: bd=g(bd,'translate(355 1000) scale(.62) translate(-355 -1030)')      # at ten: the same head on a smaller body
    hand=''
    if wave: # two fingers, the same as in the photo
        hy=1090+500*(1-wave); hand=reach_(176,1256,-1,96,hy+70,HS)[0]+g(f'<path d="M-16 -20 L-46 -160 M24 -20 L52 -164" stroke="{INK}" stroke-width="52"/><path d="M-16 -20 L-46 -160 M24 -20 L52 -164" stroke="{sk}" stroke-width="38"/>'+fist(0,10,0,sk,.98),f'translate(100 {hy:.0f}) rotate(-6)')
    bk=g(samsbook(0,0,.46),'translate(440 1420) rotate(-6)')+reach_(536,1256,1,566,1500,HO)[0]+fist(560,1500,-60,sk,.96) if book else ''
    return stand(x,shift,.98,355,bd+bk+hd+hand+front)
def samsbook(x,y,k=1.): 
    return f'<g transform="translate({x} {y}) scale({k})"><rect x="-300" y="-390" width="640" height="800" rx="26" fill="#F7F1E0" stroke="{INK}" stroke-width="14"/><rect x="-330" y="-410" width="640" height="800" rx="30" fill="#3F5E57" stroke="{INK}" stroke-width="16"/><path d="M-250 -404V384" stroke="#2C443F" stroke-width="18"/><g transform="translate(26 -90) rotate(-4)"><rect x="-150" y="-126" width="300" height="252" rx="14" fill="#FFF3C8" stroke="{INK}" stroke-width="12"/><text y="82" text-anchor="middle" font-family="MH" font-size="232" fill="#55555F">S</text></g></g>'
def passing(x,t,on=1):
    """Sam going by behind Max. From the curb all you ever see of people is this much"""
    p=t*7.4; hip=770-10*abs(math.sin(p)); J='#5C5A6E'; J2='#4A4860'; HO,HS='#6E8A86','#526B6C'
    def leg(q,c):
        fx=x+250*math.sin(q); up=max(0,math.cos(q))*110; fy=1740-up; kx=(x+fx)/2+54+40*max(0,math.cos(q)); ky=(hip+fy)/2-20
        return limb([(x,hip),(kx,ky),(fx,fy-60)],c,138)+f'<g transform="translate({fx+16:.0f} {fy:.0f}) rotate({-16*math.sin(q) if up<5 else 14:.0f})"><path d="M-84 -66 H-6 C6 -26 48 -16 96 -6 C116 6 116 40 108 48 H-84Z" fill="#8FA78C" stroke="{INK}" stroke-width="8"/><path d="M-90 36H110V60H-90Z" fill="#F4F0E8" stroke="{INK}" stroke-width="7"/></g>'
    sw=math.sin(p); hx=x+150*sw; hy=700+20*abs(sw)
    far=limb([(x,120),(x-110*sw,430),(x-190*sw+40,690)],HS,104)+fist(x-196*sw+44,720,0,'#C2A596',.94)
    torso=sh('pst',f'M{x-190} -700 H{x+190} C{x+214} 200 {x+196} 600 {x+186} 800 H{x-186} C{x-200} 600 {x-214} 200 {x-190} -700Z',HO,f'<path d="M{x-240} -700H{x-90} C{x-120} 200 {x-80} 600 {x-90} 860H{x-240}Z" fill="{HS}"/>',9)+f'<path d="M{x-186} 744 H{x+186}" stroke="{HS}" stroke-width="12"/>'
    near=limb([(x,120),(x+90*sw-20,430),(hx,hy-20)],HO,108,1)+g(samsbook(0,0,.34),f'translate({hx+20:.0f} {hy+110:.0f}) rotate(6)')+fist(hx,hy+10,0,'#C2A596',.94)
    return far+leg(p+math.pi,J2)+leg(p,J)+torso+near

def nightkit(): return '<rect x="-500" y="-300" width="700" height="2700" fill="#3E5F78"/><rect x="900" y="-300" width="700" height="2700" fill="#54648C"/>'+kitchen(KP,0)
def clk7(ck,cc,k): return f'<g transform="translate(540 210) scale({k})"><rect x="-330" y="-92" width="660" height="184" rx="34" fill="#0B0A16" stroke="#2B2846" stroke-width="8"/><text x="0" y="50" text-anchor="middle" font-family="PM" font-size="138" fill="{cc}" stroke="{cc}" stroke-width="3">{ck}</text></g>' if k>0 else ''
