"""Long goat: the pixel goat, and a lot more of it."""
from kit import *
PIX='M62 -52h4v4h-4zM66 -48h4v4h-4zM66 -44h8v4h-8zM62 -40h20v4h-20zM66 -36h24v4h-24zM30 -32h4v4h-4zM66 -32h16v4h-16zM34 -28h44v4h-44zM82 -28h4v4h-4zM34 -24h44v4h-44zM34 -20h44v4h-44zM38 -16h36v4h-36zM38 -12h4v4h-4zM46 -12h4v4h-4zM66 -12h4v4h-4zM74 -12h4v4h-4zM38 -8h4v4h-4zM46 -8h4v4h-4zM66 -8h4v4h-4zM74 -8h4v4h-4zM38 -4h4v4h-4zM46 -4h4v4h-4zM66 -4h4v4h-4zM74 -4h4v4h-4z'
MORE=46; U=30
def build():
    r=[]
    for x,y,w in re.findall(r'M(-?\d+) (-?\d+)h(\d+)',PIX):
        x,y,w=int(x)//4,int(y)//4,int(w)//4
        a,b=x,x+w
        if a>=14: a+=MORE
        if b>14: b+=MORE
        r.append(box(a*U,y*U,b*U,(y+1)*U))
    g=unary_union(r)
    cut=solid(g.buffer(U*.75,join_style=2).buffer(U*1.1,join_style=2).buffer(-U*1.1,join_style=2))
    return Sticker('long','Long goat','The CXC pixel goat in black, its body stretched about five times as long.',cut,G(g,BLACK,0),WHITE)
