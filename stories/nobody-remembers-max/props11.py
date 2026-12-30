"""Part 11: Sam with Max's cookie, a stare that can't break, a honk, and the score."""
from props10 import *
from open2 import s5
def memory(t,gone,born=0,x=330,who='sam'):
    """what is in Mia's head, in a bubble over it. It bursts when she looks away. who='' is the boy with no face"""
    if t<born: return ''
    q=s5((t-born)/.2) if born else 1; u=(t-gone)/.3
    if u>=1: return ''
    if u>0: return ''.join(f'<path d="M{x+math.cos(i*.785)*(150+110*u):.0f} {440+math.sin(i*.785)*(130+110*u):.0f} L{x+math.cos(i*.785)*(215+130*u):.0f} {440+math.sin(i*.785)*(190+130*u):.0f}" stroke="#fff" stroke-width="{22*(1-u)+3:.0f}"/>' for i in range(8))
    f=g(sam_(0,0,book=0,mouth='smile',turn=.2,lx=.2,o=.9),f'translate({x} 470) scale(.52) translate(0 -900)') if who else f'<g transform="translate({x} 440)">{boy(3,.62)}</g>'
    return f'<g transform="translate({x} 640) scale({q:.2f}) translate({-x} -640)"><circle cx="{x+6}" cy="690" r="17" fill="#fff" stroke="{INK}" stroke-width="7"/><circle cx="{x+22}" cy="640" r="27" fill="#fff" stroke="{INK}" stroke-width="7"/><clipPath id="mem"><ellipse cx="{x}" cy="440" rx="215" ry="180"/></clipPath><ellipse cx="{x}" cy="440" rx="215" ry="180" fill="#FFF6DC"/><g clip-path="url(#mem)">{f}</g><ellipse cx="{x}" cy="440" rx="215" ry="180" fill="none" stroke="{INK}" stroke-width="10"/></g>'
def hallnight(clock='',o=.55):
    """school before anybody is in it"""
    return hall()+f'<rect x="-500" y="-400" width="2100" height="2800" fill="#12173C" opacity="{o}"/>'+(f'<g transform="translate(540 480)"><rect x="-210" y="-92" width="420" height="184" rx="30" fill="#0B0A16" stroke="#2B2846" stroke-width="9"/><text y="52" text-anchor="middle" font-family="PM" font-size="146" fill="#FF8A5C">{clock}</text></g>' if clock else '')
def samcookie(x,sh,side,hx,hy): return reach('sam',x,sh,side,hx,hy+14,GRS if side>0 else GRD)[0]+halfcookie(hx,hy-60,-8*side,.72)+fist(hx,hy,-20*side,SKS,.98,side)
def stare(t,m,s):
    """two pairs of eyes, one over the other"""
    a='<clipPath id="ste"><rect x="0" y="330" width="1080" height="500"/></clipPath><clipPath id="stf"><rect x="0" y="880" width="1080" height="500"/></clipPath>'; z=2.6
    return f'<rect x="-500" y="-400" width="2100" height="2800" fill="{INK}"/>{a}<g clip-path="url(#ste)"><rect y="330" width="1080" height="500" fill="#F7C9D2"/>{g(m,f"translate(540 580) scale({z}) translate(-540 -1095)")}</g><g clip-path="url(#stf)"><rect y="880" width="1080" height="500" fill="#A9D8C6"/>{g(s,f"translate(540 1130) scale({z}) translate(-540 -902)")}</g><path d="M0 330H1080M0 830H1080M0 880H1080M0 1380H1080" stroke="#fff" stroke-width="9"/>'
def burst(x,y,t,k=1.):
    """HONK!"""
    p=' '.join(f'{(330 if i%2 else 245)*math.cos(i*math.pi/12)*1.25:.0f},{(330 if i%2 else 245)*math.sin(i*math.pi/12)*.72:.0f}' for i in range(24))
    return f'<g transform="translate({x} {y}) rotate({-7+3*math.sin(t*38):.1f}) scale({k:.2f})"><polygon points="{p}" fill="#FFD766" stroke="{INK}" stroke-width="13"/><text y="56" text-anchor="middle" font-family="PX" font-size="164" fill="#E2674E" stroke="{INK}" stroke-width="16" paint-order="stroke">HONK!</text></g>'
def score(n):
    """the back page of the notebook. n = how much of it is there, 0..3"""
    ty=lambda x,y,u:f'<path d="M{x} {y} L{x+14} {y+150*u:.0f}" stroke="#3A3A46" stroke-width="17"/>' if u>0 else ''
    return f'<g transform="translate(540 900)"><rect x="-470" y="-560" width="960" height="1180" rx="30" fill="#3F5E57" stroke="{INK}" stroke-width="14"/><rect x="-430" y="-540" width="880" height="1130" rx="14" fill="#FBF6E6" stroke="{INK}" stroke-width="9"/>'+''.join(f'<path d="M-380 {v}H400" stroke="#C9DAE0" stroke-width="5"/>' for v in range(-260,560,130))+f'<g font-family="SH" fill="#45454F" stroke="#45454F" stroke-width="7" text-anchor="middle"><text x="-190" y="-270" font-size="230">SAM</text><text x="230" y="-270" font-size="230">MAX</text></g><path d="M20 -440 C10 -100 30 200 18 500M-380 -220 C-100 -236 200 -212 410 -226" stroke="#55555F" stroke-width="12" fill="none"/>{ty(-230,-130,min(1,n))}{ty(200,-130,min(1,max(0,n-1)))}</g>'
