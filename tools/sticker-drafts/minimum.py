"""02: an isometric block of loss landscape. The goat has found a lake, and it is not the lowest one."""
from kit import *
import contourpy
S=392; C,Sn=math.cos(math.pi/6),.5
DZ=11.5; BASE=104
def iso(x,y,z=0): return ((x-y)*C*S,(x+y)*Sn*S-z)
def field(X,Y):
    g=lambda cx,cy,a,sx,sy=None,r=0:(lambda u,v:a*np.exp(-(u*u/(2*sx*sx)+v*v/(2*(sy or sx)**2))))((X-cx)*np.cos(r)+(Y-cy)*np.sin(r),-(X-cx)*np.sin(r)+(Y-cy)*np.cos(r))
    h=4.2+g(.14,.2,11.5,.15,.17)+g(.44,.1,6.5,.13,.1)+g(.1,.62,5.5,.12,.17)+g(.86,.2,6,.15,.13)+g(.3,.34,3,.2)+g(.16,.95,1.6,.12)+g(.97,.6,1.5,.1)
    h-=g(.63,.63,11.5,.2,.2)
    h+=.55*np.sin(9*X+3*Y)*np.cos(7*Y-2*X)+.35*np.sin(17*X-5*Y+1)*np.sin(13*Y+4*X)
    return np.maximum(h,-1)
