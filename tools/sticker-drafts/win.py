"""You win: the cascade of cards at the end of Solitaire. The face card is the goat, and the trail is made of the same card over and over:
where it falls fast enough to leave a wider strip behind, you can see the blue."""
from kit import *
CW,CH,LW,R,MARGIN=150,206,4,12,16             # card, line, corner, white edge round the picture
VX,GRAV,KEEP,FLOOR,STEPS=11,1.35,.76,330,65
STEP=8.4                                      # the least one copy may sit above or below the last. Closer than this they share a line, as they did on a screen
FACE,U='''
.##.........##.
##...........##
##...........##
###.........###
.###.......###.
.####.....####.
..####...####..
...###...###...
....#######....
###.#######.###
####.#####.####
.###.#####.###.
....#######....
....#######....
.....#####.....
.....#.#.#.....
.....#####.....
.....#...#.....
......###......
......###......
......###......
.......#.......'''.split(),6.4
def build():
    card,inner=block(CW,CH,R,R,R,R),block(CW-2*LW,CH-2*LW,R-LW+1,R-LW+1,R-LW+1,R-LW+1,LW,LW); back=block(CW-2*MARGIN,CH-2*MARGIN,5,5,5,5,MARGIN,MARGIN)
    x=y=vy=0.; pos=[]
    for _ in range(STEPS):
        pos.append((x,y if not pos or abs(y-pos[-1][1])>=STEP else pos[-1][1])); x+=VX; vy+=GRAV; y+=vy
        if y>FLOOR: y,vy=FLOOR,-vy*KEEP
    ink,blue,cover=[],[],Polygon()
    for X,Y in reversed(pos):                                  # from the front card back: only what still shows
        ink.append(move(card,X,Y).difference(move(inner,X,Y)).difference(cover)); blue.append(move(back,X,Y).difference(cover)); cover=cover.union(move(card,X,Y))
    paper=cover.difference(unary_union(ink)); paper=paper.buffer(-1.7,join_style='mitre').buffer(1.7,join_style='mitre').intersection(paper); ink=cover.difference(paper)   # slivers too thin to print fill in
    blue=unary_union(blue).buffer(-1.6).buffer(1.6); blue=unary_union([q for q in blue.geoms if q.area>170])                                                              # and so do crumbs of blue
    X,Y=pos[-1]; g=pixels(FACE,U,x=X+(CW-15*U)/2,y=Y+(CH-22*U)/2)
    return Sticker('win','You win','Playing cards bouncing off in a long trail, and the last one is a goat.',die(cover,10,40),G(blue,BLUE,.03)+G(ink,BLACK,.03)+G(g,WHITE,0))
