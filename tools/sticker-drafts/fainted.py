"""Fainted: a goat gone stiff, flat on its back. The legs are ruled, the rest has settled."""
from kit import *
HIDE,HORN,HOOF,BEARD,VINYL=MAGENTA,BLACK,BLACK,BLACK,WHITE
FLOOR,BELLY,SOLE=0,-394,-784                              # floor, top of the belly, and the level all four soles stop at
LEGS=(52,106,331,385)                                     # a back pair, a belly, a front pair
CROWN,TILT=(618,-178),40                                  # top of the skull, and how far the nose is lifted
RINGS=(.15,.33,.49,.63)                                   # where the horn is ringed, root to tip: closing up, then a plain point
EDGE,TOE,RING,LIPS,SCALE=13,6,11,9,.93                    # white edge, split in a hoof, ring round the horn, line of the mouth, final size
def head(a,b):
    """a point on the head: a along the forehead to the nose, b across to the jaw"""
    c,s=math.cos(math.radians(TILT)),math.sin(math.radians(TILT)); return CROWN[0]+a*c-b*s,CROWN[1]-a*s-b*c
def leg(x,w0=36,w1=25,hoof=42,hh=36,y0=-280):
    """dead straight, ending in two flat toes"""
    shin=Polygon([(x-w0/2,y0),(x+w0/2,y0),(x+w1/2,SOLE+hh),(x-w1/2,SOLE+hh)])
    toes=Polygon([(x-w1/2,SOLE+hh),(x+w1/2,SOLE+hh),(x+hoof/2,SOLE),(x-hoof/2,SOLE)])
    return shin,toes.difference(box(x-TOE/2,SOLE-9,x+TOE/2,SOLE+hh+9))
def across(line,t,w,reach=70):
    """a straight cut square across a line, t of the way along it"""
    p,a,b=(line.interpolate(q,normalized=True) for q in (t,t-.01,t+.01)); L=math.hypot(b.x-a.x,b.y-a.y); u,v=(b.x-a.x)/L,(b.y-a.y)/L
    return LineString([(p.x-v*reach,p.y+u*reach),(p.x+v*reach,p.y-u*reach)]).buffer(w/2,cap_style=2)
def build():
    x,y=CROWN; above=box(-999,-1999,1999,FLOOR)
    nose,lip,chin,throat=head(240,2),head(252,30),head(230,84),head(28,124)
    # one heavy round, flat where it meets the floor, then a straight throat and a straight-sided head
    body=path((56,0),[(56,0),(-20,-42),(-38,-142),(0,-282),(92,BELLY+30),(208,BELLY),(320,BELLY+20),(390,BELLY+48)],
              throat,chin,lip,nose,CROWN,[CROWN,(x-54,y-12),(x-112,y-42),(x-172,y+2),(x-212,y+90),(x-258,y+150),(x-326,0)])
    body=body.difference(Point(*nose).buffer(40)).union(rnd(body,9).intersection(Point(*nose).buffer(40.5))).intersection(above)
    # the horn stands clear of everything: square out of the forehead, one big bow, down to a blunt point on the floor under the tip of the ear.
    # it is ringed so that it is a horn and not a bill
    end=(x-114,-15)
    horn=path([head(72,4),(x+86,y+2),(x+98,y+62),(x+56,y+134),(x-26,y+173),(x-100,y+187)],(x-112,14),(x-118,0),end,[end,(x-34,y+122),(x+24,y+66),CROWN]).intersection(above).difference(body)
    middle=LineString(curve([head(36,2),(x+59,y+62),(x+12,y+129),(x-116,y+172)])); rings=unary_union([across(middle,t,RING) for t in RINGS])
    # the ear hangs by its own weight, well clear of the horn
    lobe=(x-118,y+96); ear=path([(x-58,y-34),(x-98,y+20),lobe],[lobe,(x-74,y+76),(x-38,y+38),(x-30,y-14)])
    # the beard stands on end off the very tip of the chin: full at the root, drawn to a point, ruled down its right side like the legs
    bx,by=chin; wisp=(bx+6,by-100); beard=path([(bx-32,by+18),(bx-34,by-12),(bx-12,by-52),wisp],(bx+6,by+20))
    tail=path([(-23,-97),(-52,-62),(-84,0)],[(-84,0),(-16,-33),(-1,-79)]).intersection(above)
    shins,toes=zip(*[leg(q) for q in LEGS])
    eye=move(slot(-18,-7,18,7,7),*head(70,32)); mouth=LineString([head(262,50),head(178,50)]).buffer(LIPS/2,cap_style=2)
    hide=unary_union([body,ear,tail,*shins]); hair=beard.difference(hide); hide=hide.difference(eye).difference(mouth)
    # cut: stiff tabs round the legs, a thin even edge round the rest, and nothing at all under the goat: the floor is the cut
    tabs=[box(a-21-EDGE,SOLE-EDGE,b+21+EDGE,-300) for a,b in (LEGS[:2],LEGS[2:])]; trunk=inr(unary_union([unary_union([body,tail,box(-60,-8,100,0)]).buffer(EDGE,quad_segs=48),*tabs]),18)
    rest=unary_union([ear,horn,unary_union([beard,Point(bx+2,by-96).buffer(4)]).convex_hull]).buffer(EDGE,quad_segs=48)
    cut=rnd(solid(inr(trunk.union(rest),13)).intersection(above),5)
    g=lambda a,c:G(size(a,SCALE),c)
    return Sticker('fainted','Fainted','A magenta goat lying flat on its back, four legs straight up in the air, its ringed black horn resting on the floor.',
                   size(cut,SCALE),g(hide,HIDE)+g(horn.difference(rings),HORN)+g(unary_union(toes),HOOF)+g(hair,BEARD),back=VINYL)
