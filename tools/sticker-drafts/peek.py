"""Peek: a goat looking over the edge.

Only the bone leans. Whatever a goat does with its head its pupils stay level with the ground, so the pupils, the lids
and the cut are all dead level here, and the skull, the horns and the ears are tipped over between them."""
from kit import *
SKIN,HORN,EYE,PUPIL=VIOLET,BLACK,WHITE,BLACK
LEAN=13                                                               # degrees the skull is tipped over
RIM=13                                                                # violet left showing round the horns, so they hold on a black lid
def at(x,y,c=(-20,-64)):                                              # a point on the leaning skull: x across the brow, y up the forehead
    t=math.radians(LEAN); return c[0]+x*math.cos(t)+y*math.sin(t),c[1]+x*math.sin(t)-y*math.cos(t)
def above(g): return g.intersection(box(-2000,-2000,2000,0))          # the edge it is standing behind is y=0
def horn(s):
    """one of the pair, s is -1 or 1. Two edges: the hollow one climbs slowly, the full one comes over the crest fast and meets it at a point"""
    f=lambda *p:[at(s*x,y) for x,y in p]
    return path(f((151,200),(148,330),(167,452),(214,552),(246,596)),f((246,596),(184,590),(101,528),(30,398),(-15,200)))
EAR=curve([(0,46),(100,70),(195,88),(285,70),(360,16)])                         # how wide the ear is on its way out: thin where it joins, then a leaf
def ear(*line): return rnd(taper(curve(line),np.interp(np.linspace(0,360,90),*zip(*EAR)),round_end=False),13)
def eye(x,y,w=110,h=45,belly=.35):
    """hung from a level lid. The belly is under the pupil and the rest runs out behind it, so the shape is already looking"""
    b=w*belly; t=np.linspace(0,math.pi/2,50); q=lambda n:list(zip(np.cos(t)**(2/n),np.sin(t)**(2/n)))
    return Polygon([(x+b-b*c,y+h*s) for c,s in q(2.6)]+[(x+b+(w-b)*c,y+h*s) for c,s in q(1.9)[::-1]]).buffer(0)
def build():
    # the head is one line, from the root of the high horn round to the root of the low one. A goat's skull is narrow: hardly wider
    # than its horns at the top, a socket pushed out at each side, then in again fast towards the muzzle
    head=path([(-4,-348),(-105,-341)],
              [(-129,-286),(-151,-220),(-193,-159),(-207,-115),(-189,-31),(-157,48)],                # temple, eye socket, cheek
              [(54,97),(117,40),(171,-30),(177,-80),(169,-166),(182,-245)],                          # the same on the low side
              (122,-311))
    # two ears, the same one twice: it stands out on the high side and hangs on the low side
    head=inr(unary_union([head,ear((-90,-312),(-215,-344),(-345,-336),(-462,-280)),ear((138,-272),(262,-268),(366,-202),(434,-86))]),14)
    crown=lambda w,d:curve([at(-w,293-d),at(0,293),at(w,293-d)])                                     # where hair stops and horn starts
    head=rnd(head.union(Polygon(crown(126,10)+[(0,0)]).buffer(0)),11)
    pair=[horn(-1),horn(1)]
    horns=unary_union([rnd(h.buffer(-RIM,join_style=2,mitre_limit=20),1.5) for h in pair]).difference(Polygon(crown(190,22)+[at(400,-200),at(-400,-200)]).buffer(0))
    eyes=[(-196,-108),(48,-36)]                                                                      # where each lid starts. The edge cuts the low eye
    cut=above(inr(unary_union([head]+[rnd(h,6) for h in pair]),8))
    return Sticker('peek','Peek','A violet goat with black horns, head tipped to one side, looking past you over a straight edge.',cut,
                   G(horns,HORN)+''.join(G(above(eye(x,y)),EYE)+G(slot(x+11,y+7,x+78,y+27,5),PUPIL) for x,y in eyes),back=SKIN)
