import geo,sim,sys
from geo import *
from sim import sweep
def build(d1,w,ea,cb_shift,tilt):
    geo.EA=ea
    pb=LEAD0+d1+6*PITCH; k=tan(radians(tilt))
    A=[loc(PA,t,r) for t,r in [(0.25,RT-ea),(1.5,RT-ea),(5.4,31.6),(5.4,34),(0.2,34)]]
    rb=27.6+cb_shift
    B=[loc(pb,t,r) for t,r in [(k*(30-rb),rb),(k*(30-rb)+w,rb),(k*(30-rb)+w+.35,30),(4.6,33.5),(-k*3.5,33.5)]]
    B=[rotpt(p,-THMAX) for p in B]
    return unary_union([Polygon(A),Polygon(B),cap(A_END,P,5.2),cap(rotpt(loc(pb,1.9,34.3),-THMAX),P,5.2),Point(P).buffer(5.6),Polygon(BLADE)])
def ok(T,gw,gt,off=(0,0),toff=(0,0),thmax=THMAX):
    l,j=sweep(af.translate(wheel(0,gw),*off),af.translate(T.buffer(gt),*toff),cycles=2,dth=.3,thmax=thmax)
    if j or abs(l[1][0]-PITCH)>.5: return False,None
    p=sum(e[2] for e in l[1][1] if e[0]=='pull'); return True,round(p,1)
if __name__=='__main__':
  for d1 in (15.2,15.7,16.2):
   for w in (1.4,1.7):
    for ea in (2.2,2.4):
     for cs in (0,.3):
      T=build(d1,w,ea,cs,15)
      res=[ok(T,g,g) for g in (.2,.15,.1,0,-.1,-.2,-.25)]
      o2=[ok(T,g,g,(.2,.1),(-.15,-.15)) for g in (.1,0,-.15)]
      o3=[ok(T,g,g,thmax=th) for g,th in ((.1,THMAX+1.2),(-.1,THMAX-1),(.1,THMAX-.7))]
      print(d1,w,ea,cs,[r[1] for r in res],[r[1] for r in o2],[r[1] for r in o3])
