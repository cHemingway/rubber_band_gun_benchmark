import numpy as np, math
from collections import defaultdict,Counter
def paths(fn):
 lines=open(fn).readlines()
 pt=complex(0,0)
 h=0
 kind=''
 w=.45
 for l in lines:
    if l.startswith(';Z:'):h=float(l[3:])
    if l.startswith(';TYPE:'):kind=l[6:].strip()
    if l.startswith(';WIDTH:'):w=float(l[7:])
    if not l.startswith(('G1 ','G2 ','G3 ')):continue
    params={k[0]:float(k[1:]) for k in l.split(';')[0].split()[1:]}
    old=pt
    pt=complex(params.get('X',pt.real),params.get('Y',pt.imag))
    if h and abs(pt-old)>1e-4 and params.get('E',-1)>0:
        if l[1]=='1':
            yield h,kind,w,old,pt
        else:
            c=old+complex(params['I'],params['J'])
            a=np.angle((pt-c)/(old-c))
            if (l[1]=='2')==(a>0):a-=math.copysign(2*np.pi,a)
            for t in np.linspace(0.,a,max(3,int(abs(a)*12)+1))[1:]:
                end=c+(old-c)*np.exp(1j*t)
                yield h,kind,w,end if False else (prev if 'prev' in locals() else old),end
                prev=end
            del prev
data=list(paths('plate.gcode'))
if __name__=='__main__':
 print('Longest bridges', sorted([(round(abs(a-b),2),a,b) for h,k,w,a,b in data if k=='Bridge infill'],key=lambda x:-x[0])[:3])
 print('spring',sorted([(round(a.imag,3),w) for h,k,w,a,b in data if h==3.2 and min(a.real,b.real)<92<max(a.real,b.real) and a.imag>125]))
 print('sheet',[(min(P),max(P)) for P in [[t(a) for h,k,w,a,b in data for a in [a,b]] for t in [np.real,np.imag]]])
