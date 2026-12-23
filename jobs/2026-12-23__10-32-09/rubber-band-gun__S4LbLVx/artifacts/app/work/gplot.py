import re,json,math
from geo import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
N_=json.load(open('nest.json')); Z=2.45
def tr(part,p):
    a,x,y=N_[part]; a=radians(a); return (p[0]*cos(a)-p[1]*sin(a)+x,p[0]*sin(a)+p[1]*cos(a)+y)
S=[];x=y=z=0;zs=set();t=''
for l in open('/tmp/f.gcode'):
    if l.startswith(';TYPE'): t=l[6:].strip()
    if l.startswith('G1'):
        d={a:float(b) for a,b in re.findall(r'([XYZE])(-?[\d.]+)',l.split(';')[0])}; nx,ny=d.get('X',x),d.get('Y',y); z=d.get('Z',z)
        if d.get('E',0)>0 and (nx,ny)!=(x,y) and abs(z-Z)<.01: S.append((x,y,nx,ny,t))
        x,y=nx,ny
fig,ax=plt.subplots(1,3,figsize=(21,7))
for a,(n,part,p) in zip(ax,[('pallet A','Trigger',loc(PA,.9,28.2)),('pallet B','Trigger',rotpt(loc(PB,KT*2+.6,28.5),-THMAX)),('tooth 1','Wheel',loc(LEAD0,-1,29.2))]):
    q=tr(part,p); near=min(((math.hypot((s[0]+s[2])/2-q[0],(s[1]+s[3])/2-q[1])) for s in S))
    for s in S: a.plot([s[0],s[2]],[s[1],s[3]],lw=.45/12*7*72*.93,color='tab:orange' if 'External' in s[4] else 'tab:blue',alpha=.6,solid_capstyle='round')
    a.plot(*q,'kx'); a.set_xlim(q[0]-6,q[0]+6); a.set_ylim(q[1]-6,q[1]+6); a.set_aspect('equal'); a.set_title(f'{n} z={Z} nearest seg mid {near:.2f}')
plt.savefig('g.png',dpi=55,bbox_inches='tight'); print(len(S))
