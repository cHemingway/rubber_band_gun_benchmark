import json, numpy as np, math
from shapely.geometry import Polygon
from shapely.validation import explain_validity
commands=[]
def cmd(command,**params):commands.append(dict(command=command,params=params))
def xy(x):return list(np.round(x,6))
def norm(x):return x/np.linalg.norm(x)
# Rows are XY tangent intersections and radii
def loop(seq):
    points=np.array([a[:2] for a in seq],float)
    edges=[]
    full=[]
    for i,v in enumerate(points):
        a=norm(points[i-1]-v)
        b=norm(points[(i+1)%len(seq)]-v)
        r=seq[i][2] if len(seq[i])>2 else 0
        h=math.acos(np.clip(a@b,-1,1))/2
        d=r/math.tan(h)
        start=v+d*a
        end=v+d*b
        if r:
            cen=v+r*norm(a+b)/math.sin(h)
            mid=cen-r*norm(a+b)
            s=math.atan2(*(start-cen)[::-1])
            e=math.atan2(*(end-cen)[::-1])
            for t in np.linspace(s,s+(e-s+math.pi)%(2*math.pi)-math.pi,25):
                full.append(cen+r*np.array([math.cos(t),math.sin(t)]))
            edges.append((xy(start),xy(mid),xy(end)))
        else:
            full.append(v)
            edges.append((xy(v),None,xy(v)))
    for i,(a,m,b) in enumerate(edges):
        c=edges[i-1][2]
        dist=(np.array(a)-c)@norm(points[i]-points[i-1])
        if dist<.02: print('OVERLAP',seq[i-1],seq[i],dist)
        cmd('sketch.line',points=[c,a])
        if m:cmd('sketch.arc.three_point',start=a,through=m,end=b)
    return full
def save(f):
    json.dump(dict(commands=commands),open(f+'.json','w'))
T=6.45
s=.115
g=.69
cmd('parameters.add',name='Stock',expression=f'{T} mm')
cmd('sketch.create',plane='XY',name='Chassis outline')
# trace starts at top of lift shelf, continues into stop, flexure, catch, nose, guard, grip and trigger
outline=[
  (-g,0),(-g-12*s,-12,1.3),(3,-12,0.8),
  (36,-8.32,2),(81,-8.32,1.32),(81,-5.35,1.32),
  (2,-5.35),(-5.35*s,-5.35,.65),(3.7*s,3.7,.85),
  (4,3.7,1.5),(10,-1.05,3),(118,-1.85,4),
  (126,1.05,2.6),(135,1.05,.85),(135,-.5,.55),(130.8,-1.3,.76),
  (130.8,-3.1,.73),(136,-4.7,.8),(136,-9.8,1.6),(127,-9.8,3.5),
  (118,-6.35,4),(89,-6.35,4),(82,-11,3),
  (69,-43,10),(59,-49,10),(14,-49,5),
  (4,-90,8),(6,-96,2),(-26,-96,5),(-9,-34,8),(-14,-21,3.4),
  (6,-21,3),(19,-31,8),(16,-44.5,2.9),
  (59,-44.5,8),(74,-9.98,3),
  (42,-9.98,3.6),(38,-15,5.5),(32,-32,11),(36,-40.5,1.9),
  (29,-40.5,2.5),(26,-31,10),(31,-15,2.6),(-7,-18,3.5),(-4.8,0,1.1)]
holes=[
 [(-8,-25,2),(5,-25,2),(14,-32,5),(11,-43,2),(-5,-36,3)],
 [(-6,-40,2),(11,-47.5,2),(6.5,-66,2),(-12,-58,2)],
 [(-12.6,-62,2),(5.4,-70,2),(.2,-91.6,2),(-20.9,-91.6,2)],
]
outer=loop(outline)
inner=[loop(h) for h in holes]
shape=Polygon(outer,inner)
print('outline',explain_validity(shape),shape.bounds,shape.area)
cmd('sketch.finish')
cmd('solid.extrude',name='Side profile',body_name='Swift',distance='Stock',operation='new')
save('base')
def key(name,left,right,y1,y2,op):
    sections=[]
    for i,y in enumerate([y1,y2]):
        sk=name+str(i)
        sections.append(dict(sketch=sk))
        cmd('sketch.create',name=sk,plane='XZ',offset=y)
        pts=[(left,-.82),(0,-.82),(right,-2.42),(right,-4.03),(0,-5.63),(left,-5.63)]
        cmd('sketch.line',points=[[round(x+s*y-(g if op=='join' else 0),6),z] for x,z in pts],closed=True)
        cmd('sketch.finish')
    cmd('solid.loft',name=name,sections=sections,operation=op)
key('Catch relief',-.32,1.46,-6,4.2,'cut')
key('Lifter tongue',-.6,1.46,-9.2,0,'join')
cmd('appearance.assign',bodies=['Swift'],color='#16A59C')
save('swift')
if __name__=='__main__':
 import matplotlib.pyplot as plt
 fig,ax=plt.subplots(figsize=(12,7.4))
 ax.fill(*np.array(outer).T,color='#168789')
 for h in inner:ax.fill(*np.array(h).T,'w')
 ax.axis('equal')
 fig.tight_layout()
 plt.savefig('view.png')
