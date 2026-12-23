"""Places and props that arrive in episode 4."""
from props3 import *
def roof(lit=99,hue=0):
    """on top of the school, the whole town behind them. lit = how many windows still glow"""
    H=[(-60,930,190,3),(110,860,150,2),(250,950,170,3),(410,820,140,2),(540,930,180,3),(710,870,150,2),(850,940,170,3),(1010,850,170,3)]; o='';n=0
    for x,y,w,c in H:
        o+=f'<path d="M{x} {y} L{x+w/2} {y-80} L{x+w} {y} V1400 H{x}Z" fill="#20264F" stroke="{INK}" stroke-width="6"/>'
        for r in range(3):
            for a in range(2): n+=1; o+=f'<rect x="{x+w*(.17+.4*a):.0f}" y="{y+40+r*105}" width="{w*.25:.0f}" height="58" fill="{"#FFD27A" if (n*17)%48<lit else "#2E3568"}"/>'
    st=''.join(f'<circle cx="{(i*211)%1240-80}" cy="{(i*137)%690-60}" r="{2.5+i%3}" fill="#E6EAFF" opacity="{.55+.15*(i%4)}"/>' for i in range(46))
    return f'''<defs><linearGradient id="rf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1236"/><stop offset="1" stop-color="#4A4B8E"/></linearGradient></defs><rect x="-500" y="-400" width="2100" height="2800" fill="url(#rf)"/>{st}<circle cx="905" cy="530" r="88" fill="#F6F0D4"/><circle cx="877" cy="506" r="16" fill="#E4DCB8"/><circle cx="935" cy="556" r="22" fill="#E4DCB8"/><path d="M-500 900 C-200 760 200 800 520 740 C800 690 1100 780 1600 720 V1500 H-500Z" fill="#1A1E45"/>{o}'''
def ledge(y=1470): return f'<rect x="-500" y="{y}" width="2100" height="1000" fill="#6C5A78"/><rect x="-500" y="{y}" width="2100" height="66" fill="#8E7A98" stroke="{INK}" stroke-width="8"/>'+''.join(f'<path d="M-500 {y+66+k*92}H1600" stroke="#57475F" stroke-width="6"/>'+''.join(f'<path d="M{x+(105 if k%2 else 0)} {y+66+k*92}v92" stroke="#57475F" stroke-width="6"/>' for x in range(-500,1600,210)) for k in range(8))
def half(x,y,rot=0,k=1.):
    """half of a sandwich, cut corner to corner"""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-150 70 L150 70 L0 -130Z" fill="#E3B06A" stroke="{INK}" stroke-width="9"/><path d="M-116 48 L116 48 L0 -104Z" fill="#F6E2B8"/><path d="M-160 70 H160 V92 C130 116 110 84 80 100 C50 118 30 86 0 100 C-30 118 -50 84 -80 100 C-110 116 -130 86 -160 92Z" fill="#7DB84F" stroke="{INK}" stroke-width="6"/><path d="M-154 98 H154 V122 H-154Z" fill="#E88A8A" stroke="{INK}" stroke-width="6"/><path d="M-154 122 H154 L146 158 H-146Z" fill="#F6E2B8" stroke="{INK}" stroke-width="8"/></g>'
