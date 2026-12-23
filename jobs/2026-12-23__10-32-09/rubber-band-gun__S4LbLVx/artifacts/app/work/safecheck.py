import sys; from simmesh import *
S=sec('Safety'); f=sec('Frame'); g=sec('Grip')
def go(gr,turn):
    s=af.rotate(S.buffer(gr),turn,origin=Q); t0=T.buffer(gr); w=W.buffer(gr)
    th=0
    while th<14 and rot(t0,th).intersection(s.difference(Point(Q).buffer(3.2))).area<.01 and rot(t0,th).intersection(af.scale(Polygon(),1,1) if 0 else g.intersection(box(-3,-80,8,-60))).area<.01: th+=.1
    l,j=sweep(w,t0,cycles=1,dth=.3,thmax=max(th-.1,.3)); return round(th,1),l[0][0],[e for e in l[0][1] if e[0] in('pull','return')]
for gr in (.15,0,-.1,-.2):
    print('grow',gr,'SAFE: trigger stops at %.1f deg, wheel moved %.1f'%go(gr,0)[:2],'| FIRE: stops at %.1f deg, wheel moved %.1f'%go(gr,FIRE_TURN)[:2])
