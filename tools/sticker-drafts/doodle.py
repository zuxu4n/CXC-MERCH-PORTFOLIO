"""Doodle: a goat drawn with a marker by somebody who cannot draw, was very tired and meant every line of it.
The head went well. The back went very well. Then the page ran out, so the goat goes round the corner."""
from kit import *
from shapely.geometry import MultiPoint
LINE,COLOUR,PAGE=BLACK,GREEN,WHITE
PEN=dict(long=11,short=4.6,hold=-38,wander=1.9,rest=.9)               # a chisel tip: half its length, half its width, the angle it is held at
FAT=dict(long=21,short=10,hold=-58,wander=4,rest=1.5,press=(1,1))     # and the big green one
def marker(runs,seed,long,short,hold,wander,rest,press=(1.12,.97,1.1),twist=7,step=5):
    """a marker pulled along runs of points that meet in corners. The line is fat one way and thin the other, the hand wanders,
    the pen rolls a little between the fingers, and the ink pools wherever it stops"""
    R=np.random.RandomState(seed); P=[]; stops=[]
    for q in [runs] if isinstance(runs[0],tuple) else runs:
        if len(q)==2:                                                 # nobody draws a straight line: the wrist swings it
            a,b=np.array(q,float); d=b-a; q=[a,(a+b)/2+np.array([-d[1],d[0]])*R.uniform(-.03,.03),b]
        c=np.array(curve([tuple(v) for v in q])); stops.append(c[0]); P+=list(c[1:] if P else c)
    stops.append(P[-1]); P=np.array(P); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]); u=np.linspace(0,s[-1],max(3,int(s[-1]/step)))
    p=np.stack([np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])],1); noise=grain(seed+1,1); k=lambda q,l:noise(np.stack([u/l+q*7.3,np.full(len(u),q*3.1)],1))
    p=p+np.stack([k(1,46),k(2,52)],1)*wander*np.minimum(1,np.minimum(u,u[-1]-u)/14+.35)[:,None]
    w=np.interp(u/u[-1],np.linspace(0,1,len(press)),press)*(1+.05*k(3,60)); t=np.radians(hold+twist*k(4,120))
    nib=np.array(slot(-long,-short,long,short,short*.8).exterior.simplify(.05).coords)
    N=[nib*w[i]@np.array([[math.cos(t[i]),math.sin(t[i])],[-math.sin(t[i]),math.cos(t[i])]])+p[i] for i in range(len(p))]
    pool=[MultiPoint(N[int(np.argmin(np.hypot(*(p-q).T)))]).convex_hull.buffer(rest) for q in stops]
    return unary_union([MultiPoint(np.concatenate(ab)).convex_hull for ab in zip(N,N[1:])]+pool)
def zig(*p): return [[a,b] for a,b in zip(p,p[1:])]                   # corner to corner
def soak(g,r=.8): return g.buffer(r,quad_segs=8).buffer(-2*r,quad_segs=8).buffer(r,quad_segs=8)
def build():
    # The page is the cut: four snips with scissors, none of them square. Its right side is what the goat runs into.
    page=rnd(Polygon([(4,8),(757,-19),(746,592),(-11,610)]),9); ink=[]
    def pen(runs,**k): ink.append(marker(runs,101+len(ink),**{**PEN,**k}))
    # 1. The head, slowly, from the left temple. The last stretch comes out too high and has to slope down past where it began.
    pen([[(131,158),(101,212),(97,262),(99,304)],[(99,304),(119,350),(124,392),(117,434),(143,474),(189,471),(214,414),(231,314),(257,226),(244,160),(196,137),(100,170)]])
    # 2. Two eyes, as far apart as there is face, with the pupils goats have. A mouth, for completeness.
    pen([(134,236),(148,235)],press=(.8,.8)); pen([(213,228),(227,227)],press=(.8,.8)); pen([(148,436),(181,430)],press=(.9,.9))
    # 3. The back. This is the best line they have ever drawn. Then there is the side of the page, so they turn, and carry on.
    pen([[(240,274),(318,215),(440,172),(580,144),(728,124)],[(728,124),(719,172),(712,290),(718,430),(701,536)],[(701,536),(664,549),(626,540)],[(626,540),(631,400),(623,246)]])
    # 4. The belly, to catch up. Starts late, stops late.
    pen([(270,336),(350,307),(480,281),(658,268)])
    # 5. Two good front legs, and two back legs just like them, on the side the back has got to by now.
    pen(zig((278,338),(258,534),(312,540),(315,318))); pen(zig((352,306),(357,506),(404,509),(403,300)))
    pen(zig((641,322),(470,316),(463,368),(640,380))); pen(zig((639,436),(474,440),(471,491),(640,497)))
    # 6. Hooves get coloured in with the same pen.
    for x,y,w,h,a in ((285,528,42,18,5),(380,498,34,18,3),(475,342,36,17,97),(483,466,34,17,92)):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); r=lambda u,v:(x+u*c-v*s,y+u*s+v*c)
        pen(zig(r(-w/2,-h/2),r(w/2,-h/2+2),r(-w/2+1,0),r(w/2,1),r(-w/2,h/2),r(w/2,h/2)))
    # 7. Tail.
    pen([(699,538),(720,548),(723,570)],press=(1.05,1,.7))
    # 8. Horns! They forgot the horns. The first one takes up nearly all the head, so the second one gets what is left.
    pen([[(150,174),(120,106),(156,50),(246,26),(338,44)],[(338,44),(260,64),(206,104),(190,168)]]); pen([[(217,154),(232,118),(277,97)],[(277,97),(262,122),(253,148)]])
    # 9. One ear. The other one would be where the body is. Beard, beard, beard.
    pen([[(119,203),(74,200),(22,240)],[(22,240),(62,257),(104,254)]])
    for q in ([(148,470),(136,554)],[(166,478),(170,576)],[(184,466),(200,540)]): pen(q,press=(1.1,.9,.55))
    # 10. Colour, with the fat marker: there and back along the goat, then round the corner with it. Bits get missed.
    fat=unary_union([marker(zig((302,284),(664,168),(296,322),(676,206),(300,342),(672,240)),9,**FAT),marker(zig((690,170),(684,520),(662,240),(656,518)),12,**FAT)])
    ink=soak(rough(rough(unary_union(ink),.7,26,3),.32,5,8)).intersection(page); fat=soak(rough(rough(fat,1.4,30,5),.45,6,6)).intersection(page)
    bare=page.difference(ink.union(fat)); specks=[q for q in bare.geoms if q.area<150]                      # missed bits too small to print, and hairlines along the pen
    fat=unary_union([fat,*specks,bare.difference(bare.buffer(-1.7).buffer(1.8)).intersection(fat.buffer(4))]).difference(ink.buffer(-2))
    return Sticker('doodle','Doodle','A goat drawn badly with a marker. It ran out of page, so its back half turns the corner and goes down the side, legs and all.',page,
                   G(fat,COLOUR,.1)+G(ink,LINE,.1),back=PAGE)