ITEMS=['Ride a lunch tray','down the BIG hill','One good picture','(NO BLINKING)','Look a goose','in the eye','Stay up all night','on the school roof']
def thelist(done=0,x=540,y=860,rot=-2,k=1.):
    """hers, written at seven. done can be fractional: the next tick is being drawn"""
    o=''
    for i in range(4):
        yy=-300+i*215; f=max(0,min(1,done-i))
        o+=f'<rect x="-350" y="{yy-52}" width="70" height="70" rx="8" fill="none" stroke="#7F6BB0" stroke-width="9"/><text x="-246" y="{yy+8}" font-family="MH" font-size="72" fill="#4A3F86">{ITEMS[2*i]}</text><text x="-246" y="{yy+88}" font-family="MH" font-size="72" fill="#4A3F86">{ITEMS[2*i+1]}</text>'
        if f: o+=f'<path d="M-342 {yy-24} L-312 {yy+10} L-256 {yy-76}" fill="none" stroke="#D9473F" stroke-width="17" stroke-dasharray="{160*f:.0f} 400"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><path d="M-420 -560 H400 L420 540 H-404Z" fill="#FFF6D8" stroke="{INK}" stroke-width="8"/>{"".join(f"<circle cx={chr(34)}{a}{chr(34)} cy={chr(34)}-526{chr(34)} r={chr(34)}13{chr(34)} fill={chr(34)}#8A5A3C{chr(34)}/>" for a in range(-370,400,82))}<text x="0" y="-420" text-anchor="middle" font-family="MH" font-size="96" fill="#D9473F">Before we’re OLD</text><path d="M-300 -396 C-100 -380 100 -404 300 -388" fill="none" stroke="#D9473F" stroke-width="8"/>{o}<path d="M-420 20 L410 -10" stroke="#C9B98C" stroke-width="5" opacity=".7"/><g fill="none" stroke="#F2B93B" stroke-width="8"><path d="M300 440 l14 30 32 4 -24 22 7 32 -29 -16 -29 16 7 -32 -24 -22 32 -4z"/></g></g>'
def hud(n,pop_=1.):
    """four boxes across the top: how much of the list is done"""
    return f'<g transform="translate(540 170)"><rect x="-250" y="-66" width="500" height="132" rx="34" fill="#14122A" stroke="#FFD766" stroke-width="7"/>'+''.join(f'<rect x="{-206+i*110}" y="-38" width="76" height="76" rx="12" fill="none" stroke="#FFD766" stroke-width="8"/>'+(f'<g transform="translate({-168+i*110} 0) scale({pop_ if i==n-1 else 1})"><path d="M-26 -4 L-6 20 L32 -32" fill="none" stroke="#7FD6D0" stroke-width="17"/></g>' if i<n else '') for i in range(4))+'</g>'
def tray(front=1):
    """a red cafeteria tray, big enough for two"""
    if not front: return f'<path d="M-520 40 C-480 -20 440 -40 520 -10 L560 70 H-540Z" fill="#A93226" stroke="{INK}" stroke-width="9"/>'
    return f'<path d="M-560 40 H470 C540 40 580 -10 596 -70 L640 -56 C630 60 580 120 480 120 H-540 C-580 120 -590 60 -560 40Z" fill="#D9473F" stroke="{INK}" stroke-width="10"/><path d="M-530 66H470C530 66 580 30 606 -30" fill="none" stroke="#F08A7A" stroke-width="9"/>'
def slope(t,run=1):
    """the big hill, falling away to the right"""
    q=(t*1700*run)%900; o=''
    for x in (-900,0,900,1800):
        a=x-q; b=940+a*.36; o+=f'<rect x="{a-20}" y="{b-250}" width="40" height="270" fill="#7A5140" stroke="{INK}" stroke-width="6"/>'+cloud([(a-70,b-280,80),(a+60,b-290,86),(a,b-370,96)],'#4F9356')
    f=''.join(f'<path d="M{x-(t*2600*run)%700} {1560+(x-(t*2600*run)%700)*.36} l90 32" stroke="#5B9150" stroke-width="16"/><path d="M{x+330-(t*2600*run)%700} {1840+(x+330-(t*2600*run)%700)*.36} l120 43" stroke="#5B9150" stroke-width="18"/>' for x in range(-700,2100,350))
    return f'<rect x="-400" y="-400" width="1900" height="3000" fill="#A9DCEB"/><g fill="#fff" opacity=".9"><ellipse cx="250" cy="260" rx="150" ry="44"/><ellipse cx="330" cy="220" rx="90" ry="48"/><ellipse cx="860" cy="420" rx="130" ry="38"/></g>{o}<path d="M-400 780 L1500 1464 V2700 H-400Z" fill="#8CC07A" stroke="{INK}" stroke-width="7"/><path d="M-400 1180 L1500 1864 V2700 H-400Z" fill="#74AB66"/>{f}'
