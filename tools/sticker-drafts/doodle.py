"""Doodle: a goat drawn with a mouse by somebody who cannot draw, was very tired and meant every line of it.
The head went well. The back went very well. Then the page ran out, so the goat goes round the corner."""
from kit import *
LINE,COLOUR,PAGE=BLACK,GREEN,WHITE
PEN,FAT=17,58                                            # the two brushes in this paint program

# ── the hand ──
def hand(runs,pace,seed,miss=1.0):
    """Where the mouse really went. runs: smooth runs of points that meet in corners, which is where the hand means to go.
    pace: how far it travels between two reports to the computer, one number per run or one per point.
    It moves in hops, each aimed a little wrong and put right by the next, so the mistakes are close together where it was
    careful and far apart where it was not, and a fast curve comes out as a few straight pieces."""
    if isinstance(runs[0],tuple): runs=[runs]
    if np.isscalar(pace): pace=[pace]*len(runs)
    R=np.random.RandomState(seed); P=[]; V=[]; S=[]; ends=[]; L=0
    for q,v in zip(runs,pace):
        if len(q)==2:                                    # nobody draws a straight line: the wrist swings it
            a,b=np.array(q,float); d=b-a; m=np.array([d[1],-d[0]]); m=-m if m[1]>0 or (abs(m[1])<abs(m[0])*.5 and m[0]>0) else m; q=[a,(a+b)/2+m*.03,b]
        c=np.array(curve(q)); s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(c,axis=0).T))]); t=np.linspace(0,1,len(c))
        P.append(c); V.append(np.interp(t,np.linspace(0,1,np.size(v)),np.atleast_1d(v))); S.append(s+L); L+=s[-1]; ends.append(L)
    P,V,S=np.concatenate(P),np.concatenate(V),np.concatenate(S); S=S+np.arange(len(S))*1e-7
    at=lambda x:np.array([np.interp(x,S,P[:,0]),np.interp(x,S,P[:,1])])
    look=[0.]                                            # the places where it stops to look
    while look[-1]<L-1e-6:
        x=look[-1]; hop=max(9,np.interp(x,S,V)*R.uniform(3.2,9.5)); c=[e for e in ends if x+1e-6<e<=x+hop*1.35]; look.append(c[0] if c else min(L,x+hop))
    off=[]
    for i,x in enumerate(look):
        t=_unit(at(min(L,x+2))-at(max(0,x-2))); hop=x-look[i-1] if i else 0
        off.append(np.array([-t[1],t[0]])*R.standard_t(4)*min(.85+.018*hop,2.9)*miss+t*R.normal(0,.5))
    out=[]
    for a,b,o0,o1 in zip(look,look[1:],off,off[1:]):
        v=max(1.2,np.interp((a+b)/2,S,V)); m=max(1,int(round((b-a)/v)))
        for u in np.arange(m)/m:
            if m>2: u=u-.55*math.sin(2*math.pi*u)/(2*math.pi)                      # quick in the middle of a hop, slow at both ends
            q=np.round(at(a+(b-a)*u)+o0*(1-u)+o1*u+R.normal(0,.16,2)*(v<9))         # and always on a whole pixel
            if not out or np.hypot(*(q-out[-1]))>.9: out.append(q)
    return out+[np.round(at(L)+off[-1])]
def _unit(v): return v/max(np.hypot(*v),1e-9)
def line(runs,pace,seed,w=PEN,**k):
    """the round brush pulled along where the mouse went. Every kink gets a tiny radius, so the outline exports clean and one width"""
    p=np.array(hand(runs,pace,seed,**k)); out=[p[0]]
    for a,b,c in zip(p,p[1:],p[2:]):
        r=min(3,.45*np.hypot(*(b-a)),.45*np.hypot(*(c-b))); s,e=b+_unit(a-b)*r,b+_unit(c-b)*r
        out+=[(1-u)**2*s+2*u*(1-u)*b+u*u*e for u in np.linspace(0,1,6)]
    return LineString(out+[p[-1]]).buffer(w/2,quad_segs=24)
def zig(*p): return [[a,b] for a,b in zip(p,p[1:])]      # corner to corner

