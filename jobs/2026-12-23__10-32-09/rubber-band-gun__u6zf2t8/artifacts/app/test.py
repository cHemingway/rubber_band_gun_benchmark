from design import *
import triangle,skfem as sk
from skfem.models.elasticity import linear_elasticity,plane_stress
from skfem.helpers import sym_grad
def run():
    pv=[]
    seg=[]
    for line in [outer]+inner:
        from shapely.geometry import LineString
        xy=np.array(LineString(line+[line[0]]).simplify(.009).coords)[:-1]
        i=np.arange(len(xy))+len(pv)
        seg.extend(zip(i,np.roll(i,1)))
        pv.extend(xy)
    tr=triangle.triangulate(dict(vertices=pv,segments=seg,holes=[Polygon(h).centroid.coords[0] for h in inner]),'pq29a0.18')
    mesh=sk.MeshTri(tr['vertices'].T.copy(),tr['triangles'].T.copy())
    p=mesh.p
    x,y=p
    print(len(x))
    b=sk.Basis(mesh,sk.ElementVector(sk.ElementTriP1()))
    def area(x,y):return (x>44)&(x<69)&(y>=-11.1)&(y<-9.25)
    m=mesh.p[:,mesh.t].mean(1)
    flex=area(*m)
    K=sum(linear_elasticity(*plane_stress(E,.34)).assemble(b.with_elements(np.where(domain)[0])) for E,domain in [(2850,flex),(1600,~flex)])*T
    D=b.get_dofs(lambda x:x[1]<-50).all()
    def f(X,Y,R,a,c):
        sel=(((x-X)**2+(y-Y)**2)<R**2)
        return (np.array([a,c])[None,:]*sel[:,None]/np.sum(sel)).flatten()
    grip=f(32,-31,3.2,-1,0)
    def solve(z): return sk.solve(*sk.condense(K,z,D=D)).reshape((-1,2)).T
    ug=solve(grip)
    def A(u,X,Y):return u[:,np.argmin((x-X)**2+(y-Y)**2)]
    def lift(u):return (A(u,-g,0)-A(u,0,2))[1]
    def strain(u):
        ten=sym_grad(b.interpolate(u.T.flatten())).mean(-1)
        eig=np.linalg.eigvalsh(ten.transpose(2,0,1))
        maxstrain=np.max(np.abs(eig),axis=1)*100
        a=np.argmax(maxstrain)
        return np.round([maxstrain[a],*m[:,a],maxstrain[flex].max()],3)
    for L,R in [(0,0),(3,0),(3,1.5),(4,3)]:
        uw=solve(f(0,2,1.6,L,R-.03*L)+f(131,-2.3,1.35,-L,.03*L)+f(-2,-.4,1.3,0,-R))
        for h in [3.6,5.8]:
            G=(h-lift(uw))/lift(ug)
            u=uw+ug*G
            print('L,R,h',L,R,h,'rest lift %.2f F %.2f'%(lift(uw),G),'strain%,xy,flex%',strain(u))
            rot=(A(u,-g,0)-A(u,30,-12))[1]/31
            gap=g+h*s-(A(u,-g,0)-A(u,0,2))[0]-h*rot/2
            print('rot %.3f gap %.2f dxdy trigger'% (rot,gap),np.round(A(u,32,-31),2),'stop',np.round((A(u,3,-12.6)-A(u,3,-6.35))[1],2))
            if h==4: print('positions',np.round(np.array([A(u,*p) for p in [(0,2),(-g,0),(30,-12),(43,-9),(70,-9),(81,-7),(100,-5),(131,-2)]]).T,2))
run()
