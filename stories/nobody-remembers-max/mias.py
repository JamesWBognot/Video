"""Different looks for Mia. full(look, x, y, ...) draws hair behind, body, then head."""
from cast import *
def st(d,c,w=6): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def outfit(id,jk,lp,skin,shirt,x,y): 
    c=sh(id+'t','M262 1050 C300 1100 410 1100 448 1050 L470 1900 H240Z',*shirt)+f'<path d="M288 1010 C262 1040 240 1056 214 1064 C236 1130 250 1200 254 1260 L300 1090Z M422 1010 C446 1040 470 1052 510 1066 C486 1130 470 1200 464 1260 L410 1090Z" fill="{lp}" stroke="{INK}" stroke-width="6"/>'
    return g(bust(jk,'',skin,c,id),f'translate({x+710} {y}) scale(-1 1)')
def hoodie(id,c1,c2,skin,x,y,motif=''):
    c=sh(id+'hd','M206 1090 C196 1010 262 978 292 1010 C322 1064 390 1070 422 1010 C474 1000 496 1050 476 1100 C420 1164 280 1164 206 1090Z',c2,f'<path d="M262 1080 C280 1040 300 1040 312 1062 C346 1100 392 1096 424 1050 L452 1080 C420 1150 300 1160 262 1080Z" {DK}/>')+f'<path d="M306 1140v120M394 1142v112" stroke="#FFF6E6" stroke-width="9"/>'+motif
    return g(bust(c1,'',skin,c,id),f'translate({x+710} {y}) scale(-1 1)')
LONG='M-60 -214 C-190 -200 -196 -40 -190 120 C-188 260 -206 360 -176 440 C-120 470 -40 450 0 440 L120 430 C150 330 128 120 140 0 C160 -150 80 -240 -60 -214Z'
LOOKS={}
def A(id,x,y,**k):   # long straight black hair, blunt fringe
    hc,hl='#221C33','#4B4470'; sk='#F0C09A'
    back=sh(id+'bk',LONG,hc,f'<path d="M-160 -60 C-176 100 -170 260 -160 420" fill="none" stroke="{hl}" stroke-width="12"/>',6)
    fr=sh(id+'fr','M-108 150 C-150 40 -172 -90 -130 -166 C-90 -240 70 -262 130 -172 C164 -110 142 -10 134 60 C128 20 126 -20 118 -58 C60 -40 -30 -40 -80 -58 C-86 -10 -86 90 -78 160Z',hc,f'<path d="M-100 -140 C-60 -196 30 -204 84 -172 C40 -176 -40 -168 -82 -110Z" fill="{hl}"/>'+st('M-40 -160 L-46 -58M10 -170 L8 -54M60 -160 L66 -58',hl,4))
    clip=f'<path d="M-104 -84 l10 22 24 3 -18 16 5 24 -21 -12 -21 12 5 -24 -18 -16 24 -3z" fill="#FF8FA3" stroke="{INK}" stroke-width="5"/>'
    return back,hoodie(id+'o','#8E7CC3','#77659F',sk,430,90),dict(skin=sk,iris='#33241F',brc='#221C33',front=fr+clip,blush='#E88080')
def B(id,x,y,**k):   # wavy red hair, green beanie, freckles
    hc,hl='#B5482A','#E07B4A'; sk='#F6CDB0'
    back=sh(id+'bk','M-60 -200 C-190 -190 -200 -60 -176 20 C-216 70 -190 130 -204 190 C-220 260 -180 290 -186 350 C-140 390 -60 370 -10 360 L110 350 C160 300 130 240 146 190 C170 120 130 60 146 0 C160 -150 80 -220 -60 -200Z',hc,st('M-150 0 C-180 70 -150 130 -168 200 C-180 250 -150 290 -150 330',hl,11))
    fr=sh(id+'fr','M-104 130 C-156 60 -150 -40 -132 -90 C-60 -150 80 -150 134 -88 C152 -30 128 20 138 70 C118 40 116 -10 112 -40 C70 -36 30 -60 8 -92 C-10 -50 -50 -30 -84 -26 C-82 30 -96 70 -84 134Z',hc,st('M-110 -60 C-116 0 -112 60 -98 104',hl,9))
    bn=sh(id+'bn','M-140 -104 C-146 -250 -60 -282 6 -280 C90 -278 158 -230 146 -100Z','#3F7D5A',st('M-80 -110 C-90 -190 -60 -250 -30 -276M0 -110V-278M76 -110 C84 -190 64 -250 40 -276','#2F6247',7))+sh(id+'bb','M-152 -80 C-160 -130 -140 -138 -120 -144 C-40 -166 60 -166 128 -142 C152 -134 160 -120 154 -76 C80 -104 -70 -106 -152 -80Z','#4F9970',st('M-100 -92v-52M-60 -98v-52M-20 -100v-54M20 -100v-54M60 -98v-54M100 -90v-52','#2F6247',5))
    fk='<g fill="#C9714C">'+''.join(f'<circle cx="{a}" cy="{b}" r="3.6"/>' for a,b in [(-40,50),(-24,60),(-8,50),(10,58),(72,50),(88,58),(98,48)])+'</g>'
    return back,outfit(id+'o','#4C6E9E','#6A8DBD',sk,('#FFF3DA','<path d="M240 1160h230v26h-230zM240 1230h230v26h-230zM240 1300h230v26h-230zM240 1370h230v26h-230zM240 1440h230v26h-230z" fill="#E9B44C"/>'),430,90),dict(skin=sk,iris='#4E8A62',brc='#8C3A22',front=fr+bn,extra=fk,blush='#F08A78')
