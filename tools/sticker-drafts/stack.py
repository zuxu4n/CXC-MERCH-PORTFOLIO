"""Stack: three goats and a kid, each standing on the back of the next. They were drawn to fit: where two of them pass
close by, their edges run parallel, W apart. The same white line parts their legs and goes round the outside; the kid's is finer."""
from kit import *
TOP,SECOND,THIRD,BOTTOM=GREEN,BLACK,PINK,BLUE          # one colour a goat, top to bottom
W=14                                                   # the white line
V=lambda *p:np.array(p,float)
EYES=[(176,158,7,3.4),(462,216,8,3.6),(38,820,8.5,3.8),(512,862,8.5,3.8)]      # top to bottom: centre, half width, half height
to=lambda a,b:(V(*b)-V(*a))/np.hypot(*(V(*b)-V(*a)))   # the direction from a to b
xy=lambda p:f'{p[0]:.2f} {p[1]:.2f}'
def bez(a,b,c,d,m=48): return [tuple((1-t)**3*V(*a)+3*t*(1-t)**2*V(*b)+3*t*t*(1-t)*V(*c)+t**3*V(*d)) for t in np.linspace(0,1,m+1)]
def beside(line,d):
    """the line running parallel to another, d to the left of the way it goes"""
    p=V(*line); g=np.gradient(p,axis=0); g/=np.hypot(*g.T)[:,None]; return [tuple(q) for q in p+np.stack([g[:,1],-g[:,0]],1)*d]
def pen(*parts):
    """a goat in one line. text holds M, L and C with absolute numbers; a list of points is followed as it is"""
    out=[]
    for p in parts:
        if not isinstance(p,str): out+=p; continue
        t=re.findall(r'[MLC]|-?[\d.]+',p); i=0
        while i<len(t):
            if t[i] in 'MLC': c=t[i]; i+=1
            k=6 if c=='C' else 2; v=[float(q) for q in t[i:i+k]]; i+=k
            out+=bez(out[-1],v[:2],v[2:4],v[4:])[1:] if c=='C' else [tuple(v)]
    return rnd(Polygon(out),1.8).simplify(.01)
def part(g,w,*lines):
    """part the legs along these lines"""
    return g.difference(unary_union([LineString(q).buffer(w/2,quad_segs=48) for q in lines]))
# Backs are level at 376, 614 and 892 and the ground is 1240. Hooves run 4 under the back they stand on, so no light gets in.
# Every goat but the kid has its horn round the one above. The two edges they share: the bottom goat's horn and the kid's rump.
HORN=bez((463,804),(502,756),(508,660),(456,580)); RUMP=beside(HORN,W)
HAUNCH=bez((364,282),(382,259),(391,246),(370,235)); NAPE=beside(HAUNCH,-W)[4:22]
past=lambda p,q,d:V(*p)+to(q,p)*d                      # d further on from p, coming from q
def bottom():
    """faces right, chin tucked in, its horn round the rump above"""
    return part(pen('M 152 892 L 418 892 C 442 892 454 852 463 804',HORN[1:],"""C 530 606 560 706 520 806 L 543 922 L 540 938 L 508 943
      C 513 972 500 1000 470 1020 C 480 992 482 968 480 944 L 452 930 C 438 950 431 972 431 1004 C 431 1036 424 1056 412 1078
      L 410 1212 L 420 1240 L 336 1240 L 338 1070 C 306 1096 252 1098 216 1066 C 192 1083 177 1102 178 1128 L 180 1212 L 191 1240 L 105 1240 L 86 1122
      C 122 1066 30 958 116 912 C 108 890 110 864 122 840 C 124 868 130 892 152 892 Z"""),W,[(374,1094),(374,1260)],[(134,1134),(150,1260)])
