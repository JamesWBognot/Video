"""Places and props that arrive in episode 2."""
from cast import *; import mias
HOOD='#B27A30'; MSK='#E9A982'; DEN='#4C6E9E'; WSK='#F3C6A2'
def arm(d,col,w=112,join=0):
    """a sleeve drawn as one thick outlined stroke; join=1 melts its start into the body it grows from"""
    x,y=d[1:].split()[:2]; j=f'<circle cx="{x}" cy="{y}" r="{w/2+9}" fill="{col}"/>' if join else ''
    return j_(d,col,w)+j
def j_(d,col,w): return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+12}"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"/>'
def fist(x,y,rot,skin,k=1.,flip=1,up=0):
    """a closed hand; up=1 raises the little finger"""
    p=sh(f'pk{x}{y}'.replace('.','_').replace('-','m'),'M38 -30 C36 -80 40 -104 54 -104 C70 -104 72 -80 68 -24Z',skin,'',5.5) if up else ''
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k*flip} {k})">{p}<path d="M-58 34 C-74 -6 -60 -46 -24 -52 C10 -60 52 -52 66 -28 C78 0 72 40 48 56 C16 70 -40 66 -58 34Z" fill="{skin}" stroke="{INK}" stroke-width="6"/><path d="M-16 -50 C-22 -30 -20 -14 -14 -4M14 -54 C8 -34 10 -16 16 -6M42 -46 C38 -30 40 -14 46 -6" fill="none" stroke="{INK}" stroke-width="4.5"/><path d="M-56 26 C-30 6 4 4 24 14 C34 22 26 36 10 36 C-6 36 -20 40 -28 50" fill="{skin}" stroke="{INK}" stroke-width="5"/></g>'
LETTER=[['Dear','Mia,'],["you",'don’t','know','me,'],['but','you’re','my','best','friend.'],['You','hate','raisins.'],['You','snort','when','you','laugh.'],['And','you’re','terrified','of','geese.']]
def rules(w,h,n=11): return ''.join(f'<path d="M{-w/2+16} {-h/2+130+i*82}H{w/2-16}" stroke="#A9C4DE" stroke-width="4"/>' for i in range(n))+f'<path d="M{-w/2+92} {-h/2+6}V{h/2-6}" stroke="#E89A9A" stroke-width="4"/>'
def paper(x,y,rot=0,k=1.,words=99,back=0,sx=1.,crease=0,song=(0,0,0),stain=0):
    """the letter. words = how many are written so far; back shows Sam's side"""
    w,h=800,1000; n=0; tx=''
    if not back:
        for i,L in enumerate(LETTER):
            s=''
            for q in L:
                n+=1; s+=f'<tspan fill-opacity="{max(0,min(1,words-n+1)):.2f}">{q} </tspan>'
            tx+=f'<text x="{-w/2+116}" y="{-h/2+130+82*(1,3,4,6,7,8)[i]-14}" font-family="MH" font-size="52" fill="#26386E">{s}</text>'
    else:
        tx='<text x="30" y="40" text-anchor="middle" font-family="SH" font-size="164" word-spacing="10">'+''.join(f'<tspan fill="#55555F" fill-opacity="{o:.2f}" stroke="#55555F" stroke-opacity="{o:.2f}" stroke-width="3">{q} </tspan>' for q,o in zip(('Try','the','song.'),song))+'</text>'
        tx=f'<g transform="translate(-20 0) rotate(-5)">{tx}</g>'
    cr='' if not crease else '<path d="M-400 -260 L-120 -190 L60 -320 L400 -230M-120 -190 L-60 120 L-400 210M-60 120 L230 60 L400 180M230 60 L180 500M-60 120 L-140 500M60 -320 L100 -500" fill="none" stroke="#8C93AC" stroke-width="6" opacity=".55"/><path d="M-120 -190 L60 -320 L230 60 L-60 120Z M-400 210 L-60 120 L-140 500 H-400Z M230 60 L400 180 V500 H180Z" fill="#6C7596" opacity=".13"/>'
    st='' if not stain else '<path d="M250 330 C300 290 370 320 366 380 C362 440 290 450 256 420 C226 396 224 352 250 330Z" fill="#B98A4C" opacity=".5"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k*sx} {k})"><path d="M-400 -500 H400 V500 H-400Z" fill="#FDFBF2" stroke="{INK}" stroke-width="8"/>{rules(w,h)}{st}{tx}{cr}</g>'
