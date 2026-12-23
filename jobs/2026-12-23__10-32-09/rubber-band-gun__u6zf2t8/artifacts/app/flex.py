from design import *
import triangle, scipy.sparse as sp
from shapely.geometry import LineString
from scipy.sparse.linalg import spsolve
pv=[]
seg=[]
for line in [outer]+inner:
    xs=np.array(LineString(line+[line[0]]).simplify(.018).coords)[:-1]
    i=np.arange(len(xs))+len(pv)
    seg.extend(zip(i,np.roll(i,1)))
    pv.extend(xs)
tr=triangle.triangulate(dict(vertices=pv,segments=seg,holes=[Polygon(h).centroid.coords[0] for h in inner]),'pq28a0.56')
p=tr['vertices']; t=tr['triangles']
x,y=p[t].mean(1).T
flex=(x>44)&(x<69)&(y>=-11.1)&(y<-9.25)
E=np.where(flex,2800,1450)
nu=.34
u=np.zeros(p.shape)
D=np.linalg.inv(np.concatenate([np.ones((len(t),3,1)),p[t]],axis=2))
V=.5*T/np.linalg.det(D)
B=D[:,1:,:]
dofs=t[:,:,None]*2+np.arange(2)
indices=np.broadcast_arrays(dofs[:,:,:,None,None],dofs[:,None,None,:,:])
ix=tuple(i.flatten() for i in indices)
free=np.where(np.repeat(p[:,1]>-50,2))[0]
C=np.array([[1,nu,0],[nu,1,0],[0,0,(1-nu)/2]])/(1-nu**2)
def energy(u):
    F=B@(p+u)[t]
    e=(F@F.transpose(0,2,1)-np.eye(2))*.5
    ev=np.stack([e[:,0,0],e[:,1,1],2*e[:,0,1]],axis=1)
    sv=(ev@C)*(V*E)[:,None]
    S=sv[:,[[0,2],[2,1]]]
    A=F[:,0,None,:]*B[:,0,:,None]
    H=F[:,1,None,:]*B[:,1,:,None]
    G=F[:,0,None,:]*B[:,1,:,None]+F[:,1,None,:]*B[:,0,:,None]
    J=np.stack([A,H,G],axis=3).reshape(len(F),6,3)
    fe=(J@sv[:,:,None]).flatten()
    fi=np.bincount(dofs.flatten(),fe)
    K=J@C@J.transpose(0,2,1)*(V*E)[:,None,None]
    K=K.reshape(-1,3,2,3,2)
    Kg=B.transpose(0,2,1)@S@B
    K[:,:,0,:,0]+=Kg
    K[:,:,1,:,1]+=Kg
    return fi,sp.coo_matrix((K.flatten(),ix)).tocsr(),np.abs(np.linalg.eigvalsh(e)).max(axis=1)
def f(X,Y,R,a,c):
    sel=np.linalg.norm(p-[X,Y],axis=-1)<R
    return (np.array([a,c])[None,:]*sel[:,None]/np.sum(sel)).flatten()
def solve(force,start):
    u=start.copy()
    for it in range(18):
        fi,K,e=energy(u)
        res=(force-fi)[free]
        if np.max(np.abs(res))<.0001:break
        u.ravel()[free]+=spsolve(K[free][:,free],res)
    assert it<17
    return u, e
def idx(X,Y):return np.argmin(np.linalg.norm(p-[X,Y],axis=-1))
tip=idx(-g,0);catch=idx(.1,.6);pad=idx(32,-31)
def check(u):
    lift=(u[tip]-u[catch])[1]
    def ln(path):
        mask=np.zeros(len(p),bool)
        mask[np.unique(tr['segments'])]=True
        ids=np.where(path(p[:,0],p[:,1])&mask)[0]
        ids=ids[np.argsort(p[ids,1])]
        return LineString((p+u)[ids])
    mover=ln(lambda x,y:(y>=-9.1)&(y<.01)&(abs(x-y*s+g)<.01))
    fixed=ln(lambda x,y:(y>=-5.5)&(y<3.56)&(abs(x-y*s)<.07))
    gap=mover.distance(fixed)
    d=6.25-(u[idx(3,-12.6)]-u[idx(3,-6.35)])[1]
    return [lift,gap,d,-u[pad,0]]
for L,R in [(0,0),(3,1.5),(4,3)]:
    start=u.copy()
    for r,goal in ([(0,None),(R,1.0),(R,2.5),(R,3.6)] if L else [])+[(0,4.5),(0,6.5)]:
        f0=f(0,1.6,1.55,L,r-.028*L)+f(131,-2.3,1.35,-L,.028*L)+f(-2,-.4,1.3,0,-r)
        finger=f(32,-31,3.2,-1,0)
        G=0 if not goal else goal*.28+r*3.2
        for j in range(6):
            out, strain=solve(f0+finger*G,start)
            h,gap,stop,dx=check(out)
            if goal==None or abs(goal-h)<.025:break
            delta=.27 if not j else (G-last)/(h-hlast)
            last,hlast=G,h
            G+=delta*(goal-h)
            start=out
        print(f'load {L} friction {r} F {G:.2f} lift {h:.2f} gap {gap:.2f} stop {stop:.2f} pull {dx:.2f} maxstrain {strain.max()*100:.2f}% flex {strain[flex].max()*100:.2f}% ',flush=True)
        start=out
