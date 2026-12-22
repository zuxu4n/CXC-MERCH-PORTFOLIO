"""Moth: the first computer bug, taped down. The moth is a lino print: a black block, and every white mark on it is one push of the gouge.
Its two sides were cut one after the other, so they do not match. The tape is a second block, in blue, printed over it."""
from kit import *
MOTH,TAPE,OVER,PAPER=BLACK,BLUE,NAVY,WHITE            # OVER is where the tape crosses the moth, like two inks overprinting
RIGHT=dict(seed=7,lean=-3,ant=[(13,-168),(66,-226),(146,-268)])      # each side: which cutting, how the wing is turned, where its antenna goes
LEFT=dict(seed=20,lean=6,ant=[(13,-168),(50,-234),(104,-296)])
ROOT=np.array([64,-86.])                               # where the veins of the wing start
def knife(g,by,size,tol,seed): return rough(g,by,size,seed,5).simplify(tol)       # an edge cut by hand: long bites, a little off
def gouge(pts,w,seed,shape=(.12,.75,1,.95,.7),shake=.09,size=9):
    """one push: in at a point, widest along the middle, out blunt"""
    return rough(taper(curve(pts) if len(pts)>2 else pts,[max(1.2,q*w) for q in shape],round_end=False),w*shake,size,seed,3)
