"""Young-adult flat 2D look: the breakfast scene as an SVG. LINE=1 adds graphic-novel ink lines."""
import sys,math
from types import SimpleNamespace as N
LINE=True
INK='#1C1830'
def sh(id,d,fill,shade='',lw=6,extra='',ink_d=None):
    """shape + cel shading clipped inside it + optional ink"""
    ink=f'<path d="{ink_d or d}" fill="none" stroke="{INK}" stroke-width="{lw}"/>' if LINE else ''
    return f'<clipPath id="{id}"><path d="{d}"/></clipPath><path d="{d}" fill="{fill}"/><g clip-path="url(#{id})">{shade}</g>{ink}{extra}'
SH='fill="#3A2A66" opacity=".34"'; DK='fill="#251C4A" opacity=".5"'; LT='fill="#FFD9A0" opacity=".75"'
def eye(cx,cy,w,iris,look,id,lid=0,lash=7,ly=0,o=1.):
    h=w*.30; x0,x1=cx-w/2,cx+w/2; o=max(0,min(1,o)); low=cy+h*.95; t=(cy-h*1.25+lid)*o+low*(1-o)
    white=f'M{x0} {cy+3} C{x0+w*.22} {t-4*o} {x1-w*.25} {t-6*o} {x1} {cy-1} C{x1-w*.15} {cy+h*.95} {x0+w*.25} {cy+h} {x0} {cy+3}Z'
    ix=cx+look*w*.17; iy=cy-3+ly*h*.6; r=w*.265; k=(cy-h*1.25+lid)
    s='' if o<.15 else f'''<clipPath id="{id}"><path d="{white}"/></clipPath><path d="{white}" fill="#F4ECE6"/><g clip-path="url(#{id})"><ellipse cx="{ix}" cy="{iy}" rx="{r*.92}" ry="{r*1.1}" fill="{iris}"/><ellipse cx="{ix}" cy="{iy}" rx="{r*.45}" ry="{r*.52}" fill="#150F1E"/><path d="M{x0-5} {t-10}H{x1+5}V{t+h*.55}Q{cx} {t+h*.2} {x0-5} {t+h*.8}Z" fill="#2A2150" opacity=".32"/><circle cx="{ix-r*.35}" cy="{iy-r*.4}" r="{r*.24}" fill="#fff"/></g>'''
    return s+f'''<path d="M{x0-3} {cy+5} C{x0+w*.2} {t-8*o} {x1-w*.25} {t-10*o} {x1+3} {cy} C{x1-w*.25} {t+4*(1-o)} {x0+w*.24} {t+1+4*(1-o)} {x0-3} {cy+5}Z" fill="{INK}" stroke="{INK}" stroke-width="{lash*.45}"/><path d="M{x0+w*.18} {k-9+7*(1-o)} Q{cx} {k-17+10*(1-o)} {x1-w*.16} {k-8+7*(1-o)}" fill="none" stroke="#8A4A42" stroke-width="3" opacity=".7"/><path d="M{x0+w*.32} {cy+h*.98+3} Q{cx+w*.08} {cy+h*1.12+3} {x1-w*.2} {cy+h*.66+3}" fill="none" stroke="#7A3F40" stroke-width="3" opacity=".7"/>'''
def eye2(cx,cy,w,iris,lx,ly,o,id,side=1,pr=1):
    """simple friendly eye: soft oval, thick upper lid, big iris. side=1: outer corner on the left"""
    h=w*.60; x0,x1=cx-w/2,cx+w/2
    if o<0: return f'<path d="M{x0+3} {cy+9} Q{cx} {cy-h*.95} {x1-3} {cy+8}" fill="none" stroke="{INK}" stroke-width="9"/>'
    o=max(0,min(1.1,o)); ty=cy-h*.98*o+h*.55*(1-o)
    top=f'C{x0+w*.12} {ty} {x1-w*.12} {ty} {x1} {cy+1}'; wh=f'M{x0} {cy+2} {top} C{x1-w*.1} {cy+h*.74} {x0+w*.1} {cy+h*.74} {x0} {cy+2}Z'
    ix=cx+lx*w*.2; iy=cy-h*.07+ly*h*.24; R=w*.30*pr; q=''
    if o>.18: q=f'''<clipPath id="{id}"><path d="{wh}"/></clipPath><path d="{wh}" fill="#FBF6F0"/><g clip-path="url(#{id})"><circle cx="{ix}" cy="{iy}" r="{R}" fill="{iris}"/><circle cx="{ix}" cy="{iy}" r="{R*.56}" fill="#1A1220"/><circle cx="{ix-R*.36}" cy="{iy-R*.4}" r="{R*.27}" fill="#fff"/></g>'''
    tail=''
    return q+f'<path d="M{x0} {cy+2} {top} {tail}" fill="none" stroke="{INK}" stroke-width="8"/>'
