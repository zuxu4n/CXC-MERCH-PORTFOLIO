"""01: 'i demoed', written in one HDMI cable on a terraced black hill."""
from kit import *
SL=.17                                             # the slant of the hand
def sk(p): return [(x+SL*y,-y) for x,y in p]
i_=[(2,82),(-1,36),(20,1),(62,-7),(104,8),(134,52)]
D0=[(64,88),(36,103),(2,54),(26,1),(60,36),(86,104),(104,180),(92,217),(68,206),(60,150),(60,36),(84,1)]
def d(o): return [(x+o,y) for x,y in D0]
e=lambda o:[(x+o,y) for x,y in [(46,62),(54,90),(30,103),(6,54),(34,0),(78,24)]]
Q=130
# the first d runs on through e and m; the o and e are one piece; the last d runs on into the tail
s1=d(Q)+[(Q+114,24)]+e(Q+112)+[(Q+216,78),(Q+232,101),(Q+245,78),(Q+245,22),(Q+254,3),(Q+263,22),(Q+277,80),(Q+295,101),(Q+309,78),(Q+309,22),(Q+318,3),(Q+327,22),(Q+341,80),(Q+359,101),(Q+373,78),(Q+374,28),(Q+394,1),(Q+422,22),(Q+440,60)]
O=Q-68
s2=[(O+556,101),(O+512,52),(O+552,0),(O+596,50),(O+568,98),(O+566,74),(O+604,66),(O+644,64),(O+676,78),(O+676,100),(O+654,102),(O+634,54),(O+662,0),(O+700,24),(O+724,62)]
Z=O+722
s3=d(Z)+[(Z+118,-14),(Z+112,-54),(Z+60,-70),(Z-20,-62),(Z-120,-55),(Z-172,-72),(Z-154,-101),(Z-130,-75),(Z-190,-56),(Z-300,-60),(Z-400,-68)]
strokes=[sk(i_),sk(s1),sk(s2),sk(s3)]
W=25
def back_piece(q,t=.6):
    a,b,c,d_=q; m=lambda u,v:u+(v-u)*t
    ab,bc,cd=m(a,b),m(b,c),m(c,d_); x,y=m(ab,bc),m(bc,cd); return (m(x,y),y,cd,d_)
def cable(pts):
    """each piece in turn, so the cable passes over itself; the colours start a little way back, so no join shows"""
    out='';prev=None
    for q in hobby(pts):
        p=bz(q); f=[bz(back_piece(prev,t))+'C'+p.split('C')[1] if prev else p for t in (.75,.6,.45)]
        out+=f'<path d="{p}" stroke="{BLACK}" stroke-width="{W+13}"/>'
        out+=f'<path d="{f[0]}" stroke="{DEEP}" stroke-width="{W}"/>'
        out+=f'<path d="{f[1]}" stroke="{BLUE}" stroke-width="{W-7}" transform="translate(-1.6 -2.2)"/>'
        out+=f'<path d="{f[2]}" stroke="#A9C6FF" stroke-width="4" transform="translate(-4.4 -6)"/>'
        prev=q
    return out
def build():
    lines=[line(s) for s in strokes]
    # the HDMI end, pointing left, at the end of the tail
    ex,ey=strokes[-1][-1]
    hx=ex-6; hw,hh=150,74
    plug =f'<g transform="translate({n(hx)} {n(ey)})">'
    for j in range(4): plug+=f'<rect x="{-20+j*11-6}" y="{-19+j*1.6}" width="7.5" height="{38-j*3.2}" rx="3" fill="{MID}"/>'
    plug+=f'<path d="M{-20-hw-54} -24H{-20-hw+4}V24H{-20-hw-54}Z" fill="#CECECE"/><path d="M{-20-hw-54} -24H{-20-hw+4}V-11H{-20-hw-54}Z" fill="{WHITE}"/><path d="M{-20-hw-54} 13H{-20-hw+4}V24H{-20-hw-54}Z" fill="#A5A3A2"/>'
    plug+=f'<rect x="{-20-hw-40}" y="-8" width="16" height="10" fill="{DARK}"/><rect x="{-20-hw-54}" y="-24" width="6" height="48" fill="{DARK}" opacity=".25"/>'
    plug+=f'<rect x="{-20-hw}" y="{-hh/2}" width="{hw}" height="{hh}" rx="11" fill="{MID}"/><rect x="{-20-hw}" y="{-hh/2}" width="{hw}" height="{hh-9}" rx="11" fill="{SMOKE}"/>'
    plug+=logo(-20-hw+22,-20,106,BLUE)+'</g>'
    plug_g=box(hx-20-hw-54,ey-hh/2,hx+14,ey+hh/2)
    # the i starts at a USB-C end, and its dot is a recording light
    x,y=strokes[0][0]; a=math.degrees(math.atan(SL))
    usb=f'<g transform="translate({n(x)} {n(y)}) rotate({a:.1f})"><path d="M-10 -52a7 7 0 0 1 7 -7h6a7 7 0 0 1 7 7v22h-20z" fill="{MID}"/><path d="M-10 -52a7 7 0 0 1 7 -7h1v29h-8z" fill="{WHITE}"/><rect x="-18" y="-34" width="36" height="42" rx="8" fill="{MID}"/><rect x="-18" y="-34" width="31" height="42" rx="8" fill="{SMOKE}"/></g>'
    dx,dy=x+SL*92+3,y-94
    dot=f'<circle cx="{n(dx)}" cy="{n(dy)}" r="25" fill="none" stroke="{CORAL}" stroke-width="3.5"/><circle cx="{n(dx)}" cy="{n(dy)}" r="16" fill="{CORAL}"/><circle cx="{n(dx-5)}" cy="{n(dy-5)}" r="4" fill="#FFD0CB"/>'
    ink=unary_union([l.buffer(W/2+6) for l in lines]+[plug_g.buffer(4),Point(dx,dy).buffer(27),Point(x,y-26).buffer(32)])
    def hill(r): return solid(ink.buffer(r+34,quad_segs=20).buffer(-34,quad_segs=20))
    base=hill(30)
    art=G(base,BLACK)
    for r,c,o in ((21,'#6B6968',1),(12.5,'#4E4C4B',1),(4.5,'#3A3837',1)):
        art+=f'<path d="{geo(hill(r))}" fill="none" stroke="{c}" stroke-width="1.5"/>'
    art+='<g fill="none">'+''.join(cable(s) for s in strokes)+'</g>'+usb+dot+plug
    tx=sk([(360,-101)])[0]
    return Sticker('demoed','I Demoed','The finisher','"i demoed" handwritten in one blue HDMI cable that ends in a plug with the CXC logo, on a black terraced hill. The dot of the i is a red recording light.',die(base,17,20),art)
