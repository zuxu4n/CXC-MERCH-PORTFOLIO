"""Drawing kit for the sticker drafts. 10 units = 1 mm, y down."""
import math, os, re
import numpy as np
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
from svgpathtools import parse_path
from scipy.ndimage import map_coordinates
HERE=os.path.dirname(os.path.abspath(__file__))
SMOKE,GREY,MID,DARK,BLACK='#F7F7F7','#E8E8E8','#CECECE','#333130','#101010'
BLUE,DEEP,NAVY='#1B66FF','#0E49C0','#082B71'
CORAL,PINK,WHITE='#FF5A4B','#FF6889','#FFFFFF'
SILVER,STONE='#DBDBDB','#757271'
PURPLE,VIOLET,GREEN,MAGENTA='#934EEE','#661AE0','#68B859','#EA42A0'
PALETTE=dict(SMOKE=SMOKE,GREY=GREY,SILVER=SILVER,MID=MID,STONE=STONE,DARK=DARK,BLACK=BLACK,BLUE=BLUE,DEEP=DEEP,NAVY=NAVY,CORAL=CORAL,PINK=PINK,
             WHITE=WHITE,PURPLE=PURPLE,VIOLET=VIOLET,GREEN=GREEN,MAGENTA=MAGENTA)
def n(v):
    s=f'{v:.1f}'; s=s[:-2] if s.endswith('.0') else s
    return '0' if s=='-0' else s
def P(d,fill,**a):
    ex=''.join(f' {k.replace("_","-")}="{v}"' for k,v in a.items()); return f'<path d="{d}" fill="{fill}"{ex}/>'
# ── geometry to path: true curves with few nodes, so the files are clean to open and edit ──
def _n2(v):
    t=f'{v:.2f}'.rstrip('0').rstrip('.'); return '0' if t in('-0','') else t
def _bz(c,t):
    t=np.asarray(t)[:,None]; return (1-t)**3*c[0]+3*t*(1-t)**2*c[1]+3*t*t*(1-t)*c[2]+t**3*c[3]
def _unit(v):
    l=np.hypot(*v); return v/l if l>1e-12 else v
