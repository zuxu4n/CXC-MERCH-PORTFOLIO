"""Drawing kit for the sticker drafts. 10 units = 1 mm, y down. Text is always outlined."""
import math, os, re
import numpy as np, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
from svgpathtools import parse_path
HERE=os.path.dirname(os.path.abspath(__file__))
SMOKE,GREY,MID,DARK,BLACK='#F7F7F7','#E8E8E8','#CECECE','#333130','#101010'
BLUE,DEEP,NAVY='#1B66FF','#0E49C0','#082B71'
CORAL,PINK,WHITE='#FF5A4B','#FF6889','#FFFFFF'
FILES={'g8':'InterTight-800','g9':'InterTight-900','m5':'AtkinsonMono-500','m8':'AtkinsonMono-800'}
_f={}
def font(k):
    if k not in _f:
        p=f'{HERE}/fonts/{FILES[k]}.ttf'; t=TTFont(p)
        _f[k]=(t,t.getGlyphSet(),t.getGlyphOrder(),hb.Font(hb.Face(hb.Blob.from_file_path(p))),t['head'].unitsPerEm)
    return _f[k]
def n(v):
    s=f'{v:.1f}'; s=s[:-2] if s.endswith('.0') else s
    return '0' if s=='-0' else s
def shape(s,k,size,track=0):
    """[(contours, pen x, advance)], contours flattened, y down, baseline 0; and the width"""
    t,gs,order,hf,upm=font(k); b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(hf,b,{'kern':True,'liga':False})
    q=size/upm; x=0; out=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        pen=DecomposingRecordingPen(gs); gs[order[i.codepoint]].draw(pen); cs=[];cur=[]
        for op,a in pen.value:
            if op=='moveTo': cur=[a[0]]
            elif op=='lineTo':
                A,B=cur[-1],a[0]
                cur+= [(A[0]+(B[0]-A[0])*u/4,A[1]+(B[1]-A[1])*u/4) for u in range(1,5)]
            elif op=='qCurveTo':
                P=list(a); on=cur[-1]
                for j in range(len(P)-1):
                    c=P[j]; e=P[j+1] if j==len(P)-2 else ((P[j][0]+P[j+1][0])/2,(P[j][1]+P[j+1][1])/2)
                    for u in (.25,.5,.75,1):
                        cur.append(((1-u)**2*on[0]+2*u*(1-u)*c[0]+u*u*e[0],(1-u)**2*on[1]+2*u*(1-u)*c[1]+u*u*e[1]))
                    on=e
            elif op in('closePath','endPath'):
                if cur: cs.append([(X*q,-Y*q) for X,Y in cur]); cur=[]
        adv=p.x_advance*q; out.append((cs,x+p.x_offset*q,adv)); x+=adv+track
    return out,x-track
def width(s,k,size,track=0): return shape(s,k,size,track)[1]
def simp(c,tol=.04):
    if len(c)<4: return c
    r=list(LineString(c+[c[0]]).simplify(tol).coords)[:-1]
    return r if len(r)>2 else c
def dpoly(cs,tol=.04): return ''.join('M'+'L'.join(f'{x:.2f} {y:.2f}'.replace('.00','') for x,y in simp(c,tol))+'Z' for c in cs)
def contours(s,k,size,x=0,y=0,anchor='l',track=0):
    g,w=shape(s,k,size,track); x-={'l':0,'m':w/2,'r':w}[anchor]
    return [[(X+x+ox,Y+y) for X,Y in c] for cs,ox,_ in g for c in cs]
def P(d,fill,**a):
    ex=''.join(f' {k.replace("_","-")}="{v}"' for k,v in a.items()); return f'<path d="{d}" fill="{fill}"{ex}/>'
def text(s,k,size,x,y,fill,anchor='l',track=0,**a): return P(dpoly(contours(s,k,size,x,y,anchor,track)),fill,**a)
def warp(cs,f): return [[f(x,y) for x,y in c] for c in cs]
def on_path(s,k,size,line,fill,track=0,at=.5,**a):
    """text centred at a fraction of a shapely line, upright to its left-hand normal"""
    g,w=shape(s,k,size,track); L=line.length*at-w/2; out=[]
    for cs,ox,adv in g:
        m=L+ox+adv/2; p=line.interpolate(m); u,v=line.interpolate(m-1.5),line.interpolate(m+1.5); t=math.atan2(v.y-u.y,v.x-u.x); c0,s0=math.cos(t),math.sin(t)
        out+=[[(p.x+(X-adv/2)*c0-Y*s0,p.y+(X-adv/2)*s0+Y*c0) for X,Y in c] for c in cs]
    return P(dpoly(out),fill,**a)
