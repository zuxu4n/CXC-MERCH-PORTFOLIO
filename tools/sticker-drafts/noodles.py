"""04: instant inference, just add data."""
from kit import *
T,Bm,H=232,164,418                                 # half widths of the cup at the rim and foot, and its height
RY=50; FY=30
def cup(u,v):
    """a point on the label: u is distance around from the centre line, v down from the rim"""
    q=v/H; R=T+(Bm-T)*q; t=u/T; t=max(-1.57,min(1.57,t)); return (R*math.sin(t),v+(RY+(FY-RY)*q)*math.cos(t))
def band(v0,v1,f0=None,f1=None):
    us=np.linspace(-T*1.5708,T*1.5708,121); a=[cup(u,(f0(u) if f0 else v0)) for u in us]; b=[cup(u,(f1(u) if f1 else v1)) for u in us]
    return Polygon(a+b[::-1]).buffer(0)
def wt(s,k,size,x,y,fill,anchor='m',track=0): return P(dpoly(warp(contours(s,k,size,x,y,anchor,track),cup)),fill)
def build():
    body=band(0,H); art=''; shp=[body]
    OUT=9
    # chopsticks, behind the noodles they lift
    def stick(a,b,w0,w1):
        dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy); nx,ny=-dy/l,dx/l
        return Polygon([(a[0]+nx*w0,a[1]+ny*w0),(b[0]+nx*w1,b[1]+ny*w1),(b[0]-nx*w1,b[1]-ny*w1),(a[0]-nx*w0,a[1]-ny*w0)]).buffer(3)
    s1=((330,-352),(-86,-236)); s2=((352,-296),(-78,-206))
    def draw_stick(s,fill):
        g=stick(*s,12,7); shp.append(g); (ax,ay),(bx,by)=s
        m=lambda t:(ax+(bx-ax)*t,ay+(by-ay)*t)
        o=G(g.buffer(OUT/2),BLACK)+G(g,fill)+G(stick(m(0),m(.17),12,11.2),BLUE)
        for t in (.045,.085): o+=G(stick(m(t),m(t+.012),9,9).intersection(g),WHITE)
        return o+L([(m(.2)[0],m(.2)[1]-5),(m(.96)[0],m(.96)[1]-3)],'#6B6968',2.6,stroke_linecap='round')
    # the lid, peeled back, with contour lines on its foil side
    lid=[(-T+6,4),(-T-40,-70),(-T-22,-170),(-150,-236),(-62,-206),(-46,-120),(-70,-30)]
    lb=hobby(lid); lp=Polygon([(c.real,c.imag) for q in lb for c in bez(q)]); shp.append(lp)
    art+=G(lp.buffer(OUT/2),BLACK)+G(lp,MID)
    for j in range(1,9):
        q=lp.buffer(-11*j)
        if not q.is_empty: art+=f'<path d="{geo(q)}" fill="{[SMOKE,"#E1E1E1"][j%2]}" stroke="#A5A3A2" stroke-width="1.4"/>'
    # inside of the cup, and the broth
    rim=affinity.scale(Point(0,0).buffer(1,quad_segs=48),T,RY); shp.append(rim)
    art+=G(rim.buffer(OUT/2+1),BLACK)+G(rim,WHITE)+G(affinity.scale(rim,.945,.86),NAVY)
    broth=affinity.translate(affinity.scale(rim,.9,.78),0,7); art+=G(broth,DEEP)
    ns=''
    def noodle(pts,w=17):
        d_=curve(pts); shp.append(line(pts).buffer(w/2+3).intersection(box(-900,-900,900,10)))
        return f'<path d="{d_}" stroke="{BLACK}" stroke-width="{w+9}"/><path d="{d_}" stroke="{MID}" stroke-width="{w}"/><path d="{d_}" stroke="{WHITE}" stroke-width="{w-6}" transform="translate(-1.6 -1)"/>'
    # a nest of them, then the ones on their way up
    nest=''
    for x0,x1,y,h in ((-190,-40,6,26),(-120,60,22,30),(20,190,8,28),(-60,120,30,26),(-170,-60,26,20),(70,196,20,22)):
        nest+=noodle([(x0,y+8),((x0*3+x1)/4,y-h*.6),((x0+x1)/2,y-h*.1),((x0+3*x1)/4,y-h*.7),(x1,y+8)],15)
    lift=''
    for i,x in enumerate((-46,38,-20,64,8,88)):
        k=1 if i%2 else -1; top=-232+ (x+46)*-.24
        lift+=noodle([(x-8*k-6,10),(x+13*k,-60),(x-9*k,-128),(x+6*k,-190),(x+1,top-5),(x+22,top-22),(x+38,top+4),(x+36-7*k,-160),(x+34+10*k,-92),(x+30-10*k,-34),(x+38,12)],16)
    art+=draw_stick(s2,BLACK)+f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{nest}</g>'
    # nori, printed with the terrain
    nori=affinity.rotate(box(128,-128,206,20).buffer(5),12); shp.append(nori)
    nr=G(nori.buffer(OUT/2),BLACK)+G(nori,'#1C1B1B')
    for j in range(1,5):
        q=affinity.translate(affinity.scale(Point(0,0).buffer(1,quad_segs=24),13*j,17*j+4),160,-66); q=Polygon([(x+5*math.sin(y/17),y+4*math.cos(x/12)) for x,y in q.exterior.coords]).intersection(nori.buffer(-4)); nr+=f'<path d="{geo(q)}" fill="none" stroke="#8B8887" stroke-width="2"/>'
    art+=nr+f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{lift}</g>'+draw_stick(s1,DARK)
    # egg and fish cake
    egg=affinity.rotate(affinity.scale(Point(-122,-16).buffer(1,quad_segs=32),58,43),-14); shp.append(egg)
    art+=G(egg.buffer(OUT/2),BLACK)+G(egg,WHITE)+G(affinity.translate(affinity.scale(egg,.55,.6),4,2),CORAL)+f'<ellipse cx="-131" cy="-24" rx="9" ry="5" fill="#FFB5AD" transform="rotate(-20 -131 -24)"/>'
    ncx,ncy=122,4; pts=[(ncx+(50+4.6*math.cos(12*t))*math.cos(t),ncy+(46+4.6*math.cos(12*t))*math.sin(t)) for t in np.linspace(0,2*math.pi,181)[:-1]]
    nar=Polygon(pts); shp.append(nar.intersection(box(-900,-900,900,20)))
    sw=[(ncx+r*math.cos(t),ncy+r*.93*math.sin(t)) for t,r in ((t,4+t*2.75) for t in np.linspace(.4,4.2*math.pi*.86,70))]
    art+=G(nar.buffer(OUT/2),BLACK)+G(nar,WHITE)+L(sw,PINK,8.5,stroke_linecap='round',stroke_linejoin='round')
    # the cup in front
    art+=G(body.buffer(OUT/2),BLACK)+G(body,BLUE)
    f1=lambda u:206+16*math.sin(u/50+1)-34*math.exp(-((u-150)/70)**2)-30*math.exp(-((u+190)/80)**2)+9*math.sin(u/21)
    hills=''
    hills+=G(band(0,H,f1,lambda u:H),BLACK)
    for j in range(1,8):
        us=np.linspace(-T*1.56,T*1.56,121); hills+=L([cup(u,f1(u)*(1-j*.085)+216*j*.085+j*8.2) for u in us],'#6B6968' if j%3 else '#A5A3A2',1.7)
    art+=hills
    art+=G(band(256,H,lambda u:258+4*math.sin(u/60),lambda u:H),SMOKE)
    lc=[[cup(x,y) for x,y in c] for c in logo_contours(420,-210,46)]
    art+=P(dpoly([[(x+0,y+7) for x,y in c] for c in lc]),NAVY)+P(dpoly(lc),WHITE)
    art+=wt('SERVES 300+','m8',18,-206,34,WHITE,'l')+wt('W27','m8',18,206,34,WHITE,'r')
    art+=wt('instant','g9',67,0,312,BLACK,'m',-2.4)+wt('inference','g9',67,0,364,BLACK,'m',-2.4)
    art+=wt('JUST ADD DATA','m8',21,0,396,BLUE,'m',1.2)
    # rim lip and a shade down the right side
    sh=Polygon([cup(u,v) for u,v in [(T*1.02,v) for v in np.linspace(0,H,12)]+[(u,H) for u in np.linspace(T*1.02,T*1.57,16)]+[(T*1.5707,v) for v in np.linspace(H,0,12)]+[(u,0) for u in np.linspace(T*1.57,T*1.02,16)]])
    art+=G(sh,BLACK,opacity='.2')
    hl=[cup(-T*1.2,v) for v in (40,200)]; art+=L(hl,WHITE,9,stroke_linecap='round',opacity='.55')
    lip=[cup(u,0) for u in np.linspace(-T*1.5708,T*1.5708,121)]
    art+=L(lip,BLACK,24,stroke_linecap='round')+L(lip,WHITE,13,stroke_linecap='round')
    shp.append(LineString(lip).buffer(12))
    return Sticker('noodles','Instant Inference','The 3 a.m. snack','A blue instant noodle cup with the CXC logo over black terraced hills. Chopsticks lift noodles out past an egg, seaweed and a pink swirl fish cake. The label reads "instant inference, just add data".',die(unary_union([q.buffer(0) for q in shp]).buffer(OUT/2),16,22),art)