def third():
    """faces left, reaches down past the rump below; its horn stands up behind the goat above"""
    i,j=20,29; a=past(RUMP[i],RUMP[i+1],60); b=past(RUMP[j],RUMP[j-1],42)
    return part(pen("""M 417 614 L 178 614 C 134 614 112 676 78 772 C 66 700 84 604 142 520 C 58 548 8 660 26 770 L 0 886 L 3 901 L 36 904
      C 32 932 42 958 66 976 C 58 950 58 926 61 902 L 100 824 C 114 796 133 762 158 762 C 181 762 190 784 191 812
      L 192 867 L 183 892 L 183 896 L 257 896 L 257 784 C 278 792 304 792 324 780 C 341 791 352 809 351 832 L 349 867 L 338 892 L 338 896 L 415 896 L 434 814
      C 408 776 """+xy(a)+' '+xy(RUMP[i]),RUMP[i+1:j+1],'C '+xy(b)+' 464 629 442 624 C 446 600 442 572 432 546 C 434 584 433 614 417 614 Z'),
      W,[(225,836),(225,910)],[(389,842),(377,906)])
def second():
    """faces right, head up, looking out; its horn curls over the kid on its back"""
    a=past(NAPE[0],NAPE[1],46); b=past(NAPE[-1],NAPE[-2],22)
    return part(pen('M 166 376 L 330 376 C 356 376 '+xy(a)+' '+xy(NAPE[0]),NAPE[1:],'C '+xy(b)+""" 396 238 409 216 C 402 182 354 156 292 193 C 320 124 424 124 448 204
      L 542 225 L 539 251 L 512 257 C 517 284 508 308 487 325 C 491 305 490 283 485 263 L 462 269 C 484 320 490 390 479 442 C 469 486 446 512 410 520
      L 408 589 L 417 614 L 417 618 L 340 618 L 342 520 C 314 531 274 531 242 516 C 232 526 225 537 226 552 L 228 589 L 239 614 L 239 618 L 164 618 L 150 546
      C 180 504 72 446 140 389 C 128 372 121 346 122 318 C 132 350 144 376 166 376 Z"""),W,[(376,540),(376,630)],[(190,560),(200,630)])
def top():
    """the kid: faces left, its rump in the hollow of the neck behind it"""
    return part(pen("""M 353 230 L 271 230 C 250 230 235 200 229 162 C 236 145 251 133 275 134 C 256 109 221 109 202 136 L 142 169 L 146 187 L 159 191.8
      C 156 206 162 221 176 230 C 172 218 172 206 175 197.6 L 184 201 C 195 228 195 250 200 271 C 203 284 204 292 204 304
      L 206 354 L 196 376 L 196 380 L 243 380 L 242 317 C 254 324 272 324 285 313 C 292 320 295 328 294 338 L 291 356 L 283 376 L 283 380 L 329 380 L 338 338
      C 322 316 348 304 364 282""",HAUNCH[1:],'C 379 226 381 216 379 204 C 375 220 369 230 353 230 Z'),
      10,[(223,322),(220,390)],[(314,334),(307,390)])
def build():
    goats=[top(),second(),third(),bottom()]                                         # each lower goat covers the hooves on its back
    chins=[g.intersection(box(*b)).convex_hull for g,b in zip(goats,((135,180,184,240),(462,240,545,330),(-5,884,64,980),(452,930,545,1025)))]
    whole=unary_union(goats+chins+[box(105,1050,420,1240),box(100,520,190,700)])     # the cut runs straight past the beards and the foot is flat
    cut=die(whole,W,45); goats=[g.difference(slot(x-w,y-h,x+w,y+h,h)) for g,(x,y,w,h) in zip(goats,EYES)]
    return Sticker('stack','Goat stack','Three goats and a kid standing on one another, each a flat silhouette in its own colour: the bottom goat tucks in its chin, the next reaches down and the next looks out ahead, its horn curled over the kid on its back.',
                   cut,''.join(G(g,c) for g,c in zip(goats,(TOP,SECOND,THIRD,BOTTOM))),back=WHITE)
