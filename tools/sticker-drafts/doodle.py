"""Doodle: a goat drawn with a marker by somebody who cannot draw, was very tired and meant every line of it.
The head went well. The back went very well. Then the page ran out, so the goat goes round the corner."""
from kit import *
from shapely.geometry import MultiPoint
LINE,COLOUR,PAGE=BLACK,GREEN,WHITE
PEN=dict(long=11,short=4.6,hold=-38,wander=1.9,rest=.9)               # a chisel tip: half its length, half its width, the angle it is held at
FAT=dict(long=21,short=10,hold=-58,wander=4,rest=1.5,press=(1,1))     # and the big green one
def marker(runs,seed,long,short,hold,wander,rest,press=(1.12,.97,1.1),twist=7,step=5,dry=()):
    """a marker pulled along runs of points that meet in corners. The line is fat one way and thin the other, the hand wanders,
    the pen rolls a little between the fingers, and the ink pools wherever it stops. dry is where the tip has run dry: how far along the nib, from, to, how wide"""
    R=np.random.RandomState(seed); P=[]; stops=[]
    for q in [runs] if isinstance(runs[0],tuple) else runs:
        if len(q)==2:                                                 # nobody draws a straight line: the wrist swings it
            a,b=np.array(q,float); d=b-a; q=[a,(a+b)/2+np.array([-d[1],d[0]])*R.uniform(-.03,.03),b]
        c=np.array(curve([tuple(v) for v in q])); stops.append(c[0]); P+=list(c[1:] if P else c)
    stops.append(P[-1]); P=np.array(P); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]); u=np.linspace(0,s[-1],max(3,int(s[-1]/step)))
    p=np.stack([np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])],1); noise=grain(seed+1,1); k=lambda q,l:noise(np.stack([u/l+q*7.3,np.full(len(u),q*3.1)],1))
    p=p+np.stack([k(1,46),k(2,52)],1)*wander*np.minimum(1,np.minimum(u,u[-1]-u)/14+.35)[:,None]
    w=np.interp(u/u[-1],np.linspace(0,1,len(press)),press)*(1+.06*k(3,60)); t=np.radians(hold+twist*k(4,120))
    nib=np.array(slot(-long,-short,long,short,short*.8).exterior.simplify(.05).coords)
    N=[nib*w[i]@np.array([[math.cos(t[i]),math.sin(t[i])],[-math.sin(t[i]),math.cos(t[i])]])+p[i] for i in range(len(p))]
    pool=[MultiPoint(N[int(np.argmin(np.hypot(*(p-q).T)))]).convex_hull.buffer(rest) for q in stops]
    g=unary_union([MultiPoint(np.concatenate(ab)).convex_hull for ab in zip(N,N[1:])]+pool); gaps=[]
    for lam,a,b,wd in dry:
        i=np.arange(int(a*(len(p)-1)),int(b*(len(p)-1))+1); q=p[i]+(lam*long*w[i])[:,None]*np.stack([np.cos(t[i]),np.sin(t[i])],1); gaps.append(taper([tuple(v) for v in q],[.7,wd*.8,wd,wd*.7,wd*1.1],round_end=False))
    return g.difference(unary_union(gaps)) if gaps else g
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
    pen([[(240,274),(318,215),(440,172),(580,144),(728,124)],[(728,124),(719,172),(712,290),(718,430),(701,536)]],press=(1.1,.92,.95,1,1,1.05))
    # 4. Underneath, all in one go: down and up for each front leg, along the belly, round the corner, and the same again, sideways.
    pen([[(274,322),(270,420),(256,532)],[(256,532),(312,540)],[(312,540),(319,440),(318,330)],[(318,330),(334,322),(352,320)],[(352,320),(353,420),(357,506)],[(357,506),(406,510)],
         [(406,510),(410,400),(405,304)],[(405,304),(470,287),(560,272),(641,262)],[(641,262),(638,292),(636,322)],[(636,322),(556,315),(466,317)],[(466,317),(461,372)],
         [(461,372),(552,380),(634,381)],[(634,381),(631,408),(632,438)],[(632,438),(554,436),(472,441)],[(472,441),(469,495)],[(469,495),(556,501),(634,498)],
         [(634,498),(634,522),(644,541)],[(644,541),(676,552),(702,534)]])
    # 5. Hooves get coloured in with the same pen.
    for x,y,w,h,a in ((285,528,42,18,5),(380,498,34,18,3),(481,345,36,17,95),(488,468,34,17,92)):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); r=lambda u,v:(x+u*c-v*s,y+u*s+v*c)
        pen(zig(r(-w/2,-h/2),r(w/2,-h/2+2),r(-w/2+1,0),r(w/2,1),r(-w/2,h/2),r(w/2,h/2)))
    # 6. Tail.
    pen([(699,538),(720,548),(723,570)],press=(1.05,1,.7))
    # 7. Horns! They forgot the horns. The first one takes up nearly all the head, so the second one gets what is left.
    pen([[(150,174),(120,106),(156,50),(246,26),(338,44)],[(338,44),(260,64),(206,104),(190,168)]]); pen([[(217,154),(232,118),(277,97)],[(277,97),(262,122),(253,148)]])
    # 8. One ear. The other one would be where the body is. Beard, beard, beard.
    pen([[(119,203),(74,200),(22,240)],[(22,240),(62,257),(104,254)]])
    for q in ([(148,470),(136,554)],[(166,478),(170,576)],[(184,466),(200,540)]): pen(q,press=(1.1,.9,.55))
    # 9. Colour, with the fat marker: there and back along the goat, then round the corner with it. Bits get missed.
    fat=unary_union([marker(zig((302,284),(664,168),(296,322),(676,206),(300,342),(672,240)),9,**FAT,dry=[(.2,.45,.57,4.2),(-.45,.66,.79,3.4),(.3,.86,1,4)]),
                     marker(zig((690,170),(684,520),(662,240),(656,518)),12,**FAT,dry=[(.5,.12,.33,4),(-.6,.74,.95,4)])])
    ink=soak(unary_union(ink)).intersection(page); fat=soak(fat).intersection(page)
    specks=[q for q in page.difference(ink.union(fat)).geoms if q.area<60]                                  # missed bits too small to print: they take the colour they are in
    ink=unary_union([ink,*[q for q in specks if q.distance(fat)>1]]); fat=unary_union([fat,*[q for q in specks if q.distance(fat)<=1]]).difference(ink.buffer(-2))
    return Sticker('doodle','Doodle','A goat drawn badly with a marker. It ran out of page, so its back half turns the corner and goes down the side, legs and all.',page,
                   G(fat,COLOUR,.08)+G(ink,LINE,.08),back=PAGE)