def hilltop():
    v=''.join(f'<path d="M{x} {y} l34 -28 34 28 v50 h-68z" fill="{c}" stroke="{INK}" stroke-width="5"/>' for x,y,c in ((80,1010,'#C9826A'),(190,1050,'#7C8DB5'),(560,1000,'#E2C48A'),(690,1046,'#C9826A'),(850,1004,'#7C8DB5'),(970,1050,'#E2C48A'),(330,1000,'#B47A8E')))
    return f'<rect x="-400" y="-400" width="1900" height="3000" fill="#A9DCEB"/><circle cx="880" cy="250" r="86" fill="#FFF2B8"/><g fill="#fff" opacity=".9"><ellipse cx="230" cy="330" rx="150" ry="44"/><ellipse cx="310" cy="290" rx="90" ry="48"/></g><path d="M-400 940 C0 900 600 960 1500 910 V1500 H-400Z" fill="#9CCB8B" stroke="{INK}" stroke-width="5"/>{v}<path d="M-400 1330 C100 1230 700 1240 1500 1340 V2700 H-400Z" fill="#74AB66" stroke="{INK}" stroke-width="7"/>'
POSE=[(dict(mt=-.2,mm='flat',mo=.05,mr=2),dict(turn=.1,mouth='smile',o=.05,lx=0)),(dict(mt=.4,mm='ah',mo=1.1,ml=1,mr=-5,mb=-8),dict(turn=.6,mouth='ah',o=-1,rot=12,by=-6)),(dict(mt=-.4,mm='ee',mo=.05,mr=9),dict(turn=0,mouth='oh',o=1.12,lx=-.6,rot=-8,by=-10)),(dict(mt=.2,mm='open',mo=1,ml=0,mr=6,mb=-5),dict(turn=.2,mouth='open',o=1,lx=0,rot=6,by=-5))]
def greyhand(x,y,k=1.):
    """somebody else was in the booth"""
    d='M0 230 V60 M-14 40 L-46 -90 M22 40 L40 -96'
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M0 330 V70" stroke="#5A6078" stroke-width="112"/><path d="M0 330 V70" stroke="#7D8499" stroke-width="96"/><path d="M-14 50 L-44 -90 M22 50 L42 -96" stroke="#5A6078" stroke-width="46"/><rect x="-58" y="20" width="116" height="100" rx="40" fill="#9AA0B4" stroke="#5A6078" stroke-width="8"/><path d="M-14 50 L-44 -90 M22 50 L42 -96" stroke="#9AA0B4" stroke-width="32"/></g>'
def booth(i,sam=0,ex=None):
    """what the camera in the photo booth sees"""
    a,b=POSE[i]; fold=''.join(f'<path d="M{x} -300V2400" stroke="#8E2F3A" stroke-width="20"/>' for x in range(-460,1600,96))
    return f'<rect x="-500" y="-400" width="2100" height="2800" fill="#B5473C"/>{fold}'+(greyhand(322,560,1.1) if sam else '')+mia_(760,60,id=f'bm{i}',**b)+max__(330,70,**a)
def strip(x,y,rot=0,k=1.):
    """the photo strip. Look at the last one."""
    o=''
    for i in range(4): o+=f'<clipPath id="ps{i}"><rect x="-150" y="{-590+i*292}" width="300" height="272"/></clipPath><g clip-path="url(#ps{i})"><g transform="translate(-150 {-590+i*292}) scale(.2778) translate(0 -425)">{booth(i,i==3)}</g></g><rect x="-150" y="{-590+i*292}" width="300" height="272" fill="none" stroke="{INK}" stroke-width="5"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k})"><rect x="-176" y="-616" width="352" height="1232" fill="#FDFBF5" stroke="{INK}" stroke-width="8"/>{o}</g>'
def flash(o): return f'<rect width="1080" height="1920" fill="#fff" opacity="{o:.2f}"/>' if o>.01 else ''
def pond(): return park()+f'<ellipse cx="330" cy="1330" rx="520" ry="80" fill="#6DB7D6" stroke="{INK}" stroke-width="7"/><path d="M90 1320q50 -16 100 0M380 1350q50 -16 100 0" stroke="#C9EAF5" stroke-width="8" fill="none"/>'
park=wide(park); street=wide(street)