def folded(x,y,rot=0,k=1.,mia=1):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-150 -95 H150 V95 H-150Z" fill="#FDFBF2" stroke="{INK}" stroke-width="7"/><path d="M-150 -95 L0 20 L150 -95" fill="none" stroke="#9AA3BC" stroke-width="6"/>'+(f'<text x="0" y="74" text-anchor="middle" font-family="MH" font-size="74" fill="#26386E">Mia</text>' if mia else '')+'</g>'
def wood(c='#8A5A3C',d='#734630'): return f'<rect width="1080" height="2300" fill="{c}"/>'+''.join(f'<path d="M0 {y} C300 {y-24} 640 {y+26} 1080 {y-6}" stroke="{d}" stroke-width="6" fill="none"/>' for y in range(60,2300,118))
def town(lit,x=0,y=0,day=0):
    """the town from Max's window; lit counts how many windows still glow"""
    o='';n=0
    for hx,hy,hw,hh in [(0,250,120,200),(110,300,100,160),(200,220,120,240),(310,290,130,170)]:
        o+=f'<path d="M{hx} {hy} L{hx+hw/2} {hy-60} L{hx+hw} {hy} V{hy+hh} H{hx}Z" fill="{"#7C8DB5" if day else "#1B1F48"}" stroke="{INK}" stroke-width="5"/>'
        for a in (.18,.58):
            n+=1; o+=f'<rect x="{hx+hw*a}" y="{hy+30}" width="{hw*.24}" height="40" fill="{"#FFD27A" if n<=lit else "#5C6E96" if day else "#2C3266"}"/>'
    return g(o,f'translate({x} {y})')
def bedroom(lit=8,day=0,lamp=1,clock='3:02',cc='#FFB65C'):
    wall,sky=('#6F86B8','#BDE3F2') if day else ('#343B70','#141A40')
    sk='<circle cx="820" cy="380" r="46" fill="#FFF8DC"/>' if day else '<circle cx="900" cy="370" r="36" fill="#F6F0D4"/><g fill="#DDE3FF"><circle cx="690" cy="350" r="4"/><circle cx="780" cy="420" r="3"/><circle cx="960" cy="470" r="3"/></g>'
    return f'''<rect x="-500" y="-300" width="2100" height="2700" fill="{wall}"/><g fill="none" stroke="#000" stroke-opacity=".07" stroke-width="22">{''.join(f'<path d="M{x} -300V2300"/>' for x in range(-400,1500,110))}</g>
    <g transform="rotate(-4 220 470)"><rect x="60" y="300" width="270" height="360" fill="#E2674E" stroke="{INK}" stroke-width="7"/><circle cx="195" cy="450" r="74" fill="#FFD766"/><path d="M90 590h210M120 622h150" stroke="#FFF3D8" stroke-width="14"/></g>
    <clipPath id="bw"><rect x="640" y="300" width="380" height="520"/></clipPath><rect x="612" y="272" width="436" height="576" fill="#E9DFCF" stroke="{INK}" stroke-width="7"/><g clip-path="url(#bw)"><rect x="640" y="300" width="380" height="520" fill="{sky}"/>{sk}{town(lit,620,370,day)}</g><path d="M830 300V820M640 560H1020" stroke="#E9DFCF" stroke-width="16"/><rect x="640" y="300" width="380" height="520" fill="none" stroke="{INK}" stroke-width="5"/>'''
