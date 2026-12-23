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
s=.17
g=.92
cmd('parameters.add',name='Stock',expression=f'{T} mm')
cmd('parameters.add',name='TongueDepth',expression='1.68 mm')
cmd('sketch.create',plane='XY',name='Chassis outline')
# trace starts at top of lift shelf, continues into stop, flexure, catch, nose, guard, grip and trigger
outline=[
  (-g,0),(-g-12*s,-12,1.3),(3,-12.6,0.8),
  (46,-9.32,2),(70,-9.32,1.32),(70,-6.35,1.32),
  (-6.35*s,-6.35,.65),(3.55*s,3.55,.85),
  (4,3.55,1.5),(10,-1.05,3),(118,-1.85,4),
  (126,1.05,2.6),(135,1.05,.85),(135,-.5,.55),(130.8,-1.3,.76),
  (130.8,-3.1,.73),(136,-4.7,.8),(136,-9.8,1.6),(127,-9.8,3.5),
  (118,-6.35,4),(79,-6.35,4),(74,-12,3),
  (68,-43,10),(59,-49,10),(14,-49,5),
  (3.4,-92.46,8),(5.9,-101,2.2),(-10.3,-101,1.1),(-11.5,-99.25,.96),(-19,-99.25,.96),(-20.2,-101,1.1),(-27.37,-101,4),(-9,-34,8),(-15.2,-21,3.4),
  (-4.5,-21,.9),(-3.3,-22.75,.95),(4.2,-22.75,.95),(5.4,-21,.8),
  (6.6,-21,1.1),(19,-31,8),(16,-44.5,2.9),
  (59,-44.5,8),(68,-10.98,1.9),
  (45,-10.98,4),(38,-15,5.5),(32,-32,11),(36,-41,1.9),
  (29,-41,2.5),(26,-31,10),(31,-16,2.6),(-7,-18,3.5),(-4.8,0,1.1)]
holes=[
 [(-8.1,-26.4,2),(5,-26.4,2),(14,-32,5),(11,-43,2),(-5,-36,3)],
 [(-6,-40,2),(11,-47.5,2),(6.5,-66,2),(-12,-58,2)],
 [(-12.6,-62,2),(5.4,-70,2),(-.65,-95.5,2),(-21.9,-95.5,2)],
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
        cmd('sketch.line',points=[[('TongueDepth + ('+str(round(s*y-(g if op=='join' else 0),6))+' mm)' if x==right else round(x+s*y-(g if op=='join' else 0),6)),f'-Stock/2 + ({z+T/2:.3f} mm)'] for x,z in pts],closed=True)
        cmd('sketch.finish')
    cmd('solid.loft',name=name,sections=sections,operation=op)
key('Catch relief',-.32,1.68,-7,4.2,'cut')
key('Lifter tongue',-.6,1.68,-9.2,0,'join')
def bevel(name,point,vector,sign,start,end):
    v=norm(np.array(vector))
    inward=np.array([-v[1],v[0]])*sign
    for side in ['Bed','Top']:
        sections=[]
        for j,depth in enumerate([-.15,1.3]):
            sk=name+side+str(j)
            z=depth if side=='Bed' else 'Stock - ('+str(depth)+' mm)'
            cmd('sketch.create',name=sk,plane='XY',offset=z)
            sections.append(dict(sketch=sk))
            d=1.1-depth
            cmd('sketch.line',points=[xy(np.array(point)+i*v+t*inward) for i,t in [(start,-1.7),(start,-.5),(start+2,d),(end-2,d),(end,-.5),(end,-1.7)]],closed=True)
            cmd('sketch.finish')
        cmd('solid.loft',name=name+side,sections=sections,operation='cut')
bevel('Palm',[-9,-34],[-18.37,-67],1,2,62)
bevel('Fingers',[14,-49],[-10.6,-43.46],-1,5,40)
cmd('solid.move',bodies=['Swift'],translate=[35.06283,138.725,0],name='Center on MINI')
cmd('appearance.assign',bodies=['Swift'],color='#16A59C')
cmd('browser.visibility',folder='sketches',visible=False)
save('swift')
if __name__=='__main__':
 import matplotlib.pyplot as plt
 fig,ax=plt.subplots(figsize=(12,7.4))
 ax.fill(*np.array(outer).T,color='#168789')
 for h in inner:ax.fill(*np.array(h).T,'w')
 ax.axis('equal')
 fig.tight_layout()
 plt.savefig('view.png')
