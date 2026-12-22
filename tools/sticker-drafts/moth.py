"""Moth: the first computer bug, taped down. The moth is drawn dead true, the tape went on in a hurry."""
from kit import *
MOTH,TAPE,OVER,PAPER=BLACK,BLUE,NAVY,WHITE            # OVER is where the tape crosses the moth, like two inks overprinting
both=lambda g:unary_union([g,flip(g)])                # the moth is drawn once, on the right, and mirrored
def feather(pts,k,wide,peak=.44,rib=9,lean=48,t0=.15,t1=.74):
    """an antenna: a leaf along a curve, combed by thin cuts that open outward. Gives the ink, and the whole leaf for the cut line"""
    c=np.array(curve(pts)); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(c,axis=0).T))]); s/=s[-1]
    at=lambda t:np.array([np.interp(t,s,c[:,0]),np.interp(t,s,c[:,1])])
    def way(t): d=at(min(1,t+.04))-at(max(0,t-.04)); return d/np.hypot(*d)
    half=lambda t:wide*(math.sin(math.pi/2*t/peak)**.8 if t<peak else 1-((t-peak)/(1-peak))**1.9)
    side=lambda q:[tuple(at(t)+q*half(t)*np.array([-way(t)[1],way(t)[0]])) for t in np.linspace(0,1,60)]
    leaf=Polygon(side(1)+side(-1)[::-1]).buffer(0); cuts=[]
    for t in np.linspace(t0,t1,k):
        for q in (-lean,lean):
            a=math.atan2(*way(t)[::-1])+math.radians(q); e=np.array([math.cos(a),math.sin(a)]); m=np.array([-e[1],e[0]]); p=at(t)+e*rib/2/math.sin(math.radians(lean)); o=p+e*60
            cuts.append(Polygon([tuple(v) for v in (p-m*1.8,p+m*1.8,o+m*4,o-m*4)]))
    stem=taper([tuple(p) for p in c[:len(c)//4]],[rib*.6,rib*.6],round_end=False)
    return both(leaf.difference(unary_union(cuts)).union(stem)),both(leaf.union(stem))
def strip(x0,x1,w,a,y,k=6,d=14,lean0=6,lean1=36):
    """the tape: a level strip, cut square on the dispenser at the left and yanked off at a slant at the right, then turned"""
    end=lambda x,s:[q for i in range(k) for q in ((x+s*(i/k-.5),w*(i/k-.5)),(x+d+s*((i+.5)/k-.5),w*((i+.5)/k-.5)))]+[(x+s/2,w/2)]
    return move(turn(Polygon(end(x1,lean1)+[(-x,q) for x,q in end(-x0,lean0)][::-1]),a),0,y)
def build():
    # all four wings are one black shape: a dead straight front edge, the drooping tip, the scooped outer edge, then the hindwing tucked in behind
    fore=path([(0,-168),(110,-95.5),(220,-23),(306,33),(350,66),(376,98)],[(376,98),(306,120),(238,166),(196,234)],(92,152),(0,152))
    hind=path((0,152),(92,152),[(196,234),(140,272),(84,284),(20,270),(0,262)])
    # white is cut out of the wings. The marks: a band on the forewing, and the line where one wing lies over the other
    band=rnd(path((214,-4),(294,48),[(294,48),(228,102),(172,182)],[(172,182),(136,148)],[(136,148),(188,80),(214,-4)]),3)
    slit=path([(196,234),(150,188),(92,152)],(212,290),(290,310))
    # and a smooth almond for the body to lie in
    bed=path((0,-240),(86,-240),[(86,-118),(113,-48),(102,46),(66,150),(0,274)])
    # the body: one smooth spindle, its flanks parallel to the bed. The fur is in one place only, a white ruff round the neck: short tufts laid over
    # each other, all leaning to the middle, each a long bulging side and a short undercut. Then three clean bands towards the tail
    ruff=both(path((0,-260),(130,-260),(130,-95),[(103,-89),(100,-72),(85,-63)],[(85,-63),(85,-75),(82,-87)],[(82,-87),(80,-66),(62,-55)],[(62,-55),(63,-70),(60,-84)],[(60,-84),(56,-67),(41,-59)],
                   [(41,-59),(43,-70),(38,-82)],[(38,-82),(33,-60),(17,-46)],[(17,-46),(19,-63),(15,-79)],[(15,-79),(10,-61),(0,-49)],(0,-260)))
    stripe=lambda y,t,r=340:path(arc(0,y-r,r,60,120),arc(0,y-r,r-t,120,60))
    body=both(bed).buffer(-13,join_style=2).difference(unary_union([ruff,stripe(130,12),stripe(171,10),stripe(206,8)]))
    head=rnd(path([(-33,-126),(-36,-156),(-21,-181),(0,-184),(21,-181),(36,-156),(33,-126)],[(33,-126),(0,-118),(-33,-126)]),7)
    comb,leaf=feather([(11,-172),(62,-230),(140,-276)],7,28)
    wings=both(fore.union(hind)); ink=unary_union([rnd(wings.difference(both(unary_union([band,slit,bed]))),3),body,head,comb]); tape=strip(-412,418,104,-9,28)
    moth=die(unary_union([wings,body,head,leaf]),11,24)                      # a thin even edge round the moth, none round the tape
    return Sticker('moth','Moth','A black moth with a white furry collar, seen from above with its wings spread, held down by a strip of see-through blue tape put on slightly crooked.',
                   moth.union(tape),G(tape,TAPE)+G(ink,MOTH)+G(ink.intersection(tape),OVER),back=PAPER)
