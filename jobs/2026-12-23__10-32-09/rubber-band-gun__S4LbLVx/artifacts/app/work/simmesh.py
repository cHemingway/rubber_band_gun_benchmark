"""Slice the exported STLs at mid height and run the escapement on the real printed outlines."""
import trimesh,sys
from multiprocessing import Pool
from geo import *; from sim import sweep
from shapely.ops import unary_union
D=sys.argv[1] if len(sys.argv)>1 else 'out'
def sec(n,z=4.25):
    m=trimesh.load(f'{D}/{n}.stl'); s=m.section([0,0,1],[0,0,z]); q,M=s.to_2D() if hasattr(s,'to_2D') else s.to_planar()
    g=unary_union([p for p in q.polygons_full]); return af.affine_transform(g,[M[0,0],M[0,1],M[1,0],M[1,1],M[0,3],M[1,3]])
W=sec('Wheel').simplify(.005); T=sec('Trigger').simplify(.005)
C=[(0,0,(0,0),(0,0),0)]+[(g,g,(0,0),(0,0),0) for g in (.2,.15,.1,-.1,-.2,-.25)]+[(g,g,(.2,.15),(-.2,-.2),0) for g in (.1,0,-.15)]+[(.1,.1,(0,0),(0,0),1.2),(-.1,-.1,(0,0),(0,0),1.2),(.1,.1,(0,0),(0,0),-.8)]
def one(c):
    gw,gt,o,to,dt=c
    l,j=sweep(af.translate(W.buffer(gw),*o),af.translate(T.buffer(gt),*to),cycles=14 if c==C[0] else 3,dth=.3,thmax=THMAX+dt)
    adv=[x[0] for x in l]; pull=[round(sum(e[2] for e in x[1] if e[0]=='pull'),1) for x in l]
    good=(j==0 and all(abs(a-PITCH)<.5 for a in adv[1:])); return c,good,min(pull),float(sum(adv))
if __name__=='__main__':
    with Pool(8) as p: R=p.map(one,C)
    for c,g,pl,s in R: print('OK ' if g else 'BAD','grow',c[0],'wheel off',c[2],'trig off',c[3],'dStop',c[4],'| pull-phase adv',pl,'total',round(s,1),'tip after pull y=%.2f (hill %.1f)'%(RT*cos(radians(PSI_TR+pl)),HILL))