def _fit(p,t0,t1,err,depth=0):
    """Schneider's curve fitting: cubic pieces through the points p, leaving along t0 and arriving along t1"""
    d=np.hypot(*np.diff(p,axis=0).T); L=d.sum()
    if len(p)==2 or L<1e-9: return [np.array([p[0],p[0]+t0*L/3,p[-1]+t1*L/3,p[-1]])]
    u=np.concatenate([[0],np.cumsum(d)])/L; best=None
    for _ in range(12):
        b0,b1,b2,b3=(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3
        A1,A2=b1[:,None]*t0,b2[:,None]*t1
        c00,c01,c11=(A1*A1).sum(),(A1*A2).sum(),(A2*A2).sum()
        r=p-(p[0]*(b0+b1)[:,None]+p[-1]*(b2+b3)[:,None]); x0,x1=(A1*r).sum(),(A2*r).sum()
        det=c00*c11-c01*c01
        a0,a1=((x0*c11-x1*c01)/det,(c00*x1-c01*x0)/det) if abs(det)>1e-12 else (L/3,L/3)
        if a0<L*.02 or a1<L*.02 or a0>L*2 or a1>L*2: a0=a1=L/3
        c=np.array([p[0],p[0]+t0*a0,p[-1]+t1*a1,p[-1]]); q=_bz(c,u); e=np.hypot(*(q-p).T); k=int(e.argmax())
        if best is None or e[k]<best[0]: best=(e[k],c,k)
        if e[k]<err: return [c]
        if e[k]>err*40: break
        d1=3*((1-u)**2)[:,None]*(c[1]-c[0])+6*(u*(1-u))[:,None]*(c[2]-c[1])+3*(u*u)[:,None]*(c[3]-c[2])
        d2=6*(1-u)[:,None]*(c[2]-2*c[1]+c[0])+6*u[:,None]*(c[3]-2*c[2]+c[1])
        num=((q-p)*d1).sum(1); den=(d1*d1).sum(1)+((q-p)*d2).sum(1)
        u=np.clip(np.where(np.abs(den)>1e-9,u-num/np.where(np.abs(den)>1e-9,den,1),u),0,1); u[0],u[-1]=0,1; u=np.maximum.accumulate(u)
    k=min(max(best[2],1),len(p)-2)
    if depth>24: return [best[1]]
    h1,h2=np.hypot(*(p[k]-p[k-1])),np.hypot(*(p[k+1]-p[k])); m=_unit((p[k]-p[k-1])/max(h1,1e-9)*h2+(p[k+1]-p[k])/max(h2,1e-9)*h1)
    return _fit(p[:k+1],t0,-m,err,depth+1)+_fit(p[k:],m,t1,err,depth+1)
def ring(c,err=.03):
    v=np.array(c.simplify(.004 if err else 0).coords)[:-1,:2]; v=v[np.hypot(*(v-np.roll(v,1,0)).T)>1e-6]; N=len(v)
    if N<3: return ''
    if not err: return 'M'+'L'.join(f'{n(x)} {n(y)}' for x,y in v)+'Z'
    e=np.roll(v,-1,0)-v; l=np.hypot(*e.T); a=np.arctan2(e[:,1],e[:,0]); turn=np.abs((a-np.roll(a,1)+np.pi)%(2*np.pi)-np.pi)
    corner=turn>math.radians(17); line=np.zeros(N,bool)
    for i in range(N):                                           # edge i runs from v[i] to v[i+1]
        nb=([l[i-1]] if not corner[i] else [])+([l[(i+1)%N]] if not corner[(i+1)%N] else [])
        line[i]=not nb or l[i]>6*max(nb)
    brk=corner|line|np.roll(line,1)
    if not brk.any(): brk[[v[:,0].argmin(),v[:,0].argmax(),v[:,1].argmin(),v[:,1].argmax()]]=True
    B=np.flatnonzero(brk); out=f'M{_n2(v[B[0]][0])} {_n2(v[B[0]][1])}'
    def tan(i,s):
        """direction out of vertex i, forward (s=1) or back (s=-1)"""
        if not corner[i]:
            if line[i-1]: return s*_unit(e[i-1])
            if line[i]: return s*_unit(e[i])
            return s*_unit(e[i-1]/l[i-1]*l[i]+e[i]/l[i]*l[i-1])
        p0,p1,p2=v[i],v[(i+s)%N],v[(i+2*s)%N]; h1,h2=np.hypot(*(p1-p0)),np.hypot(*(p2-p1)); A,Bb=(p1-p0)/h1,(p2-p1)/h2
        return _unit(A-(Bb-A)*h1/(h1+h2))
    for j,i in enumerate(B):
        k=B[(j+1)%len(B)]; m=(k-i)%N or N
        if m==1: out+=f'L{_n2(v[k][0])} {_n2(v[k][1])}'; continue
        for c in _fit(v[[(i+q)%N for q in range(m+1)]],tan(i,1),tan(k,-1),err): out+='C'+' '.join(f'{_n2(x)} {_n2(y)}' for x,y in c[1:])
    return out+'Z'
def geo(g,tol=.04):
    """path data for a shapely shape. tol is how far the curves may stray (10 = 1 mm); 0 keeps every point, for pixel art"""
    gs=[g] if isinstance(g,Polygon) else [q for q in getattr(g,'geoms',[]) if isinstance(q,Polygon)]
    if not tol: gs=[q.simplify(0) for q in gs]
    return ''.join(ring(q.exterior,tol)+''.join(ring(i,tol) for i in q.interiors) for q in gs if not q.is_empty)
def G(g,fill,tol=.04,**a): return P(geo(g,tol),fill,fill_rule='evenodd',**a)
def solid(g): return unary_union([Polygon(q.exterior) for q in (g.geoms if hasattr(g,'geoms') else [g])])
def die(g,by=18,soft=16):
    """cut line: the art grown by a border, with inside corners eased so a blade can follow them"""
    return solid(solid(g).buffer(by+soft,quad_segs=64).buffer(-soft,quad_segs=64))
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
# ── drawing: everything comes back as a shapely shape, so it can be joined, cut and grown ──
def hobby(pts,closed=False,tension=1.0):
    """smooth cubic pieces through points (John Hobby's splines, as in METAFONT): the most natural curve for hand-placed points"""
    z=[complex(*p) for p in pts]
    if closed:
        k=len(z); m=min(6,k); w=z[-m:]+z+z[:m+1]; q=hobby([(c.real,c.imag) for c in w],False,tension); return q[m:m+k]
    N=len(z)
    if N==2: d=(z[1]-z[0])/3; return [(z[0],z[0]+d,z[1]-d,z[1])]
    d=[abs(z[i+1]-z[i]) for i in range(N-1)]
    psi=[0]+[float(np.angle((z[i+1]-z[i])/(z[i]-z[i-1]))) for i in range(1,N-1)]+[0]
    A=np.zeros((N,N)); b=np.zeros(N); A[0,0]=A[0,1]=1; A[-1,-1]=A[-1,-2]=1; b[0]=-psi[1]
    for i in range(1,N-1):
        A[i,i-1]=1/d[i-1]; A[i,i]=2/d[i-1]+2/d[i]; A[i,i+1]=1/d[i]; b[i]=-2*psi[i]/d[i-1]-psi[i+1]/d[i]
    th=np.linalg.solve(A,b); ph=[-psi[i]-th[i] for i in range(N)]
    def rho(a,c):
        sa,sc,ca,cc=math.sin(a),math.sin(c),math.cos(a),math.cos(c)
        return (2+math.sqrt(2)*(sa-sc/16)*(sc-sa/16)*(ca-cc))/(3*(1+.5*(math.sqrt(5)-1)*ca+.5*(3-math.sqrt(5))*cc))
    out=[]
    for i in range(N-1):
        e=z[i+1]-z[i]; t,p=th[i],ph[i+1]; out.append((z[i],z[i]+e*np.exp(1j*t)*rho(t,p)/tension,z[i+1]-e*np.exp(-1j*p)*rho(p,t)/tension,z[i+1]))
    return out
def curve(pts,closed=False,tension=1.0,m=40):
    """a smooth curve through points, as a list of close points"""
    out=[]
    for q in hobby(pts,closed,tension): out+=[(c.real,c.imag) for c in ((1-t)**3*q[0]+3*t*(1-t)**2*q[1]+3*t*t*(1-t)*q[2]+t**3*q[3] for t in np.linspace(0,1,m,endpoint=False))]
    return out if closed else out+[tuple(map(float,pts[-1]))]
def blob(pts,tension=1.0):
    """a filled shape with a smooth closed outline through points"""
    return Polygon(curve(pts,True,tension)).buffer(0)
def path(*parts):
    """a filled shape from parts joined end to end: a tuple (x,y) is a corner, a list of points is a smooth curve through them"""
    out=[]
    for p in parts: out+=curve(p) if isinstance(p,list) else [p]
    return Polygon(out).buffer(0)
def arc(cx,cy,r,a0,a1,m=0):
    """points on a circle from a0 to a1 degrees (0 is right, 90 is down)"""
    m=m or int(max(8,abs(a1-a0)/3,r*math.radians(abs(a1-a0))/1.2)); return [(cx+r*math.cos(math.radians(t)),cy+r*math.sin(math.radians(t))) for t in np.linspace(a0,a1,m+1)]
def stroke(pts,w,cap='round',join='round'):
    """a line of width w as a filled shape"""
    p=np.array(pts,float); d=np.diff(p,axis=0); t=np.arctan2(d[:,1],d[:,0]); bend=np.abs((np.diff(t)+np.pi)%(2*np.pi)-np.pi)
    if len(p)>8 and cap=='round' and bend.max()<math.radians(17):          # a smooth line: offset it directly, which keeps the outline clean
        g=taper(pts,[w,w],raw=True)
        if g.is_valid: return unary_union([g,Point(p[0]).buffer(w/2,quad_segs=48),Point(p[-1]).buffer(w/2,quad_segs=48)])
    return LineString(pts).buffer(w/2,quad_segs=48,cap_style=cap,join_style=join)
def taper(pts,widths,round_end=True,raw=False):
    """a line whose width runs through the given widths from start to end (a horn, a tail)"""
    p=np.array(pts,float); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))]); u=np.linspace(0,s[-1],max(24,int(s[-1]/1.5)))
    p=np.stack([np.interp(u,s,p[:,0]),np.interp(u,s,p[:,1])],1); d=np.gradient(p,axis=0)
    e=np.pad(d,((4,4),(0,0)),'reflect',reflect_type='odd'); d=sum(e[4+k:len(e)-4+k]*w for k,w in zip(range(-4,5),(1,3,6,9,10,9,6,3,1))); d/=np.hypot(*d.T)[:,None]; nrm=np.stack([-d[:,1],d[:,0]],1)
    s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))]); s/=s[-1]; w=np.interp(s,np.linspace(0,1,len(widths)),widths)[:,None]/2
    g=Polygon(np.concatenate([p+nrm*w,(p-nrm*w)[::-1]]))
    if raw: return g
    g=g.buffer(0)
    return unary_union([g]+([Point(p[-1]).buffer(w[-1,0],quad_segs=24)] if round_end else []))