def build():
    N=241; a=np.linspace(0,1,N); X,Y=np.meshgrid(a,a); H=field(X,Y)
    pad=np.pad(H,1,constant_values=-50); ax=np.concatenate([[-1e-6],a,[1+1e-6]])
    cg=contourpy.contour_generator(ax,ax,pad,fill_type='OuterOffset')
    sq=box(0,0,1,1)
    def level(l):
        ps,of=cg.filled(l,1e9); out=[]
        for p,o in zip(ps,of):
            r=[p[o[i]:o[i+1]] for i in range(len(o)-1)]; q=Polygon(r[0],r[1:]).buffer(0)
            if q.area>.0009: out.append(q)
        return unary_union(out).intersection(sq).simplify(.0011) if out else Polygon()
    pr=lambda g,z:unary_union([Polygon([iso(x,y,z) for x,y in q.exterior.coords],[[iso(x,y,z) for x,y in i.coords] for i in q.interiors]) for q in (g.geoms if hasattr(g,'geoms') else [g]) if isinstance(q,Polygon) and not q.is_empty])
    A,B,D,E=(0,1),(1,1),(1,0),(0,0)
    quad=lambda p,q,z0,z1:Polygon([iso(*p,z1),iso(*q,z1),iso(*q,z0),iso(*p,z0)])
    art=G(quad(A,B,-BASE,0),BLUE)+G(quad(B,D,-BASE,0),DEEP)
    allg=[quad(A,B,-BASE,0),quad(B,D,-BASE,0),pr(sq,0)]
    # the lettering on the two cut faces: both words share one size
    sz=100*S*.86/width('minimum','g9',100,-3)
    k=(BASE-sz*.73)/2+3
    tr=-3*sz/100; wl=width('local','g9',sz,tr)/S
    for s,p,dy in (('local',(.93-wl,1),.5),('minimum',(1,.93),-.5)):
        o=iso(*p,-BASE+k); art+=P(dpoly(contours(s,'g9',sz,track=tr)),WHITE,transform=f'matrix({C:.4f} {dy} 0 1 {n(o[0])} {n(o[1])})')
    o=iso(.07,1,-BASE+k); lw=S*.31; art+=f'<g transform="matrix({C:.4f} .5 0 1 {n(o[0])} {n(o[1])})">{logo(0,-lw*163/559,lw,WHITE)}</g>'
    # the lake, with rings around the goat
    art+=G(pr(sq,0),BLUE)
    gx,gy=.625,.625; cx,cy=iso(gx,gy)
    lake=pr(sq.difference(level(.5)),0)
    for r,w,o in ((78,2.6,.95),(100,2.2,.7),(124,2,.45)):
        e=affinity.scale(Point(cx,cy+6).buffer(r,quad_segs=40),1,.56); art+=f'<path d="{geo(e)}" fill="none" stroke="#fff" stroke-width="{w}" opacity="{o}"/>'
    tops=['#1C1B1B','#201F1F','#242323','#282726','#2D2B2A','#312F2E','#363433','#3B3938','#413F3D','#474543','#4E4B49','#565351','#5F5C5A','#D9D9D9','#EDEDED','#F7F7F7','#FFFFFF']
    lv=0
    while True:
        g=level(lv+.5)
        if g.is_empty: break
        z0,z1=lv*DZ,(lv+1)*DZ
        # the riser is the whole shape swept up, then its top laid over it
        st=[pr(g,z0+(z1-z0)*t) for t in np.linspace(0,1,5)]
        sw=unary_union(st); allg.append(sw)
        snow=lv>=13
        art+=G(sw,'#A9BEEA' if snow else '#080808',.1)
        for q in (g.geoms if hasattr(g,'geoms') else [g]):
            for ax_,c in ((1,'#3A3837'),(0,'#121111')):
                e=q.intersection(LineString([(0,.9975),(1,.9975)]) if ax_ else LineString([(.9975,0),(.9975,1)]))
                for s in (e.geoms if hasattr(e,'geoms') else [e]):
                    if s.geom_type=='LineString' and s.length>.004:
                        p,r=s.coords[0],s.coords[-1]; p,r=[((round(a) if min(a,1-a)<.004 else a),1) if ax_ else (1,(round(b) if min(b,1-b)<.004 else b)) for a,b in (p,r)]; art+=G(quad(p,r,z0,z1+.3),c)
        art+=f'<path d="{geo(st[-1],.1)}" fill="{tops[min(lv,16)]}" fill-rule="evenodd" stroke="{"#8FB0F5" if snow else "#8B8887" if lv%4==0 else "#5C5A59"}" stroke-width="{1.7 if lv%4==0 else 1.1}" stroke-linejoin="round"/>'
        lv+=1
    hz=lambda x,y:(math.floor(float(field(np.array(x),np.array(y)))-.5)+1)*DZ
    # houses and pines, back to front
    items=[]
    for x,y in [(.27,.5),(.33,.4),(.22,.6),(.4,.33),(.2,.5),(.5,.27),(.6,.25),(.69,.27),(.25,.68)]: items.append((x+y,'h',x,y))
    for x,y in [(.2,.42),(.42,.24),(.12,.8),(.17,.86),(.09,.9),(.24,.82),(.3,.9),(.36,.86),(.75,.12),(.92,.32),(.95,.42),(.88,.42),(.82,.36),(.6,.06),(.06,.72)]: items.append((x+y,'t',x,y))
    for _,kd,x,y in sorted(items):
        px,py=iso(x,y,max(0,hz(x,y)))
        if kd=='h':
            w,d_,h=12,8,11
            a_=(px-w*C,py-w*.5);b_=(px,py);c_=(px+d_*C,py-d_*.5)
            up=lambda p,v:(p[0],p[1]-v)
            art+=P('M'+'L'.join(f'{n(q[0])} {n(q[1])}' for q in (a_,b_,up(b_,h),up(a_,h)))+'Z','#DBDBDB')+P('M'+'L'.join(f'{n(q[0])} {n(q[1])}' for q in (b_,c_,up(c_,h),(px+d_*C/2,py-d_*.25-h-7),up(b_,h)))+'Z','#8C8A89')
            rx,ry=px+d_*C/2,py-d_*.25-h-7
            art+=P('M'+'L'.join(f'{n(q[0])} {n(q[1])}' for q in (up(a_,h),up(b_,h),(rx,ry),(rx-w*C,ry-w*.5)))+'Z',WHITE)
            art+=f'<path d="M{n(px-w*C*.62)} {n(py-w*.31-2.6)}v-5l3.4 1.7v5z" fill="{BLUE}"/>'
        else:
            art+=P(f'M{n(px)} {n(py-30)}l8.5 17h-4.2l6.2 12h-21l6.2 -12h-4.2z','#BDBBBA')+P(f'M{n(px)} {n(py-30)}l8.5 17h-4.2l6.2 12h-10.5z','#7D7B7A')
            allg.append(box(px-9,py-28,px+9,py))
    # the sign nobody read
    sx,sy=iso(.86,.2,hz(.86,.2))
    sign=f'<rect x="{n(sx-4)}" y="{n(sy-64)}" width="8" height="66" rx="2" fill="{WHITE}" stroke="{BLACK}" stroke-width="3"/>'
    pw=206; l,r_=sx-pw*.36,sx+pw*.64; plate=[(l,sy-104),(r_,sy-104),(r_+21,sy-79),(r_,sy-54),(l,sy-54)]; mx=(l+r_)/2+4
    dd='M'+'L'.join(f'{n(a)} {n(b)}' for a,b in plate)+'Z'
    sign+=f'<path d="{dd}" fill="{CORAL}" stroke="{BLACK}" stroke-width="5" stroke-linejoin="round"/>'
    sign+=text('global minimum','g8',25,mx,sy-80,WHITE,'m')+text('4,000 epochs','m8',16.5,mx,sy-62,WHITE,'m')
    allg.append(Polygon(plate).buffer(2.5))
    # the goat, in a swim ring
    gw=136; gyb=cy+44
    ry=.40; R=66
    clip=f'<clipPath id="min-water"><path d="M-900 -900H900V{n(cy-2)}H{n(cx+R)}A{R} {R*ry} 0 0 1 {n(cx-R)} {n(cy-2)}H-900Z"/></clipPath>'
    r_=f'<ellipse cx="{n(cx)}" cy="{n(cy+8)}" rx="{R+4}" ry="{R*ry+8}" fill="{NAVY}" opacity=".55"/>'
    back=f'<path d="M{n(cx-R)} {n(cy-2)}A{R} {R*ry} 0 0 1 {n(cx+R)} {n(cy-2)}" fill="none" stroke="{BLACK}" stroke-width="29"/><path d="M{n(cx-R)} {n(cy-2)}A{R} {R*ry} 0 0 1 {n(cx+R)} {n(cy-2)}" fill="none" stroke="#D8443A" stroke-width="21"/>'
    fr=f'M{n(cx-R)} {n(cy-2)}A{R} {R*ry} 0 0 0 {n(cx+R)} {n(cy-2)}'
    el=lambda t:(cx+R*math.cos(t),cy-2+R*ry*math.sin(t))
    def arc(a,b): p=el(a);q=el(b); return f'M{n(p[0])} {n(p[1])}A{R} {R*ry} 0 0 0 {n(q[0])} {n(q[1])}'
    front=f'<path d="{fr}" fill="none" stroke="{BLACK}" stroke-width="29" stroke-linecap="round"/><path d="{fr}" fill="none" stroke="{CORAL}" stroke-width="21" stroke-linecap="round"/>'
    for a0 in (2.75,1.98,1.2,.42): front+=f'<path d="{arc(a0+.2,a0-.2)}" fill="none" stroke="{WHITE}" stroke-width="21"/>'
    front+=f'<path d="{arc(2.6,1.7)}" transform="translate(0 -7)" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".85"/>'
    art+=sign+r_+back+f'<g clip-path="url(#min-water)">{goat(cx,cy+27,gw)}</g>'+front
    cut=die(unary_union(allg).buffer(.5),17,14)
    return Sticker('minimum','Local Minimum','The landscape','An isometric block of black terraced hills. The goat floats in a red swim ring in a blue lake, past a sign pointing off the edge to the global minimum. The cut faces read "local minimum".',cut,art,clip)
