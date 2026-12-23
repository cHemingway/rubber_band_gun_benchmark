import trimesh
bad=0
for f in ['Frame','Cover','Wheel','Trigger','Safety','Grip','plate1']:
    m=trimesh.load(f'out/{f}.stl'); n=len(m.split(only_watertight=False)); want=6 if f=='plate1' else 1
    bad|=n!=want or not m.is_watertight; print(f,'shells',n,'want',want,'watertight',m.is_watertight)
print('SHELLS OK' if not bad else 'SHELLS BAD')
