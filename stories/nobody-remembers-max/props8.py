"""Places and props for episode 8: the bathroom door from both sides, the plunger, the towel, the sheriff without his hat, the roof by day, the notebook page."""
from props7c import *
from props4 import ledge
SFS='#C98B63'; SFU='#A68A58'
def plunger(x,y,rot=0,k=1.): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M0 -20 V520" stroke="{INK}" stroke-width="50"/><path d="M0 -20 V520" stroke="#D9A766" stroke-width="34"/><path d="M-120 0 C-130 -110 -60 -170 0 -170 C60 -170 130 -110 120 0 C70 30 -70 30 -120 0Z" transform="rotate(180) translate(0 -20)" fill="#C8493F" stroke="{INK}" stroke-width="10"/><path d="M-60 -60 C-50 -20 -30 0 -10 10" transform="translate(-20 20)" stroke="#E88378" stroke-width="14" fill="none"/></g>'
def plung(x,y,rot=0,k=1.):
    """cup at (x,y), handle running away from it"""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M0 60 V640" stroke="{INK}" stroke-width="52"/><path d="M0 60 V640" stroke="#D9A766" stroke-width="35"/><path d="M-128 -10 C-128 70 -60 120 0 120 C60 120 128 70 128 -10Z" fill="#C8493F" stroke="{INK}" stroke-width="10"/><ellipse cx="0" cy="-10" rx="128" ry="34" fill="#8E2F2A" stroke="{INK}" stroke-width="10"/><path d="M-92 40 C-76 72 -50 88 -24 94" stroke="#E88378" stroke-width="14" fill="none"/></g>'
def cell(x,y,rot=0,k=1.): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-46" y="-100" width="92" height="200" rx="18" fill="#2B2B3A" stroke="{INK}" stroke-width="9"/><circle cx="0" cy="-74" r="8" fill="#6E7488"/></g>'
def landing():
    """the hallway, the bathroom door shut, light under it"""
    door=f'<rect x="150" y="-400" width="640" height="2100" fill="#F7F2E6" stroke="{INK}" stroke-width="10"/><rect x="200" y="-400" width="540" height="2060" fill="#DCE6E4" stroke="{INK}" stroke-width="9"/><rect x="270" y="-400" width="400" height="900" fill="none" stroke="#B9CBC8" stroke-width="13"/><rect x="270" y="640" width="400" height="800" fill="none" stroke="#B9CBC8" stroke-width="13"/><circle cx="262" cy="1130" r="34" fill="#F6D860" stroke="{INK}" stroke-width="8"/>'
    return f'<rect x="-500" y="-400" width="2100" height="2100" fill="#7A6276"/>{door}<rect x="200" y="1640" width="540" height="34" fill="#FFF3C8"/><path d="M-500 1690H1600V2700H-500Z" fill="#A87C52"/><path d="M-500 1690H1600" stroke="{INK}" stroke-width="10"/>'
def doorway(u=1.):
    """the same door from the bathroom, thrown open"""
    return bathroom()+f'<rect x="130" y="60" width="820" height="2400" fill="#7A6276" stroke="{INK}" stroke-width="12"/><path d="M130 1760H950V2460H130Z" fill="#A87C52"/><rect x="130" y="60" width="820" height="2400" fill="none" stroke="{INK}" stroke-width="56"/><rect x="130" y="60" width="820" height="2400" fill="none" stroke="#F7F2E6" stroke-width="38"/><path d="M944 84 L{950+330*u:.0f} {84-130*u:.0f} V2700 L944 2460Z" fill="#DCE6E4" stroke="{INK}" stroke-width="10"/><circle cx="{950+270*u:.0f}" cy="1180" r="32" fill="#F6D860" stroke="{INK}" stroke-width="8"/>'
def towel(x,y,rot=0,k=1.): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-130 -20 C-90 -46 90 -46 130 -20 C142 120 130 260 138 380 C90 398 40 380 0 392 C-46 402 -92 380 -138 390 C-128 250 -142 120 -130 -20Z" fill="#F2B8A0" stroke="{INK}" stroke-width="10"/><path d="M-134 300 C-60 284 60 312 136 296M-134 334 C-60 318 60 346 137 330" stroke="#fff" stroke-width="13" fill="none"/><path d="M-60 -20 C-50 80 -66 170 -56 270M50 -24 C60 70 44 170 56 270" stroke="#D98F78" stroke-width="8" fill="none"/></g>'
HATP='M-124 -110 C-150 -250 -90 -290 -30 -262 C0 -250 20 -250 50 -262 C110 -286 150 -240 134 -108Z'; BRIM='M-226 -124 C-120 -80 130 -80 234 -124 C214 -60 90 -50 4 -50 C-90 -50 -206 -60 -226 -124Z'
def hat(x,y,rot=0,k=1.12): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})">'+sh('h8','M-124 -110 C-150 -250 -90 -290 -30 -262 C0 -250 20 -250 50 -262 C110 -286 150 -240 134 -108Z','#8A6238','<path d="M-150 -150H160V-104H-150Z" fill="#4A3020"/>')+sh('h9',BRIM,'#9C7244','')+'</g>'
def sheriff8(x,shift=0,on=1,**k):
    """the sheriff. on=0: what is under the hat"""
    s=sheriff_(x,shift,**k)
    if on: return s
    a=s.index('<clipPath id="sfh"'); b=s.index('<g transform="translate(',s.index('<clipPath id="sfr"')); d='M-126 -40 C-144 -200 -66 -232 4 -232 C84 -232 152 -196 138 -36'
    return s[:a]+f'<path d="{d}Z" fill="{SFS}"/><path d="{d}" fill="none" stroke="{INK}" stroke-width="7"/><path d="M-70 -150 C-54 -186 -20 -200 10 -202" stroke="#F0BE94" stroke-width="16" fill="none"/><path d="M20 -232 C16 -262 34 -276 52 -270M6 -232 C-4 -256 -18 -262 -30 -256" stroke="#5B4030" stroke-width="7" fill="none"/>'+s[b:]
