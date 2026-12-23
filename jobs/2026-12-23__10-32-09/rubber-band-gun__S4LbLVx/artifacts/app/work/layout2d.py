from geo import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from sim import sweep
T=trigger_core(); W=wheel(); o,rim,gd=grip()
print('rest peg',rest_peg(), 'A_END',A_END,'B_END',B_END)
peg=Point(rest_peg()).buffer(2.5); gr=o.union(gd).union(Polygon(STOPNUB))
print('peg-grip',peg.distance(gr),'peg-leaf',peg.distance(Polygon(LEAF)))
for th in (0,4,THMAX,9.8,11):
    t=rot(T,th); 
    print(th,'grip',round(t.distance(gr),2),'peg',round(t.distance(peg),2),'safetyFIRE',round(t.distance(safety(FIRE_TURN)),2),'SAFE',round(t.distance(safety(0)),2), 'ovl',round(t.intersection(safety(0)).area,2))
for s in (0,35,70): print('safety',s,'guard',safety(s).distance(gr),'wheel',safety(s).distance(W))
print('wheel-grip',W.distance(gr),'wheel-peg',W.distance(peg),'G3-wheel',Point(G3).distance(Point(0,0))-30, 'F1',np.hypot(*F1)-30)
print(sweep(W,T,1)[0][0][0])
fig,ax=plt.subplots(figsize=(20,13))
def pl(g,c,a=.4,l=None):
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon': continue
        x,y=q.exterior.xy; ax.fill(x,y,color=c,alpha=a); ax.plot(x,y,color=c,lw=1)
        for h in q.interiors: ax.plot(*h.xy,color=c,lw=1)
pl(Polygon(PLATE).difference(Polygon(WINDOW)).union(Polygon(BARREL)).union(Polygon(NOSE)),'gray',.3)
pl(W,'tab:orange'); pl(T,'tab:red'); pl(rot(T,THMAX),'k',.05); pl(Polygon(LEAF),'tab:red'); pl(safety(0),'tab:green'); pl(safety(70),'tab:green',.15)
pl(rim.union(gd).union(Polygon(STOPNUB)),'tab:blue'); pl(peg,'k')
for c,r in ((G1,3),(G2,3),(G3,2.5),(F1,3),((0,0),4),(P,3),(Q,3)): pl(Point(c).buffer(r),'k')
for k in range(6):
    a=PSI_TR-k*PITCH; s=pol(RR+1,a); ax.plot([s[0],XN-6],[s[1],YN],'m',lw=.8)
ax.set_aspect('equal'); ax.grid(alpha=.3); plt.savefig('lay.png',dpi=60,bbox_inches='tight')
fr=unary_union([Polygon(PLATE),Polygon(BARREL),Polygon(NOSE)])
best=min((max((b:=af.rotate(fr,a).bounds)[2]-b[0],b[3]-b[1]),a) for a in range(0,180))
print('frame bbox side',best)
