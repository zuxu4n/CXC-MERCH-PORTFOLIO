"""Snail: its shell is the coloured wheel every Mac user has sat and watched. The whole thing is cut out of paper:
scissors take long, almost straight bites, no two blades are alike, and the gaps between them wander."""
from kit import *
BODY,VINYL=BLACK,WHITE
WHEEL=[GREEN,BLUE,VIOLET,MAGENTA,PINK,CORAL]            # the blades, clockwise
CX,CY,R=268,-318,262                                    # the wheel
TWIST,START,GAP=62,-100,5                               # how far a blade swings on its way out, where the first one leaves, half the gap between two
EDGE=11                                                 # white round the outside
THIN,FOOT,EYE,SWELL=31,26,23,130                        # the stalks: width, extra width where they stand on the head, eye, swell under the eye
# the animal, clockwise from the tip of the tail: from, handle, handle, to
TAIL=[(30,-31),(86,-32),(140,-40),(196,-60)]
BACK=[(400,-101),(522,-118),(588,-170),(600,-290)]      # one line from under the shell, up the neck
REAR=[(600,-290),(605,-345),(583,-385),(574,-442)]      # and on to the first eye
FORE=[(785,-374),(735,-332),(710,-290),(710,-236)]      # from the other eye down to the brow
FACE=[(710,-236),(710,-190),(746,-200),(746,-152)]
CHIN=[(746,-152),(746,-112),(707,-103),(656,-76)]
SOLE=[(656,-76),(594,-43),(525,0),(380,0)]              # the front lifts off the ground
def pen(p0,c0,c1,p1,k=60):
    p=np.array([p0,c0,c1,p1],float); t=np.linspace(0,1,k)[:,None]
    return [tuple(q) for q in (1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3]]
def beside(p,w):
    """a line shifted sideways by w, one width or one for each point"""
    p=np.array(p,float); d=np.gradient(p,axis=0); d/=np.hypot(*d.T)[:,None]; w=np.broadcast_to(w,len(p))[:,None]
    return p+np.stack([-d[:,1],d[:,0]],1)*w
def ease(g,at,zone,r):
    """round the inside corners near one spot only"""
    return g.union(g.buffer(r,quad_segs=160).buffer(-r,quad_segs=160).intersection(Point(at).buffer(zone)))
def stalk(edge,side):
    """an eye stalk. edge is its outer line, from head to tip: wide where it stands, then thin, then swelling into the eye"""
    s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(np.array(edge),axis=0).T))]); w=THIN+FOOT*np.exp(-s/45); tip=beside(edge,side*w/2)[-1]
    return ease(Polygon(edge+[tuple(q) for q in beside(edge,side*w)[::-1]]).buffer(0).union(Point(tip).buffer(EYE,quad_segs=48)),tip,70,SWELL)
def animal():
    back,fore=pen(*BACK),pen(*FORE); nape,brow=34,4     # where the stalks leave the head, counted in points along those lines
    g=Polygon(arc(30,-15.5,15.5,90,270)+pen(*TAIL)[1:]+[(300,-120)]+back[:nape+4]+fore[-brow:]+pen(*FACE)+pen(*CHIN)+pen(*SOLE)).buffer(0)
    return ease(unary_union([g,stalk(back[nape:]+pen(*REAR)[1:],1),stalk(fore[::-1],-1)]),(656,-250),60,15)
def wheel(seed=3,slip=4.5):
    """each blade is drawn to fit, cut a bit off, and laid down by eye"""
    Q=np.random.RandomState(seed); step=360/len(WHEEL); out=[]
    at=lambda r,a:(CX+r*math.cos(math.radians(a)),CY+r*math.sin(math.radians(a))); side=lambda a:[at(R*f,a+TWIST*f**1.05) for f in (0,.3,.62,1)]
    for i,c in enumerate(WHEEL):
        a=START+i*step; A,B=side(a),side(a+step); rim=[at(R*(1+Q.uniform(-.008,.008)),a+TWIST+step*f) for f in (0,.33,.68,1)]
        g=path(A,[A[-1],*rim[1:-1],B[-1]],B[::-1]).buffer(-GAP,join_style=2,mitre_limit=8); g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g
        g=turn(move(g,Q.uniform(-2,2),Q.uniform(-2,2)),Q.uniform(-2.2,2.2),(CX,CY)); out.append((rough(g,2.2,70,seed*31+i,6).simplify(1.6),c))
    return out
def build():
    body=rough(animal().simplify(.3),2,80,8,8).simplify(1.8); body=rnd(inr(body,6),6); shell=Point(CX,CY).buffer(R+13,quad_segs=64)
    cut=solid(inr(solid(body.buffer(EDGE,quad_segs=32).union(shell)),14))
    # two holes punched for eyes, and one flat snip of a mouth: it has been waiting a while
    eyes=[rough(Point(x,y).buffer(9),1.1,14,5+i,4) for i,(x,y) in enumerate(((589,-438),(775,-385)))]
    body=body.difference(unary_union(eyes+[Polygon([(688,-150),(742,-163),(743,-155),(690,-141)])]))
    return Sticker('snail','Snail','A black snail whose shell is a rainbow wait wheel, all cut out of coloured paper.',cut,G(body.difference(shell),BODY)+''.join(G(g,c) for g,c in wheel()),VINYL)
