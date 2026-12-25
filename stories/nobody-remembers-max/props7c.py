"""Extra places for the chase cut of episode 7."""
from props7 import *
HOG,HOGS,SKG='#6E8A86','#526B6C','#C2A596'
def pencilnote(x,y,rot=0,k=1.): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-330 -300 H330 V300 H-330Z" fill="#FFFBEA" stroke="{INK}" stroke-width="9"/><path d="M-330 -170H330M-330 -60H330M-330 50H330M-330 160H330" stroke="#D5E0E6" stroke-width="5"/><text y="-20" text-anchor="middle" font-family="SH" font-size="190" fill="#55555F" stroke="#55555F" stroke-width="4">Turn</text><text y="160" text-anchor="middle" font-family="SH" font-size="190" fill="#55555F" stroke="#55555F" stroke-width="4">around.</text><path d="M-90 -330 H90 V-262 H-90Z" fill="#F4E3A0" opacity=".92" stroke="{INK}" stroke-width="4"/></g>'
def pole(x=540): return f'<rect x="{x-120}" y="-1400" width="240" height="4000" fill="#8A6A50" stroke="{INK}" stroke-width="10"/><path d="M{x-60} -1400V2600M{x+30} -1400V2600M{x+80} -1400V2600" stroke="#6E5240" stroke-width="9"/>'
def twofingers(x,y,rot,sk,k=1.): return g(f'<path d="M-16 -20 L-46 -160 M24 -20 L52 -164" stroke="{INK}" stroke-width="52"/><path d="M-16 -20 L-46 -160 M24 -20 L52 -164" stroke="{sk}" stroke-width="38"/>'+fist(0,10,0,sk,.98),f'translate({x} {y}) rotate({rot}) scale({k})')
def samback(x,y,k=.98,wave=1,tilt=0):
    """Sam from behind, head to toe. y is where his feet are"""
    leg=''.join(limb([(a*96,820),(a*104,1700)],'#5C5A6E',150)+g(f'<path d="M-74 -50 H74 L86 40 H-86Z" fill="#8FA78C" stroke="{INK}" stroke-width="9"/><path d="M-92 26H92V60H-92Z" fill="#F4F0E8" stroke="{INK}" stroke-width="8"/>',f'translate({a*108} 1740)') for a in (-1,1))
    b=ghost(0,0,tilt=tilt,k=1).replace('V900','V880'); ar=limb([(-230,330),(-390,120),(-330,-140)],HOG,104)+twofingers(-322,-190,4,SKG) if wave else ''
    return g(leg+b+ar,f'translate({x} {y-1800*k:.0f}) scale({k})')
def bus7(x):
    w=''.join(f'<rect x="{a}" y="330" width="270" height="300" rx="26" fill="#A9DCEB" stroke="{INK}" stroke-width="10"/>' for a in range(120,2700,330))
    wh=''.join(f'<circle cx="{a}" cy="1890" r="170" fill="#2B2B3A" stroke="{INK}" stroke-width="10"/><circle cx="{a}" cy="1890" r="80" fill="#AEB8C8"/>' for a in (520,2300))
    return g(f'<rect x="0" y="100" width="2850" height="1780" rx="90" fill="#F2B93B" stroke="{INK}" stroke-width="12"/>{w}<path d="M0 760H2850M0 1500H2850" stroke="{INK}" stroke-width="26"/><text x="1420" y="1180" text-anchor="middle" font-family="PX" font-size="300" fill="{INK}">SCHOOL BUS</text>{wh}',f'translate({x:.0f} 0)')
def runner(x,t,who='max',rate=13.):
    """legs at full speed, from the chest down"""
    J,J2,SHO,HO,HS,SK=('#4A5570','#3C465F','#E2674E',MC,'#C98A2B',MSK) if who=='max' else ('#5C5A6E','#4A4860','#8FA78C',HOG,HOGS,SKG)
    p=t*rate; hip=790-34*abs(math.sin(p))
    def leg(q,c):
        a=math.sin(q); lift=max(0,math.cos(q)); kx=x+150*a+110*lift; ky=hip+440-90*lift; fx=x+330*a-150*lift*(a<.3); fy=1740-330*lift*(1 if a<.4 else .55)
        return limb([(x,hip),(kx,ky),(fx,fy-60)],c,142)+f'<g transform="translate({fx+16:.0f} {fy:.0f}) rotate({38*lift-14*a:.0f})"><path d="M-84 -66 H-6 C6 -26 48 -16 96 -6 C116 6 116 40 108 48 H-84Z" fill="{SHO}" stroke="{INK}" stroke-width="8"/><path d="M-90 36H110V60H-90Z" fill="#F4F0E8" stroke="{INK}" stroke-width="7"/></g>'
    def ar(q,c): a=math.sin(q); return limb([(x-10,180),(x-70+130*a,470),(x+100+190*a,420-90*a)],c,108,1)+fist(x+116+194*a,410-92*a,-60,SK,.94)
    torso=g(sh('rt'+who,f'M{x-180} -700 H{x+190} C{x+214} 200 {x+190} 600 {x+176} 830 H{x-176} C{x-196} 600 {x-210} 200 {x-180} -700Z',HO,f'<path d="M{x-240} -700H{x-100} C{x-120} 200 {x-90} 600 {x-90} 860H{x-240}Z" fill="{HS}"/>',9),f'rotate(9 {x} 800)')
    return ar(p,HS if who!='max' else '#8A6038')+leg(p+math.pi,J2)+leg(p,J)+torso+ar(p+math.pi,HO)
