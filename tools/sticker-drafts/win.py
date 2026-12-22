"""You win: the cascade of cards at the end of Solitaire. The face card is the goat."""
from kit import *
CW,CH,LW,R=150,206,4,12             # card, line, corner
VX,GRAV,KEEP,FLOOR,STEPS=11,1.35,.76,330,65
FACE='''
.#.........#.
.##.......##.
.###.....###.
..###...###..
..####.####..
...#######...
##.#######.##
####.###.####
..#########..
....#####....
....#####....
....#.#.#....
.....###.....
.....###.....
......#......
......#......'''.split()
def build():
    card,inner=block(CW,CH,R,R,R,R),block(CW-2*LW,CH-2*LW,R-LW+1,R-LW+1,R-LW+1,R-LW+1,LW,LW)
    x=y=vy=0.; pos=[]
    for _ in range(STEPS):
        pos.append((x,y)); x+=VX; vy+=GRAV; y+=vy
        if y>FLOOR: y,vy=FLOOR,-vy*KEEP
    ink,cover=[],None
    for X,Y in reversed(pos):                                  # from the front card back: only what still shows
        edge=move(card,X,Y).difference(move(inner,X,Y)); ink.append(edge if cover is None else edge.difference(cover)); cover=move(card,X,Y) if cover is None else cover.union(move(card,X,Y))
    paper=cover.difference(unary_union(ink)); paper=paper.buffer(-1.7,join_style='mitre').buffer(1.7,join_style='mitre').intersection(paper); ink=cover.difference(paper)   # slivers too thin to print fill in
    X,Y=pos[-1]; u=9; g=pixels(FACE,u,x=X+(CW-13*u)/2,y=Y+(CH-16*u)/2)
    return Sticker('win','You win','Playing cards bouncing off in a long trail, and the last one is a goat.',die(cover,10,40),G(move(card,X,Y).buffer(-1.5),BLUE)+G(ink,BLACK,.03)+G(g,WHITE,0))