def rnd(g,r): return g.buffer(-r,quad_segs=48).buffer(r,quad_segs=48)      # round the outside corners
def inr(g,r): return g.buffer(r,quad_segs=48).buffer(-r,quad_segs=48)      # round the inside corners
def block(w,h,tl=10,tr=10,br=10,bl=10,x=0,y=0):
    """the logo's building block: a slab with its own radius on each corner"""
    def c(r,X,Y,a): return arc(X,Y,r,a,a+90) if r else [(X,Y)]
    return Polygon(c(tl,tl,tl,180)+c(tr,w-tr,tr,270)+c(br,w-br,h-br,0)+c(bl,bl,h-bl,90)) if not(x or y) else affinity.translate(block(w,h,tl,tr,br,bl),x,y)
def slot(x0,y0,x1,y1,r=8): return box(x0+r,y0+r,x1-r,y1-r).buffer(r,quad_segs=48)   # the logo's slot
move=lambda g,x=0,y=0:affinity.translate(g,x,y)
flip=lambda g,x=0:affinity.scale(g,-1,1,origin=(x,0))                      # mirror left to right about x
turn=lambda g,a,o=(0,0):affinity.rotate(g,a,origin=o)
size=lambda g,k,o=(0,0):affinity.scale(g,k,k,origin=o)
def pixels(rows,u,on='#',x=0,y=0):
    """pixel art: rows of text, u units to a pixel"""
    return unary_union([box(x+i*u,y+j*u,x+(i+1)*u,y+(j+1)*u) for j,r in enumerate(rows) for i,c in enumerate(r) if c in on])