def speed(t,n=16): return ''.join(f'<path d="M{(i*397-t*5200)%2200-500:.0f} {(i*211)%1900} h{180+i%4*70}" stroke="#fff" stroke-width="9" opacity=".7"/>' for i in range(n))
def porch(lift=0,key_=1,hand=None):
    """the front step, looking down. Mom's plants give it away"""
    bd=''.join(f'<path d="M-500 {y}H1600" stroke="#A98F74" stroke-width="8"/>' for y in range(900,2400,170))
    door=f'<rect x="-500" y="-400" width="2100" height="1240" fill="#C6D3DE"/>'+''.join(f'<path d="M-500 {y}H1600" stroke="#A9B9C9" stroke-width="7"/>' for y in range(-380,840,90))+f'<rect x="250" y="-400" width="580" height="1240" fill="#F7F2E6" stroke="{INK}" stroke-width="10"/><rect x="300" y="-400" width="480" height="1240" fill="#7C4B5E" stroke="{INK}" stroke-width="9"/><rect x="360" y="380" width="360" height="380" fill="none" stroke="#5E3547" stroke-width="12"/><circle cx="730" cy="300" r="26" fill="#F6D860" stroke="{INK}" stroke-width="7"/>'
    k_=f'<g transform="translate(610 1290) rotate(-20)"><circle cx="-60" r="44" fill="none" stroke="{INK}" stroke-width="34"/><path d="M-20 0H110M70 0V40M100 0V34" stroke="{INK}" stroke-width="34"/><circle cx="-60" r="44" fill="none" stroke="#F2C94C" stroke-width="18"/><path d="M-20 0H110M70 0V40M100 0V34" stroke="#F2C94C" stroke-width="18"/></g>'
    mt=f'<path d="M170 1060 H910 L{970-190*lift:.0f} {1480-170*lift:.0f} L{560+60*lift:.0f} 1480 H110Z" fill="#8A6A50" stroke="{INK}" stroke-width="10"/><text x="500" y="1220" text-anchor="middle" font-family="PX" font-size="120" fill="#F4E9D2">HOME</text>'+(f'<path d="M{970-190*lift:.0f} {1480-170*lift:.0f} L{560+60*lift:.0f} 1480 L{640:.0f} {1310}Z" fill="#6E5240" stroke="{INK}" stroke-width="9"/>' if lift>.05 else '')
    h=''
    if hand is not None: hx,hy=hand; h=limb([(1350,1900),(hx+130,hy+110)],HOG,120)+fist(hx,hy,-60,SKG,1.25)
    return door+f'<rect x="-500" y="840" width="2100" height="1700" fill="#C4AA8C"/><path d="M-500 840H1600" stroke="{INK}" stroke-width="10"/>{bd}'+plant(110,720,.95)+plant(960,720,.95)+(k_ if key_ and lift>.3 else '')+mt+(g(k_,f'translate({hand[0]-560} {hand[1]-1330})') if hand and not key_ else '')+h
def mirror(inside,x=130,y=150,w=820,h=1300):
    """whatever is in the bathroom mirror, and the wall around it"""
    return bathroom()+f'<clipPath id="mir"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="60"/></clipPath><g clip-path="url(#mir)"><rect x="-500" y="-400" width="2100" height="2800" fill="#D7EEEA"/>{inside}<path d="M{x+60} {y+420} L{x+400} {y-20}M{x+60} {y+560} L{x+520} {y-20}" stroke="#fff" stroke-width="26" opacity=".35"/></g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="60" fill="none" stroke="{INK}" stroke-width="46"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="60" fill="none" stroke="#F4EFE4" stroke-width="28"/>'
def hiding(x,shift=0,y=0,**k):
    """Sam with his notebook up in front of his face"""
    f=g(samsbook(0,0,.46),f'translate(352 {960+y}) rotate(-3)')+limb([(60,2500),(20,1500),(180,1150+y)],HOGS,104)+limb([(660,2500),(700,1500),(520,1140+y)],HOG,104)+fist(206,1100+y,70,SKG,.96)+fist(500,1090+y,-70,SKG,.96,-1)
    return sam_(x,shift,col=0,book=0,front=f,**k)
def brushing(x,t,shift=0,**k):
    """Sam, brushing his teeth, entirely at home"""
    d=14*math.sin(t*16) if k.pop('go',1) else 0
    f=g(brush(0,0,0,'#8FA78C','#C4D3B8',.62,560,1,'S',1),f'translate({318+d:.0f} 1002) rotate(-62)')+limb([(740,2500),(760,1560),(640+d,1240)],mix(HOG,'#5FA08C',1),104)+fist(560+d,1158,-60,SKS,.98)+''.join(f'<circle cx="{318+a}" cy="{1010+b}" r="{r}" fill="#fff" stroke="#BFD8E0" stroke-width="4"/>' for a,b,r in ((-20,6,15),(4,16,18),(24,6,13)))
    return sam_(x,shift,book=0,front=f,**k)
