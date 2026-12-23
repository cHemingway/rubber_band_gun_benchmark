import re,json,subprocess,math
from geo import *
subprocess.run('prusa-slicer -g --load /opt/slicer/mini.ini --load print.ini -o /tmp/f.gcode out/plate1.stl',shell=True,capture_output=True)
N_=json.load(open('nest.json'))
import trimesh; B_=trimesh.load('out/plate1.stl').bounds; SH=90-(B_[0]+B_[1])/2
def tr(part,p):
    a,x,y=N_[part]; a=radians(a); return (p[0]*cos(a)-p[1]*sin(a)+x+SH[0],p[0]*sin(a)+p[1]*cos(a)+y+SH[1])
pts={'leaf mid':tr('Trigger',tuple((np.array(LEAF_A)*.3+np.array(LEAF_B)*.7))),'pallet A tip':tr('Trigger',loc(PA,.9,28.2)),'pallet B tip':tr('Trigger',rotpt(loc(PB,KT*2+.6,28.5),-THMAX)),'tooth 1 tip':tr('Wheel',loc(LEAD0,-1,29.2)),'nose lip':tr('Frame',(XN-3,17.1)),'grip wall':tr('Grip',(-55.2,-98))}
seen={k:set() for k in pts}; x=y=z=0; ext=[1e9,-1e9,1e9,-1e9]
def seg(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=dx*dx+dy*dy; t=0 if L==0 else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L)); return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
for l in open('/tmp/f.gcode'):
    if l.startswith('G1'):
        d={a:float(b) for a,b in re.findall(r'([XYZE])(-?[\d.]+)',l.split(';')[0])}; nx,ny=d.get('X',x),d.get('Y',y)
        if 'Z' in d: z=d['Z']
        if d.get('E',0)>0 and (nx,ny)!=(x,y) and y>0:
            for k,p in pts.items():
                if seg(p,(x,y),(nx,ny))<.45: seen[k].add(round(z,2))
            ext=[min(ext[0],nx),max(ext[1],nx),min(ext[2],ny),max(ext[3],ny)]
        x,y=nx,ny
print({k:len(v) for k,v in seen.items()},'print XY extents',ext, 'layers for a 5 mm part: 20 (0.2 + 19-20 x 0.25)')
