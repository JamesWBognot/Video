"""Part 9: a mop closet, a mop for a wig, cue cards, half a cookie, a handful of raisins, and a page that is filling up."""
from props8 import *
from props3 import *
from props7c import *
GRS,GRD='#5FA08C','#52777F'
def closet():
    """where the school keeps its mops"""
    sh_=lambda y:f'<rect x="-500" y="{y}" width="2100" height="40" fill="#8A6A50" stroke="{INK}" stroke-width="8"/>'
    jug=lambda x,y,c,t:f'<g transform="translate({x} {y})"><path d="M-60 0 V-130 C-60 -170 -30 -170 -26 -200 H26 C30 -170 60 -170 60 -130 V0Z" fill="{c}" stroke="{INK}" stroke-width="8"/><rect x="-32" y="-232" width="64" height="36" rx="8" fill="#F4EFE4" stroke="{INK}" stroke-width="7"/><rect x="-46" y="-110" width="92" height="70" rx="8" fill="#FFF6DF"/><text y="-60" text-anchor="middle" font-family="PX" font-size="40" fill="#33406A">{t}</text></g>'
    rollp=lambda x,y:f'<g transform="translate({x} {y})"><rect x="-56" y="-120" width="112" height="120" rx="16" fill="#F7F3EA" stroke="{INK}" stroke-width="8"/><ellipse cy="-120" rx="56" ry="20" fill="#E4DCCB" stroke="{INK}" stroke-width="7"/><ellipse cy="-120" rx="18" ry="7" fill="#8A6A50"/></g>'
    items=''.join(jug(x,300,c,t) for x,c,t in ((-260,'#5C9BD1','SUDS'),(-90,'#E2674E','WOW'),(420,'#6FB36A','GOO'),(900,'#5C9BD1','SUDS'),(1220,'#E2674E','WOW')))+''.join(rollp(x,300) for x in (110,240,620,740,1070,1400))
    items+=''.join(jug(x,640,c,t) for x,c,t in ((-150,'#6FB36A','GOO'),(560,'#5C9BD1','SUDS'),(1130,'#6FB36A','GOO')))+''.join(rollp(x,640) for x in (30,160,730,1290))
    return f'<rect x="-500" y="-400" width="2100" height="2800" fill="#6F6A8C"/>'+''.join(f'<path d="M{x} -400V2400" stroke="#635E7F" stroke-width="8"/>' for x in range(-460,1600,150))+sh_(300)+sh_(640)+items+f'<path d="M540 -400V-60" stroke="{INK}" stroke-width="10"/><circle cx="540" cy="-20" r="50" fill="#FFF2B8" stroke="{INK}" stroke-width="8"/>'
def mopwig(sway=0):
    """in a person's own units: a string mop, worn"""
    Y,D,L='#F2C95B','#CF9638','#FFE49A'; S=[]
    for i,(a,b,e) in enumerate(((-30,-190,430),(-20,-172,330),(-10,-150,440),(30,190,430),(20,172,330),(10,150,440),(-24,-128,210),(24,128,210),(-16,-92,150),(16,92,146),(-8,-52,122),(8,50,124),(0,-6,112))):
        x0,y0=355+a,652; x1,y1=355+b+sway*(e/430),652+e; S.append(f'<path d="M{x0} {y0} C{355+b*1.02:.0f} {y0+14} {355+b*1.12:.0f} {y0+e*.45:.0f} {x1:.0f} {y1:.0f}" fill="none" stroke="{INK}" stroke-width="54"/><path d="M{x0} {y0} C{355+b*1.02:.0f} {y0+14} {355+b*1.12:.0f} {y0+e*.45:.0f} {x1:.0f} {y1:.0f}" fill="none" stroke="{(Y,L,D)[i%3]}" stroke-width="40"/>')
    return f'<path d="M355 640 V120" stroke="{INK}" stroke-width="42"/><path d="M355 640 V120" stroke="#C99A62" stroke-width="28"/>'+''.join(S)+f'<rect x="295" y="596" width="120" height="76" rx="20" fill="#5C9BD1" stroke="{INK}" stroke-width="8"/>'
def cue(x,y,rot,t,k=1.,up=0,fs=150):
    """a card held up so somebody else can read it; up=1 is the wrong way round"""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-300" y="-170" width="600" height="340" rx="16" fill="#FFF9E8" stroke="{INK}" stroke-width="11"/><rect x="-272" y="-142" width="544" height="284" rx="8" fill="none" stroke="#E5D9BC" stroke-width="7"/><g transform="rotate({180*up})"><text y="{fs*.34:.0f}" text-anchor="middle" font-family="SH" font-size="{fs*1.25:.0f}" fill="#45454F" stroke="#45454F" stroke-width="6">{t}</text></g></g>'
