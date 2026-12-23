import solidcraft as sc
with sc.session() as d:
    c=d.cmd; c.doc.open(path='/app/work/out/gun.sc')
    for k,v in (('axle_fit','0.8 mm'),('pin_fit','0.6 mm'),('neck_fit','0.6 mm'),('t_wheel','4.75 mm')): c.parameters.change(name=k,expression=v)
    t=c.document.inspect(); bad=[f for f in t['timeline'] if isinstance(f,dict) and f.get('error')] if isinstance(t.get('timeline'),list) else t.get('timeline')
    m=c.inspect.measure()['bodies']; print('param rebuild: errors',str(bad)[:200],[(x['name'],round(x['volume_mm3']),x.get('closed')) for x in m])