def brow(x,y,w,tilt,c,arch=9): return f'<path d="M{x-w/2} {y-tilt} Q{x} {y-arch} {x+w/2} {y+tilt}" fill="none" stroke="{c}" stroke-width="11"/>'
def fingers(x,y,rot,n,w,l,c,g=2,dark=INK):
    """one hand shape: scalloped tips and short creases, open where it joins the palm"""
    r=w/2; Ls=[l*(.9,1,.97,.82)[i%4] for i in range(n)]; d=f'M0 0'; cr=''
    for i,L in enumerate(Ls):
        y0=i*w; d+=f' L{-L+r} {y0+.5} C{-L-r*.35} {y0+.5} {-L-r*.35} {y0+w-.5} {-L+r} {y0+w-.5}'
        if i<n-1: cr+=f'M{-min(L,Ls[i+1])+r*.8} {y0+w}L{-l*.18} {y0+w+1}'
        cr+=f'M{-L+r*.15} {y0+r*.6}q{-r*.35} {r*.4} 0 {r*.8}'*0
    b=d+f' L0 {n*w}'
    return f'<g transform="translate({x} {y}) rotate({rot})"><path d="{b} L{l*.25} {n*w} V0Z" fill="{c}"/><path d="{b}" fill="none" stroke="{dark}" stroke-width="5.5"/><path d="{cr}" stroke="{dark}" stroke-width="4" fill="none"/></g>'