def Cc(id,x,y,**k):   # short brown bob with pink ends, headphones
    hc,hl='#5A3A2A','#8E6044'; sk='#E3AE84'
    tips='<path d="M-220 74 H220 V240 H-220Z" fill="#F0679A"/>'
    back=sh(id+'bk','M-60 -220 C-190 -200 -186 -60 -180 40 C-180 110 -190 140 -166 160 C-100 180 60 176 120 150 C150 100 140 40 146 -20 C156 -150 80 -240 -60 -220Z',hc,tips)
    fr=sh(id+'fr','M-96 154 C-140 150 -172 120 -164 40 C-170 -80 -160 -170 -90 -212 C20 -266 150 -210 146 -80 C146 -30 140 40 150 96 C126 80 118 20 114 -34 C90 -60 70 -100 64 -140 C20 -70 -40 -44 -88 -40 C-84 30 -80 110 -96 154Z',hc,tips+f'<path d="M-104 -150 C-66 -200 0 -212 50 -200 C0 -190 -50 -170 -84 -120Z" fill="{hl}"/>')
    hp=f'<path d="M270 1040 C262 1110 300 1150 356 1150 C412 1150 450 1110 440 1040" fill="none" stroke="{INK}" stroke-width="34"/><path d="M270 1040 C262 1110 300 1150 356 1150 C412 1150 450 1110 440 1040" fill="none" stroke="#F4F0E8" stroke-width="22"/><rect x="236" y="1010" width="54" height="104" rx="26" fill="#3CB8C4" stroke="{INK}" stroke-width="6"/><rect x="420" y="1010" width="54" height="104" rx="26" fill="#3CB8C4" stroke="{INK}" stroke-width="6"/>'
    bd=outfit(id+'o','#F2B93B','#FFD164',sk,('#33304F','<path d="M330 1300 l14 30 32 4 -24 22 7 32 -29 -16 -29 16 7 -32 -24 -22 32 -4z" fill="#FFD164"/>'),430,90)+g(hp,'translate(1140 90) scale(-1 1)')
    return back,bd,dict(skin=sk,iris='#7A4E2A',brc='#4A2E22',front=fr,blush='#EA8078')
def Dd(id,x,y,**k):   # same girl, long braids and a varsity jacket
    hc,hl='#2B1C2A','#5C3F55'; sk='#A9694A'
    def braid(x0,y0,n,dx): return ''.join(f'<ellipse cx="{x0+dx*i+(5 if i%2 else -5)}" cy="{y0+i*34}" rx="21" ry="23" fill="{hc}" stroke="{INK}" stroke-width="5"/>'+st(f'M{x0+dx*i-10} {y0+i*34-6} q10 10 20 0',hl,4) for i in range(n))+f'<rect x="{x0+dx*n-15}" y="{y0+n*34-22}" width="30" height="26" rx="8" fill="#FFC94A" stroke="{INK}" stroke-width="5"/>'
    back=sh(id+'bk','M-60 -210 C-190 -190 -190 -60 -160 60 L-60 130 L100 60 C160 -40 150 -220 -60 -210Z',hc,'')+braid(-170,30,11,-1)+braid(-128,60,11,1)+braid(-86,90,10,1)
    fr=sh(id+'fr','M-110 40 C-150 -40 -160 -150 -90 -204 C10 -256 140 -210 140 -90 C140 -50 134 -30 126 -10 C126 -50 104 -86 60 -100 C10 -112 -50 -92 -84 -50 C-96 -30 -98 0 -110 40Z',hc,st('M-20 -106 C-40 -170 -60 -190 -84 -200M20 -108 C14 -180 4 -206 -10 -226M60 -102 C74 -170 76 -196 70 -216M96 -82 C124 -140 130 -160 124 -178M-56 -82 C-90 -140 -110 -150 -128 -150',hl,6))
    ear=f'<circle cx="-116" cy="66" r="20" fill="none" stroke="#FFC94A" stroke-width="7"/>'
    return back,outfit(id+'o','#A8334A','#F4EAD8',sk,('#F4EAD8',f'<g transform="translate(355 1420) scale(-1 1)"><text text-anchor="middle" font-family="PX" font-size="170" fill="#A8334A">G</text></g>'),430,90),dict(skin=sk,iris='#3E2519',brc='#1F131C',front=fr+ear,blush='#C2504E')