LAMP='<defs><radialGradient id="dl" gradientUnits="userSpaceOnUse" cx="200" cy="1240" r="900"><stop offset="0" stop-color="#FFC970" stop-opacity=".55"/><stop offset="1" stop-color="#FFC970" stop-opacity="0"/></radialGradient></defs><rect width="1080" height="2300" fill="url(#dl)" style="mix-blend-mode:screen"/>'
def desk(lamp=1,clock='3:02',cc='#FFB65C'):
    return f'''<rect y="1490" width="1080" height="820" fill="#8A5A3C"/><path d="M0 1490H1080" stroke="{INK}" stroke-width="8"/><path d="M0 1600 C300 1580 700 1626 1080 1594M0 1730 C400 1700 700 1750 1080 1716" stroke="#734630" stroke-width="6" fill="none"/>
    <g transform="translate(860 1420)"><rect x="-150" y="-70" width="300" height="140" rx="22" fill="#1A1830" stroke="{INK}" stroke-width="7"/><text x="0" y="36" text-anchor="middle" font-family="PM" font-size="100" fill="{cc}" stroke="{cc}" stroke-width="3">{clock}</text></g>'''
def goose(x,y,k=1.,look=0,honk=0,blink_=0):
    """calm. always calm."""
    bk='<path d="M96 -300 L176 -318 L100 -276Z M98 -274 L168 -250 L92 -256Z" fill="#F08A2A" stroke="#1E1832" stroke-width="6"/>' if honk else '<path d="M94 -300 L166 -276 L92 -262Z" fill="#F08A2A" stroke="#1E1832" stroke-width="6"/><path d="M96 -282 L150 -276" stroke="#1E1832" stroke-width="4"/>'
    ey=f'<path d="M44 -298h22" stroke="{INK}" stroke-width="7"/>' if blink_ else f'<circle cx="{54}" cy="-298" r="10" fill="{INK}"/><circle cx="{57+2*look}" cy="-302" r="3.4" fill="#fff"/>'
    return f'''<g transform="translate({x} {y}) scale({k})"><ellipse cx="-10" cy="130" rx="170" ry="16" fill="#1E1832" opacity=".25"/><path d="M-30 90v36h-30M40 90v36h34" fill="none" stroke="#F08A2A" stroke-width="16"/>
    {sh('gsb','M-190 -60 C-150 -40 -120 -90 -50 -90 C10 -92 24 -130 14 -210 C6 -290 20 -352 66 -350 C112 -346 116 -280 98 -240 C84 -190 120 -120 118 -40 C114 60 40 104 -40 100 C-130 96 -170 20 -190 -60Z','#FBF8F0',f'<path d="M-200 0 C-80 60 40 60 130 -40 V120 H-200Z" {SH}/>',7)}
    <path d="M-110 -30 C-70 -60 10 -50 40 -14 C10 50 -70 50 -110 -30Z" fill="#E9E4DA" stroke="{INK}" stroke-width="6"/><path d="M-70 10 C-50 20 -20 22 0 14" fill="none" stroke="{INK}" stroke-width="5"/>{bk}{ey}</g>'''
