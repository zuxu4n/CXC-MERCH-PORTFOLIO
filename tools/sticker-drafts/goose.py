"""Goose: a Canada goose with a goat's horns, looking down its bill at you.
   Everything is set out on two angles. The neck stands square on the flat back and leans away from you, 13 degrees off plumb:
   both ends of the stocking and the strap are cut to that. The head hangs at 20: crown, underside of the bill, webs of the feet."""
from kit import *
INK,HORN,DOWN,PAPER=BLACK,CORAL,MID,WHITE            # bird, horns, body, vinyl
LEAN,HANG=math.radians(13),math.radians(20)
NAPE=(204,636)                                       # the corner where the straight neck meets the straight back
CROWN=124                                            # length of the flat top of the skull, where the horns stand
EDGE,PART=18,14                                      # white round the outside, white between the horns
FIT=.77                                              # drawn large, then brought down to size
cos,sin,tan=math.cos,math.sin,math.tan
def on(a,b): return (NAPE[0]+a*cos(LEAN)+b*sin(LEAN),NAPE[1]+a*sin(LEAN)-b*cos(LEAN))      # a along the back, b up the neck
def slab(a0,a1,b0,b1): return Polygon([on(a0,b0),on(a1,b0),on(a1,b1),on(a0,b1)])
def head(x,y,k=1.16,t=math.radians(26)): return (236+k*(cos(t)*x+sin(t)*y),232+k*(cos(t)*y-sin(t)*x))      # drawn level, then tipped down
def horn(root,rise,length,curl,w,p):
    """leaves the skull at `rise` degrees and turns back through `curl` in all; w thick at the root and slow to thin (p).
    The inside of the curve runs clean to the tip, and the outside comes round to meet it"""
    n=500; u=np.linspace(0,1,n); a=np.cumsum(np.interp(u,(0,.25,.5,.75,1),(.3,.9,1.1,1.,1.))); a=(a-a[0])/(a[-1]-a[0])*curl; d=length/(n-1)
    inn=(w/2-10)*(1-u**p)+10; out=inn-20*np.maximum(1-(1-u)*length/80,0)**3
    t=np.radians(rise-a); x=root[0]+np.concatenate([[0],np.cumsum(np.cos(t[:-1])*d)]); y=root[1]-np.concatenate([[0],np.cumsum(np.sin(t[:-1])*d)])
    o,q=(list(zip(x+k*np.sin(t),y+k*np.cos(t))) for k in (-out,inn)); return Polygon(o+q[::-1]).buffer(0)
def edged(g,by): return g.buffer(by,quad_segs=64)               # an even edge that ends round, so the vinyl stays wide at the points
def build():
    brow=head(-52,-40); crown=lambda s,drop=0:(brow[0]+s*CROWN*cos(HANG),brow[1]-s*CROWN*sin(HANG)+drop); poll=crown(1)
    lip=head(-166,24.4); chin=LineString([lip,(lip[0]+300*cos(HANG),lip[1]-300*sin(HANG))]).intersection(LineString([on(-72,0),on(-72,600)])); chin=(chin.x,chin.y)
    end=481; vent=on(end-8,-34)                                                                  # the tail stops plumb under the far horn's point
    # the breast is an ellipse, and the underside a straight line from the tail that just touches it
    cx,cy,rx,ry,q=182,712,138,90,math.radians(5); breast=lambda f:(cx+rx*cos(f)*cos(q)-ry*sin(f)*sin(q),cy+rx*cos(f)*sin(q)+ry*sin(f)*cos(q))
    dx,dy=vent[0]-cx,vent[1]-cy; u,v=(dx*cos(q)+dy*sin(q))/rx,(dy*cos(q)-dx*sin(q))/ry; touch=math.atan2(v,u)+math.acos(1/math.hypot(u,v))
    # the bird in one outline: bill, brow, crown, nape, straight neck, straight back, tail, straight underside, breast, throat, chin
    bird=Polygon(curve([head(-172,8.4),head(-118,-11),head(-76,-23),brow])+curve([poll,head(67,-8),head(60,16),on(0,344)])+[NAPE,on(end+17,0),on(end+13,-14),vent]
        +curve([*(breast(f) for f in np.linspace(touch,math.pi,8)),on(-122,-4),on(-86,58),on(-76,150),on(-72,270)])+[chin,lip]).buffer(0)
    # white strap: a slot laid along the neck, from behind the eye down and out through the throat
    strap=unary_union([Polygon([on(-110,274),on(-28,274),on(-28,386),on(-72,386),chin,(chin[0]-40,chin[1]+40*tan(HANG)+1)]),Point(on(-50,386)).buffer(22,quad_segs=64)])
    black=bird.intersection(slab(-900,900,0,900)).difference(strap); low=bird.intersection(slab(-900,900,-900,0))
    # the wing tip lies over the root of the tail, so the white of the rump only shows underneath
    tail=low.intersection(Polygon([on(end-78,10),on(end+90,10),on(end+90,-300),on(end-190,-300)]))
    body=bird.intersection(Polygon([on(-900,4),on(-4,4),on(-4,0),on(end-72,0),on(end-280,-200),on(-900,-200)]))        # runs a hair under the neck
    x,y=head(-51,-9); eye=slot(x-18,y-5.5,x+18,y+5.5,5.4)                                       # level, however the head hangs: a goat's pupil
    G0,web,toe=900,112,6; legs=unary_union([path((x-web-11.5,G0),(x-web-11.5,G0-toe),(x-11.5,G0-toe-web*tan(HANG)),(x-11.5,760),(x+11.5,760),(x+11.5,G0)) for x in (226,371)]).difference(low.buffer(-4))
    # horns: the near one stands whole, the far one comes out from behind it across an even gap that runs right down to the skull
    def root(s,rise): x,y=crown(s); r=math.radians(rise); return (x-44*cos(r),y+44*sin(r))
    NEAR=(root(.638,92),92,690,222,78,1.35); FAR=(root(.335,100),100,1110,212,84,1.45)
    under=lambda d:Polygon([crown(-1,d),crown(1.3,d),(crown(1.3)[0],900),(crown(-1)[0],900)])
    trim=lambda g:g.difference(under(0)).union(g.intersection(under(0)).difference(under(4)).intersection(black))      # and a hair under the crown
    big=lambda g:max(g.geoms,key=lambda k:k.area) if hasattr(g,'geoms') else g
    near,far=horn(*NEAR),horn(*FAR); halo=edged(near.union(far),EDGE).difference(under(0))
    far=big(trim(far.difference(edged(near,PART))))
    # the near one grows out of the skull: its foot is round and lies over the black
    foot=affinity.rotate(affinity.scale(Point(crown(.638)).buffer(1,quad_segs=64),60,24),-20,origin=crown(.638)); near=big(near.difference(under(0)).union(near.intersection(foot)))
    # the cut: a thin even edge that keeps the drawing's square corners and its points
    sharp=lambda g:g.buffer(EDGE,join_style=2,mitre_limit=5)
    cut=solid(unary_union([sharp(bird),sharp(legs).intersection(box(226-11.5-web-EDGE,0,900,1000)),halo]))
    cut=solid(cut.buffer(11,quad_segs=64).buffer(-11,quad_segs=64))
    fit=lambda g:size(g,FIT)
    return Sticker('goose','Goose','A Canada goose with a pair of enormous coral goat horns, leaning back and looking down its bill.',fit(cut),
        ''.join(G(fit(g),c) for g,c in ((far,HORN),(legs,INK),(body,DOWN),(tail,INK),(black,INK),(near,HORN),(eye,PAPER))),back=PAPER)
