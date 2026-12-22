"""03: the sticker on an apple, for the people who make things by hand."""
from kit import *
def ell(a,b,q=48): return affinity.scale(Point(0,0).buffer(1,quad_segs=q),a,b)
def arc(a,b,t0,t1,m=160): return LineString([(a*math.cos(math.radians(t)),b*math.sin(math.radians(t))) for t in np.linspace(t0,t1,m)])
def build():
    A,B=352,296
    outer=ell(A,B); inner=ell(A-94,B-94)
    tab=affinity.rotate(box(-44,-B-40,44,-B+60).buffer(16).buffer(-0),32,origin=(0,0))
    whole=outer.union(tab).buffer(14).buffer(-14)
    art=G(whole,BLUE)
    art+=f'<g transform="rotate(32)">{logo(-37,-B-42,74,WHITE)}</g>'                  # the pull tab
    art+=f'<path d="{geo(ell(A-9,B-9))}" fill="none" stroke="{WHITE}" stroke-width="2.6"/>'
    art+=on_path('100% ORGANIC','g9',69,arc(A-75,B-75,178,362),WHITE,track=15)
    art+=on_path('INTELLIGENCE','g9',69,arc(A-25,B-25,182,-2),WHITE,track=17)
    for sx in (-1,1): art+=f'<path transform="translate({sx*(A-48)} 6)" d="M0 -13L4 -4L13 0L4 4L0 13L-4 4L-13 0L-4 -4Z" fill="{WHITE}"/>'
    # the field
    s=f'<rect x="-300" y="-240" width="600" height="480" fill="{SMOKE}"/>'
    hy=34; cx,cy=0,-42
    for r,w,o,dash in ((128,1.8,1,''),(150,1.4,.8,'3 7'),(176,1.8,1,'150 40 260 60'),(206,1.4,.7,'2 8'),(236,1.6,.8,'300 90')):
        s+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLUE}" stroke-width="{w}" opacity="{o}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
    for r,t in ((128,200),(176,318),(176,222),(236,205),(236,338)): s+=f'<circle cx="{n(cx+r*math.cos(math.radians(t)))}" cy="{n(cy+r*math.sin(math.radians(t)))}" r="4.6" fill="{BLUE}"/>'
    # the sun is a slice of blood orange, and its segments are a small network
    R=108
    s+=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{CORAL}"/><circle cx="{cx}" cy="{cy}" r="{R-10}" fill="#FFE4E0"/>'
    N=9; nodes=[]
    for i in range(N):
        a=math.radians(-90+(i-.5)*360/N); b=math.radians(-90+(i+.5)*360/N); m=(a+b)/2; r=R-15
        w=Polygon([(0,0)]+[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(a,b,18)]).buffer(-9.5).buffer(7)
        s+=G(affinity.translate(w,cx,cy),CORAL if i%2 else '#FF7467')
        for rr,dt,k in ((40,0,1),(73,-.17,0),(73,.17,0)): nodes.append((i,k,cx+rr*math.cos(m+dt),cy+rr*math.sin(m+dt)))
    for i in range(N):
        q=[p for p in nodes if p[0]==i]; s+=L([q[1][2:],q[0][2:],q[2][2:]],WHITE,2.6,stroke_linejoin='round')
        for p in q: s+=f'<circle cx="{n(p[2])}" cy="{n(p[3])}" r="{5.4 if p[1] else 4.6}" fill="{WHITE}"/>'
    # hills, terraced like the site's, behind rows of crops that meet at the horizon
    def hill(f,dy): 
        xs=np.linspace(-300,300,121); return Polygon([(x,f(x)+dy) for x in xs]+[(300,300),(-300,300)])
    hl=lambda x:34-64*math.exp(-((x+215)/88)**2)-16*math.exp(-((x+92)/42)**2)
    hr=lambda x:36-50*math.exp(-((x-222)/84)**2)-22*math.exp(-((x-118)/46)**2)
    for f in (hl,hr):
        s+=G(hill(f,0),BLACK)
        for j in range(1,7): s+=L([(x,f(x)*(1-j*.11)+34*j*.11+j*7.5) for x in np.linspace(-300,300,121)],'#6B6968',1.4)
    g=lambda x:58+5*math.sin(x/70)
    ground=Polygon([(x,g(x)) for x in np.linspace(-300,300,61)]+[(300,300),(-300,300)])
    s+=G(ground,BLUE)
    van=(0,30); rows=[]
    for i in range(-15,16):
        x0=i*62; rows.append(Polygon([van,(x0-15,330),(x0+15,330)]))
    s+=G(unary_union(rows).intersection(ground),NAVY)
    for i in range(-15,16):                                      # sprouts, bigger as they come nearer
        for j,t in enumerate((.15,.27,.45,.7)):
            if (i+j)%2: continue
            x=van[0]+(i*62-van[0])*t; y=van[1]+300*t
            if y<g(x)+7: continue
            z=.2+t*1.5
            s+=f'<path transform="translate({n(x)} {n(y)}) scale({z:.2f})" d="M0 0C-3 -14 -16 -20 -26 -19C-24 -8 -12 0 0 0C3 -18 14 -27 27 -28C26 -13 14 0 0 0Z" fill="{WHITE}"/>'
    s+=L([(x,g(x)) for x in np.linspace(-300,300,61)],WHITE,3)
    art+=f'<g clip-path="url(#org-in)">{s}</g><path d="{geo(inner)}" fill="none" stroke="{WHITE}" stroke-width="7"/>'
    # the code on the front: five digits that start with a 9 mean organic
    w=236; art+=f'<g transform="translate(0 116)"><rect x="{-w/2}" y="-42" width="{w}" height="92" rx="13" fill="{WHITE}"/>'
    art+=text('#92027','g9',55,0,10,BLACK,'m',-1)+text('GROWN IN WATERLOO','m8',18.6,0,35,BLUE,'m',.4)+'</g>'
    return Sticker('organic','Organic Intelligence','The fruit label','A blue fruit sticker reading "100% organic intelligence". A blood orange slice with a small neural network in its segments rises over rows of crops, above the code 92027, grown in Waterloo.',die(whole,15,14),art,f'<clipPath id="org-in"><path d="{geo(inner)}"/></clipPath>')
