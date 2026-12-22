"""Plush: the real goat, photographed, through a coarse one-colour screen."""
from kit import *
from PIL import Image, ImageFilter, ImageOps
import contourpy
from scipy import ndimage as nd
def build():
    im=Image.open(HERE+'/../../assets/goat-cut.png').convert('RGBA'); a=np.array(im).astype(float)
    al=a[...,3]/255; yy,xx=np.mgrid[:im.height,:im.width]
    tag=(yy>268)&(xx<np.interp(yy,[268,300,440,475],[128,121,108,98]))        # the paper tag behind it
    al=np.where(tag,0,al); mask=nd.binary_opening(al>.5,iterations=5)
    lb,k=nd.label(mask); mask=lb==1+np.argmax(nd.sum(mask,lb,range(1,k+1)))
    g=(a[...,:3]@[.299,.587,.114])/255
    # the fleece is nearly white: lift its own light and shade out of it
    f=np.where(mask,g,np.nan); m0=mask.astype(float); bl=lambda v,s:nd.gaussian_filter(np.where(mask,v,0),s)/np.maximum(nd.gaussian_filter(m0,s),1e-3)
    loc=bl(g,1.6)-bl(g,20); t=np.clip(.1-loc*2.6+np.clip(.84-bl(g,9),0,1)*1.15,.02,.62)
    horn=(a[...,0]-a[...,2])/255; t=np.where(nd.gaussian_filter(horn,1.2)>.22,np.clip(1.22-g*1.05,.45,1),t)
    dk=(nd.gaussian_filter(g,.8)<.42)&(yy>170); t=np.where(nd.binary_dilation(dk,iterations=1)&(yy>170)&(yy<225),1.25,t)   # eyes and nose
    SC=1.42; pitch=6.6; ang=math.radians(45); c,s=math.cos(ang),math.sin(ang); ts=nd.gaussian_filter(t,.9); dots=[]
    for i in range(-125,126):
        for j in range(-125,126):
            x=229+(i*c-j*s)*pitch/SC; y=273+(i*s+j*c)*pitch/SC
            if not(0<=x<im.width-1 and 0<=y<im.height-1) or not mask[int(y),int(x)]: continue
            v=ts[int(y),int(x)]; r=pitch*math.sqrt(min(v,1.25)/math.pi)*(1.0+.16*v)
            if r>1.1: dots.append((x*SC,y*SC,r))
    sm=nd.gaussian_filter(np.pad(m0,2),2.2); cs=contourpy.contour_generator(np.arange(-2,im.width+2),np.arange(-2,im.height+2),sm).lines(.5)
    body=max((Polygon(q) for q in cs if len(q)>3),key=lambda p:p.area); body=affinity.scale(body,SC,SC,origin=(0,0))
    d=''.join(f'M{n(x-r)} {n(y)}a{r:.2f} {r:.2f} 0 1 0 {2*r:.2f} 0a{r:.2f} {r:.2f} 0 1 0 {-2*r:.2f} 0z' for x,y,r in dots)
    return Sticker('plush','Plush','A photograph of the plush goat printed as coarse blue halftone dots.',die(body,15,14),P(d,BLUE),WHITE)
