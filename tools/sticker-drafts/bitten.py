"""Bitten: a plain logo sticker. A goat got to it first."""
from kit import *
def build():
    lw=640; lh=lw*163/559; m=52; W,H=lw+2*m,lh+2*m
    sheet=box(14,14,W-14,H-14).buffer(14)
    # one mouthful out of the corner: uneven teeth along a rough arc, each a scoop
    bites=[(W-196,-16,40),(W-172,34,37),(W-132,74,42),(W-82,96,36),(W-38,126,41),(W+8,150,38)]
    hole=unary_union([Point(x,y).buffer(r,quad_segs=24) for x,y,r in bites]+[Polygon([(x,y) for x,y,_ in bites]+[(W+80,-80),(W-196,-80)])])
    left=sheet.difference(hole); left=max(left.geoms,key=lambda g:g.area) if hasattr(left,'geoms') else left
    left=left.buffer(-2.5).buffer(5).buffer(-2.5)
    mark=unary_union([Polygon(c) for c in logo_contours(lw,m,m)]).intersection(left)
    return Sticker('bitten','Bitten','A plain red sticker with the white CXC logo and a bite taken out of the top right corner, through the last C.',left,G(mark,WHITE,.05),CORAL)
