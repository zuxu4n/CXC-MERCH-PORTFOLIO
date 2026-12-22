"""Relief: one diagonal line, repeated. Where the logo is, every line steps sideways."""
from kit import *
from scipy import ndimage as nd
from PIL import Image, ImageDraw
def build():
    WW,HH=880,400; pit=14.5; lw=720; pad=20
    im=Image.new('L',(WW+2*pad,HH+2*pad)); d=ImageDraw.Draw(im); lh=lw*163/559
    for c in logo_contours(lw,(WW-lw)/2+pad,(HH-lh)/2+pad): d.polygon(c,fill=255)
    h=nd.gaussian_filter(np.array(im)/255.,4.6); A=pit; q=math.sqrt(.5); s=''
    for j in range(-int(WW*q/pit)-4,int(HH*q/pit)+int(WW*q/pit)+5):
        # along the line (q,-q), across it (q,q)
        c=j*pit; ts=np.arange(-WW,WW,2.); x=c*q+ts*q; y=c*q-ts*q
        ok=(x>-pad)&(x<WW+pad-1)&(y>-pad)&(y<HH+pad-1)
        if ok.sum()<3: continue
        x,y=x[ok],y[ok]; v=nd.map_coordinates(h,[y+pad,x+pad],order=1)*A
        p=list(LineString(list(zip(x-v*q,y-v*q))).simplify(.12).coords)
        s+='M'+'L'.join(f'{n(a)} {n(b)}' for a,b in p)
    cut=box(38,38,WW-38,HH-38).buffer(24,quad_segs=24)
    art=f'<g clip-path="url(#rel)"><path d="{s}" fill="none" stroke="{WHITE}" stroke-width="6.6" stroke-linejoin="round"/></g>'
    return Sticker('relief','Relief','Diagonal white lines on black. Each one steps sideways inside the CXC logo, so it stands up out of the pattern.',cut,art,BLACK,f'<clipPath id="rel"><path d="{geo(cut)}"/></clipPath>')
