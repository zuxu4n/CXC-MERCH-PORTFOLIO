"""Look at a sticker properly, and check it will print.

   python3 proof.py KEY [OUT]          one sticker: large on the desk, then at real size on three laptop lids, then squinted at
   python3 proof.py --set OUT KEY...   several side by side, all to one scale

   Writes OUT/KEY.png (and KEY.svg) and prints what a printer would complain about."""
import sys, os, re, json, subprocess, importlib, tempfile
sys.dont_write_bytecode=True
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
JS="""const {chromium}=require('playwright');(async()=>{const J=JSON.parse(process.argv[1]);const b=await chromium.launch();
for(const j of J){const p=await b.newPage({viewport:{width:j.w,height:j.h}});await p.goto('file://'+j.html);await p.screenshot({path:j.png,omitBackground:true});await p.close()}await b.close()})()"""
def shoot(jobs):
    """jobs: [(html text, w, h, png path)]"""
    J=[]
    for t,w,h,png in jobs:
        f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write('<!doctype html><meta charset=utf-8><style>*{margin:0;box-sizing:border-box}svg{display:block}</style>'+t); f.close(); J.append(dict(html=f.name,w=int(w),h=int(h),png=png))
    subprocess.run(['node','-e',JS,json.dumps(J)],check=True)
    for j in J: os.unlink(j['html'])
def load(k): return importlib.import_module(k).build()
def at(s,k,style=''): return f'<div style="width:{s.box[2]*k:.1f}px;height:{s.box[3]*k:.1f}px;flex:none;{style}">{s.svg()}</div>'
SH='filter:drop-shadow(0 1px 1px rgba(16,16,16,.26)) drop-shadow(0 8px 14px rgba(16,16,16,.16))'
def page(s):
    k=min(880/s.box[2],880/s.box[3]); a=min(.43,440/s.box[2],290/s.box[3])           # .43 px a unit is about life size on a laptop screen
    lids=''.join(f'<div style="flex:1;background:{c};display:flex;align-items:center;justify-content:center">{at(s,a,SH.replace(".26",".4"))}</div>' for c in ('#C6C8CB','#2A2B2E','#FBFBFB'))
    q=min(90/s.box[2],70/s.box[3])
    return f'<div style="display:flex;width:1500px;height:1000px;background:#E8E8E8"><div style="width:1000px;position:relative;display:flex;align-items:center;justify-content:center">{at(s,k,SH)}<div style="position:absolute;left:14px;bottom:14px">{at(s,q,"filter:blur(1.6px) grayscale(1)")}</div></div><div style="width:500px;display:flex;flex-direction:column">{lids}</div></div>'
