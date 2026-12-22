"""05: prove you are a hacker."""
from kit import *
Z=182; GAP=8; PAD=22; Wd=3*Z+2*GAP
PIXG='M62 -52h4v4h-4zM66 -48h4v4h-4zM66 -44h8v4h-8zM62 -40h20v4h-20zM66 -36h24v4h-24zM30 -32h4v4h-4zM66 -32h16v4h-16zM34 -28h44v4h-44zM82 -28h4v4h-4zM34 -24h44v4h-44zM34 -20h44v4h-44zM38 -16h36v4h-36zM38 -12h4v4h-4zM46 -12h4v4h-4zM66 -12h4v4h-4zM74 -12h4v4h-4zM38 -8h4v4h-4zM46 -8h4v4h-4zM66 -8h4v4h-4zM74 -8h4v4h-4zM38 -4h4v4h-4zM46 -4h4v4h-4zM66 -4h4v4h-4zM74 -4h4v4h-4z'
K=f'stroke="{BLACK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
bg=lambda c:f'<rect width="{Z}" height="{Z}" fill="{c}"/>'
def ter(f,fill,lines,col,j0=9,flat=0): 
    xs=np.linspace(-4,Z+4,64); o=P('M'+'L'.join(f'{n(x)} {n(f(x))}' for x in xs)+f'V{Z+4}H-4Z',fill)
    return o+''.join(L([(x,f(x)+j*j0) for x in xs],col,1.8) for j in range(1,lines+1))
def pixel():
    f=lambda x:138+7*math.sin(x/24)
    return bg(BLUE)+f'<g fill="none" stroke="#fff" opacity=".5" stroke-width="1.8"><circle cx="122" cy="62" r="34"/><circle cx="122" cy="62" r="54" stroke-dasharray="90 30"/><circle cx="122" cy="62" r="78" stroke-dasharray="4 7"/></g>'+ter(f,BLACK,5,'#6B6968')+f'<path transform="translate(-32 142) scale(2.05)" d="{PIXG}" fill="{WHITE}" shape-rendering="crispEdges"/>'
def light():
    o=bg('#C9DAFF')+f'<path d="M0 {Z}V128h38v-26h34v40h50V96h60v{Z-96}Z" fill="#8FB0F5"/><path d="M10 138h9v9h-9zM48 114h7v9h-7zM138 110h9v11h-9zM158 110h9v11h-9zM138 132h9v11h-9z" fill="{WHITE}"/>'
    o+=f'<path d="M84 140h14v50h-14z" fill="{DARK}" {K}/><rect x="56" y="16" width="70" height="136" rx="14" fill="{DARK}" {K}/>'
    for i,c in enumerate((CORAL,'#5D5B59',BLUE)): o+=f'<circle cx="91" cy="{41+i*43}" r="16" fill="{c}"/><path d="M71 {36+i*43}a21 21 0 0 1 40 0" fill="none" stroke="{BLACK}" stroke-width="6"/>'
    return o+f'<circle cx="86" cy="36" r="4" fill="#fff" opacity=".8"/>'
def eye():
    import random; r=random.Random(4); o=bg(SMOKE)
    for i in range(64):
        x,y=r.uniform(-5,Z),r.uniform(-5,Z); o+=f'<path d="M{n(x)} {n(y)}q9 7 {n(13+r.random()*8)} {n(17+r.random()*8)}" fill="none" stroke="{MID}" stroke-width="4" stroke-linecap="round"/>'
    o+=f'<path d="M12 98C34 44 122 24 172 74C160 128 66 156 12 98Z" fill="{BLUE}" stroke="{BLACK}" stroke-width="11" stroke-linejoin="round"/><g clip-path="url(#cap-eye)"><g stroke="{DEEP}" stroke-width="4">'
    for i in range(36):
        t=i*math.pi/18; o+=f'<path d="M{n(94+34*math.cos(t))} {n(87+22*math.sin(t))}L{n(94+(74+8*(i%2))*math.cos(t))} {n(87+(50+6*(i%2))*math.sin(t))}"/>'
    o+=f'</g><path d="M0 60C50 20 130 10 180 66L180 40L0 20Z" fill="{NAVY}" opacity=".45"/></g><rect x="44" y="72" width="100" height="31" rx="13" fill="{BLACK}" transform="rotate(-9 94 87)"/><ellipse cx="66" cy="66" rx="13" ry="7.5" fill="#fff" transform="rotate(-20 66 66)"/>'
    return o+f'<path d="M22 66C52 22 126 10 176 50" fill="none" {K}/>'