def roofday():
    """the school roof in late afternoon"""
    r=__import__('props4').roof(0)
    for a,b in (('#0E1236','#F2A477'),('#4A4B8E','#FBE3B4'),('#1A1E45','#C98A78'),('#20264F','#A8707A'),('#2E3568','#8A5A6A'),('#F6F0D4','#FFF3C2'),('#E4DCB8','#FFF3C2'),('#E6EAFF','#F9C79A')): r=r.replace(a,b)
    return r
def ledgeday(y=1470): return ledge(y).replace('#6C5A78','#B98A78').replace('#8E7A98','#D9AE94').replace('#57475F','#97695C')
def outside(t,inside):
    """somebody standing in the dark, looking in at a kitchen with the light on"""
    br=''.join(f'<path d="M{x} {y}h150" stroke="#2C3050" stroke-width="8"/>' for i,y in enumerate(range(-100,2300,90)) for x in range(-300+(i%2)*110,1400,330))
    return f'<rect x="-500" y="-400" width="2100" height="2800" fill="#353A5E"/>{br}<clipPath id="wn"><rect x="150" y="260" width="780" height="620"/></clipPath><rect x="70" y="180" width="940" height="780" fill="#FFE2A0" opacity=".16"/><g clip-path="url(#wn)">{inside}</g><path d="M540 260V880M150 560H930" stroke="{INK}" stroke-width="30"/><path d="M540 260V880M150 560H930" stroke="#F7F2E6" stroke-width="18"/><rect x="150" y="260" width="780" height="620" fill="none" stroke="{INK}" stroke-width="44"/><rect x="150" y="260" width="780" height="620" fill="none" stroke="#F7F2E6" stroke-width="28"/><rect x="110" y="894" width="860" height="46" fill="#F7F2E6" stroke="{INK}" stroke-width="9"/>'+ghost(800,1170,k=1.3)
def mianote(w=1.,x=540,y=900,k=1.):
    """the page that was there before Max said a word. w = how much of line one is written"""
    ln=''.join(f'<path d="M-380 {v}H400" stroke="#C9DAE0" stroke-width="5"/>' for v in range(-260,560,130))
    face='<g transform="translate(270 -390) scale(.8)" fill="none" stroke="#6B6B74" stroke-width="9"><path d="M-70 30 C-90 -80 -40 -120 6 -120 C70 -118 90 -50 72 30 C50 84 -46 84 -70 30Z"/><path d="M-80 90 C-120 0 -110 -130 0 -140 C110 -136 124 0 88 96"/><path d="M-62 -50 C-30 -40 20 -60 40 -96"/><path d="M-26 -10v.1M34 -10v.1" stroke-width="16"/><path d="M-18 34 C0 48 20 46 34 30"/></g>'
    tx='1. hates raisins'; n=int(len(tx)*w+.01)
    return f'<g transform="translate({x} {y}) scale({k})"><rect x="-470" y="-560" width="960" height="1180" rx="30" fill="#3F5E57" stroke="{INK}" stroke-width="14"/><rect x="-430" y="-540" width="880" height="1130" rx="14" fill="#FBF6E6" stroke="{INK}" stroke-width="9"/>{ln}<path d="M-330 -540V590" stroke="#E9B7AE" stroke-width="5"/>'+''.join(f'<circle cx="-390" cy="{v}" r="17" fill="#3F5E57" stroke="{INK}" stroke-width="6"/>' for v in (-420,20,460))+f'<text x="-290" y="-320" font-family="SH" font-size="250" fill="#55555F" stroke="#55555F" stroke-width="6">MIA</text><path d="M-290 -286 C-150 -300 0 -280 90 -292" stroke="#55555F" stroke-width="9" fill="none"/>{face}<text x="-300" y="-150" font-family="SH" font-size="112" fill="#55555F" stroke="#55555F" stroke-width="2">{tx[:n]}</text>'+''.join(f'<text x="-300" y="{-20+130*i}" font-family="SH" font-size="112" fill="#8A8A92">{i+2}.</text>' for i in range(4))+'</g>'
def pencil8(x,y,rot=0,k=1.): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M0 0 L44 -24 V24Z" fill="#F6E2B8" stroke="{INK}" stroke-width="7"/><path d="M0 0 L16 -9 V9Z" fill="{INK}"/><rect x="44" y="-24" width="300" height="48" fill="#F2B93B" stroke="{INK}" stroke-width="7"/><rect x="344" y="-24" width="46" height="48" fill="#E88A8A" stroke="{INK}" stroke-width="7"/></g>'
