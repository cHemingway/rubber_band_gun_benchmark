"""2D profiles (gun coords: +x muzzle, +y up, wheel axle at origin). psi = angle from 12 o'clock, clockwise (forward) positive."""
import numpy as np
from math import *
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity as af
N=14; PITCH=360/N; RT=30.0; RR=24.5; TIP=2.0
D1=15.4                      # wheel advance on pull
PSI_TR=29.0                  # rest angle of the front band seat
LEAD0=PSI_TR+degrees(TIP/RT)
def pol(r,psi): a=radians(psi); return np.array([r*sin(a),r*cos(a)])
def loc(psi,t,r):            # point at tangential offset t (cw +) and height r on the ray psi
    a=radians(psi); return tuple(np.array([sin(a),cos(a)])*r+np.array([cos(a),-sin(a)])*t)
TOOTH=[(0,RT),(0.3,26.8),(2.3,24.2),(2.3,22),(-0.6,22),(-0.6,24.3),(-1.95,29.0),(-TIP,29.95)]
def wheel(adv=0,grow=0):
    g=[Point(0,0).buffer(RR,128)]
    for k in range(N): g.append(Polygon([loc(LEAD0+k*PITCH+adv,t,r) for t,r in TOOTH]))
    w=unary_union(g); return w.buffer(grow) if grow else w
PA=LEAD0+4*PITCH; PB=LEAD0+D1+6*PITCH
P=(7.0,-38.0)
EA=2.4; CB=0.8; THMAX=8.7
P=(6.2,-38.0)
def rot(g,a,o=P): return af.rotate(g,-a,origin=o)     # clockwise by a degrees
def cap(a,b,w): return LineString([a,b]).buffer(w/2,16)
KT=tan(radians(19)); RB=27.9; WB=1.4
A_POLY=[loc(PA,t,r) for t,r in [(0.25,RT-EA),(1.5,RT-EA),(5.4,31.6),(5.4,34),(0.2,34)]]
B_PULL=[loc(PB,t,r) for t,r in [(KT*(30-RB),RB),(KT*(30-RB)+WB,RB),(KT*(30-RB)+WB+.35,30),(4.6,33.5),(-KT*3.5,33.5)]]
def rotpt(p,a):
    q=af.rotate(Point(p),-a,origin=P); return (q.x,q.y)
B_POLY=[rotpt(p,-THMAX) for p in B_PULL]
A_END=loc(PA,2.75,34.2); B_END=rotpt(loc(PB,1.9,34.3),-THMAX)
BLADE=[(2.6,-40),(10.8,-40),(11.2,-47),(9.3,-55),(9.6,-63),(12.6,-71),(8.6,-72.5),(5.2,-64),(4.6,-55)]
def strip(a,b,w):   # rectangle a->b of width w
    a,b=np.array(a),np.array(b); d=(b-a)/np.hypot(*(b-a)); n=np.array([-d[1],d[0]])*w/2
    return [tuple(a+n),tuple(b+n),tuple(b-n),tuple(a-n)]
ARMS=[strip(P,A_END,5.2),strip(P,B_END,5.2)]
LEAF_A=(2.6,-40.2); LEAF_B=(-19.8,-65.5)            # free shape; the grip front pushes the tip in
def _leaf(root=3.4,w=0.9,taper=11.0):
    a,b=np.array(LEAF_A),np.array(LEAF_B); L=np.hypot(*(b-a)); u=(b-a)/L; n=np.array([-u[1],u[0]])
    return [tuple(q) for q in (a+n*root/2,a+u*taper+n*w/2,b+n*w/2,b-n*w/2,a+u*taper-n*w/2,a-n*root/2)]
LEAF=_leaf()
def trigger_core():
    return unary_union([Polygon(A_POLY),Polygon(B_POLY),cap(A_END,P,5.2),cap(B_END,P,5.2),Point(P).buffer(5.6),Polygon(BLADE)])
HILL=21.6
Q=(25.0,-39.0)                                     # safety pivot
G1=(-28.5,-30.0); G2=(-21.5,-47.3); G3=(44.0,-14.0); F1=(38.0,4.0)
PLATE=[(9.5,HILL),(19.5,HILL),(33,13),(46,12.9),(46,-19),(38.5,-19),(33,-34),(30,-45),(20,-47),(6,-50),(-8,-52.5),(-28,-52.5),(-33.5,-38),(-33.5,-26),(-23,-19),(-8.5,2),(-6.5,8)]
WINDOW=[(-7,-13),(18.5,-13),(23,-19),(11,-30.0),(0,-31),(-14,-24)]
XN=183.0
YN=14.0                                            # band seat height in the nose notch
BTOP=[(31,13),(XN-38,12.4),(XN-9,18.0)]            # top flange: flat, then a ramp that lifts the band's tail over the nose
BBOT=[(33,-5),(46,-4.5),(XN-9,3.5)]
BARREL=BTOP+BBOT[::-1]
NOSE=[(XN-11,17.6),(XN-9,18.0),(XN-1.2,18.0),(XN,17.0),(XN-.4,16.6),(XN-6,16.0),(XN-6,12.0),(XN,11.0),(XN,6.5),(XN-4,3.2),(XN-11,3.4)]
GRIP=[(-20.5,-29.5),(-24.5,-25),(-33,-25),(-41,-37),(-48.5,-38.5),(-46,-50),(-50.5,-74),(-59,-112),(-55,-117),(-32,-117),(-27.5,-111),(-17.5,-68),(-16,-54),(-16,-43),(-20.5,-40)]
GUARD=[(-19,-70),(-10,-76.5),(28,-76.5),(42.5,-55),(44,-14)]   # centre line
STOPNUB=[(-1.4,-76.5),(-1.4,-71.0),(1.6,-71.0),(4.5,-76.5)]
SAFE_DIR=126.5; HANDLE_SAFE=268.0; FIRE_TURN=70.0; LOBE=8.7; HANDLE=15.0
def safety(turn=0):
    d=lambda a,r:(Q[0]+r*cos(radians(a)),Q[1]+r*sin(radians(a)))
    g=unary_union([Point(Q).buffer(4.8),Polygon(strip(Q,d(SAFE_DIR,LOBE),4.5)),Polygon(strip(Q,d(HANDLE_SAFE,HANDLE),4.0))]).difference(Point(Q).buffer(2.95))
    g=g.difference(Polygon(strip(Q,d(20,7),1.0)))
    return af.rotate(g,turn,origin=Q)
def rest_peg():
    a,b=np.array(P),np.array(B_END); d=(b-a)/np.hypot(*(b-a)); n=np.array([-d[1],d[0]]); n=n if n[1]<0 else -n
    return tuple(a+d*15.5+n*(2.6+2.5))
def grip():
    from shapely.geometry import LineString
    o=Polygon(GRIP); rim=o.difference(o.buffer(-1.65,join_style=2))
    tong=o.intersection(box(-60,-53,0,0))
    return o,rim,LineString(GUARD).buffer(1.2,cap_style=2,join_style=1)
