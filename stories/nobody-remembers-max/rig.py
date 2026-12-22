"""The size chart. Everyone is drawn once, at one size, standing on one floor (y=2950 when shift=0).
A scene may move people and move the camera. It may never resize one person against another."""
from props2 import *
FLOOR=2950; MIA=.92; MOM=.97          # height against Max
HAND=dict(max=.98,mia=.90,mom=.92)    # fists, in each person's own units
PAPER=.47; BOX=.74                    # a sheet of paper and a lunchbox, in Max's units
JK='#4C6E9E'; SKM='#F3C6A2'
def stand(x,shift,k,cx,body): return f'<g transform="translate({x} {FLOOR+shift}) scale({k}) translate({-cx} {-FLOOR})">{body}</g>'
def limbs(id,bust_,w,col,shade,jeans,skin,hand,L=None,R=None,hem=1840,sh_=0):
    """turn a bust into a whole person: waist, two arms, two legs"""
    c=355; s=w-58
    torso=f'M{c-w+22} 1230 C{c-w+(20 if sh_ else 30)} 1125 {c-(150 if sh_ else 125)} 1085 {c-(120 if sh_ else 72)} {1000 if sh_ else 1046} H{c+(120 if sh_ else 72)} C{c+(150 if sh_ else 125)} 1085 {c+w-(20 if sh_ else 30)} 1125 {c+w-22} 1230 C{c+w-62} 1420 {c+w-74} 1600 {c+w-66} {hem} H{c-w+66} C{c-w+74} 1600 {c-w+62} 1420 {c-w+22} 1230Z'
    legs=f'<path d="M{c-w+74} {hem-60} C{c-w+70} 2200 {c-138} 2500 {c-132} 2860 H{c-26} L{c} 2010 L{c+26} 2860 H{c+132} C{c+138} 2500 {c+w-70} 2200 {c+w-74} {hem-60}Z" fill="{jeans}" stroke="{INK}" stroke-width="9"/>'+''.join(f'<path d="M{c+a*24} 2850 H{c+a*132} V2890 C{c+a*180} 2900 {c+a*200} 2926 {c+a*196} 2950 H{c+a*20}Z" fill="#F4F0E8" stroke="{INK}" stroke-width="9"/>' for a in (-1,1))
    def side(a,h):
        if h==0: return ''
        x,y=(c+a*(s+18),1800) if h is None else h; sx,sy=c+a*(s-14),1190
        ex,ey=(sx+a*34,1500) if h is None else (sx+a*110+(x-sx)*.3,max(sy+60,(sy+y)/2+150))
        return arm(f'M{sx} {sy} C{sx+a*20} {sy+110} {ex} {ey} {x} {y}',shade if a<0 else col,104,1)+fist(x,y+(46 if h is None else -40),a*(-90) if h is None else 0,skin,hand,a)
    return f'<clipPath id="{id}t"><path d="{torso}"/></clipPath>{legs}<path d="{torso}" fill="{col}"/><g clip-path="url(#{id}t)">{bust_}</g><path d="{torso}" fill="none" stroke="{INK}" stroke-width="8"/>',side(-1,L)+side(1,R)
def mia_(x,shift=0,full=0,L=None,R=None,front='',pale=0,id='mia',legs=1,**k):
    """Mia. x is where her middle stands. front = whatever she holds, in her units"""
    bk,bd,h=mias.pieces('E',355,872,id=id,pale=pale,**k)
    if pale: bd=bd.replace(SKM,mias.mix(SKM,'#F4F2F2',pale))
    bd=g(bd,'translate(36 34) scale(.9 1)')
    if full:
        neck=f'<path d="M300 960 H412 V1080 H300Z" fill="{SKM if not pale else mias.mix(SKM,"#F4F2F2",pale)}"/><path d="M300 960V1070M412 960V1070" stroke="{INK}" stroke-width="7"/><path d="M297 990 H415 V1050 C370 1050 330 1040 297 1018Z" {DK}/>'
        b,a=limbs(id,bd,250,JK,'#455F92','#3A3F63',SKM,HAND['mia'],L,R); body=neck+b+a
    else: body=bd
    return stand(x,shift,MIA,355,bk+body+h+front)
def max__(x,shift=0,full=0,front='',L=None,R=None,**k):
    if not full: return max_(x-352,shift,**k)+(g(front,f'translate({x-352} {shift})') if front else '')
    p=parts(**k); b,a=limbs('mx',p.max_body.replace('1540','2300').replace('1550','2300'),276,'#98693F','#C98A2B','#4A5570',MSK,HAND['max'],L,R,sh_=1)
    return g(b+a+p.max_head+front,f'translate({x-352} {shift})')
def mom_(x,shift=0,front='',**k):
    p=parts(**k); return stand(x,shift,MOM,790,p.mom_body.replace('1540','2300')+p.mom_head+front)
def sheet_(cx,cy,rot=2,**k):
    """the letter, held up in both of Mia's hands (her units)"""
    q=PAPER/MIA; return paper(cx,cy,rot,q,**{**dict(back=1),**k})+fist(cx-400*q+6,cy+50,70,SKM,HAND['mia'])+fist(cx+400*q-6,cy+44,-70,SKM,HAND['mia'],-1)
def standing_(x,y,S,**k):
    """Mia on her feet, on whatever is at height y"""
    return g(mia_(0,0,1,**k),f'translate({x} {y}) scale({S}) translate(0 {-FLOOR})')
def raised(words=99): return paper(735,670,9,PAPER/MIA,words)
SEAT=.58
def in_tree_(arm_='',**k):
    """Mia sitting on the branch, legs hanging, all at one size"""
    q=SEAT*MIA; w=104*q
    legs=''.join(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+9}"/><path d="{d}" fill="none" stroke="#3A3F63" stroke-width="{w}"/>' for d in ('M622 935 C616 1010 622 1080 614 1150','M688 930 C694 1000 684 1070 694 1140'))+''.join(f'<path d="M{a-28} {b}h56v34h-86c0-20 10-28 30-34z" fill="#F4F0E8" stroke="{INK}" stroke-width="6"/>' for a,b in ((614,1150),(694,1140)))
    return tree_back()+'<clipPath id="br"><rect width="1080" height="930"/></clipPath><g clip-path="url(#br)">'+g(mia_(0,0,**k),f'translate(655 930) scale({SEAT}) translate(0 -1892)')+'</g>'+tree_front()+legs+arm_