def cloudleaf(c,col,ink=INK): return cloud(c,col)
def park(): return f'<rect width="1080" height="2300" fill="#A9DCEB"/><circle cx="170" cy="220" r="80" fill="#FFF2B8"/><path d="M0 1220 C240 1120 460 1230 700 1160 C860 1110 980 1160 1080 1140 V2300 H0Z" fill="#8CC07A" stroke="{INK}" stroke-width="6"/><path d="M0 1500 C400 1440 700 1490 1080 1460 V2300 H0Z" fill="#74AB66"/>'
def tree_back(): return f'''<path d="M600 1640 C640 1300 640 1000 610 760 L760 760 C750 1000 760 1300 820 1640Z" fill="#7A5140" stroke="{INK}" stroke-width="8"/>'''+cloud([(420,420,150),(600,300,190),(800,300,180),(960,430,150),(980,620,130),(420,620,130),(700,520,240)],'#4F9356')
def tree_front(): return f'<path d="M330 930 C520 890 800 900 1080 850 L1080 920 C820 960 560 960 336 990Z" fill="#7A5140" stroke="{INK}" stroke-width="8"/>'+cloud([(380,960,90),(980,900,100),(480,1010,70),(880,980,80)],'#5FA764')
def raisins(x,y,rot=0,k=1.): return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-110" y="-160" width="220" height="320" rx="10" fill="#C8433C" stroke="{INK}" stroke-width="8"/><path d="M-110 -160 L-86 -196 H134 L110 -160Z" fill="#9E2F2C" stroke="{INK}" stroke-width="7"/><circle cx="0" cy="40" r="74" fill="#FFD766"/><g fill="#5A3040" stroke="{INK}" stroke-width="4"><ellipse cx="-24" cy="30" rx="22" ry="17"/><ellipse cx="24" cy="24" rx="22" ry="17"/><ellipse cx="0" cy="62" rx="22" ry="17"/></g><text x="0" y="-82" text-anchor="middle" font-family="PX" font-size="48" fill="#fff">RAISINS</text></g>'
def lunchbox(x,y,lid=1.,k=1.,front=0):
    """lid 1 open .. 0 shut. draw front=0, then what goes in, then front=1"""
    if not front: return f'<g transform="translate({x} {y}) scale({k})"><g transform="translate(0 -150) scale(1 {max(.02,lid)})"><rect x="-330" y="-300" width="660" height="300" rx="46" fill="#3C8F8A" stroke="{INK}" stroke-width="9"/><rect x="-286" y="-262" width="572" height="250" rx="30" fill="#2C706C"/></g><path d="M-330 -150 H330 V-40 H-330Z" fill="#24585A" stroke="{INK}" stroke-width="9"/><circle cx="190" cy="-120" r="66" fill="#D9473F" stroke="{INK}" stroke-width="7"/><path d="M190 -182 q6 -34 26 -40" stroke="{INK}" stroke-width="8" fill="none"/><rect x="-280" y="-196" width="190" height="130" rx="16" fill="#F2D9A8" stroke="{INK}" stroke-width="7" transform="rotate(-6 -190 -130)"/></g>'
    top=f'<rect x="-330" y="-196" width="660" height="80" rx="30" fill="#4FAAA3" stroke="{INK}" stroke-width="9"/><path d="M-90 -196 C-90 -262 90 -262 90 -196" fill="none" stroke="{INK}" stroke-width="34"/><path d="M-90 -196 C-90 -262 90 -262 90 -196" fill="none" stroke="#F4EFE4" stroke-width="18"/>' if lid<=.05 else ''
    return f'<g transform="translate({x} {y}) scale({k})"><rect x="-330" y="-130" width="660" height="300" rx="46" fill="#4FAAA3" stroke="{INK}" stroke-width="9"/><path d="M-330 60 H330 V126 Q330 170 284 170 H-284 Q-330 170 -330 126Z" fill="#3C8F8A"/><rect x="-34" y="-140" width="68" height="74" rx="12" fill="#F6D860" stroke="{INK}" stroke-width="7"/><text x="0" y="36" text-anchor="middle" font-family="PX" font-size="104" fill="#FFF6E6">MIA</text>{top}</g>'