def build():
    # The page is the cut: printed out and cut round with scissors, four snips, none of them square. Its right side is what the goat runs into.
    page=rnd(Polygon([(4,8),(757,-19),(746,592),(-11,610)]),9)
    ink=[]; pen=lambda *a,**k: ink.append(line(*a,**k))
    # 1. The head, slowly, starting at the left temple. They get to the cheek, stop, and change their mind about the cheek.
    #    Going back up they have got the idea, speed up, come out too high, and have to slope down past where they began.
    pen([[(130,160),(98,214),(96,260),(98,300)],[(98,300),(120,348),(123,390),(116,432),(142,472),(188,470),(214,414),(232,312),(256,226),(244,160),(196,136),(102,168)]],
        [[4,5,5,4],[5,5,5,4,4,6,12,16,14,12,12,14]],304)
    # 2. Two eyes, as far apart as there is face, with the pupils goats have. A mouth, for completeness.
    pen([(134,240),(142,239)],3,3821); pen([(219,228),(228,229)],3,4821); pen([(148,436),(180,430)],4,4)
    # 3. The back. This is the best line they have ever drawn. Then there is the side of the page, so they stop, and turn, and carry on.
    pen([[(242,272),(318,215),(440,172),(580,144),(727,125)],[(727,125),(719,172),(712,290),(718,430),(702,536)],[(702,536),(664,548),(628,540)],[(628,540),(632,400),(622,250)]],
        [[10,36,54,60,24],[5,8,14,18,16],14,16],401)
    # 4. The belly, to catch up. Starts late, stops late.
    pen([(272,334),(350,307),(480,281),(656,270)],[[14,40,46,24]],1401)
    # 5. Two good front legs.
    pen(zig((276,336),(258,536),(314,542),(314,321)),[8,5,12],511); pen(zig((352,307),(358,508),(406,512),(402,320)),[12,8,16],1511)
    # 6. And two back legs, wherever there is still room.
    pen(zig((648,349),(530,325),(522,369),(603,382)),[14,8,14],615); pen(zig((629,436),(484,464),(494,510),(652,484)),[16,8,16],1615)
    # 7. Hooves get coloured in with the same pen.
    def hoof(x,y,w,h,a,sd):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); r=lambda u,v:(x+u*c-v*s,y+u*s+v*c)
        pen(zig(r(-w/2,-h/2),r(w/2,-h/2+2),r(-w/2+1,0),r(w/2,1),r(-w/2,h/2),r(w/2,h/2)),9,sd)
    hoof(286,530,44,20,5,41); hoof(382,502,36,20,4,42); hoof(533,347,30,12,101,43); hoof(496,486,32,12,79,44)
    # 8. Tail.
    pen([(700,538),(721,549),(724,569)],[[10,16,20]],12)
    # 9. Horns! They forgot the horns. The first one takes up nearly all the head, so the second one gets what is left.
    pen([[(148,172),(120,106),(156,50),(246,26),(338,44)],[(338,44),(260,64),(206,104),(192,166)]],[[10,14,16,18],[16,18]],817)
    pen([[(219,152),(232,118),(275,99)],[(275,99),(262,122),(254,146)]],[14,14],1817)
    # 10. One ear. The other one would be where the body is.
    pen([[(120,202),(74,200),(24,240)],[(24,240),(66,256),(112,254)]],[12,14],2821)
    # 11. Beard, beard, beard.
    pen([(148,470),(136,552)],26,17); pen([(166,478),(170,574)],30,18); pen([(184,466),(200,538)],30,19)
    # 12. Colour, with the fat brush. Along, back, round the corner with the goat, done. It misses the outline, as you would.
    fat=[line([[(295,294),(430,230),(600,199),(680,190)]],[[30,50,60,40]],903,FAT),line([[(680,233),(560,261),(430,300),(270,343)]],[[30,50,50,40]],1904,FAT),
         line([[(676,205),(676,360),(664,506)]],[[30,44,30]],2707,FAT)]
    fat=unary_union(fat); done=solid(fat); fat=done.difference(rnd(done.difference(fat),1.8))      # the bit they missed, with ends a press can hold
    ink=unary_union(ink).intersection(page); fat=fat.intersection(page)
    bare=page.difference(ink.union(fat)); fat=fat.union(bare.difference(bare.buffer(-1.7).buffer(1.8)).intersection(fat.buffer(4))).difference(ink.buffer(-2))      # no white hairs along the colour
    return Sticker('doodle','Doodle','A badly drawn goat that ran out of page, so its back half turns the corner and goes down the side, legs and all.',page,G(fat,COLOUR)+G(ink,LINE),back=PAGE)
