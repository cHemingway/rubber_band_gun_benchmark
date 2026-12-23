import solidcraft as sc,sys
dy=float(sys.argv[1])
with sc.session() as d:
    c=d.cmd; c.doc.open(path='/app/work/out/gun.sc')
    c.solid.move(bodies=['Cover'],translate=[0,dy,0.05]); r=c.inspect.interference(bodies=['Cover'],against='*')
    print('cover raised',dy,'mm ->',[(i['a'],i['b'],round(i['volume_mm3'],2),[round(v,1) for v in i['bbox']['min']],[round(v,1) for v in i['bbox']['max']]) for i in r['interferences']],'unchecked',r.get('unchecked'))
