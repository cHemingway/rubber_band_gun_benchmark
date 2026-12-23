import solidcraft as sc,json,os
N=json.load(open('nest.json')); O='/app/work/out'
with sc.session() as d:
    c=d.cmd; c.doc.open(path=f'{O}/gun.sc')
    bb={x['name']:x['bbox'] for x in c.inspect.measure()['bodies']}
    for k,(a,x,y) in N.items():
        c.solid.move(bodies=[k],axis=[0,0,1],angle=f'{a:.4f} deg',origin=[0,0,0],translate=[round(x,3),round(y,3),-round(bb[k]['min'][2],5)],name=f'Lay {k}')
    m=c.inspect.measure()['bodies']
    print('z min',[round(x['bbox']['min'][2],4) for x in m],'xy max',max(max(x['bbox']['max'][:2]) for x in m),'min',min(min(x['bbox']['min'][:2]) for x in m))
    c.file.save(path=f'{O}/plate1.sc'); c.file.export_stl(path=f'{O}/plate1.stl')
