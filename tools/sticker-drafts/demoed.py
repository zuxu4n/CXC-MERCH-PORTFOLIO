"""i demoed: five letters drawn to the rules of the CXC logo (same block, same slot, same corners), stacked solid."""
from kit import *
W,H,GP=173,163,18
rnd=lambda g,r:g.buffer(-r,quad_segs=16).buffer(r,quad_segs=16)
def cor(w,h,tl,tr,br,bl):
    g=box(0,0,w,h)
    for r,x,y,sx,sy in ((tl,0,0,1,1),(tr,w,0,-1,1),(br,w,h,-1,-1),(bl,0,h,1,-1)):
        g=g.difference(box(*sorted((x,x+sx*r))[:1],min(y,y+sy*r),max(x,x+sx*r),max(y,y+sy*r)).difference(Point(x+sx*r,y+sy*r).buffer(r,quad_segs=24)))
    return g
slot=lambda x0,y0,x1,y1,r=8:box(x0+r,y0+r,x1-r,y1-r).buffer(r)
D=cor(W,H,10,62,62,10).difference(slot(38,68,W-38,95))
O=cor(W,H,62,62,62,62).difference(slot(38,68,W-38,95))
E_=cor(W,H,10,10,10,10).difference(slot(38,42,W+20,64)).difference(slot(38,99,W+20,121))
M=cor(W,H,10,10,10,10).difference(slot(45,42,67,H+20)).difference(slot(106,42,128,H+20))
def build():
    iw=64; T=3*H+2*GP; at=affinity.translate
    g=[cor(iw,iw,10,10,10,10),at(cor(iw,T-iw-GP,10,10,10,10),0,iw+GP)]
    for r,row in enumerate(((D,E_),(M,O),(E_,D))):
        for c,l in enumerate(row): g.append(at(l,iw+GP+c*(W+GP),r*(H+GP)))
    g=unary_union(g); m=34; w=g.bounds[2]
    cut=box(-m+26,-m+26,w+m-26,T+m-26).buffer(26,quad_segs=24)
    return Sticker('demoed','I demoed','White letters on solid blue, stacked in a block: a tall i, then DE, MO, ED, drawn like the CXC logo.',cut,G(g,WHITE,.05),BLUE)