def cloud():
    c=unary_union([Point(x,y).buffer(r) for x,y,r in ((48,104,27),(78,80,33),(114,84,32),(140,106,24),(94,100,30))]+[box(46,100,142,130.5)])
    o=bg(BLUE)+f'<g fill="none" stroke="{WHITE}" stroke-width="2.4" opacity=".55"><path d="M14 34h52M22 44h22M120 158h48M112 148h26"/></g>'
    return o+G(c,WHITE,stroke=BLACK,stroke_width=6,stroke_linejoin='round')+f'<path d="M60 120h66" stroke="{MID}" stroke-width="6" stroke-linecap="round"/><path d="M70 74a20 20 0 0 1 20 -14" fill="none" stroke="{MID}" stroke-width="5" stroke-linecap="round"/>'
def toon(): return bg('#C9DAFF')+f'<path d="M0 0h{Z}v{Z}h-{Z}z" fill="url(#cap-dots)"/>'+goat(91,216,196)
def croissant():
    o=bg(GREY)+f'<ellipse cx="91" cy="146" rx="70" ry="11" fill="{MID}"/>'
    segs=[]
    for i,(t,ln,w) in enumerate(((-82,28,17),(82,28,17),(-56,44,27),(56,44,27),(-28,57,33),(28,57,33),(0,62,36))):
        a=math.radians(t); cx,cy=91+66*math.sin(a),134-66*math.cos(a)*1.02
        e=affinity.rotate(affinity.scale(Point(cx,cy).buffer(1,quad_segs=24),w,ln*.72),t,origin=(cx,cy)); 
        o+=G(e,['#D9A283','#C98D6C'][i//2%2] if i<6 else '#DDA787',stroke=BLACK,stroke_width=6)
        g=affinity.rotate(LineString([(cx-w*.35,cy-ln*.34),(cx-w*.42,cy+ln*.16)]),t,origin=(cx,cy)); o+=L(list(g.coords),'#F6DCCB',5,stroke_linecap='round')
    return o
def goose():
    o=bg('#A9C6FF')+f'<path d="M0 142c30 -8 50 6 92 0s60 -6 90 2v40h-182z" fill="{BLUE}"/><path d="M8 160h40M120 168h44M60 172h30" stroke="{WHITE}" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
    o+=f'<path d="M190 190V136C170 116 140 116 122 128C116 108 122 88 121 66C119 34 96 20 76 25C62 28 55 38 52 48L20 58C18 64 22 68 30 68L60 70C76 76 80 92 76 114C70 140 70 164 78 190Z" fill="{BLACK}" stroke="{WHITE}" stroke-width="7" stroke-linejoin="round" paint-order="stroke"/>'
    o+=f'<path d="M80 190C72 160 78 146 88 140C104 134 120 142 134 134C160 126 180 136 192 146V190Z" fill="#A5A3A2"/><path d="M80 190C74 166 80 150 90 146C98 160 96 176 100 190Z" fill="{SMOKE}"/>'
    o+=f'<path d="M116 156q18 9 36 1M126 174q20 9 42 0" stroke="{DARK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o+=f'<path d="M96 44C110 50 108 72 90 84C80 82 72 76 70 70C82 70 92 58 96 44Z" fill="{WHITE}"/><circle cx="76" cy="43" r="5.4" fill="{WHITE}"/><circle cx="75" cy="43" r="2.8" fill="{BLACK}"/><path d="M66 32l16 4" stroke="{WHITE}" stroke-width="4" stroke-linecap="round"/><path d="M24 62.5l28 1" stroke="{WHITE}" stroke-width="2.4"/>'
    return o
def peak():
    f=lambda x:150-94*math.exp(-((x-112)/38)**2)-30*math.exp(-((x-30)/30)**2)+3*math.sin(x/7)
    o=bg(GREY)+f'<circle cx="52" cy="50" r="22" fill="{WHITE}"/><g fill="none" stroke="{BLUE}" stroke-width="1.6"><circle cx="52" cy="50" r="33" stroke-dasharray="60 14"/><circle cx="52" cy="50" r="46" stroke-dasharray="3 6"/></g>'
    xs=np.linspace(-4,Z+4,90); o+=P('M'+'L'.join(f'{n(x)} {n(f(x))}' for x in xs)+f'V{Z+4}H-4Z','#1C1B1B')
    for j in range(1,10): o+=L([(x,f(x)*(1-j*.07)+160*j*.07+j*7) for x in xs],'#8B8887' if j%3==0 else '#5C5A59',1.7)
    return o+f'<path transform="translate(88 58) scale(.42)" d="{PIXG}" fill="{BLACK}" shape-rendering="crispEdges"/>'
def robot():
    o=bg(NAVY)+f'<path d="M0 0h{Z}v{Z}h-{Z}z" fill="url(#cap-grid)"/>'
    for s in (1,-1):
        o+=f'<g transform="translate(91 0) scale({s} 1)"><path d="M22 58C20 30 36 12 62 14C58 24 52 30 50 58Z" fill="{MID}" {K}/><path d="M29 38l24 -3M35 25l20 -1" stroke="{BLACK}" stroke-width="5"/><path d="M52 72l34 -4l-6 26l-28 0z" fill="{SMOKE}" {K}/></g>'
    o+=f'<path d="M62 142h58v46h-58z" fill="{MID}" {K}/><path d="M62 160h58M62 174h58" stroke="{BLACK}" stroke-width="5"/><rect x="36" y="48" width="110" height="98" rx="20" fill="{SMOKE}" {K}/><rect x="48" y="62" width="86" height="54" rx="11" fill="{BLACK}"/>'
    o+=f'<path d="M58 82h26v12h-26zM98 82h26v12h-26z" fill="#6FA0FF"/><path d="M79 128h8v7h8v-7h8" fill="none" stroke="{BLACK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><path d="M91 48V34" {K}/><circle cx="91" cy="28" r="8" fill="{CORAL}" {K}/>'
    return o
def build():
    hh=152; fh=86; X0,Y0=PAD,PAD; Wt=Wd+2*PAD; Ht=PAD+hh+GAP+3*Z+2*GAP+fh
    card=box(0,0,Wt,Ht).buffer(0); rad=26
    rr=box(rad,rad,Wt-rad,Ht-rad).buffer(rad,quad_segs=16)
    art=G(rr,WHITE)+f'<path d="{geo(rr.buffer(-2))}" fill="none" stroke="{BLACK}" stroke-width="4"/>'
    hr=f'<path d="M{X0} {Y0+10}a10 10 0 0 1 10 -10h{Wd-20}a10 10 0 0 1 10 10v{hh-10}h-{Wd}z" fill="{BLUE}"/>'
    art+=hr+text('Select all squares with','g8',25,X0+22,Y0+37,WHITE)+text('goats','g9',74,X0+19,Y0+97,WHITE,track=-2.6)+text('If there are none, keep building.','m5',18.2,X0+22,Y0+137,WHITE)
    art+=logo(X0+Wd-22-128,Y0+21,128,WHITE)+text('W27','m8',22,X0+Wd-22,Y0+82,WHITE,'r')
    tiles=[(pixel,1),(light,0),(eye,1),(cloud,0),(toon,1),(croissant,0),(goose,0),(peak,0),(robot,1)]
    for i,(f,on) in enumerate(tiles):
        x=X0+(i%3)*(Z+GAP); y=Y0+hh+GAP+(i//3)*(Z+GAP)
        if on:
            m=13; k=(Z-2*m)/Z
            art+=f'<rect x="{x}" y="{y}" width="{Z}" height="{Z}" fill="#D3E1FF"/><g transform="translate({x+m} {y+m}) scale({k:.4f})"><g clip-path="url(#cap-t)">{f()}</g></g>'
            art+=f'<g transform="translate({x+21} {y+21})"><circle r="21" fill="{WHITE}"/><circle r="17.5" fill="{BLUE}"/><path d="M-8 .5l5.5 5.8L8 -5.5" fill="none" stroke="#fff" stroke-width="4.6"/></g>'
        else: art+=f'<g transform="translate({x} {y})"><g clip-path="url(#cap-t)">{f()}</g></g>'
    fy=Ht-fh; my=fy+fh/2
    ic=f'fill="none" stroke="#757271" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round"'
    art+=f'<g transform="translate({X0+28} {my})" {ic}><path d="M14 -5A15.5 15.5 0 1 0 15 5"/><path d="M16 -16v11h-11"/></g>'
    art+=f'<g transform="translate({X0+86} {my})" {ic}><path d="M-15 4v-4a15 15 0 0 1 30 0v4"/><path d="M-15 3h5v13h-5zM10 3h5v13h-5z" fill="#757271"/></g>'
    art+=f'<g transform="translate({X0+144} {my})" {ic}><circle r="16"/><path d="M0 -1v8"/><path d="M0 -7.5v.1"/></g>'
    bw=176; art+=f'<rect x="{X0+Wd-bw}" y="{my-28}" width="{bw}" height="56" rx="6" fill="{BLUE}"/>'+text('SHIP IT','g9',29,X0+Wd-bw/2,my+10.4,WHITE,'m',.6)
    defs=f'<clipPath id="cap-t"><rect width="{Z}" height="{Z}"/></clipPath><clipPath id="cap-eye"><path d="M12 98C34 44 122 24 172 74C160 128 66 156 12 98Z"/></clipPath><pattern id="cap-dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="9" cy="9" r="2.2" fill="{BLUE}" opacity=".5"/></pattern><pattern id="cap-grid" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M0 0h26M0 0v26" stroke="{BLUE}" stroke-width="2" opacity=".6"/></pattern>'
    return Sticker('captcha','Select All Goats','The checkpoint','A captcha in CXC blue: select all squares with goats. Four of nine squares are ticked: a pixel goat, a goat eye, the cartoon goat and a robot goat. A tiny goat on a mountain has been missed. The button reads "ship it".',rr.buffer(15,quad_segs=16),art,defs)