def Ee(id,x,y,**k):   # blonde, shoulder length, side-swept, denim jacket
    hc,hl,dk='#F2C35B','#FFE49A','#CF9638'; sk='#F3C6A2'
    back=sh(id+'bk','M-60 -216 C-196 -204 -196 -70 -182 20 C-206 80 -176 120 -198 180 C-206 222 -176 244 -150 262 C-110 280 -60 250 -20 256 C30 262 70 262 106 240 C136 214 120 170 136 120 C150 60 134 30 146 -20 C158 -150 80 -236 -60 -216Z',dk,st('M-158 40 C-176 100 -150 140 -166 200M-128 120 C-140 160 -120 200 -134 240',hc,10))
    fr=sh(id+'fr','M-90 170 C-128 184 -152 150 -146 110 C-176 60 -158 20 -162 -30 C-170 -120 -140 -196 -70 -220 C-40 -236 0 -240 30 -232 C110 -236 158 -160 148 -70 C146 -30 156 20 142 64 C136 88 128 98 120 104 C130 60 122 10 112 -30 C96 -60 74 -92 62 -124 C30 -72 -30 -46 -92 -40 C-78 10 -104 60 -92 100 C-88 130 -84 150 -90 170Z',hc,f'<path d="M-112 -130 C-80 -186 -20 -204 36 -190 C-10 -182 -60 -158 -88 -108Z" fill="{hl}"/>'+st('M-122 -30 C-140 30 -110 70 -120 130',hl,10)+st('M62 -124 C64 -160 54 -196 30 -228M116 -110 C132 -70 124 -20 134 30',dk,5))
    clip=f'<g transform="translate(-104 -66) rotate(-28)"><rect x="-32" y="-11" width="64" height="22" rx="9" fill="#E2674E" stroke="{INK}" stroke-width="5"/></g>'
    bd=outfit(id+'o','#4C6E9E','#6A8DBD',sk,('#FFF3DA','<path d="M240 1160h230v26h-230zM240 1230h230v26h-230zM240 1300h230v26h-230zM240 1370h230v26h-230zM240 1440h230v26h-230zM240 1510h230v26h-230zM240 1580h230v26h-230zM240 1650h230v26h-230zM240 1720h230v26h-230zM240 1790h230v26h-230z" fill="#E2674E"/>'),430,90)
    return back,bd,dict(skin=sk,iris='#4C86B8',brc='#A8762E',front=fr+clip,blush='#EE8A7C')
LOOKS=dict(A=A,B=B,C=Cc,D=Dd,E=Ee)
def full(look,x,y,id='mia',body=1,**k):
    k={**k}; rot=k.get('rot',0); bk,bd,h=LOOKS[look](id,x,y); q={**dict(flip=1),**k,**h}; q.pop('id',None)
    f=-1 if q['flip'] else 1; kk=q.get('k',1.1)
    return f'<g transform="translate({x} {y}) scale({f*kk} {kk}) rotate({rot} 0 170)">{bk}</g>'+(g(bd,f'translate({x-770} 0)') if body else '')+head(x,y,id=id,**q)
def mix(a,b,t): return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02X}' for i in (1,3,5))
def pieces(look,x,y,id='mia',**k):
    """hair behind, body (standing at x=0), and head, so a scene can place each one"""
    bk,bd,h=LOOKS[look](id,x,y); q={**dict(flip=1),**k,**h}; f=-1 if q['flip'] else 1; kk=q.get('k',1.1)
    if look=='D': q['blush']='#C2504E'
    pale=q.pop('pale',0)
    if pale: q['skin']=mix(q['skin'],'#F4F2F2',pale); q['blush']=mix(q['blush'],'#F4F2F2',pale)
    return f'<g transform="translate({x} {y}) scale({f*kk} {kk}) rotate({k.get("rot",0)} 0 170)">{bk}</g>',g(bd,'translate(-430 -90)'),head(x,y,id=id,**q)
def small(look):
    """Mia at four, for the photo"""
    bk,bd,hd=pieces(look,352,828,id='mk2',mouth='open',turn=.3,lx=.3,rot=6)
    return bk+g(bd,'translate(352 1000) scale(.62) translate(-352 -1030)')+hd
if __name__=='__main__':
    import json
    z=1.5; F=[]
    for n,l in enumerate('ABCD',1):
        body=hall(sam=.55)+full(l,740,860,mouth='smile',turn=.7,lx=.9,rot=3)+max_(-110,110,mm='soft',ml=.95,mt=.7,mr=-2)+g(sticker(),'translate(-110 110)')
        tag=f'<circle cx="955" cy="585" r="52" fill="#FFF6E6" stroke="{INK}" stroke-width="7"/><text x="955" y="610" text-anchor="middle" font-family="PX" font-size="72" fill="{INK}">{n}</text>'
        F.append(svg(body+tag,cam=(660-540/z,905-724/z,z)))
    json.dump(F,open('/tmp/m.json','w'))
