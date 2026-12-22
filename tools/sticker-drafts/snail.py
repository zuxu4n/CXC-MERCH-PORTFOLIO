"""Snail: its shell is the spinner everybody has waited for, coiled up. Twelve bars to a turn and fading round it as they do on
a screen, but every bar is a little smaller than the one before, so the ring never closes and winds in on itself."""
from kit import *
BODY,VINYL=BLUE,WHITE
TONES,FADE=[BLACK,DARK,STONE,MID,SILVER,GREY],(3,6,9,12,15)      # black at the mouth of the shell; the bars at which it goes a tone paler
CX,CY=266,-322; R,COIL=290,.55                       # the coil: centre, reach at the mouth, and what is left of it after one turn
MOUTH,BAR,ROOM,LEAST=47,.262,.075,8                  # angle of the first bar; width of a bar and gap to the next turn, by reach; thinnest bar
GAP=14                                               # white between the bars and the cut or the body
THIN,FOOT,EYE,SWELL=31,26,23,130                     # the stalks: width, extra width where they stand on the head, eye, swell under the eye
# the animal, clockwise from the tip of the tail: from, handle, handle, to
TAIL=[(30,-31),(86,-32),(140,-40),(196,-60)]       # ends blunt, 3 mm wide, so the vinyl does not lift
BACK=[(400,-101),(522,-118),(588,-170),(600,-290)]   # one line from under the shell, up the neck
REAR=[(600,-290),(605,-345),(583,-385),(574,-442)]   # and on to the first eye, which ends parallel to the top bar
FORE=[(785,-374),(735,-332),(710,-290),(710,-236)]   # from the other eye, which ends parallel to the second black bar, down to the brow
FACE=[(710,-236),(710,-190),(746,-200),(746,-152)]
CHIN=[(746,-152),(746,-112),(707,-103),(656,-76)]
SOLE=[(656,-76),(594,-43),(525,0),(380,0)]           # the front lifts off the ground
FEEL=[(712,-128,20,52,62)]                           # the feeler: x, y, angle leaving, angle arriving, length (3 mm wide, the least vinyl allows)
FORK=(656,-250)
def pen(p0,c0,c1,p1,k=60):
    """one curve as the pen tool draws it"""
    p=np.array([p0,c0,c1,p1],float); t=np.linspace(0,1,k)[:,None]
    return [tuple(q) for q in (1-t)**3*p[0]+3*t*(1-t)**2*p[1]+3*t*t*(1-t)*p[2]+t**3*p[3]]
def beside(p,w):
    """a line shifted sideways by w, one width or one for each point"""
    p=np.array(p,float); d=np.gradient(p,axis=0); d/=np.hypot(*d.T)[:,None]; w=np.broadcast_to(w,len(p))[:,None]
    return p+np.stack([-d[:,1],d[:,0]],1)*w
def ease(g,at,zone,r):
    """round the inside corners near one spot only (in finer steps than inr, for the big radius under the eyes)"""
    return g.union(g.buffer(r,quad_segs=160).buffer(-r,quad_segs=160).intersection(Point(at).buffer(zone)))
def stalk(edge,side):
    """an eye stalk. edge is its outer line, from head to tip: wide where it stands, then thin, then swelling into the eye"""
    s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(np.array(edge),axis=0).T))]); w=THIN+FOOT*np.exp(-s/45)
    tip=beside(edge,side*w/2)[-1]
    g=Polygon(edge+[tuple(q) for q in beside(edge,side*w)[::-1]]).buffer(0).union(Point(tip).buffer(EYE,quad_segs=48))
    return ease(g,tip,70,SWELL)
def feeler(x,y,a0,a1,l):
    u=lambda a:np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]); p=np.array([x,y]); tip=p+l*u((a0+a1)/2)
    return taper(pen(p,p+u(a0)*l*.36,tip-u(a1)*l*.36,tip,30),30.5+8*(1-np.linspace(0,1,30))**1.6)
def snail():
    back,fore=pen(*BACK),pen(*FORE); nape,brow=34,4  # where the stalks leave the head, counted in points along those lines
    g=Polygon(arc(30,-15.5,15.5,90,270)+pen(*TAIL)[1:]+[(300,-120)]+back[:nape+4]+fore[-brow:]+pen(*FACE)+pen(*CHIN)+pen(*SOLE)).buffer(0)
    g=unary_union([g,stalk(back[nape:]+pen(*REAR)[1:],1),stalk(fore[::-1],-1)])
    return unary_union([ease(g,FORK,60,15)]+[feeler(*f) for f in FEEL])
def coil():
    """the bars from the mouth inwards, and the edge of the shell: the same spiral, a hair outside them"""
    at=lambda r,d:(CX+r*math.cos(math.radians(MOUTH+d)),CY+r*math.sin(math.radians(MOUTH+d))); reach=lambda d:R*COIL**(d/360); bars=[]
    for d in range(0,1080,30):
        r=reach(d); w=BAR*r
        if w<LEAST: break
        bars.append(stroke([at(r*(COIL+ROOM)+w/2,d),at(r-w/2,d)],w))
    edge=Polygon([at((reach(-10.5)+GAP)*COIL**(d/360),d) for d in np.linspace(-18.6,372,260)]+[(CX,CY)]).buffer(0)
    return bars,rnd(inr(solid(edge),18),12)
def build():
    bars,shell=coil(); cut=solid(inr(solid(snail()).union(shell),9)); body=cut.difference(shell)
    return Sticker('snail','Snail','A blue snail whose shell is a loading spinner: round-ended bars that wind inwards as they fade from black to pale grey.',cut,
        G(body,BODY)+''.join(G(b,TONES[sum(i>=f for f in FADE)]) for i,b in enumerate(bars)),VINYL)
