"""Drawing kit for the sticker drafts. 10 units = 1 mm, y down."""
import math, os, re
import numpy as np
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
from svgpathtools import parse_path
HERE=os.path.dirname(os.path.abspath(__file__))
SMOKE,GREY,MID,DARK,BLACK='#F7F7F7','#E8E8E8','#CECECE','#333130','#101010'
BLUE,DEEP,NAVY='#1B66FF','#0E49C0','#082B71'
CORAL,PINK,WHITE='#FF5A4B','#FF6889','#FFFFFF'
def n(v):
    s=f'{v:.1f}'; s=s[:-2] if s.endswith('.0') else s
    return '0' if s=='-0' else s
def P(d,fill,**a):
    ex=''.join(f' {k.replace("_","-")}="{v}"' for k,v in a.items()); return f'<path d="{d}" fill="{fill}"{ex}/>'
def ring(c): return 'M'+'L'.join(f'{n(x)} {n(y)}' for x,y in list(c.coords)[:-1])+'Z'
def geo(g,tol=.12):
    g=g.simplify(tol) if tol else g
    gs=[g] if isinstance(g,Polygon) else [q for q in getattr(g,'geoms',[]) if isinstance(q,Polygon)]
    return ''.join(ring(q.exterior)+''.join(ring(i) for i in q.interiors) for q in gs if not q.is_empty)
def G(g,fill,tol=.12,**a): return P(geo(g,tol),fill,fill_rule='evenodd',**a)
def solid(g): return unary_union([Polygon(q.exterior) for q in (g.geoms if hasattr(g,'geoms') else [g])])
def die(g,by=18,soft=16):
    """cut line: the art grown by a border, with inside corners eased so a blade can follow them"""
    return solid(solid(g).buffer(by+soft,quad_segs=24).buffer(-soft,quad_segs=24))
LOGO='M10,0H163A10,10 0 0 1 173,10V64A4,4 0 0 1 169,68H44A8,8 0 0 0 36,76V87A8,8 0 0 0 44,95H169A4,4 0 0 1 173,99V153A10,10 0 0 1 163,163H10A10,10 0 0 1 0,153V10A10,10 0 0 1 10,0Z'
LOGX='M10,0H68A4,4 0 0 1 72,4V38A8,8 0 0 0 80,46H94A8,8 0 0 0 102,38V4A4,4 0 0 1 106,0H163A10,10 0 0 1 173,10V64A4,4 0 0 1 169,68H131A8,8 0 0 0 123,76V87A8,8 0 0 0 131,95H169A4,4 0 0 1 173,99V153A10,10 0 0 1 163,163H106A4,4 0 0 1 102,159V125A8,8 0 0 0 94,117H80A8,8 0 0 0 72,125V159A4,4 0 0 1 68,163H10A10,10 0 0 1 0,153V99A4,4 0 0 1 4,95H42A8,8 0 0 0 50,87V76A8,8 0 0 0 42,68H4A4,4 0 0 1 0,64V10A10,10 0 0 1 10,0Z'
def logo(x,y,w,fill,**a):
    """the CXC mark, w wide (its height is w*163/559), top left at x,y"""
    return f'<g transform="translate({n(x)} {n(y)}) scale({w/559:.4f})" fill="{fill}">'+''.join(f'<path transform="translate({i*193} 0)" d="{d}"/>' for i,d in enumerate((LOGO,LOGX,LOGO)))+'</g>'
def logo_contours(w,x=0,y=0):
    out=[]
    for i,d in enumerate((LOGO,LOGX,LOGO)):
        c=[]
        for s in parse_path(d):
            m=10
            c+=[(s.point(u/m).real,s.point(u/m).imag) for u in range(m)]
        out.append([((X+i*193)*w/559+x,Y*w/559+y) for X,Y in c])
    return out
class Sticker:
    def __init__(s,key,name,alt,cut,art,back=WHITE,defs=''):
        s.key,s.name,s.alt,s.cut,s.art,s.back,s.defs=key,name,alt,cut,art,back,defs
        x0,y0,x1,y1=cut.bounds; m=14; s.box=(x0-m,y0-m,x1-x0+2*m,y1-y0+2*m); s.mm=((x1-x0)/10,(y1-y0)/10)
    def vb(s): return ' '.join(f'{v:.2f}'.rstrip('0').rstrip('.') for v in s.box)
    def symbol(s,i):
        return f'<symbol id="st-{s.key}" viewBox="{s.vb()}" data-w="{s.box[2]/10:.2f}" data-h="{s.box[3]/10:.2f}" data-file="cxc-w27-draft-{i:02d}-{s.key}"><defs>{s.defs}</defs><path class="back" d="{geo(s.cut,.05)}" fill="{s.back}"/><g class="art">{s.art}</g></symbol>'
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{s.vb()}"><defs>{s.defs}</defs><path d="{geo(s.cut,.05)}" fill="{s.back}"/>{s.art}</svg>'
