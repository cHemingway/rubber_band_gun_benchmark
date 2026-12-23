"""Builds the gun in its assembled pose with SolidCraft, saves gun.sc and exports one STL per part."""
import sys, json, numpy as np
import solidcraft as sc
from geo import *
OUT=sys.argv[1] if len(sys.argv)>1 else 'out'
import os; os.makedirs(OUT,exist_ok=True)
F=lambda p:[round(float(p[0]),4),round(float(p[1]),4)]
PARAMS=dict(t_plate=1.5,cavity=5.5,t_cover=1.5,t_web=1.0,t_flange=1.25,t_wheel=5.0,t_trigger=5.0,t_tongue=5.25,t_grip=10.0,
  play=0.25,axle_d=8.0,axle_fit=0.5,pin_d=6.0,pin_fit=0.4,neck_fit=0.4,head_fit=0.7,slide=5.5,bump_h=1.0)
val=dict(PARAMS); ev=lambda e: float(eval(str(e),{},val))
with sc.session() as d:
    c=d.cmd
    for k,v in PARAMS.items(): c.parameters.add(name=k,expression=f"{v} mm")
    n=[0]
    def poly(body,name,pts,z,h,op='join',fil={},targets=None):
        """closed outline -> prism from z, height h; fil: {radius: [vertex indices]}"""
        pts=[F(p) for p in pts]; sk='sk '+name
        c.sketch.create(plane='XY',name=sk,offset=str(z))
        c.sketch.line(points=pts,closed=True)
        c.sketch.constraint.fix(entities=[f'l{i+1}' for i in range(len(pts))],fixed=True)
        c.sketch.finish()
        kw=dict(distance=str(h),name=name,operation=op)
        if op=='new': kw['body_name']=body
        else: kw['targets']=[body]
        c.solid.extrude(**kw)
        if op=='new':
            zm=ev(z)+ev(h)/2
            for r,idx in fil.items():
                c.solid.fillet(edges=[pts[i]+[zm] for i in idx],radius=r,name=f'{name} r{r}',body=body)
    def cyl(body,name,p,dia,z,h,op='join'):
        kw=dict(diameter=str(dia),height=str(h),base=[round(float(p[0]),4),round(float(p[1]),4),str(z)],operation=op,name=name)
        if op=='new': kw['body_name']=body
        else: kw['targets']=[body]
        c.solid.cylinder(**kw)
    def cone(body,name,p,d1,d2,z,h):
        c.solid.cone(diameter=str(d1),top_diameter=str(d2),height=str(h),base=[p[0],p[1],str(z)],operation='join',targets=[body],name=name)
    Z='t_plate+cavity'
    # ---------------- frame
    b='Frame'
    poly(b,'Frame plate',PLATE,0,'t_plate','new',{4:[2,5,6,7,8],6:[11,12,13],3:[0,1]})
    poly(b,'Frame window',WINDOW,'-1','t_plate+2','cut')
    poly(b,'Barrel web',BARREL,0,'t_web')
    ft=PARAMS['t_flange']; up=lambda L,q:[(x,y+q) for x,y in L]
    poly(b,'Barrel top flange',BTOP+up(BTOP,-ft)[::-1],0,Z)
    poly(b,'Barrel bottom flange',BBOT+up(BBOT,ft)[::-1],0,Z)
    poly(b,'Nose',NOSE,0,Z+'+t_cover')
    MUSH={'Axle':((0,0),'axle_d',6.0,8.0),'Trigger pin':(P,'pin_d',4.2,5.9),'Front post':(F1,'8',4.8,7.0),'Rear post':(G1,'pin_d',4.4,6.0)}
    for k,(p,dd,nd,hd) in MUSH.items():
        cyl(b,k,p,dd,0,Z); cyl(b,k+' neck',p,nd,Z,'t_cover+play')
        cone(b,k+' head',p,nd,hd,Z+'+t_cover+play',(hd-nd)/2); cone(b,k+' lead',p,hd,hd-1.0,f'{Z}+t_cover+play+{(hd-nd)/2}',0.5)
    cyl(b,'Latch post',G2,'pin_d',0,Z); cone(b,'Latch bump',G2,4.0,3.4,Z,'bump_h')
    cyl(b,'Guard post',G3,'5',0,Z); cyl(b,'Safety post',Q,'pin_d',0,Z); cyl(b,'Rest stop',rest_peg(),'5',0,Z)
    # ---------------- cover
    b='Cover'
    CP=[p for p in PLATE]
    poly(b,'Cover plate',CP,Z,'t_cover','new',{4:[2,5,6,7,8],6:[11,12,13],3:[0,1]})
    poly(b,'Cover window',WINDOW,Z+'-1','t_cover+2','cut')
    for k,(p,dd,nd,hd) in MUSH.items():
        w=nd/2+PARAMS['neck_fit']/2
        poly(b,k+' slot',[(p[0]-w,p[1]),(p[0]+w,p[1]),(p[0]+w,p[1]-PARAMS['slide']),(p[0]-w,p[1]-PARAMS['slide'])],Z+'-1','t_cover+2','cut')
        cyl(b,k+' slot end',p,f'{nd}+neck_fit',Z+'-1','t_cover+2','cut')
        c.solid.cylinder(diameter=f'{hd}+head_fit',height='t_cover+2',base=[p[0],f'{p[1]} mm-slide',Z+'-1'],operation='cut',targets=[b],name=k+' keyhole')
    poly(b,'Latch slit',[(-45,-42.2),(-4,-42.2),(-4,-41.2),(-45,-41.2)],Z+'-1','t_cover+2','cut')
    poly(b,'Latch end',[(-45,-60),(-28.3,-60),(-28.3,-41.7),(-45,-41.7)],Z+'-1','t_cover+2','cut')
    cyl(b,'Latch hole',G2,4.5,Z+'-1','t_cover+2','cut')
    # ---------------- wheel
    b='Wheel'; zw='t_plate+(cavity-t_wheel)/2'
    cyl(b,'Wheel disc',(0,0),2*RR,zw,'t_wheel','new')
    for k in range(N):
        poly(b,f'Tooth {k+1}',[loc(LEAD0+k*PITCH,t,r) for t,r in TOOTH],zw,'t_wheel')
    cyl(b,'Wheel bore',(0,0),'axle_d+axle_fit',zw+'-1','t_wheel+2','cut')
    for k in range(5):
        cyl(b,f'Wheel window {k+1}',pol(14.0,LEAD0+k*72),12,zw+'-1','t_wheel+2','cut')
    cyl(b,'THIS SIDE UP dimple',pol(18.5,LEAD0+36),2.6,zw+'+t_wheel-0.75','1','cut')
    # ---------------- trigger
    b='Trigger'; zt='t_plate+(cavity-t_trigger)/2'
    poly(b,'Blade',BLADE,zt,'t_trigger','new',{1.5:[5,6]})
    cyl(b,'Trigger hub',P,11.2,zt,'t_trigger')
    for nm,arm,end,pal in (('A',ARMS[0],A_END,A_POLY),('B',ARMS[1],B_END,B_POLY)):
        poly(b,f'Arm {nm}',arm,zt,'t_trigger'); cyl(b,f'Arm {nm} end',end,5.2,zt,'t_trigger'); poly(b,f'Pallet {nm}',pal,zt,'t_trigger')
    poly(b,'Return leaf',LEAF,zt,'t_trigger')
    cyl(b,'Leaf tip',LEAF_B,2.0,zt,'t_trigger')
    cyl(b,'Trigger bore',P,'pin_d+pin_fit',zt+'-1','t_trigger+2','cut')
    # ---------------- safety
    b='Safety'; dv=lambda a,r:(Q[0]+r*cos(radians(a)),Q[1]+r*sin(radians(a)))
    cyl(b,'Safety hub',Q,9.6,zt,'t_trigger','new')
    poly(b,'Safety lobe',strip(Q,dv(SAFE_DIR,LOBE),4.5),zt,'t_trigger'); poly(b,'Safety handle',strip(Q,dv(HANDLE_SAFE,HANDLE),4.0),zt,'t_trigger')
    cyl(b,'Safety bore',Q,'pin_d-0.1',zt+'-1','t_trigger+2','cut')
    poly(b,'Safety split',strip(Q,dv(20,7),1.0),zt+'-1','t_trigger+2','cut')
    # ---------------- grip
    b='Grip'; zg='t_plate+(cavity-t_tongue)/2'; W=1.25
    poly(b,'Grip outline',GRIP,zg,'t_grip','new',{5:[3,10,11],3:[4,8,9],2:[1,2]})
    from shapely.geometry import Polygon as PG
    # hollow the handle and the tongue, leaving ribs
    o=PG(GRIP); inner=o.buffer(-W,join_style=2)
    from shapely.geometry import box as bx
    cells=[inner.intersection(bx(-80,-140,0,-84)),inner.intersection(bx(-80,-82.75,0,-55.2))]
    for i,q in enumerate(cells):
        poly(b,f'Grip cell {i+1}',list(q.exterior.coords)[:-1],zg+'-1','t_grip+2','cut')
    t=inner.intersection(bx(-80,-53.6,0,0))
    poly(b,'Grip step',[(-34.3,-53.3),(5,-53.3),(5,0),(-34.3,0)],zg+'+t_tongue','t_grip','cut')
    poly(b,'Tongue pocket',list(t.exterior.coords)[:-1],zg+'+1.5','t_grip','cut')
    for i,p in enumerate((G1,G2)): cyl(b,f'Grip boss {i+1}',p,10,zg,'t_tongue')
    for i in range(len(GUARD)-1): poly(b,f'Guard {i+1}',strip(GUARD[i],GUARD[i+1],2.4),zg,'t_tongue')
    for i in range(1,len(GUARD)-1): cyl(b,f'Guard bend {i}',GUARD[i],3.2,zg,'t_tongue')
    poly(b,'Trigger stop',STOPNUB,zg,'t_tongue')
    cyl(b,'Guard eye',G3,9,zg,'t_tongue')
    for i,(p,dd) in enumerate(((G1,'pin_d+pin_fit'),(G2,'pin_d+pin_fit'),(G3,'5+pin_fit'))): cyl(b,f'Grip hole {i+1}',p,dd,zg+'-1','t_tongue+3','cut')
    for k,col in dict(Frame='#e8672c',Cover='#f0b429',Wheel='#2f353d',Trigger='#d7263d',Safety='#2a9d5c',Grip='#30577d').items():
        c.appearance.assign(bodies=[k],color=col)
    m=c.inspect.measure()
    for x in m['bodies']: print(x['name'],round(x['volume_mm3']),json.dumps(x.get('bbox')),x.get('closed'))
    c.file.save(path=os.path.abspath(f'{OUT}/gun.sc'))
    for x in ('Frame','Cover','Wheel','Trigger','Safety','Grip'):
        c.file.export_stl(path=os.path.abspath(f'{OUT}/{x}.stl'),bodies=[x])
