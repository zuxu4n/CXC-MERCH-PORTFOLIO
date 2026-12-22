"""Eye test: an optician's chart of the logo's C, turned every way. The last line you can read is the logo."""
from kit import *
C=move(Polygon(logo_contours(559)[0]).buffer(0),-86.5,-81.5)
ROWS=[(200,'2',200),(128,'01',356),(86,'320',430),(62,'0213',430),(40,'310201',430)]     # height, quarter turns, width of the row
W,M,LAST=590,64,31
def build():
    y=0; art=[]
    for i,(h,r,w) in enumerate(ROWS):
        step=(w-h)/max(1,len(r)-1)
        for j,q in enumerate(r): art.append(move(size(turn(C,90*int(q)),h/163),-w/2+h/2+j*step if len(r)>1 else 0,y+h/2))
        nx=ROWS[i+1][0] if i+1<len(ROWS) else LAST; y+=h+max(nx,38)
    k=LAST/163; mark=move(size(unary_union([Polygon(c).buffer(0) for c in logo_contours(559)]),k),-559*k/2,y); y+=LAST
    return Sticker('eyetest','Eye test','An eye chart made of the logo\'s C, turned a different way each time.',block(W,y+2*M,18,18,18,18,-W/2,-M),G(unary_union(art),BLACK,.02)+G(mark,BLACK,.02))
