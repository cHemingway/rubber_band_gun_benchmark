from geo import *
EPS=0.002
def sweep(W0,T0,cycles=3,dth=0.15,thmax=THMAX,P=P,verbose=0):
    """Quasi-static: the wheel is always driven clockwise by the bands; the trigger is moved 0->max->0."""
    hit=lambda om,T: rot(W0,om,(0,0)).intersection(T).area>EPS
    om=0.0; log=[]; jam=0
    def advance(T,om,limit=70):
        s=0
        while s<limit and not hit(om+.1,T): om+=.1; s+=.1
        return om,s
    for c in range(cycles):
        ths=np.concatenate([np.arange(0,thmax,dth),[thmax],np.arange(thmax,0,-dth),[0]])
        o0=om; up=None; ev=[]
        for i,th in enumerate(ths):
            T=rot(T0,th,P)
            if hit(om,T):                      # the trigger pushes the wheel: try small recoil / advance
                ok=False
                for d in np.arange(.05,4,.05):
                    if not hit(om-d,T): om-=d; ok=True; ev.append(('recoil',round(th,1),round(d,2))); break
                    if not hit(om+d,T): om+=d; ok=True; break
                if not ok: jam+=1; ev.append(('JAM',round(th,2)));break
            om2,s=advance(T,om)
            if s>1: ev.append((('pull' if i<len(ths)//2+1 else 'return'),round(th,1),round(s,1)))
            om=om2
        log.append((round(om-o0,1),ev))
    return log,jam
if __name__=='__main__':
    T=trigger_core()
    for gw,gt in [(0,0),(.1,.1),(-.1,-.1),(.15,.1),(-.2,-.15)]:
        print(gw,gt); l,j=sweep(wheel(0,gw),T.buffer(gt)); print(' jam',j); [print('  ',x) for x in l]
    print('rest clearances', wheel().distance(Polygon(B_POLY)), wheel().intersection(cap(A_END,P,5.2)).area)