def halfcookie(x,y,rot=0,k=1.):
    """half a raisin cookie, with a hole everywhere a raisin was"""
    h=''.join(f'<ellipse cx="{a}" cy="{b}" rx="17" ry="14" fill="#9A6234" stroke="#7E4C26" stroke-width="5"/>' for a,b in ((-88,-14),(-52,-76),(-22,-26),(28,-92),(46,-30),(96,-52),(-8,-122)))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-150 6 C-164 -90 -90 -166 0 -164 C92 -164 160 -90 150 4 L112 16 L84 -4 L48 18 L10 0 L-30 18 L-66 -2 L-104 18Z" fill="#D79A56" stroke="{INK}" stroke-width="9"/><path d="M-128 -50 C-110 -110 -60 -140 -10 -142" fill="none" stroke="#EDBE82" stroke-width="13"/>{h}</g>'
def handful(x,y,k=1.,n=99):
    """an open hand, seen from above, full of raisins"""
    P=[(-96,-10),(-52,-44),(-8,-16),(38,-50),(84,-14),(-70,34),(-22,26),(26,20),(70,34),(-44,-4),(10,-66),(54,-6),(2,58),(-96,-52),(-30,-74),(44,58)]
    r=''.join(f'<g transform="translate({a} {b}) rotate({(i*47)%180})"><path d="M-30 2 C-34 -16 -16 -24 -4 -18 C8 -28 28 -18 28 -2 C34 14 16 24 4 18 C-8 26 -26 20 -30 2Z" fill="#4A2438" stroke="{INK}" stroke-width="6"/><path d="M-16 -8 l7 13M0 -10 l-3 9M12 -8 l5 12M2 10 l8 -3" fill="none" stroke="#8A4E6C" stroke-width="4"/></g>' for i,(a,b) in enumerate(P[:n]))
    F=[(-104,-120,-150,-292),(-36,-140,-52,-350),(34,-140,46,-344),(100,-118,140,-280)]
    f=''.join(f'<path d="M{a} {b} L{c} {d}" stroke="{INK}" stroke-width="86"/>' for a,b,c,d in F)+f'<path d="M-130 60 L-262 -56" stroke="{INK}" stroke-width="90"/>'; i=''.join(f'<path d="M{a} {b} L{c} {d}" stroke="{MSK}" stroke-width="70"/>' for a,b,c,d in F)
    pm=f'<path d="M-150 -120 C-120 -150 120 -150 146 -116 C176 -20 150 120 96 186 H-92 C-150 120 -176 -20 -150 -120Z" fill="{MSK}"'
    return f'<g transform="translate({x} {y}) scale({k})">{f}{pm} stroke="{INK}" stroke-width="16"/>{i}<path d="M-130 60 L-262 -56" stroke="{MSK}" stroke-width="74"/>{pm}/><path d="M-110 90 C-40 120 40 116 110 76" fill="none" stroke="#C27F5C" stroke-width="8"/>{r}</g>'
def page9(w=1.,x=540,y=900):
    """everything that worked, and one line more. w = how much of the last line is written"""
    ln=''.join(f'<path d="M-380 {v}H400" stroke="#C9DAE0" stroke-width="5"/>' for v in range(-260,560,130)); tx='MY TURN.'; n=int(len(tx)*w+.01)
    L=('no raisins','geese have teeth','pick them out','snort = it worked')
    return f'<g transform="translate({x} {y})"><rect x="-470" y="-560" width="960" height="1180" rx="30" fill="#3F5E57" stroke="{INK}" stroke-width="14"/><rect x="-430" y="-540" width="880" height="1130" rx="14" fill="#FBF6E6" stroke="{INK}" stroke-width="9"/>{ln}<path d="M-330 -540V590" stroke="#E9B7AE" stroke-width="5"/>'+''.join(f'<circle cx="-390" cy="{v}" r="17" fill="#3F5E57" stroke="{INK}" stroke-width="6"/>' for v in (-420,20,460))+f'<text x="-290" y="-320" font-family="SH" font-size="250" fill="#55555F" stroke="#55555F" stroke-width="6">MIA</text><path d="M-290 -286 C-150 -300 0 -280 90 -292" stroke="#55555F" stroke-width="9" fill="none"/>'+''.join(f'<text x="-300" y="{-150+130*i}" font-family="SH" font-size="104" fill="#55555F" stroke="#55555F" stroke-width="2">{i+1}. {a}</text>' for i,a in enumerate(L))+f'<text x="-290" y="450" font-family="SH" font-size="210" fill="#3A3A46" stroke="#3A3A46" stroke-width="7">{tx[:n]}</text></g>'