def cafeteria(): return f'''<rect width="1080" height="2300" fill="#F1E2C4"/><rect width="1080" height="190" fill="#D9C7A0"/><g fill="#FFF9E2"><rect x="90" y="56" width="280" height="54" rx="8"/><rect x="700" y="56" width="280" height="54" rx="8"/></g>
    <rect y="980" width="1080" height="560" fill="#4E9AA0"/><path d="M0 980H1080" stroke="{INK}" stroke-width="7"/><rect x="90" y="300" width="560" height="190" rx="16" fill="#33406A" stroke="{INK}" stroke-width="8"/><text x="370" y="376" text-anchor="middle" font-family="PX" font-size="54" fill="#FFD766">TODAY’S LUNCH</text><text x="370" y="448" text-anchor="middle" font-family="MH" font-size="62" fill="#fff">soup? (maybe)</text>
    <g><rect x="740" y="270" width="280" height="420" fill="#BDE3F2" stroke="{INK}" stroke-width="8"/><path d="M880 270V690M740 480H1020" stroke="#FFF6E6" stroke-width="14"/></g><rect y="1540" width="1080" height="800" fill="#C9B287"/><path d="M0 1540H1080" stroke="{INK}" stroke-width="7"/>'''
def table(y=1400,x0=-40,x1=1120,panel=0,wide_=500):
    if panel:
        x0-=wide_; x1+=wide_
        return f'<rect x="{x0}" y="{y+40}" width="{x1-x0}" height="900" fill="#B9702E" stroke="{INK}" stroke-width="8"/><rect x="{x0}" y="{y}" width="{x1-x0}" height="70" rx="16" fill="#E9A24C" stroke="{INK}" stroke-width="8"/>'
    return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="70" rx="16" fill="#E9A24C" stroke="{INK}" stroke-width="8"/><path d="M{x0+90} {y+70}V2300M{x1-90} {y+70}V2300" stroke="{INK}" stroke-width="40"/><path d="M{x0+90} {y+74}V2300M{x1-90} {y+74}V2300" stroke="#9AA6B8" stroke-width="26"/>'
CROWD=[(120,'#4A3020','#7F6BB0'),(330,'#C98B3A','#D9673F'),(560,'#26202E','#4FA06A'),(780,'#8A4A2C','#E0B13E'),(980,'#3A2A40','#C9506A')]
def crowd(y=1640,bob=lambda i:0,k=1.):
    """backs of heads, watching"""
    return ''.join(f'<g transform="translate({x} {y+bob(i)}) scale({k})"><path d="M-130 420 V160 C-124 80 -70 60 0 60 C70 60 124 80 130 160 V420Z" fill="{s}" stroke="{INK}" stroke-width="7"/><path d="M-26 40h52v44h-52z" fill="{["#E9A982","#A9694A","#F0C39C","#D9A07C","#8A5238"][i]}" stroke="{INK}" stroke-width="6"/><path d="M-78 -10 C-84 -92 -40 -120 0 -120 C40 -120 84 -92 78 -10 C74 44 40 62 0 62 C-40 62 -74 44 -78 -10Z" fill="{h}" stroke="{INK}" stroke-width="7"/><path d="M-40 -84 C-20 -100 14 -100 34 -88" stroke="#fff" stroke-opacity=".25" stroke-width="10" fill="none"/></g>' for i,(x,h,s) in enumerate(CROWD))
def standing(head_,body,x=0,y=0,k=.62,armx='',back=''):
    """Mia from head to shoes, feet at y"""
    legs=f'<path d="M255 1500 L262 2010 H352 L362 1600 L372 2010 H462 L470 1500Z" fill="#3A3F63" stroke="{INK}" stroke-width="8"/><path d="M240 2010 H352 V2060 H214 C210 2030 224 2016 240 2010Z M372 2010 H484 C500 2016 514 2030 510 2060 H372Z" fill="#F4F0E8" stroke="{INK}" stroke-width="8"/>'
    b=f'<clipPath id="hem"><path d="M-400 0H1200V1540H-400Z"/></clipPath><g clip-path="url(#hem)">{body}</g><path d="M66 1540H646" stroke="{INK}" stroke-width="8"/>'
    return f'<g transform="translate({x} {y}) scale({k}) translate(-355 -2060)">{back}{legs}{b}{armx}{head_}</g>'