def check(s,png):
    v=s.svg(); out=[f'{s.key}: {s.mm[0]:.0f} x {s.mm[1]:.0f} mm, {len(v)//1000 or 1} KB, {len(re.findall("[LlCcQqAaHhVv]",re.sub(chr(34)+"[^"+chr(34)+"]*url[^"+chr(34)+"]*"+chr(34),"","".join(re.findall(" d=\"([^\"]*)\"",v)))))} nodes']
    names={h.upper():k for k,h in PALETTE.items()}; used=set(c.upper() for c in re.findall(r'#[0-9a-fA-F]{6}\b',v)); odd=[c for c in used if c not in names]
    out.append('colours: '+', '.join(sorted(names.get(c,c) for c in used)))
    if odd: out.append('!! off the palette: '+', '.join(odd))
    for w in ('<text','<image','Gradient','<filter','opacity','blend','<pattern'):
        if w in v: out.append(f'!! has {w}')
    ps=list(s.cut.geoms) if hasattr(s.cut,'geoms') else [s.cut]
    if len(ps)>1: out.append(f'cut into {len(ps)} pieces, nearest two {min(a.distance(b) for i,a in enumerate(ps) for b in ps[i+1:])/10:.1f} mm apart')
    lo,hi=0,60
    for _ in range(9):
        m=(lo+hi)/2; ok=all((lambda q:not q.is_empty and q.geom_type=='Polygon')(p.buffer(-m)) for p in ps); lo,hi=(m,hi) if ok else (lo,m)
    out.append(f'narrowest part of the vinyl: about {2*lo/10:.1f} mm')
    # a tail that tapers away never pinches in two, so look for it separately: what a 3 mm disc cannot reach, unless it is only a corner
    thin=s.cut.difference(s.cut.buffer(-15,quad_segs=24).buffer(15.2,quad_segs=24)); thin=[q for q in (thin.geoms if hasattr(thin,'geoms') else [thin]) if not q.is_empty and math.hypot(q.bounds[2]-q.bounds[0],q.bounds[3]-q.bounds[1])>35]
    for q in sorted(thin,key=lambda q:-q.area)[:3]: c=q.centroid; out.append(f'!! the vinyl is under 3 mm wide for about {math.hypot(q.bounds[2]-q.bounds[0],q.bounds[3]-q.bounds[1])/10:.0f} mm near {c.x:.0f},{c.y:.0f}')
    # anything too fine to hold ink: what vanishes when each colour is opened with a 0.3 mm disc
    from PIL import Image; from scipy import ndimage as nd
    im=np.array(Image.open(png).convert('RGBA')).astype(int); px=im.shape[1]/(s.box[2]/10); r=.15*px; yy,xx=np.mgrid[-int(r+1):int(r+1)+1,-int(r+1):int(r+1)+1]; disc=xx*xx+yy*yy<=r*r
    seen=[c for c in used if c in names]
    if im.shape[1]>200 and seen and px>=9:
        D=np.stack([np.abs(im[...,:3]-[int(c[i:i+2],16) for i in (1,3,5)]).sum(-1) for c in seen]); L=np.where(im[...,3]>127,D.argmin(0),-1)
        for i,c in enumerate(seen):
            m=np.pad(L==i,8); a=m.sum()
            if not a: continue
            lost=m&~nd.binary_opening(m,disc); lb,k=nd.label(lost); sz=nd.sum(lost,lb,range(1,k+1)) if k else np.array([]); big=(sz>(.3*px)*(.6*px)).sum()
            if big: y,x=nd.center_of_mass(lost,lb,1+int(np.argmax(sz))); out.append(f'!! {names[c]}: {big} bits thinner than 0.3 mm, the worst near {(x-8)/px*10+s.box[0]:.0f},{(y-8)/px*10+s.box[1]:.0f}')
    return '\n'.join(out)
def one(k,out):
    s=load(k); os.makedirs(out,exist_ok=True); open(f'{out}/{k}.svg','w').write(s.svg()); q=min(20/10,2400/max(s.box[2:])); raw=f'{out}/.{k}-raw.png'
    shoot([(page(s),1500,1000,f'{out}/{k}.png'),(f'<div style="width:{s.box[2]*q}px" shape-rendering="crispEdges">{s.svg().replace("<svg ","<svg shape-rendering=\"crispEdges\" ",1)}</div>',s.box[2]*q,s.box[3]*q,raw)])
    print(check(s,raw)); os.unlink(raw); print('proof:',f'{out}/{k}.png')
def many(keys,out,W=1800):
    T=[load(k) for k in keys]; k=.62; x=y=40; row=0; h=''
    for s in T:
        w,hh=s.box[2]*k,s.box[3]*k
        if x+w>W-30: x=40; y+=row+26; row=0
        h+=f'<div style="position:absolute;left:{x:.0f}px;top:{y:.0f}px">{at(s,k,SH)}</div>'; x+=w+26; row=max(row,hh)
    H=y+row+40; shoot([(f'<div style="position:relative;width:{W}px;height:{H:.0f}px;background:#E8E8E8">{h}</div>',W,H,out)]); print('sheet:',out)
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='--set': many(a[2:],a[1])
    else: one(a[0],a[1] if len(a)>1 else tempfile.gettempdir())