# ── made by hand: ink that creeps along the paper, blades that wander ──
def grain(seed,size):
    """smooth noise over the plane, roughly -1 to 1, its lumps about `size` across"""
    g=np.random.RandomState(seed).normal(0,1,(61,61))
    return lambda p:map_coordinates(g,(np.asarray(p,float)/size).T%61,order=3,mode='grid-wrap')*.8
def rough(g,by,size,seed=0,step=None):
    """push an outline in and out by about `by`, in waves about `size` long"""
    f=grain(seed,size); step=step or size/3
    def r(c):
        c=np.array(c.coords)[:,:2]; s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(c,axis=0).T))]); u=np.linspace(0,s[-1],max(8,int(s[-1]/step)),endpoint=False)
        p=np.stack([np.interp(u,s,c[:,0]),np.interp(u,s,c[:,1])],1); d=np.roll(p,-1,0)-np.roll(p,1,0); d/=np.maximum(np.hypot(*d.T),1e-9)[:,None]
        return p+np.stack([-d[:,1],d[:,0]],1)*(by*f(p))[:,None]
    return unary_union([Polygon(r(q.exterior),[r(i) for i in q.interiors if Polygon(i).area>4]).buffer(0) for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.area>4])
class Sticker:
    def __init__(s,key,name,alt,cut,art,back=WHITE,defs=''):
        s.key,s.name,s.alt,s.cut,s.art,s.back,s.defs=key,name,alt,cut,art,back,defs
        x0,y0,x1,y1=cut.bounds; m=14; s.box=(x0-m,y0-m,x1-x0+2*m,y1-y0+2*m); s.mm=((x1-x0)/10,(y1-y0)/10)
    def vb(s): return ' '.join(f'{v:.2f}'.rstrip('0').rstrip('.') for v in s.box)
    def symbol(s,i):
        return f'<symbol id="st-{s.key}" viewBox="{s.vb()}" data-w="{s.box[2]/10:.2f}" data-h="{s.box[3]/10:.2f}" data-file="cxc-w27-draft-{i:02d}-{s.key}"><defs>{s.defs}</defs><path class="back" d="{geo(s.cut,.05)}" fill="{s.back}"/><g class="art">{s.art}</g></symbol>'
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{s.vb()}"><defs>{s.defs}</defs><path d="{geo(s.cut,.05)}" fill="{s.back}"/>{s.art}</svg>'
