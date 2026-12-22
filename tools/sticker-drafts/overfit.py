"""Overfit: a curve that goes through every single point on the chart, so well that it has drawn a goat. The one point it misses is the eye."""
from kit import *
LINE,DOT,AXIS,M,FIT=13,16,12,46,.9
# one line from left to right. It comes in along the ground, rises into a goat, and leaves as if nothing had happened.
# It only turns back sharply where there is a point to turn on; everywhere else it flows, and at the ear it crosses itself
CURVE=[[(-322,206),(-254,206),(-196,196),(-170,156),(-190,108),(-177,44),(-187,-20),(-174,-72),(-190,-114),(-226,-156)],          # up the hind leg to the tail
 [(-226,-156),(-160,-112),(-60,-89),(30,-96),(92,-126),(126,-184),(110,-224),(70,-222),(34,-186),(20,-146)],                     # back, neck, over the ear
 [(20,-146),(62,-158),(106,-192),(130,-234),(122,-286),(76,-329),(-14,-338)],[(-14,-338),(66,-370),(140,-326),(160,-240)],     # under it and up into the horn, and down again
 [(160,-240),(204,-222),(244,-190),(254,-160),(238,-138),(214,-132),(208,-112),(216,-84),(208,-54)],                             # forehead, nose, lips, beard
 [(208,-54),(192,-92),(166,-106),(148,-78),(156,-22),(150,40),(150,110),(148,172),(136,200),(118,206),(103,198),(100,170),(103,96),   # throat, chest, front leg
  (80,54),(30,47),(-56,40),(-104,58),(-122,108),(-140,156),(-126,196),(-92,206),(-70,206),(-40,206),(54,206),(256,206),(334,206)]]      # belly, and down again
DATA=[(-254,206),(-190,108),(-187,-20),(-226,-156),(-60,-89),(92,-126),(20,-146),(-14,-338),(128,-342),(160,-240),(254,-160),(208,-54),
 (156,-22),(150,110),(103,96),(30,47),(-56,40),(-122,108),(54,206),(256,206)]
MISSED=(186,-186)
def build():
    p=[]
    for r in CURVE: p+=curve(r)[1 if p else 0:]
    rail=LineString(p); on=[rail.interpolate(rail.project(Point(q))) for q in DATA]                          # every point exactly on the curve
    dots=unary_union([q.buffer(DOT,quad_segs=32) for q in on+[Point(MISSED)]])
    axes=unary_union([box(-354-AXIS,-390,-354,266+AXIS),box(-354-AXIS,266,356,266+AXIS)]); x0,y0,x1,y1=axes.bounds
    g=lambda s,c:G(size(s,FIT),c)
    return Sticker('overfit','Overfit','A chart whose fitted curve runs through every point and draws a goat.',size(block(x1-x0+2*M,y1-y0+2*M,19,19,19,19,x0-M,y0-M),FIT),
        g(axes,BLACK)+g(rail.buffer(LINE/2,quad_segs=32),CORAL)+g(dots,BLUE))
