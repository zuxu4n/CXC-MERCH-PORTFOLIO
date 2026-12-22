"""Overfit: a curve that goes through every single point on the chart, so well that it has drawn a goat. The one point it misses is the eye."""
from kit import *
LINE,DOT,AXIS,M,FIT=13,16,12,46,.9
# one line from left to right, in smooth runs that meet in corners: flat, then the goat, then flat again as if nothing had happened
CURVE=[[(-322,206),(-168,206)],
 [(-168,206),(-172,154),(-196,108),(-178,46),(-188,-24),(-166,-80)],[(-166,-80),(-190,-112),(-224,-154)],    # up the hind leg, over the rump, tail
 [(-224,-154),(-172,-120),(-118,-98),(-40,-88),(44,-98),(100,-140),(118,-200)],                              # tail, back and neck in one
 [(118,-200),(82,-204),(38,-178)],[(38,-178),(72,-226),(126,-236)],                                          # ear
 [(126,-236),(116,-292),(70,-334),(-14,-338)],[(-14,-338),(70,-370),(144,-324),(160,-240)],                  # horn
 [(160,-240),(206,-216),(252,-172),(250,-142),(214,-134)],                                                   # forehead, nose, lips
 [(214,-134),(210,-102),(188,-66)],[(188,-66),(184,-100),(170,-126)],                                        # beard
 [(170,-126),(162,-80),(172,-28),(152,34),(144,90),(150,136),(140,206)],[(140,206),(94,206)],                # throat, chest, front leg
 [(94,206),(104,140),(100,86),(72,46),(8,46),(-62,40),(-104,58),(-122,108),(-138,146),(-126,206)],           # up, along the belly and down
 [(-126,206),(334,206)]]
DATA=[(-252,206),(-190,118),(-186,-14),(-224,-154),(-60,-89),(84,-124),(38,-178),(-14,-338),(128,-342),(160,-240),(253,-160),(188,-66),
 (170,-22),(149,136),(101,92),(34,48),(-56,40),(-122,108),(-126,206),(54,206),(256,206)]
MISSED=(182,-186)
def build():
    p=[]
    for r in CURVE: p+=list(curve(r) if len(r)>2 else r)[1 if p else 0:]
    rail=LineString(p); on=[rail.interpolate(rail.project(Point(q))) for q in DATA]                          # every point exactly on the curve
    dots=unary_union([q.buffer(DOT,quad_segs=32) for q in on+[Point(MISSED)]])
    axes=unary_union([box(-354-AXIS,-390,-354,266+AXIS),box(-354-AXIS,266,356,266+AXIS)]); x0,y0,x1,y1=axes.bounds
    g=lambda s,c:G(size(s,FIT),c)
    return Sticker('overfit','Overfit','A chart whose fitted curve runs through every point and draws a goat.',size(block(x1-x0+2*M,y1-y0+2*M,19,19,19,19,x0-M,y0-M),FIT),
        g(axes,BLACK)+g(stroke(p,LINE,'round','round'),CORAL)+g(dots,BLUE))