def feather(pts,seed,k=8,wide=29,peak=.44):
    """an antenna: a leaf along a curve, combed from the middle outwards. Gives the ink, and the whole leaf for the cut line"""
    Q=np.random.RandomState(seed+500); c=np.array(curve(pts)); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(c,axis=0).T))]); s/=s[-1]
    at=lambda t:np.array([np.interp(t,s,c[:,0]),np.interp(t,s,c[:,1])])
    def way(t): d=at(min(1,t+.04))-at(max(0,t-.04)); return d/np.hypot(*d)
    half=lambda t:wide*(math.sin(math.pi/2*t/peak)**.8 if t<peak else 1-((t-peak)/(1-peak))**1.9)
    edge=lambda q:[tuple(at(t)+q*half(t)*np.array([-way(t)[1],way(t)[0]])) for t in np.linspace(0,1,60)]
    leaf=Polygon(edge(1)+edge(-1)[::-1]).buffer(0); cuts=[]
    for i,t in enumerate(np.linspace(.14,.78,k)):
        for q in (-48,48):
            a=math.atan2(*way(t+Q.uniform(-.02,.02))[::-1])+math.radians(q+Q.uniform(-5,5)); e=np.array([math.cos(a),math.sin(a)]); p=at(t)+e*(6+Q.uniform(0,2))
            cuts.append(gouge([tuple(p),tuple(p+e*46)],Q.uniform(6,7.6),seed+200+i,(.2,.8,1,1.1,1.2)))
    stem=taper([tuple(p) for p in c[:len(c)//4]],[6,6],round_end=False)
    return knife(leaf,1,20,.8,seed+3).difference(unary_union(cuts)).union(stem),leaf.union(stem)
def side(seed,lean,ant,left=False):
    """one side, drawn on the right: the wings, the marks cut out of them, and the antenna"""
    Q=np.random.RandomState(seed); J=lambda x,y,a=3.5:(x+Q.uniform(-a,a),y+Q.uniform(-a,a)); outer=[(376,98),(306,120),(238,166),(196,234)]
    fore=path([(0,-168),(110,-95),(220,-23),(306,33),(350,66),(376,98)],outer,(92,152),(0,152)); hind=path((0,152),(92,152),[(196,234),(140,272),(84,284),(20,270),(0,262)])
    # a light band, cleared with four pushes of a broad gouge, and a comb of short marks along the outer edge
    cuts=[gouge([J(*a,3),J(*b,2),J(*c,3)],w*Q.uniform(.92,1.08),seed+90+i,(.75,1.05,1,.85,.55),.055,22) for i,(a,b,c,w) in
          enumerate((((222,8),(190,82),(140,146),17),((244,16),(209,92),(155,160),17),((266,30),(230,100),(166,172),17),((288,46),(250,104),(182,180),16)))]
    for i,t in enumerate(np.linspace(.13,.95,9)):
        a=LineString(curve(outer)).interpolate(t+Q.uniform(-.012,.012),normalized=True); q=np.array([a.x,a.y]); d=np.array([210,40.])-q; d/=np.hypot(*d); l=Q.uniform(26,40); b=q+d*7
        cuts.append(gouge([tuple(b+d*l),tuple(b+d*l*.5+Q.uniform(-1.5,1.5,2)),tuple(b)],Q.uniform(6.5,8.5),seed+i,(.1,.7,1,1,.8)))
    # veins, from the shoulder out to the band
    for i,p in enumerate(((196,2),(180,52),(152,100),(116,134))):
        p=np.array(J(*p,3)); r=ROOT+(p-ROOT)*Q.uniform(.2,.3); cuts.append(gouge([tuple(r),tuple((r+p)/2+[4,-5]),tuple(p)],Q.uniform(5.5,7),seed+40+i,(.1,.6,1,.8,.35)))
    # the line where one wing lies over the other, and three marks on the one behind
    cuts.append(gouge([J(96,142,2),(148,184),J(204,250,2),(216,266)],13,seed+60,(.1,.6,.9,1.2,1.6)))
    for i,(a,b,c) in enumerate((((70,176),(96,226),(112,262)),((92,176),(128,220),(150,250)),((52,190),(64,232),(70,268)))): cuts.append(gouge([J(*a,3),J(*b,2),J(*c,3)],Q.uniform(6,7.5),seed+70+i,(.1,.7,1,1,.7)))
    lay=lambda g:turn(flip(g) if left else g,lean if left else -lean,(0,-120))
    return [lay(g) for g in (unary_union([fore,hind]),unary_union(cuts),*feather(ant,seed))]
def trunk(seed=8):
    """the body: a furry chest, then a tail in bands"""
    Q=np.random.RandomState(seed); whole=Polygon([(-32,-133),*curve([(30,-133),(78,-118),(101,-70),(103,-8),(92,56),(58,150),(4,262)]),*curve([(-2,262),(-56,154),(-94,52),(-101,-6),(-100,-68),(-80,-114),(-32,-133)])]).buffer(0); cuts=[]
    for j,(y,k,w,l,t) in enumerate(((-112,5,44,30,8.5),(-86,7,74,33,9.5),(-54,8,86,35,10),(-20,7,84,36,10),(12,6,72,32,8.5))):      # fur, in rows from the neck down
        for i in range(k):
            x=(i-(k-1)/2+(0 if j%2 else .12))/((k-1)/2)*w+Q.uniform(-4,4); a=math.radians(90-x*.42+Q.uniform(-7,7)); L=l*Q.uniform(.8,1.2); y0=y+abs(x)*.16+Q.uniform(-4,4); c,s=math.cos(a)*L,math.sin(a)*L
            cuts.append(gouge([(x,y0),(x+c/2+Q.uniform(-1.5,1.5),y0+s/2),(x+c,y0+s)],t*Q.uniform(.8,1.15),seed+300+j*20+i,(.8,1,.9,.5,.1)))
    for q in (1,-1):                                                                              # nicks along the shoulders, so the edge is furry too
        line=LineString([(30*q,-133),(78*q,-116),(100*q,-72),(103*q,-30)])
        for i,t in enumerate((.18,.36,.53,.7,.86)):
            p=line.interpolate(t+Q.uniform(-.03,.03),normalized=True); d=np.array([-q*.45,1.]); d/=np.hypot(*d); a=np.array([p.x,p.y]); cuts.append(gouge([tuple(a-d*16),tuple(a+d*4),tuple(a+d*Q.uniform(16,24))],Q.uniform(8,10),seed+500+i,(1.3,1.1,.8,.45,.1)))
    for i,(y,t) in enumerate(((62,9),(95,10),(126,10),(156,9),(185,8),(211,6.5))):                # the bands, cut from alternate sides
        w=np.interp(y,(46,150,250),(112,70,26)); cuts.append(gouge([(-w,y-10+Q.uniform(-2,2)),(0,y+4+Q.uniform(-2,2)),(w,y-10+Q.uniform(-3,3))],t*Q.uniform(.9,1.15),seed+400+i,(.35,.9,1,1,.8) if i%2 else (.8,1,1,.9,.35)))
    return whole,knife(whole,1.8,38,1,seed+80).difference(unary_union(cuts))
def strip(x0,x1,w,a,y,k=6,d=15,lean0=6,lean1=36,seed=4):
    """the tape: a second block, printed over the first. Torn off square on the dispenser at the left and yanked off at a slant at the right.
    Gives the whole strip, and the strip with its creases cut out of it"""
    Q=np.random.RandomState(seed); j=lambda r:Q.uniform(-r,r)
    def end(x,s):
        t=np.linspace(0,1,k+1)+np.array([0,*[j(.028) for _ in range(k-1)],0]); out=[]
        for p,q in zip(t,t[1:]): out+=[(x+s*(p-.5)+j(2),w*(p-.5)),(x+d+j(5)+s*((p+q)/2-.5),w*((p+q)/2-.5)+j(2.5))]
        return [(x+d-s/2,-w/2)]+out[2:]+[(x+s/2,w/2)]      # the first tooth is the corner itself
    right,left=end(x1,lean1),[(-p,q) for p,q in end(-x0,lean0)][::-1]; edge=lambda p,q,*b:curve([p,*[(p[0]+(q[0]-p[0])*t,p[1]+v) for t,v in zip((.35,.68),b)],q])[1:-1]
    whole=Polygon(right+edge(right[-1],left[0],1.4,-1)+left+edge(left[-1],right[0],1.2,-1.5)).buffer(0)      # ruled, give or take a hair
    crease=[gouge([(p,r),((p+q)/2,r+j(2.5)),(q,r+j(3))],v,seed+20+i,(.15,.8,1,.8,.2)) for i,(p,q,r,v) in enumerate(((-396,-300,-28,5),(-388,-344,20,4.5),(300,392,-26,5),(352,402,8,4.5)))]
    return [move(turn(g,a),0,y) for g in (whole,whole.difference(unary_union(crease)))]
def build():
    sides=[side(**RIGHT),side(**LEFT,left=True)]; wings,cuts,comb,leaf=(unary_union(g) for g in zip(*sides)); whole,body=trunk()
    # the head is small and round, two dots look at you, and one short cut parts it from the chest
    head=knife(path([(-36,-128),(-41,-156),(-25,-182),(0,-187),(26,-181),(40,-155),(35,-128)],[(35,-128),(0,-120),(-36,-128)]),1.1,20,.7,97)
    eyes=unary_union([knife(affinity.scale(Point(x,y).buffer(1),6.4,7.4),.9,6,.3,7+i) for i,(x,y) in enumerate(((-23,-157),(22,-159)))]); neck=stroke([(-24,-127),(0,-123),(25,-127)],5)
    ink=unary_union([knife(wings,1.6,46,.9,14).difference(unary_union([cuts,whole.buffer(12,quad_segs=32)])),body.difference(neck),head.difference(eyes).difference(neck),comb.difference(head.buffer(4))]).buffer(0)
    ink=unary_union([q for q in ink.geoms if q.area>16]).buffer(-1.6).buffer(1.6); hole=solid(ink).difference(ink); ink=ink.union(hole.difference(hole.buffer(-1.6).buffer(1.65)))      # nothing a press would lose
    strap,tape=strip(-412,418,104,-9,28); cut=die(unary_union([wings,whole,head,leaf]),11,24)            # a thin edge round the moth, none round the tape
    return Sticker('moth','Moth','A lino print of a moth with feathery antennae and two white eyes, held down by a strip of see-through blue tape put on crooked.',
                   cut.union(strap),G(tape,TAPE)+G(ink,MOTH,.08)+G(ink.buffer(.35).intersection(tape),OVER,.05),back=PAPER)