_l='fill="none" stroke="#5B2433" stroke-width="6"'
MM={'frown':f'<path d="M8 121 C24 113 40 117 50 115 C60 114 72 116 80 121" {_l}/>','flat':f'<path d="M12 118 C30 117 58 116 78 117" {_l}/>','soft':f'<path d="M12 114 C32 124 58 122 80 110" {_l}/>','side':f'<path d="M10 119 C30 119 56 117 72 112 L82 106" {_l}/>'}
def _m(d,teeth,tongue=''): return f'<path d="{d}" fill="#6B2036" stroke="#4A1A2B" stroke-width="4"/>{teeth}{tongue}'
WM={'none':f'<path d="M14 112 C32 113 52 112 68 110" {_l}/>','calm':f'<path d="M8 110 C28 117 54 116 74 107" {_l}/>','small':_m('M16 106 C32 102 56 102 68 105 C66 120 24 123 16 106Z',''),'smile':f'<path d="M0 104 C24 118 56 118 82 101" {_l}/><path d="M-4 99 Q-1 104 4 106M80 102 Q84 99 85 95" {_l}/>',
'open':_m('M2 104 C22 112 56 112 80 102 C72 134 22 138 2 104Z','<path d="M10 108 C30 114 54 113 73 106 L69 113 C50 119 30 120 15 114Z" fill="#F7EFEA"/>'),
'ah':_m('M10 104 C26 98 58 98 74 103 C74 142 20 148 10 104Z','<path d="M17 105 C32 102 54 102 68 105 L66 112 C50 115 32 115 20 112Z" fill="#F7EFEA"/>','<path d="M26 133 C36 124 52 124 60 131 C50 141 34 141 26 133Z" fill="#D06470"/>'),
'oh':_m('M28 106 C36 98 54 98 60 106 C64 124 54 134 44 134 C32 134 24 122 28 106Z',''),
'ee':_m('M4 105 C24 108 58 108 79 102 C74 122 20 126 4 105Z','<path d="M11 108 C30 111 54 110 73 106 C66 116 24 118 11 108Z" fill="#F7EFEA"/>')}
def scene(P):
    # ---------- Max, ~17, turned toward Mom ----------
    sk='#E9A982'
    face='M-122 -110 C-70 -190 92 -190 122 -96 C128 -62 124 -36 117 -10 C128 18 126 44 117 68 C109 118 82 158 54 180 C40 190 18 190 4 181 C-38 156 -78 122 -98 74 L-124 0Z'
    D=P.mt*15
    max_head=f'''<g transform="{P.mB}"><g transform="translate({352+P.mx} {828+P.my}) rotate({5+P.mr} 0 170) scale(1.12)">
    {sh('mhb','M-150 40 C-182 -90 -150 -225 -10 -236 C90 -240 160 -180 150 -70 L60 60 L-90 96 Q-120 90 -150 40Z','#2E2036')}
    <g transform="translate({-D*.5} 0)">{sh('mear','M-98 -22 C-128 -46 -152 -20 -142 14 C-136 42 -118 62 -98 52Z',sk,f'<path d="M-104 -12 C-122 -20 -132 -4 -124 14 L-110 28Z" fill="#B9655A" opacity=".5"/>')}</g>
    {sh('mface','M-120 -110 C-70 -190 92 -190 122 -96 C130 -50 130 -8 127 22 C123 74 104 120 68 148 C48 163 10 164 -14 152 C-60 130 -92 98 -105 58 L-124 0Z',sk,f'<path d="M-140 -120 L150 -130 V-52 C110 -66 80 -50 50 -62 C10 -44 -40 -52 -86 -34 C-84 20 -70 84 -10 122 C30 138 70 132 100 104 L110 200 H-140Z" fill="#8A3F58" opacity=".22"/>')}
    <g transform="translate({D} {P.mp*7})">{eye2(-20,12,62,'#6B4128',P.ml,P.mv,P.mo,'me1')}{eye2(80,10,49-P.mt*6,'#6B4128',P.ml,P.mv,P.mo,'me2',2)}
    <path d="M{48+D*.35} 40 C{56+D*.35} 50 {62+D*.35} 58 {55+D*.35} 64 C{50+D*.35} 67 44 66 40 64" fill="none" stroke="#A3574C" stroke-width="5.5"/><g transform="translate(0 -20)">{MM[P.mm]}</g></g>
    <g transform="rotate({P.mh} 0 -120)">{sh('mhair','M-128 34 C-184 -70 -170 -200 -46 -240 C-52 -252 -40 -262 -24 -262 C-20 -254 -6 -248 12 -248 C100 -262 172 -196 160 -92 C158 -62 150 -40 134 -22 C136 -62 126 -92 104 -112 C108 -84 100 -58 78 -38 C82 -78 68 -106 44 -124 C44 -84 14 -46 -30 -26 C-12 -60 -10 -90 -22 -116 C-42 -78 -72 -54 -104 -46 C-94 -18 -100 6 -110 26Z','#3B2A41',f'<path d="M-170 -60 C-120 -60 -60 -90 -20 -130 C0 -100 30 -110 46 -140 C80 -120 110 -120 170 -80 L170 0 L-150 60Z" {DK}/><path d="M-112 -176 C-70 -222 -10 -228 40 -214 C-10 -212 -60 -190 -96 -140Z" fill="#7A5560" opacity=".9"/><path d="M62 -206 C104 -190 128 -158 134 -122 C116 -156 92 -178 52 -192Z" fill="#7A5560" opacity=".7"/>')}
    </g>
    <g transform="translate({D} {P.mb})">{brow(-22,-32,56,-P.mq,'#2E2036')}{brow(84,-34,42,P.mq*.8,'#2E2036')}</g>
    </g></g>'''
    hood='#C98A2B'
    max_body=f'''{sh('mneck','M290 930 L418 950 L424 1090 L276 1080Z',sk,f'<path d="M280 920 H430 V1032 L300 1010Z" {DK}/>')}
    {sh('mhd','M214 1096 C196 1010 262 978 300 1010 C330 1068 390 1078 430 1012 C482 1000 500 1050 478 1102 C420 1170 280 1170 214 1096Z','#A66D22',f'<path d="M262 1080 C280 1040 300 1040 312 1062 C346 1100 392 1096 424 1050 L452 1080 C420 1150 300 1160 262 1080Z" {DK}/>')}
    {sh('mbody','M60 1540 V1440 C62 1260 96 1150 214 1088 C262 1158 414 1170 474 1092 C566 1136 602 1240 612 1440 V1540Z',hood,f'<path d="M250 1160 C200 1260 210 1360 196 1550 H640 V1250 C590 1200 560 1130 474 1092 C410 1172 300 1170 250 1130Z" {SH}/><path d="M60 1540 V1440 C62 1260 96 1150 214 1088 L226 1104 C120 1168 88 1270 84 1440 V1540 H60Z" {LT}/>')}
    <path d="M304 1140 C300 1190 306 1220 300 1262M396 1142 C402 1184 394 1206 400 1240" fill="none" stroke="#F0DCC0" stroke-width="9"/><path d="M300 1262v18M400 1240v18" stroke="#8C97A8" stroke-width="10"/>'''
    max_arm=f'''{sh('marm','M96 1290 C62 1400 90 1484 170 1500 L420 1520 V1462 C350 1424 270 1412 222 1384 C218 1346 212 1318 196 1290Z',hood,f'<path d="M150 1290 C160 1420 260 1460 430 1470 V1540 H80Z" {SH}/>',ink_d='M88 1400 C92 1460 120 1490 170 1500 M420 1462 C350 1424 270 1412 222 1384 C220 1352 214 1326 202 1300')}{sh('marm2','M560 1250 C620 1330 628 1420 590 1470 C560 1492 520 1484 500 1462 L468 1390 L530 1352Z',hood,f'<path d="M540 1240 L560 1500 H650 V1240Z" {SH}/>',ink_d='M600 1330 C622 1390 616 1440 590 1470 C560 1492 520 1484 500 1462 L468 1390 M530 1352 L546 1290')}'''
    max_hand=f'''<g transform="translate({P.sx} {P.sy}) rotate({P.sr} 500 1370)">{sh('spn','M318 1448 L474 1322 L482 1332 L326 1458Z','#C9CEDA','',4)}{sh('spb','M284 1482 C276 1462 298 1438 322 1442 C340 1450 326 1476 306 1484 C296 1488 288 1488 284 1482Z','#C9CEDA','',4)}
    {sh('mhand','M470 1316 C500 1300 540 1312 552 1344 L590 1392 L540 1446 L496 1420 C464 1420 446 1400 446 1370 C446 1346 452 1326 470 1316Z',sk,f'<path d="M512 1300 C500 1350 510 1390 490 1450 H620 V1300Z" {SH}/>',5.5)}{fingers(494,1340,-6,4,20,48,sk)}{sh('mcf','M530 1440 L586 1378 C606 1384 622 1400 624 1420 L570 1478 C550 1474 536 1460 530 1440Z','#A66D22',f'<path d="M600 1370 L560 1490 H640 V1370Z" {SH}/>',5.5)}<path d="M514 1338 C500 1318 480 1310 452 1322 C440 1328 442 1344 456 1344 C472 1342 484 1346 494 1356" fill="{sk}" stroke="{INK}" stroke-width="5.5"/></g>'''
    # ---------- Mom, early 40s, leaning in from the right (drawn facing right, mirrored) ----------
    ms='#EDB493'; hr='#6A3A2E'; cd='#A8455A'
    mom_body=f'''{sh('wbody','M508 1540 V1440 C540 1300 560 1150 660 1040 C720 982 800 968 868 980 C1010 1010 1090 1110 1110 1440 V1540Z',cd,f'<path d="M700 1540 V1440 C740 1300 800 1160 900 1000 L1120 980 V1540Z" {SH}/><path d="M508 1540 V1440 C540 1300 560 1150 660 1040 L672 1052 C590 1160 560 1310 536 1440 V1540 H508Z" {LT}/>')}
    {sh('wtee','M684 1022 C716 986 790 974 838 984 C850 1110 790 1290 742 1440 V1540 H604 V1440 C626 1280 640 1110 684 1022Z','#EFE3D6',f'<path d="M760 980 C770 1140 700 1300 690 1440 V1540 H860 V980Z" {SH}/>')}
    {sh('wneck','M716 780 L846 760 C838 860 840 930 862 996 C820 1076 730 1084 690 1016 C712 960 718 880 716 780Z',ms,f'<path d="M690 740 H880 V1010 C820 990 750 960 706 916Z" {DK}/>')}'''
    wface='M-116 -110 C-66 -186 88 -186 114 -96 C120 -60 116 -34 110 -10 C119 16 118 42 109 66 C100 114 76 150 50 170 C38 179 20 179 8 171 C-34 148 -74 116 -94 70 L-118 0Z'
    G=P.wt*14
    mom_head=f'''<g transform="{P.wB}"><g transform="translate({756+P.wx} {772+P.wy}) scale(-1.08 1.08) rotate({9+P.wr} 0 170)">
    <g transform="rotate({P.wh} 0 -80)">{sh('wbun','M-196 -150 C-250 -170 -272 -100 -236 -58 C-204 -26 -150 -40 -140 -86Z',hr,f'<path d="M-260 -90 C-220 -80 -180 -90 -150 -120 V-20 H-260Z" {DK}/>')}
    {sh('whb','M-150 60 C-186 -70 -160 -214 -16 -226 C90 -230 146 -170 136 -70 L60 40 L-80 90Z','#4C2730')}
    </g>{sh('wear','M-94 -18 C-120 -40 -142 -16 -134 14 C-128 40 -112 58 -94 48Z',ms,'<path d="M-98 -12 C-118 -20 -126 -4 -120 14 L-104 32Z" fill="#B0645A" opacity=".4"/>')}<circle cx="-116" cy="62" r="8" fill="#F2C66B"/>
    {sh('wface','M-114 -110 C-66 -186 88 -186 116 -96 C124 -50 123 -10 119 18 C114 68 94 112 60 139 C42 152 14 153 -8 142 C-50 122 -84 92 -98 54 L-118 0Z',ms,f'<path d="M-140 -130 L140 -130 V-78 C80 -92 0 -72 -76 -36 C-80 20 -64 78 -8 112 C30 126 64 122 94 96 L110 200 H-140Z" fill="#8A3F58" opacity=".2"/><ellipse cx="-44" cy="58" rx="26" ry="13" fill="#E0736A" opacity=".28"/><ellipse cx="104" cy="54" rx="15" ry="11" fill="#E0736A" opacity=".28"/>')}
    <g transform="translate({G} {P.wp*7})">{eye2(-22,12,62,'#4C7A6A',P.wl,P.wv,P.wo,'we1',1,P.pr)}{eye2(78,10,49,'#4C7A6A',P.wl,P.wv,P.wo,'we2',2,P.pr)}<path d="M-54 8l-12 -9M103 6l9 -8" stroke="{INK}" stroke-width="5.5"/>
    <path d="M44 40 C52 49 57 56 51 61 C47 64 41 63 38 61" fill="none" stroke="#A85F52" stroke-width="5.5"/><g transform="translate(0 -14)">{WM[P.wm]}</g></g>
    <g transform="rotate({P.wh*.6} 0 -120)">{sh('whair','M-112 40 C-182 -60 -166 -202 -34 -232 C70 -250 142 -192 134 -92 C132 -70 126 -52 116 -36 C112 -86 86 -132 34 -156 C10 -110 -40 -66 -92 -48 C-94 -14 -96 14 -98 40Z',hr,f'<path d="M-180 -40 C-120 -60 -40 -100 20 -176 C70 -140 100 -120 140 -60 V40 H-180Z" {DK}/><path d="M-116 -160 C-76 -210 -20 -220 26 -206 C-30 -196 -74 -172 -104 -124Z" fill="#A9684F" opacity=".9"/>')}
    <path d="M-98 -30 C-106 20 -94 70 -106 112 C-90 84 -78 30 -84 -40Z" fill="{hr}"/><path d="M108 -80 C126 -30 120 20 126 66 C134 20 138 -50 118 -98Z" fill="{hr}"/>
    </g><g transform="translate({G} {P.wb})">{brow(-22,-32,54,-P.wq,'#4C2730')}{brow(78,-34,40,P.wq*.8,'#4C2730')}</g>
    <path d="M-98 -30 C-106 20 -94 70 -106 112 C-90 84 -78 30 -84 -40Z" fill="{hr}"/></g></g>'''
    PHONE=f'''<g transform="rotate(-14 700 1160)"><rect x="644" y="1040" width="104" height="204" rx="18" fill="#191a2c" stroke="{INK}" stroke-width="{6 if LINE else 0}"/><rect x="652" y="1050" width="16" height="184" rx="6" fill="#9FD0E8" opacity=".85"/><circle cx="728" cy="1064" r="9" fill="#454866"/></g>'''
    MUG=f'''<g transform="rotate(-7 700 1160)"><path d="M632 1070 C580 1066 580 1170 634 1166" fill="none" stroke="{INK}" stroke-width="26"/><path d="M632 1070 C580 1066 580 1170 634 1166" fill="none" stroke="#E9DFD0" stroke-width="14"/>{sh('mug','M626 1036 H770 L764 1190 Q762 1208 744 1208 H652 Q634 1208 632 1190Z','#F3EADC',f'<path d="M720 1030 V1220 H790 V1030Z" {SH}/>')}<text x="690" y="1098" text-anchor="middle" font-family="PX" font-size="34" fill="#B0394F">BEST</text><text x="688" y="1136" text-anchor="middle" font-family="PX" font-size="34" fill="#B0394F">MOM</text></g>'''
    mom_arm=f'''{sh('warm','M960 1040 C1056 1086 1096 1220 1092 1360 C1080 1450 1010 1482 940 1452 C870 1414 810 1364 768 1296 L836 1228 C880 1270 918 1298 948 1308 C950 1240 930 1120 960 1040Z',cd,f'<path d="M1010 1040 C1040 1180 1050 1300 1010 1366 C940 1400 850 1340 790 1270 L740 1310 C820 1420 900 1500 1000 1500 H1120 V1040Z" {SH}/>',ink_d='M1040 1130 C1080 1200 1094 1280 1092 1360 C1080 1450 1010 1482 940 1452 C870 1414 810 1364 768 1296 L836 1228 C880 1270 918 1298 948 1308 C952 1270 946 1230 936 1196')}
    {sh('wcuff','M762 1302 L842 1222 L866 1246 L788 1330Z','#8A3349')}
    {sh('whand','M700 1180 C730 1150 784 1150 812 1182 L846 1232 L776 1306 C740 1290 700 1250 694 1212Z',ms,f'<path d="M760 1140 L740 1320 H880 V1140Z" {SH}/>')}
    {PHONE if P.phone else MUG}
    {fingers(748,1146,-16,4,24,66,ms)}'''
    bowl=f'''<ellipse cx="290" cy="1590" rx="190" ry="22" fill="#251C4A" opacity=".45"/>{sh('bwl','M130 1470 C140 1560 200 1596 250 1598 H336 C390 1594 446 1560 454 1470Z','#5F87A8',f'<path d="M290 1460 C300 1540 280 1580 240 1600 H470 V1460Z" {SH}/><path d="M130 1470 C140 1560 200 1596 250 1598 L252 1584 C200 1570 160 1530 152 1470Z" {LT}/>')}
    {sh('mlk','M130 1470 A162 34 0 1 1 454 1470 A162 34 0 1 1 130 1470Z','#F3E9DC',f'<path d="M300 1430 C330 1470 320 1500 300 1510 H470 V1430Z" {SH}/>')}'''+''.join(f'<ellipse cx="{x}" cy="{y}" rx="19" ry="10" fill="{c}"/><ellipse cx="{x}" cy="{y}" rx="7" ry="3.5" fill="#8A4B22"/>' for x,y,c in[(190,1468,'#D9973F'),(236,1482,'#C97F30'),(262,1458,'#D9973F'),(352,1484,'#C97F30'),(392,1466,'#D9973F'),(340,1456,'#C97F30'),(214,1450,'#C97F30')])
    bg=f'''<defs><linearGradient id="wl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3E5F78"/><stop offset="1" stop-color="#232A50"/></linearGradient><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141A40"/><stop offset="1" stop-color="#474C8C"/></linearGradient><linearGradient id="beam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFD595" stop-opacity=".55"/><stop offset="1" stop-color="#FFD595" stop-opacity="0"/></linearGradient><linearGradient id="tb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C17F55"/><stop offset="1" stop-color="#6F465A"/></linearGradient><linearGradient id="dn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B1838" stop-opacity="0"/><stop offset="1" stop-color="#1B1838" stop-opacity=".75"/></linearGradient></defs>
    <rect width="1080" height="1920" fill="url(#wl)"/>
    <g stroke="#24294B" stroke-width="3" opacity=".22">{''.join(f'<path d="M0 {y}H1080"/>' for y in range(640,1460,62))}{''.join(f'<path d="M{x+(62 if r%2 else 0)} {640+r*62}v62"/>' for r in range(13) for x in range(0,1080,124))}</g>
    
    <rect x="60" y="150" width="440" height="470" fill="#D8C3AE"/><rect x="84" y="174" width="392" height="422" fill="url(#sky)"/><circle cx="150" cy="250" r="34" fill="#F6F0D4"/><circle cx="164" cy="242" r="30" fill="#1E2450"/><g fill="#DDE3FF"><circle cx="230" cy="220" r="3"/><circle cx="340" cy="262" r="4"/><circle cx="420" cy="214" r="3"/><circle cx="390" cy="330" r="3"/><circle cx="226" cy="322" r="3"/></g><path d="M84 500 L140 452 L190 494 V474 L262 420 L330 478 V500 L400 450 L476 506 V596 H84Z" fill="#2B2E5C"/><path d="M84 560 C150 520 220 560 280 540 C350 516 420 556 476 536 V596 H84Z" fill="#1D1F45"/><path d="M274 174v422M84 372h392" stroke="#D8C3AE" stroke-width="16"/><rect x="40" y="610" width="480" height="30" fill="#E7D3BC"/>
    <rect x="600" y="0" width="480" height="420" fill="#39456B"/><g fill="none" stroke="#232A4B" stroke-width="7"><rect x="624" y="-20" width="206" height="412"/><rect x="852" y="-20" width="206" height="412"/></g><path d="M800 300v54M880 300v54" stroke="#C9A36B" stroke-width="10"/><rect x="600" y="420" width="480" height="14" fill="#1E2342"/>
    <rect x="900" y="560" width="200" height="900" fill="#7E8CA3"/><path d="M900 880h200" stroke="#39456B" stroke-width="8"/><rect x="924" y="740" width="14" height="110" rx="7" fill="#39456B"/>
    '''
    table=f'''<path d="M0 1500 C300 1496 700 1496 1080 1500 V2100 H0Z" fill="url(#tb)"/><path d="M0 1500H1080" stroke="#FFD9A0" stroke-width="6" opacity=".6"/><g stroke="#4A2C48" stroke-width="4" opacity=".28" fill="none"><path d="M0 1640 C300 1620 620 1660 1080 1630M0 1770 C400 1740 700 1790 1080 1750M0 1560 C260 1550 700 1572 1080 1556"/></g><path d="M560 1500 H1080 V1700 C900 1660 700 1560 560 1500Z" fill="#251C4A" opacity=".35"/>'''
    napkin='<g transform="rotate(-7 800 1690)"><rect x="690" y="1625" width="250" height="150" rx="5" fill="#E9DCCB"/><path d="M716 1662h180M716 1694h196M716 1726h120" stroke="#8C88A0" stroke-width="7"/></g>'
    
    sash='<path d="M274 174v422M84 372h392" stroke="#D8C3AE" stroke-width="16"/><path d="M84 174H476V596H84Z" fill="none" stroke="#C9B49F" stroke-width="6"/>'
    sheriff='' if P.shf<=0 else f'''<clipPath id="win"><rect x="84" y="174" width="392" height="422"/></clipPath><g clip-path="url(#win)"><g transform="translate(178 {478+(1-P.shf)*330}) scale(1.12)">
    {sh('shb','M-120 200 C-110 110 -60 92 0 92 C60 92 110 110 120 200Z','#A68A58','')}<path d="M44 128l7 14 15 2-11 11 3 15-14-7-14 7 3-15-11-11 15-2z" fill="#F2C94C" stroke="{INK}" stroke-width="4"/>
    {sh('shf','M-58 -30 C-60 60 -30 92 0 92 C30 92 60 60 58 -30Z','#C98B63','<path d="M10 -40 H80 V110 H20 C50 60 40 0 10 -40Z" fill="#5A2F55" opacity=".25"/>')}{eye2(-20,10,32,'#3A2A20',.6,.3,.9,'se1')}{eye2(26,10,30,'#3A2A20',.6,.3,.9,'se2',2)}
    <path d="M-38 52 C-24 34 -6 36 2 44 C10 36 28 34 42 52 C24 60 12 56 2 52 C-8 56 -20 60 -38 52Z" fill="#5B4030" stroke="{INK}" stroke-width="4"/>
    {sh('shh','M-54 -28 C-62 -96 -40 -112 -14 -100 C-4 -94 6 -94 16 -100 C42 -112 62 -96 54 -28Z','#8A6238','<path d="M-60 -48 H60 V-30 H-60Z" fill="#4A3020"/>')}{sh('shr','M-112 -34 C-60 -14 60 -14 112 -34 C104 -6 40 4 0 4 C-40 4 -104 -6 -112 -34Z','#9C7244','')}</g></g>'''
    lamp=f'''<path d="M545 0V140" stroke="#15182F" stroke-width="7"/>{sh('lmp','M440 262 L506 140 H584 L650 262Z','#D9973F' if P.dk<.5 else '#5A4A4A',f'<path d="M560 130 H660 V270 H590Z" {SH}/>')}<ellipse cx="545" cy="262" rx="82" ry="13" fill="{'#FFF0C0' if P.dk<.5 else '#3A3448'}"/>'''
    pl='' if P.pol<=0 else ''.join(f'<rect x="-100" y="-100" width="1300" height="2300" fill="url(#p{c})" opacity="{P.pol*max(0,g*math.sin(P.t*6.0)):.3f}" style="mix-blend-mode:screen"/>' for c,g in (('r',1),('b',-1)))
    light=f'''<defs><radialGradient id="ng" gradientUnits="userSpaceOnUse" cx="545" cy="640" r="1150"><stop offset="0" stop-color="#0E1034" stop-opacity="0"/><stop offset=".42" stop-color="#0E1034" stop-opacity=".12"/><stop offset="1" stop-color="#0E1034" stop-opacity=".72"/></radialGradient><radialGradient id="wg" gradientUnits="userSpaceOnUse" cx="545" cy="300" r="640"><stop offset="0" stop-color="#FFC070" stop-opacity=".26"/><stop offset="1" stop-color="#FFB860" stop-opacity="0"/></radialGradient>
    <radialGradient id="pr" gradientUnits="userSpaceOnUse" cx="280" cy="385" r="1000"><stop offset="0" stop-color="#FF3040" stop-opacity=".75"/><stop offset="1" stop-color="#FF3040" stop-opacity=".1"/></radialGradient><radialGradient id="pb" gradientUnits="userSpaceOnUse" cx="280" cy="385" r="1000"><stop offset="0" stop-color="#3060FF" stop-opacity=".8"/><stop offset="1" stop-color="#3060FF" stop-opacity=".12"/></radialGradient></defs>
    <rect x="-100" y="-100" width="1300" height="2300" fill="url(#ng)"/><rect x="-100" y="-100" width="1300" height="2300" fill="url(#wg)" opacity="{1-P.dk}" style="mix-blend-mode:screen"/>{pl}<rect x="-100" y="-100" width="1300" height="2300" fill="#070922" opacity="{.88*P.dk}"/>'''
    clock='' if P.ck<=0 else f'''<g opacity="{P.ck}" transform="translate(540 210) scale({P.cs})"><rect x="-330" y="-92" width="660" height="184" rx="34" fill="#0B0A16" stroke="#2B2846" stroke-width="8"/><text x="0" y="50" text-anchor="middle" font-family="PM" font-size="138" fill="{P.cc}" stroke="{P.cc}" stroke-width="3">{P.clock}</text></g>'''
    if getattr(P,'parts',0): return N(**{k:v for k,v in locals().items() if isinstance(v,str)})
    dust=''.join(f'<circle cx="{(330+k*61+P.t*(9+k%5*3))%760+150}" cy="{(300+k*97-P.t*(12+k%3*5))%1150+200}" r="{2.5+k%3}" fill="#FFE3B0" opacity="{.25+.2*math.sin(P.t*1.3+k)}"/>' for k in range(22))
    cap=f'<text x="540" y="1570" text-anchor="middle" font-family="PX" font-size="72" fill="{P.capc}" stroke="#15102A" stroke-width="16" paint-order="stroke">{P.cap}</text>' if P.cap else ''
    return f'''<svg width="1080" height="1920" viewBox="0 0 1080 1920" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(0 -130)"><g transform="translate({P.fx} {P.fy}) scale({P.z}) translate({-P.cx} {-P.cy})">{bg}{sheriff}{sash if P.shf>0 else ""}{lamp}<g transform="{P.wB}">{mom_body}</g>{mom_head}<g transform="{P.mB}">{max_body}</g>{max_head}<g transform="{P.wB}"><g transform="rotate({P.pa} 960 1430)">{mom_arm}</g></g>{table}<g transform="{P.mB}">{max_arm}</g>{bowl}{max_hand}<rect y="1500" width="1080" height="600" fill="url(#dn)"/>{light}</g></g>{clock}{cap}</svg>'''

MM.update({k:v for k,v in WM.items() if k not in MM})