def poster(x,y,rot=0,k=1.):
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-250" y="-340" width="500" height="680" fill="#FFF6DF" stroke="{INK}" stroke-width="8"/><text x="0" y="-262" text-anchor="middle" font-family="PX" font-size="50" fill="#D93B36">HAVE YOU SEEN</text><text x="0" y="-198" text-anchor="middle" font-family="PX" font-size="58" fill="#D93B36">THIS WEIRDO?</text>
    <g fill="none" stroke="#2B2B3A" stroke-width="9"><path d="M-92 20 C-110 -90 -40 -140 20 -134 C100 -126 112 -30 92 40 C76 116 -70 124 -92 20Z"/><path d="M-96 -50 L-130 -120 L-70 -100 L-60 -164 L-14 -122 L20 -172 L44 -120 L104 -146 L96 -70"/><circle cx="-34" cy="-10" r="24"/><circle cx="44" cy="-22" r="13"/><path d="M-44 60 C-10 40 20 82 62 44M-60 116 C-150 140 -160 220 -164 262M56 112 C140 134 160 210 160 262"/><path d="M-10 6 L10 30 L-12 30"/></g><circle cx="-30" cy="-6" r="8" fill="#2B2B3A"/><circle cx="46" cy="-20" r="6" fill="#2B2B3A"/><text x="0" y="306" text-anchor="middle" font-family="MH" font-size="42" fill="#2B2B3A">knows about the geese</text>
    <path d="M-60 -366 h120 v44 h-120z" fill="#BFD9EE" opacity=".8" transform="rotate(-3 0 -344)"/></g>'''
def classroom(sam=None):
    """after school. sam = x of the shape outside the window"""
    s='' if sam is None else f'<g fill="#5E6584" opacity=".85" transform="translate({sam} 0)"><circle cx="0" cy="560" r="62"/><path d="M-86 1100 V720 C-80 650 -40 634 0 634 C40 634 80 650 86 720 V1100Z"/></g>'
    desks=''.join(f'<g transform="translate({x} 1290)"><rect x="-120" y="0" width="240" height="40" rx="8" fill="#C98B4E" stroke="{INK}" stroke-width="6"/><path d="M-96 40V330M96 40V330" stroke="{INK}" stroke-width="16"/></g>' for x in (170,500))
    return f'''<defs><linearGradient id="cd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A6BA8"/><stop offset=".6" stop-color="#EE9A80"/><stop offset="1" stop-color="#FFD69A"/></linearGradient><clipPath id="cw"><rect x="520" y="300" width="500" height="720"/></clipPath></defs><rect width="1080" height="2300" fill="#9C8FA8"/><rect y="1180" width="1080" height="1200" fill="#7E6A78"/><path d="M0 1180H1080" stroke="{INK}" stroke-width="6"/>
    <rect x="40" y="330" width="380" height="440" fill="#2F5B52" stroke="#8A6238" stroke-width="22"/><text x="230" y="470" text-anchor="middle" font-family="MH" font-size="60" fill="#E9F2EA">no geese</text><text x="230" y="540" text-anchor="middle" font-family="MH" font-size="60" fill="#E9F2EA">inside. again.</text>
    <rect x="492" y="272" width="556" height="776" fill="#EFE2CC" stroke="{INK}" stroke-width="7"/><g clip-path="url(#cw)"><rect x="520" y="300" width="500" height="720" fill="url(#cd)"/><path d="M520 900 C640 840 800 880 1020 830 V1020 H520Z" fill="#5E5A80"/>{s}</g><path d="M770 300V1020M520 640H1020" stroke="#EFE2CC" stroke-width="16"/><path d="M520 300H1020V1020H520Z" fill="none" stroke="{INK}" stroke-width="5"/><path d="M520 1020 L160 2300 H760 L1020 1020Z" fill="#FFC890" opacity=".16"/>{desks}'''
def bin_(x,y,k=1.):
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M-170 0 L-130 460 H130 L170 0Z" fill="#8C97A8" stroke="{INK}" stroke-width="9"/><path d="M-90 50 L-72 420M0 50V420M90 50 L72 420" stroke="#6C7688" stroke-width="12"/><rect x="-190" y="-34" width="380" height="56" rx="20" fill="#A9B4C4" stroke="{INK}" stroke-width="9"/></g>'
def in_tree(back,body,head_):
    """Mia sitting up on the branch, out of goose range"""
    legs=''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="66"/><path d="{d}" fill="none" stroke="#3A3F63" stroke-width="52"/>' for d in ('M600 940 C596 1010 604 1070 590 1130','M700 930 C704 1000 690 1050 706 1110'))+f'<path d="M560 1126h62v40h-96c0-24 14-34 34-40zM676 1106h62v40h-96c0-24 14-34 34-40z" fill="#F4F0E8" stroke="{INK}" stroke-width="7"/>'
    return tree_back()+back+'<clipPath id="br"><rect width="1080" height="930"/></clipPath><g clip-path="url(#br)">'+body+'</g>'+head_+tree_front()+legs
def hoodie_(x,y,k=1.):
    """one of his, held up by the shoulders"""
    return f'<g transform="translate({x} {y}) scale({k})">'+sh('hoo','M-150 -150 C-230 -120 -260 40 -270 170 L-200 186 L-170 40 L-176 330 H176 L170 40 L200 186 L270 170 C260 40 230 -120 150 -150 C90 -110 -90 -110 -150 -150Z','#C98A2B',f'<path d="M40 -160 C20 60 60 200 40 340 H290 V-160Z" {SH}/>',7)+f'<path d="M-120 -150 C-130 -230 130 -230 120 -150 C80 -80 -80 -80 -120 -150Z" fill="#A66D22" stroke="{INK}" stroke-width="7"/><path d="M-78 -156 C-60 -196 60 -196 78 -156 C50 -120 -50 -120 -78 -156Z" fill="#6E4520"/><path d="M-34 -104v80M34 -104v70" stroke="#F0DCC0" stroke-width="9"/><path d="M-90 180 H90 L110 280 H-110Z" fill="#B67A24" stroke="{INK}" stroke-width="6"/></g>'
def portrait(k=1.,x=540,y=860):
    """on the living-room wall: the two of them, and only one of them knows"""
    p=parts(mm='soft',mt=.2,ml=.1,mv=0,mr=3,wm='smile',wl=0,wv=0,wt=.3,wr=2,wx=20,mx=30)
    return f'<rect width="1080" height="2300" fill="#C9B7A0"/><g stroke="#B9A58C" stroke-width="26">{"".join(f"<path d='M{a} 0V2300'/>" for a in range(50,1080,120))}</g><g transform="translate({x} {y}) scale({k})"><rect x="-430" y="-430" width="860" height="860" rx="10" fill="#8A5A3C" stroke="{INK}" stroke-width="10"/><rect x="-370" y="-370" width="740" height="740" fill="#A9D3D8" stroke="{INK}" stroke-width="7"/><clipPath id="pc"><rect x="-367" y="-367" width="734" height="734"/></clipPath><g clip-path="url(#pc)"><g transform="scale(.84) translate(-560 -860)">{p.mom_body}{p.mom_head}{p.max_body}{p.max_head}</g></g><path d="M-360 -200 L-120 -360 H-10 L-360 -110Z" fill="#fff" opacity=".18"/></g>'
def wide(f):
    """rooms run past the frame, so a close-up never finds the edge of the world"""
    import re
    def w(*a,**k):
        x=f(*a,**k); x=x.replace('<rect width="1080"','<rect x="-500" width="2100"'); x=re.sub(r'<rect y="(\d+)" width="1080"',r'<rect x="-500" y="\1" width="2100"',x); return re.sub(r'M0 (\d+)H1080',r'M-500 \1H1600',x)
    return w
wood,cafeteria,classroom=wide(wood),wide(cafeteria),wide(classroom)
