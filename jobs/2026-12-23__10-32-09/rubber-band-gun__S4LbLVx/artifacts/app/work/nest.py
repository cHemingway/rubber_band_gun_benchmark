"""Raster/FFT packing of the parts' true footprints on the MINI bed: every free position of every rotation is seen."""
import trimesh,json,numpy as np,sys,time
from multiprocessing import Pool
from scipy.signal import fftconvolve
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from shapely import affinity as af, contains_xy
D='out'; BED=180; M=3; GAP=2.6; S=180
def foot(n):
    m=trimesh.load(f'{D}/{n}.stl'); zs=np.linspace(m.bounds[0][2]+.1,m.bounds[1][2]-.1,9); g=[]
    for z in zs:
        s=m.section([0,0,1],[0,0,z])
        if s is None: continue
        q,T=s.to_2D(); g+= [af.affine_transform(p,[T[0,0],T[0,1],T[1,0],T[1,1],T[0,3],T[1,3]]) for p in q.polygons_full]
    return unary_union(g).simplify(.05)
def raster(g):
    b=g.bounds; w,h=int(np.ceil(b[2]-b[0]))+1,int(np.ceil(b[3]-b[1]))+1
    X,Y=np.meshgrid(np.arange(w)+b[0],np.arange(h)+b[1]); return contains_xy(g,X,Y).astype(np.float32),b
def pack(seed):
    rng=np.random.default_rng(seed); t0=time.time(); occ=np.ones((S,S),np.float32); occ[M:S-M,M:S-M]=0; pl={}
    order=['Frame','Grip','Cover','Wheel','Trigger','Safety']
    if seed%2: order[2],order[3]=order[3],order[2]
    for n in order:
        cand=[]
        rots=rng.uniform(26,33,6) if n=='Frame' else rng.uniform(0,360,24 if n in('Grip','Cover','Trigger') else 6)
        for a in rots:
            g=af.rotate(FT[n],a,origin=(0,0)); R,b=raster(g.buffer(GAP+.6)); 
            if R.shape[0]>S or R.shape[1]>S: continue
            # frame margin already inside M: buffer may overlap the margin band by GAP
            c=fftconvolve(occ if n!='Frame' else occ,raster(g.buffer(.6))[0][::-1,::-1],mode='valid') if n=='Frame' else None
            if n=='Frame': b=g.buffer(.6).bounds
            else:
                c=fftconvolve(occ,R[::-1,::-1],mode='valid')
            free=np.argwhere(c<.5)
            if len(free):
                pick=free[rng.integers(len(free))] if rng.random()<.3 else free[np.argmin(free@rng.normal(size=2))]
                cand.append((a,pick[1]-b[0],pick[0]-b[1]))
        if not cand: break
        a,x,y=cand[rng.integers(len(cand))]; q=af.translate(af.rotate(FT[n],a,origin=(0,0)),x,y)
        X,Y=np.meshgrid(np.arange(S),np.arange(S)); occ=np.maximum(occ,contains_xy(q,X,Y).astype(np.float32)); pl[n]=(float(a),float(x),float(y))
    return len(pl),pl
FT={n:foot(n) for n in ('Frame','Grip','Wheel','Cover','Trigger','Safety')}
def report(pl):
    P={k:af.translate(af.rotate(FT[k],a,origin=(0,0)),x,y) for k,(a,x,y) in pl.items()}; K=list(P)
    print('parts',len(K),'min gap',round(min(P[i].distance(P[j]) for i in K for j in K if i<j),2),'bounds',[round(v,1) for v in unary_union(list(P.values())).bounds])
if __name__=='__main__' and 'check' in sys.argv: report(json.load(open('nest.json'))); sys.exit()
if __name__=='__main__':
    best=(0,None); t=time.time()
    with Pool(8) as p:
        for r in p.imap_unordered(pack,range(100000)):
            if r[0]>best[0]: best=r; print(best[0],list(best[1]),round(time.time()-t))
            if best[0]==6 or time.time()-t>50: p.terminate(); break
    json.dump(best[1],open('nest.json','w'),indent=1)
    P={k:af.translate(af.rotate(FT[k],a,origin=(0,0)),x,y) for k,(a,x,y) in best[1].items()}; K=list(P)
    print('min gap',min(P[i].distance(P[j]) for i in K for j in K if i<j),'bounds',unary_union(list(P.values())).bounds)