def ring(c): return 'M'+'L'.join(f'{n(x)} {n(y)}' for x,y in list(c.coords)[:-1])+'Z'
def geo(g,tol=.12):
    g=g.simplify(tol) if tol else g
    gs=[g] if isinstance(g,Polygon) else [q for q in getattr(g,'geoms',[]) if isinstance(q,Polygon)]
    return ''.join(ring(q.exterior)+''.join(ring(i) for i in q.interiors) for q in gs if not q.is_empty)
def G(g,fill,tol=.12,**a): return P(geo(g,tol),fill,fill_rule='evenodd',**a)
def L(pts,stroke,w,fill='none',**a):
    ex=''.join(f' {k.replace("_","-")}="{v}"' for k,v in a.items())
    return f'<path d="M'+'L'.join(f'{n(x)} {n(y)}' for x,y in pts)+f'" fill="{fill}" stroke="{stroke}" stroke-width="{w}"{ex}/>'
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
def hobby(pts,cyc=False,tension=1.0):
    """smooth beziers through points (John Hobby's splines, solved as METAFONT does)"""
    z=[complex(*p) for p in pts]; N=len(z)
    if cyc: raise NotImplementedError
    d=[abs(z[i+1]-z[i]) for i in range(N-1)]
    psi=[0]+[np.angle((z[i+1]-z[i])/(z[i]-z[i-1])) for i in range(1,N-1)]+[0]
    A=np.zeros((N,N)); b=np.zeros(N); A[0,0]=A[0,1]=1; A[-1,-1]=A[-1,-2]=1
    b[0]=-psi[1]
    for i in range(1,N-1):
        A[i,i-1]=1/d[i-1]; A[i,i]=2/d[i-1]+2/d[i]; A[i,i+1]=1/d[i]
        b[i]=-2*psi[i]/d[i-1]-(psi[i+1]/d[i] if i+1<N else 0)
    th=np.linalg.solve(A,b); phi=[-psi[i]-th[i] for i in range(N)]
    def rho(a,c):
        sa,sc,ca,cc=math.sin(a),math.sin(c),math.cos(a),math.cos(c)
        return (2+math.sqrt(2)*(sa-sc/16)*(sc-sa/16)*(ca-cc))/(3*(1+.5*(math.sqrt(5)-1)*ca+.5*(3-math.sqrt(5))*cc))
    out=[]
    for i in range(N-1):
        e=(z[i+1]-z[i]); t,p=th[i],phi[i+1]
        out.append((z[i],z[i]+e*np.exp(1j*t)*rho(t,p)/tension,z[i+1]-e*np.exp(-1j*p)*rho(p,t)/tension,z[i+1]))
    return out
def bez(q,m=14): return [((1-t)**3*q[0]+3*t*(1-t)**2*q[1]+3*t*t*(1-t)*q[2]+t**3*q[3]) for t in np.linspace(0,1,m+1)]
def bz(q): return f'M{n(q[0].real)} {n(q[0].imag)}C'+' '.join(f'{n(c.real)} {n(c.imag)}' for c in q[1:])
def curve(pts):
    b=hobby(pts); return f'M{n(b[0][0].real)} {n(b[0][0].imag)}'+''.join('C'+' '.join(f'{n(c.real)} {n(c.imag)}' for c in q[1:]) for q in b)
def line(pts): return LineString([(c.real,c.imag) for q in hobby(pts) for c in bez(q)])
def goat(x,y,w,extra=''):
    """the W27 cartoon goat, w wide, centred on x with its feet on y"""
    k=w/576; return f'<g transform="translate({n(x-288*k)} {n(y-520*k)}) scale({k:.4f})"{extra}>'+open(f'{HERE}/goat.svgfrag').read()+'</g>'
class Sticker:
    def __init__(s,key,name,kind,alt,cut,art,defs='',back=WHITE):
        s.key,s.name,s.kind,s.alt,s.cut,s.art,s.defs,s.back=key,name,kind,alt,cut,art,defs,back
        x0,y0,x1,y1=cut.bounds; m=14; s.box=(x0-m,y0-m,x1-x0+2*m,y1-y0+2*m); s.mm=((x1-x0)/10,(y1-y0)/10)
    def vb(s): return ' '.join(f'{v:.2f}'.rstrip('0').rstrip('.') for v in s.box)
    def symbol(s,i):
        return f'<symbol id="st-{s.key}" viewBox="{s.vb()}" data-w="{s.box[2]/10:.2f}" data-h="{s.box[3]/10:.2f}" data-file="cxc-w27-draft-{i:02d}-{s.key}"><defs>{s.defs}</defs><path class="back" d="{geo(s.cut,.05)}" fill="{s.back}"/><g class="art">{s.art}</g></symbol>'
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{s.vb()}"><defs>{s.defs}</defs><path d="{geo(s.cut,.05)}" fill="{s.back}"/>{s.art}</svg>'
